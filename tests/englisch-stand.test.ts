import { ORT } from './ort'; import { describe, expect, it } from 'vitest'; import { existsSync, readdirSync, readFileSync } from 'node:fs'; import { liesHeft, type Vorlage } from '../src/ueben/ziehen'; import { validiere, zieheSicher } from '../src/ueben/pruefer'; import { wuerfel } from '../src/uebungen/siegel'; import { ausBytes, summe } from '../src/lernmodell/kern'; import { eingaben } from '../src/los/stapel'; import { stufeAus } from '../src/los/stufe';
// Kurze Aufgaben Englisch: jede Vorlage lässt sich ziehen, und das Lernmodell schlägt nur Aufgaben vor, die es gibt.
const ORDNER = 'training/diagnose-englisch', WASM = 'src/lernmodell/lernmodell.wasm', hefte = Object.fromEntries(readdirSync(ORDNER).map(f => [String(stufeAus(f.replace('.yaml', ''))), liesHeft(readFileSync(`${ORDNER}/${f}`, 'utf8'))])), alle = Object.entries(hefte).flatMap(([k, h]) => Object.entries(h).flatMap(([nr, V]) => V.map((v, i) => [`d${k}:${nr}:${i}`, v] as [string, Vorlage])));
// Das Lernmodell nimmt auch passende Übungsaufgaben aus training/englisch.
const ueben = ['5', '6', '7', '8', '9', '10', '11', 'J1', 'J2'].flatMap(k => Object.entries(liesHeft(readFileSync(`training/englisch/${k}.yaml`, 'utf8'))).flatMap(([nr, V]) => V.map((v, i) => [`${stufeAus(k)}:${nr}:${i}`, v] as [string, Vorlage])));
describe('Kurze Aufgaben Englisch', () => {
  it('gibt es für alle Klassen', () => { expect(Object.keys(hefte).sort((a, b) => +a - +b)).toEqual(['5', '6', '7', '8', '9', '10', '11', '12', '13']); });
  it.each(alle)('%s', (_id, v) => { expect(validiere(v, wuerfel(v.t), 60).fehler).toEqual([]); });
  /* Die kurzen Lesetexte des Lesechecks sind fest: Abwechslung entsteht durch vier verschiedene Texte. */
  it('der Lesecheck hat vier verschiedene kurze Texte', () => { expect(new Set(alle.filter(([, v]) => v.t.startsWith('Kurzer Text')).map(([, v]) => JSON.stringify(v))).size).toBe(4); });
  it('jede Vorlage hat mindestens drei Fassungen', () => { const arm: string[] = []; for (const [id, v] of alle) { if (v.t.startsWith('Kurzer Text')) continue; const da = new Set<string>(); for (let i = 0; i < 60; i++) { const g = zieheSicher(v, wuerfel(id + i)), u = g.u as { text?: string; optionen?: string[]; zeilen?: string[]; aussagen?: { a: string }[]; paare?: [string, string][] }; da.add(JSON.stringify([u.text, (g as { werte?: unknown }).werte, [...(u.optionen ?? [])].sort(), u.zeilen, u.aussagen?.map(a => a.a).sort(), u.paare?.map(p => p[0]).sort()])); } if (da.size < 3) arm.push(id); } expect(arm).toEqual([]); }, 60000);
});
describe.skipIf(!existsSync(WASM))('Lernmodell Englisch', () => {
  it.each([5, 6, 7, 8, 9, 10, 11, 12, 13])('Stufe %i: 45 Aufgaben', async klasse => {
    const kern = (await ausBytes(readFileSync(WASM), ORT, 'englisch'))!, da = Object.fromEntries([...alle, ...ueben]), tag = 20813; expect(kern).toBeTruthy();
    for (const saat of [1, 2, 3]) { const z = wuerfel(`k${klasse}s${saat}`), gesehen = new Set<string>(); kern.neu(saat, klasse);
      for (let i = 0; i < 45; i++) { const n = kern.naechste(tag), v = da[n.v]; expect(v, n.v).toBeTruthy(); expect(summe(v), n.v).toBe(n.summe); gesehen.add(n.v); const g = zieheSicher(v, wuerfel('los' + n.saat)), ok = z() < .65, a = g.u.typ === 'auswahl' ? [g.folge!.findIndex(f => ok ? f === 0 : f !== 0)] : g.u.typ === 'wahrfalsch' ? [] : [], einzeln = g.u.typ === 'wahrfalsch' ? g.u.aussagen.map((_, j) => ok || j > 0) : [];
        const r = kern.antwort(tag, { v: n.v, anteil: +ok, angesehen: false, werte: {}, eingaben: eingaben(g, a as never, ok, einzeln), signale: { ms: 20000, erste: 9000, tasten: 0, geloescht: 0, wechsel: 0, weg: 0, optionen: [] } }); expect(r.punkte).toBeGreaterThanOrEqual(0); }
      expect(gesehen.size).toBeGreaterThan(klasse > 5 ? 28 : 22); const s = kern.stand(tag); expect(s.antworten).toBe(45); expect(s.bereiche.map(b => b.name)).toEqual(['Sprachbewusstheit', 'Sprachlernkompetenz', 'Fremdsprachenspezifische digitale Kompetenz']); for (const b of s.bereiche) expect(b.n, b.name).toBeGreaterThanOrEqual(b.nr === '2.3' ? (klasse > 6 ? 1 : 0) : 3); }
  });
});
