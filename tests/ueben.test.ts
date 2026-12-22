import { describe, expect, it } from 'vitest'; import { readdirSync, readFileSync } from 'node:fs'; import katex from 'katex'; import { liesHeft, type Vorlage } from '../src/ueben/ziehen'; import { validiere, zieheSicher } from '../src/ueben/pruefer'; import { wuerfel } from '../src/uebungen/siegel';
const formel = (t: string) => { try { katex.renderToString(t); return ''; } catch (e) { return (e as Error).message; } };
const hefte = readdirSync('training', { recursive: true }).map(String).filter(f => f.endsWith('.yaml'));
describe.each(hefte)('Mehr üben %s', f => {
  const heft = liesHeft(readFileSync('training/' + f, 'utf8')), [fach, k] = f.replace('.yaml', '').split('/'), da = readdirSync(`katalog/${fach}/${k}`).map(x => x.replace('.md', ''));
  it('gibt es zu jeder Lektion', () => { expect(Object.keys(heft).sort()).toEqual(da.sort()); });
  it.each(Object.entries(heft))('%s', (_nr, V) => {
    for (const s of [1, 2, 3]) expect(V.filter(v => v.s === s).length, `Stufe ${s}`).toBeGreaterThanOrEqual(2);
    for (const v of V) expect(validiere(v, wuerfel(v.t), 40, formel).fehler, v.t).toEqual([]);
  });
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
