import { describe, expect, it } from 'vitest'; import { readdirSync, readFileSync } from 'node:fs'; import katex from 'katex'; import { liesHeft, type Vorlage } from '../src/ueben/ziehen'; import { liesLaborhefte, liesQuelle } from '../src/ueben/labore'; import { LABORE } from '../src/labor/liste'; import { LABORNAMEN } from '../src/labor/index'; import { binom } from '../src/labor/mathe_mehr'; import { laengen, vigenere } from '../src/labor/informatik_mehr'; import { validiere, zieheSicher } from '../src/ueben/pruefer'; import { wuerfel } from '../src/uebungen/siegel';
const formel = (t: string) => { try { katex.renderToString(t); return ''; } catch (e) { return (e as Error).message; } };
const hefte = readdirSync('training', { recursive: true }).map(String).filter(f => /^\w+\/\w+\.yaml$/.test(f) && !f.startsWith('diagnose/'));
describe.each(hefte)('Mehr üben %s', f => {
  const heft = liesHeft(readFileSync('training/' + f, 'utf8')), [fach, k] = f.replace('.yaml', '').split('/'), da = readdirSync(`katalog/${fach}/${k}`).map(x => x.replace('.md', ''));
  it('gibt es zu jeder Lektion', () => { expect(Object.keys(heft).sort()).toEqual(da.sort()); });
  it.each(Object.entries(heft))('%s', (_nr, V) => {
    for (const s of [1, 2, 3]) expect(V.filter(v => v.s === s).length, `Stufe ${s}`).toBeGreaterThanOrEqual(2);
    for (const v of V) expect(validiere(v, wuerfel(v.t), 40, formel).fehler, v.t).toEqual([]);
  });
});
const labore = liesLaborhefte(readFileSync('training/labore.yaml', 'utf8'));
describe('Laborhefte', () => {
  it('gibt es zu jedem Labor', () => { expect(Object.keys(labore).sort()).toEqual(LABORE.map(l => l[0]).sort()); });
  it.each(Object.entries(labore))('%s', (_n, L) => {
    expect(L.probiere.length).toBeGreaterThan(0); for (const p of L.probiere) { expect(p).toHaveLength(2); p.forEach(x => expect(typeof x).toBe('string')); }
    for (const q of L.aus ?? []) { const { fach, klasse, nr } = liesQuelle(q); expect(liesHeft(readFileSync(`training/${fach}/${klasse}.yaml`, 'utf8'))[nr], q).toBeTruthy(); }
    for (const v of L.aufgaben) expect(validiere(v, wuerfel(v.t), 40, formel).fehler, v.t).toEqual([]);
  });
  it('jedes Labor der Liste ist gebaut', () => { for (const [n] of LABORE) expect(LABORNAMEN).toContain(n); });
  it('unverständliche Quelle fällt auf', () => { expect(() => liesQuelle('mathe 7')).toThrow(/nicht verständlich/); });
});
describe('Rechnen in den Laboren', () => {
  it('Vigenère hin und zurück', () => { expect(vigenere('HAUS', 'BC')).toBe('ICVU'); expect(vigenere('ICVU', 'BC', -1)).toBe('HAUS'); });
  it('Lauflängen beginnen mit Weiß', () => { expect(laengen([0, 0, 1, 1, 1, 0])).toEqual([2, 3, 1]); expect(laengen([1, 1])).toEqual([0, 2]); });
  it('Binomialverteilung', () => { expect(binom(4, .5, 2)).toBeCloseTo(.375, 12); expect([...Array(21)].reduce((s, _, k) => s + binom(20, .3, k), 0)).toBeCloseTo(1, 12); });
});
describe('Neue Aufgabenformate', () => {
  const zieh = (x: Partial<Vorlage>, i: number) => zieheSicher({ s: 1, t: 'Probe', ...x } as Vorlage, wuerfel('f' + i));
  it('Fehler finden: die markierte Zeile weicht als erste ab', () => { const gut = ['A', 'B', 'C']; for (let i = 0; i < 20; i++) { const r = zieh({ text: 'Rechne.', fehler: gut, falsch: [[2, 'X', 'Y', '!Weil.']] }, i), u = r.u as unknown as { optionen: string[]; richtig: number }; expect(u.optionen[u.richtig]).toContain('X'); expect(u.optionen.join()).not.toContain('B'); expect(r.weg).toContain('Weil.'); } });
  it('Ordnen: gleiche Werte werden nie gezogen', () => { for (let i = 0; i < 40; i++) { const u = zieh({ zahlen: { a: '1..9', b: '1..9' }, ordne: [['{a} m', 'a'], ['{b} m', 'b'], ['50 cm', 0.5]] }, i) as unknown as { u?: { zeilen: string[] }; zeilen?: string[] }, z = (u.u?.zeilen ?? u.zeilen)!; expect(z[0]).toBe('50 cm'); expect(parseInt(z[1])).toBeLessThan(parseInt(z[2])); } });
});
// Der Prüfer selbst: Er muss fehlerhafte Vorlagen finden, sonst nützt er nichts.
describe('Prüfer für Zufallsaufgaben', () => {
  const v = (x: Partial<Vorlage>): Vorlage => ({ s: 1, t: 'Probe', text: 'Berechne {a} · {b}.', zahlen: { a: '2..9', b: '2..9' }, loesung: 'a*b', weg: '{a} · {b} = {=a*b}', ...x }), f = (x: Partial<Vorlage>) => validiere(v(x), wuerfel('p'), 200, formel).fehler.join('\n');
  it('lässt eine gute Vorlage durch', () => { const b = validiere(v({}), wuerfel('p'), 200, formel); expect(b.fehler).toEqual([]); expect(b.hinweise).toEqual([]); expect(b.varianten).toBe(64); });
  it.each<[string, Partial<Vorlage>, RegExp]>([
    ['Tippfehler im Platzhalter', { text: 'Berechne {a} · {c}.' }, /Platzhalter/], ['Teilen durch null', { zahlen: { a: '0..9', b: '2..9' }, loesung: 'b/a', text: 'Runde. {b} : {a}' }, /brauchbare/], ['zu wenige Zahlen', { zahlen: { a: '2..3', b: [2] } }, /Zahlenvarianten/],
    ['doppelte Vorzeichen', { text: 'Berechne {a} + {b}.', zahlen: { a: '2..9', b: '-9..-1' }, loesung: 'a+b' }, /Vorzeichen/], ['fehlende Rundung', { loesung: 'a/b/7', text: 'Berechne {a} : {b} : 7.' }, /Runden/], ['zu enge Toleranz', { loesung: 'a/b/7', text: 'Runde auf eine Dezimale: {a} : {b} : 7', toleranz: .001 }, /abgelehnt/], ['zu weite Toleranz', { toleranz: 50 }, /angenommen/],
    ['kaputte Formel', { text: 'Berechne $\\frac{{a}}{{b}$.' }, /Formel/],
    ['gleiche Antworten', { zahlen: undefined, text: undefined, loesung: undefined, weg: undefined, fragen: [['Frage?', 'A', 'B', 'B']] }, /gleiche Antworten/],
  ])('findet: %s', (_n, x, e) => { expect(f(x)).toMatch(e); });
  it('meldet einen Lösungsweg mit anderem Ergebnis', () => { expect(validiere(v({ weg: '{a} · {b} = {=a*b+1000}' }), wuerfel('p'), 50).hinweise.length).toBeGreaterThan(0); });
  it('zieht nie eine fehlerhafte Aufgabe', () => { expect(() => zieheSicher(v({ text: '{c}' }), wuerfel('p'))).toThrow(/Platzhalter/); });
});
