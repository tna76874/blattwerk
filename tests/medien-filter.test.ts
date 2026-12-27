import { readFileSync } from 'node:fs'; import { describe, expect, it } from 'vitest';
import { liesCode } from '../src/medien/codes'; import { artikelPasst, baueFilter, schluessel, worte, type Listen, type Muster, type Video } from '../src/medien/filter';
const lies = <T,>(p: string) => JSON.parse(readFileSync(p, 'utf8')) as T, P = lies<{ filter: [string, string, Video, number | null][]; text: { begriffe: string[]; proben: [Video, number | null][] }; worte: [string, string[]][]; schluessel: [string, string][]; codes: [string, string | null][] }>('tests/medien-proben.json');
const L = lies<Listen>('public/medien/allgemein.json'), M: Record<string, Record<string, { m?: Muster }>> = {}, muster = (f: string) => M[f] ??= lies(`public/medien/muster/${f}.json`);
describe('Medien: gleiche Entscheidungen wie im Katalog', () => {
  it('Wörter, Schlüssel, Codes', () => { for (const [s, w] of P.worte) expect(worte(s), s).toEqual(w); for (const [s, k] of P.schluessel) expect(schluessel(s)).toBe(k); for (const [s, c] of P.codes) expect(liesCode(s), s).toBe(c); });
  it('Videos bekommen dieselben Punkte', () => { expect(P.filter.length).toBeGreaterThan(300); for (const [f, nr, v, p] of P.filter) expect(baueFilter(muster(f)[nr].m!, nr, f, L).pruefe(v), `${f} ${nr} ${v.title}`).toBe(p); });
  it('sucht auf Wunsch auch in der Beschreibung', () => { for (const [v, p] of P.text.proben) expect(baueFilter({ ...muster('physik')['7-1.1'].m!, text: 1, b: P.text.begriffe }, '7-1.1', 'physik', L).pruefe(v), v.title).toBe(p); });
  it('Artikel zählen nur nach dem Titel', () => { const p = artikelPasst({ b: ['Vulkan', 'Lava.'], min: 2, max: 30, w: 'W', aus: ['Vulkaneifel'] }); expect(['Vulkane speien Asche', 'Lavalampe', 'Urlaub in der Vulkaneifel', 'Wetter'].map(p)).toEqual([true, false, false, false]); });
});
