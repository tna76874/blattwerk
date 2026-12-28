import { ORT } from './ort'; import { describe, expect, it } from 'vitest'; import { existsSync, readFileSync } from 'node:fs';
import { ausBytes } from '../src/lernmodell/kern'; import { liesErgebnis } from '../src/los/einzel'; import { jeFrage } from '../src/los/statistik'; import { frageTabelle, KOPF } from '../src/los/tabelle'; import { liesDateien } from '../src/los/einlesen'; import { alsText } from '../src/los/bericht'; import { leere, tabelle } from '../src/los/verlauf'; import { spiele, TAG } from './spieler';
/** Zeilen einer CSV-Datei mit Anführungszeichen */
const zeilen = (t: string) => t.replace('\ufeff', '').split('\r\n').map(z => [...z.matchAll(/"((?:[^"]|"")*)"/g)].map(m => m[1].replace(/""/g, '"')));
const WASM = 'src/lernmodell/lernmodell.wasm';
describe.skipIf(!existsSync(WASM))('Lesecheck im Bericht', () => {
  it.each(['mathe', 'deutsch', 'physik', 'chemie', 'biologie', 'informatik', 'englisch', 'geografie', 'gemeinschaftskunde', 'musik', 'geschichte', 'wbs'])('%s: kommt vor, zählt aber nirgends für das Fach', async fach => {
    const k = (await ausBytes(readFileSync(WASM), ORT, fach))!; k.neu(5, 8); leere(); spiele(k, fach, 40, i => i % 3 ? 'r' : 'f'); const e = (await liesErgebnis(k, fach, k.bericht(TAG, 300), null, tabelle()))!, P = e.posten.filter(p => p.probe);
    expect(P.length).toBeGreaterThanOrEqual(2); expect(P.length).toBeLessThanOrEqual(10); for (const p of P) { expect(p.zaehlt).toBe(false); expect(p.urteil).not.toBe('fluechtig'); }
    const v = new Set(P.map(p => p.v)); expect(jeFrage([e]).some(f => v.has(f.v))).toBe(false); const Z = zeilen(frageTabelle([e], fach)); expect(Z).toHaveLength(e.posten.length + 1); expect(Z.every(z => z.length === KOPF.length)).toBe(true); expect(Z.filter(z => z[KOPF.indexOf('Zählt mit')] === 'nein, Lesecheck')).toHaveLength(P.length);
  });
});
describe('Gesicherte Sammlung', () => {
  it('lädt Codes und Verläufe unverändert, fremde Dateien nicht', async () => { const code = alsText(new Uint8Array(20)), datei = (x: unknown) => new File([JSON.stringify(x)], 'sammlung.json'), [gut, fremd] = await liesDateien([datei({ blattwerk: 'sammlung', fassung: 1, fach: 'mathe', stufe: 7, berichte: [{ code, verlauf: 'a;b' }, { code }] }), datei({ irgendwas: 1 })], () => {}); expect(gut.funde).toEqual([{ art: 'einzel', fach: 'mathe', code, verlauf: 'a;b' }, { art: 'einzel', fach: 'mathe', code, verlauf: null }]); expect(fremd.fehler).toBeTruthy(); });
});
