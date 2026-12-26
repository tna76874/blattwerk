import { ORT } from './ort'; import { describe, expect, it } from 'vitest'; import { existsSync, readdirSync, readFileSync } from 'node:fs'; import { liesHeft, type Vorlage } from '../src/ueben/ziehen'; import { validiere, zieheSicher } from '../src/ueben/pruefer'; import { wuerfel } from '../src/uebungen/siegel'; import { ausBytes, summe } from '../src/lernmodell/kern'; import { eingaben } from '../src/los/stapel';
// Kurze Aufgaben Deutsch: jede Vorlage lässt sich ziehen, und das Lernmodell schlägt nur Aufgaben vor, die es gibt.
const ORDNER = 'training/diagnose-deutsch', WASM = 'src/lernmodell/lernmodell.wasm', hefte = Object.fromEntries(readdirSync(ORDNER).map(f => [f.replace('.yaml', ''), liesHeft(readFileSync(`${ORDNER}/${f}`, 'utf8'))])), alle = Object.entries(hefte).flatMap(([k, h]) => Object.entries(h).flatMap(([nr, V]) => V.map((v, i) => [`d${k}:${nr}:${i}`, v] as [string, Vorlage])));
describe('Kurze Aufgaben Deutsch', () => {
  it('gibt es für alle Klassen', () => { expect(Object.keys(hefte).sort((a, b) => +a - +b)).toEqual(['5', '6', '7', '8', '9', '10', '11']); });
  it.each(alle)('%s', (_id, v) => { expect(validiere(v, wuerfel(v.t), 60).fehler).toEqual([]); });
  /* Die kurzen Lesetexte des Lesechecks sind fest: Abwechslung entsteht durch vier verschiedene Texte. */
  it('der Lesecheck hat vier verschiedene kurze Texte', () => { expect(new Set(alle.filter(([, v]) => v.t.startsWith('Kurzer Text')).map(([, v]) => JSON.stringify(v))).size).toBe(4); });
  it('jede Vorlage hat mindestens drei Fassungen', () => { for (const [id, v] of alle) { if (v.t.startsWith('Kurzer Text')) continue; const da = new Set<string>(); for (let i = 0; i < 60; i++) { const g = zieheSicher(v, wuerfel(id + i)), u = g.u as { text?: string; optionen?: string[]; zeilen?: string[]; aussagen?: { a: string }[]; paare?: [string, string][] }; da.add(JSON.stringify([u.text, [...(u.optionen ?? [])].sort(), u.zeilen, u.aussagen?.map(a => a.a).sort(), u.paare?.map(p => p[0]).sort()])); } expect(da.size, id).toBeGreaterThanOrEqual(3); } });
});
describe.skipIf(!existsSync(WASM))('Lernmodell Deutsch', () => {
  it.each([5, 6, 7, 8, 9, 10, 11])('Klasse %i: 45 Aufgaben', async klasse => {
    const kern = (await ausBytes(readFileSync(WASM), ORT, 'deutsch'))!, da = Object.fromEntries(alle), tag = 20812; expect(kern).toBeTruthy();
    for (const saat of [1, 2, 3]) { const z = wuerfel(`k${klasse}s${saat}`), gesehen = new Set<string>(); kern.neu(saat, klasse);
      for (let i = 0; i < 45; i++) { const n = kern.naechste(tag), v = da[n.v]; expect(v, n.v).toBeTruthy(); expect(summe(v), n.v).toBe(n.summe); gesehen.add(n.v); const g = zieheSicher(v, wuerfel('los' + n.saat)), ok = z() < .65, a = g.u.typ === 'auswahl' ? [g.folge!.findIndex(f => ok ? f === 0 : f !== 0)] : g.u.typ === 'wahrfalsch' ? [] : [], einzeln = g.u.typ === 'wahrfalsch' ? g.u.aussagen.map((_, j) => ok || j > 0) : [];
        const r = kern.antwort(tag, { v: n.v, anteil: +ok, angesehen: false, werte: {}, eingaben: eingaben(g, a as never, ok, einzeln), signale: { ms: 20000, erste: 9000, tasten: 0, geloescht: 0, wechsel: 0, weg: 0, optionen: [] } }); expect(r.punkte).toBeGreaterThanOrEqual(0); }
      expect(gesehen.size).toBeGreaterThan(klasse > 5 ? 35 : 22); const s = kern.stand(tag); expect(s.antworten).toBe(45); expect(s.bereiche.map(b => b.name)).toEqual(['Sprechen und Zuhören', 'Schreiben', 'Lesen']); for (const b of s.bereiche) expect(b.n, b.name).toBeGreaterThanOrEqual(3); }
  });
});
describe('Seite „Üben“', () => {
  it('hält die kurzen Aufgaben nicht für ein eigenes Fach', async () => { const { klassenMitHeft } = await import('../src/seiten/ueben'), { FAECHER } = await import('../src/faecher'); const da = klassenMitHeft(); expect(da.length).toBeGreaterThan(20); for (const [f] of da) expect(FAECHER.some(x => x.id === f), f).toBe(true); });
});
