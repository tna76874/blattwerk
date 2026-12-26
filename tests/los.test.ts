import { describe, expect, it } from 'vitest'; import { readdirSync, readFileSync } from 'node:fs'; import katex from 'katex';
import { liesHeft, ziehe, type Vorlage } from '../src/ueben/ziehen'; import { validiere, zieheSicher } from '../src/ueben/pruefer'; import { wuerfel } from '../src/uebungen/siegel'; import { alsText, ausText, berichtPdf, liesPdf, umbruch } from '../src/los/bericht'; import { Beobachter, vergissStelle } from '../src/los/signale'; import { eingaben } from '../src/los/stapel'; import { finde, kurz, leere, lies, merke, tabelle } from '../src/los/verlauf';
const formel = (t: string) => { try { katex.renderToString(t); return ''; } catch (e) { return (e as Error).message; } }, daten = Uint8Array.from({ length: 300 }, (_, i) => i * 37 & 255), seite = { antworten: 42, kann: [{ name: 'Brüche addieren', satz: 'Du findest den gemeinsamen Nenner (auch bei großen Zahlen) – sicher und schnell.' }], naechstes: [{ name: 'Terme', satz: 'Aus −(x − 3) wird −x + 3.', schritt: 'Rechne drei Aufgaben mit Minusklammer.' }] };
describe.each(readdirSync('training/diagnose'))('Kurze Aufgaben %s', f => {
  const H = liesHeft(readFileSync('training/diagnose/' + f, 'utf8'));
  it.each(Object.entries(H))('%s', (_n, V) => { for (const v of V) { expect(validiere(v, wuerfel(v.t), 40, formel).fehler, v.t).toEqual([]); expect(v.weg ?? v.fragen?.[0].at(-1) ?? v.aussagen?.every(a => a.includes(' | ')), v.t).toBeTruthy(); } });
  it('verrät keine Fehlvorstellung', () => { expect(readFileSync('training/diagnose/' + f, 'utf8')).not.toMatch(/ >[a-z]+-[a-z]+/); });
});
describe('Bericht', () => {
  it('PDF hin und zurück', async () => { const p = berichtPdf(seite, daten, 'https://example.org/'); expect(await liesPdf(p)).toEqual({ daten, fach: 'mathe', verlauf: null }); const s = Buffer.from(p).toString('latin1'), x = Number(s.match(/startxref\n(\d+)/)![1]); expect(s.slice(x, x + 4)).toBe('xref'); for (const [i, m] of [...s.matchAll(/^(\d{10}) 00000 n/gm)].entries()) expect(s.slice(Number(m[1])).startsWith(`${i + 1} 0 obj`)).toBe(true); });
  it('findet gepackte Angaben', async () => { const p = Buffer.concat([Buffer.from('%PDF-1.5\n1 0 obj\nstream\n'), Buffer.from(await new Response(new Blob([`<</Keywords(BLATTWERK1:${alsText(daten)})>>`]).stream().pipeThrough(new CompressionStream('deflate'))).arrayBuffer()), Buffer.from('\nendstream')]); expect(await liesPdf(new Uint8Array(p))).toEqual({ daten, fach: 'mathe', verlauf: null }); });
  it('PDF nennt das Fach, Mathe bleibt wie bisher', async () => { const p = berichtPdf(seite, daten, 'https://example.org/', '', daten, 'deutsch'); expect(await liesPdf(p)).toEqual({ daten, fach: 'deutsch', verlauf: null }); expect(Buffer.from(p).toString('latin1')).toContain('BLATTWERK1:deutsch.'); expect(Buffer.from(berichtPdf(seite, daten, 'https://example.org/')).toString('latin1')).not.toContain('BLATTWERK1:mathe'); });
  it('fremdes PDF', async () => { expect(await liesPdf(new TextEncoder().encode('%PDF-1.4 nichts'))).toBeNull(); });
  it('Text und Bytes', () => { expect(ausText(alsText(daten))).toEqual(daten); });
  it('Umbruch verliert kein Wort', () => { const t = 'Dein Name steht nicht darin. Ausgewertet wird die ganze Klasse.'; expect(umbruch(t, 11, 120).join(' ')).toBe(t); });
});
describe('Aufgabenverlauf', () => {
  const s = { ms: 4210.4, erste: 900, tasten: 3, geloescht: 1, wechsel: 0, weg: 0, optionen: [] }, n = { v: 'd7:3.2:0', saat: 12345, phase: 'einstieg', grund: 1, summe: 0xabc } as const;
  it('steht im PDF und kommt unverändert zurück, auch gepackt', async () => {
    leere(); expect(tabelle()).toBe(''); merke(20000, n, { s: 2, t: 'x' }, 1, '0', s, 'ff'); merke(20003, n, { s: 2, t: 'x' }, 0, 'w', s, 'ff'); const t = tabelle(), Z = lies(t); expect(Z.length).toBe(2); expect(Z[1]).toMatchObject({ nr: '2', tag: '3', aufgabe: 'd7:3.2:0', fassung: 'abc', zufallszahl: '12345', ergebnis: '0', antwort: 'w', ms: '4210' });
    const p = berichtPdf(seite, daten, 'https://example.org/', t); expect(await liesPdf(p)).toEqual({ daten, fach: 'mathe', verlauf: t }); const roh = Buffer.from(p).toString('latin1'); for (const [i, m] of [...roh.matchAll(/^(\d{10}) 00000 n/gm)].entries()) expect(roh.slice(Number(m[1])).startsWith(`${i + 1} 0 obj`)).toBe(true);
    const pack = async (x: string) => Buffer.concat([Buffer.from('stream\n'), Buffer.from(await new Response(new Blob([x]).stream().pipeThrough(new CompressionStream('deflate'))).arrayBuffer()), Buffer.from('\nendstream\n')]); expect(await liesPdf(new Uint8Array(Buffer.concat([await pack(t), await pack(`(BLATTWERK1:${alsText(daten)})`)])))).toEqual({ daten, fach: 'mathe', verlauf: t }); leere();
  });
  it('nimmt keine Namen auf', () => { expect(kurz({ typ: 'rechnen' }, ['0', 'Max 12,5'])).toBe('??x 12,5'); expect(kurz({ typ: 'eingabe' }, 'Lena;3')).toBe('?????3'); });
  it('legt Plätze der Vorlage ab', () => { expect(kurz({ typ: 'auswahl', optionen: ['a', 'b', 'c'] }, [1], [2, 0, 1])).toBe('0'); expect(kurz({ typ: 'auswahl', optionen: [] }, null)).toBe('w'); });
  it('abgeschnitten', () => { expect(finde('#BLATTVERLAUF1\nnr')).toBeNull(); });
});
describe('Beobachter', () => {
  it('misst Zeiten ohne die Zeit in einem anderen Tab', () => { let t = 0; const b = new Beobachter(3, () => t); t = 1000; b.zeige(1); t = 1600; b.zeige(2); t = 1800; b.zeige(-1); t = 2000; b.versteckt(true); t = 5000; b.versteckt(false); t = 5500; b.taste(); b.loesche(); t = 6000; const s = b.fertig(); expect(s).toMatchObject({ ms: 3000, erste: 2500, tasten: 1, geloescht: 1, wechsel: 0, weg: 3000, optionen: [0, 600, 200], besucht: 2, zurueck: 0 }); });
  it('erkennt Kehrtwenden, aber kein Zittern', () => { let t = 0; const b = new Beobachter(2, () => t++); for (const x of [0, 50, 55, 50, 100, 50, 100]) b.bewege(x, 0); const s = b.fertig(); expect(s.kehren).toBe(2); expect(s.umweg).toBe(20); });
  it('zählt Rückkehr zu einer Antwort und Klicks ins Leere', () => { let t = 0; const b = new Beobachter(2, () => t); for (const i of [0, 1, 0]) { b.zeige(i); t += 300; } b.klickeDaneben(); expect(b.fertig()).toMatchObject({ besucht: 2, zurueck: 1, daneben: 1 }); });
  it('merkt lange Ruhe, ein anderer Tab zählt nur als weg', () => { let t = 0; const b = new Beobachter(0, () => t); t = 60000; b.lebt(); b.versteckt(true); t = 200000; b.versteckt(false); t = 201000; expect(b.fertig()).toMatchObject({ ruhe: 60000, weg: 140000, ms: 61000 }); });
  it('zählt Klicks an immer dieselbe Stelle, bis jemand anders drankommt', () => { vergissStelle(); const klick = (x: number) => { const b = new Beobachter(3, () => 0); b.waehle(1, 3, x, 200); return b.fertig().gleich; }; expect([klick(100), klick(105), klick(110), klick(300)]).toEqual([1, 2, 3, 1]); vergissStelle(); expect(klick(300)).toBe(1); });
});
describe('Antwort für das Lernmodell', () => {
  const v = (x: Partial<Vorlage>) => ({ s: 1, t: 'Probe', ...x }) as Vorlage;
  it('Auswahl', () => { for (let i = 0; i < 30; i++) { const g = zieheSicher(v({ fragen: [['A?', 'ja', 'n0', 'n1', '!w'], ['B?', 'ja', 'm0', 'm1', '!w']] }), wuerfel('a' + i)), o = (g.u as { optionen: string[] }).optionen; o.forEach((x, j) => { const e = eingaben(g, [j], x === 'ja')[0]; expect(e).toBe(x === 'ja' ? 'r' + g.fall : `q${x[0] === 'n' ? 0 : 1}.${x[1]}`); }); } });
  it('Auswahl mit Zahlen', () => { const g = ziehe(v({ zahlen: { a: '3..9' }, fragen: [['{a}?', '{a}', '{=a+1}', '{=a+2}', '!w']] }), wuerfel('b')), o = (g.u as { optionen: string[] }).optionen; expect(g.werte!.a).toBe(Number(o[g.folge!.indexOf(0)])); expect(eingaben(g, [o.indexOf(String(g.werte!.a + 2))], false)).toEqual(['q0.1']); });
  it('Aussagen', () => { const A = ['+ a', '- b', '+ c', '- d', '+ e'], g = ziehe(v({ aussagen: A }), wuerfel('c')); const e = eingaben(g, [], false, [true, false, true, true]); e.forEach((x, i) => expect(A[Number(x.slice(1))].slice(2)).toBe((g.u as { aussagen: { a: string }[] }).aussagen[i].a)); expect(e[1][0]).toBe('a'); });
});
