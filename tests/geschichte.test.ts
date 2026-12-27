import { describe, expect, it } from 'vitest';
import { BROT, EPOCHEN, feldjahr, felder, HUNGER, jeTag, kriegsstaaten, WAHLEN, wortzahl, type Juli } from '../src/labor/geschichte';
const s = (l: number[]) => l.reduce((a, b) => a + b, 0), juli = (e: Partial<Juli> = {}) => kriegsstaaten({ rueckendeckung: true, russland: true, frankreich: true, belgien: true, britannien: true, italien: false, ...e });
describe('Labore Geschichte', () => {
  it('Zeitleiste: fünf Ereignisse je Zeitraum, der Reihe nach, im Bereich', () => { for (const e of Object.values(EPOCHEN)) { expect(e.l).toHaveLength(5); const j = e.l.map(x => x[1]); expect([...j].sort((a, b) => a - b)).toEqual(j); expect(j[0]).toBeGreaterThan(e.von); expect(j[4]).toBeLessThan(e.bis); } });
  it('Dreifelderwirtschaft ist besser als Dauerkorn und Zweifelderwirtschaft', () => {
    const drei = felder([0, 1, 2].map(f => [0, 1, 2, 3, 4, 5].map(j => (f + j) % 3))), dauer = felder([0, 1, 2].map(() => Array(6).fill(0))), zwei = felder([0, 1, 2].map(f => [0, 1, 2, 3, 4, 5].map(j => (f + j) % 2 ? 2 : 0)));
    console.log(drei, dauer, zwei); expect(Math.min(...drei.ernte)).toBeGreaterThanOrEqual(HUNGER); expect(drei.summe).toBeGreaterThanOrEqual(170); expect(Math.min(...drei.guete)).toBeGreaterThanOrEqual(50);
    expect(Math.min(...dauer.ernte)).toBeLessThan(HUNGER); expect(drei.summe).toBeGreaterThan(zwei.summe); expect(Math.min(...zwei.ernte)).toBeLessThan(HUNGER); expect(feldjahr(100, 2, 0)).toEqual([0, 100]);
  });
  it('Juli 1914: jede Entscheidung zählt', () => { expect(juli().size).toBe(7); expect([...juli({ russland: false })]).toEqual(['AT', 'RS']); expect(juli({ rueckendeckung: false }).size).toBe(0); expect(juli({ belgien: false }).has('GB')).toBe(false); expect(juli({ belgien: false }).size).toBe(5); expect(juli({ italien: true }).size).toBe(8); });
  it('Reichstag: Summen stimmen, alle Aufgaben lösbar', () => {
    expect(WAHLEN.map(w => s(w[1]))).toEqual([423, 459, 472, 493, 491, 577, 608, 584]);
    expect(WAHLEN.filter(([, q]) => (q[2] + q[3] + q[4]) * 2 > s(q)).map(w => w[0])).toEqual(['Januar 1919', 'Dezember 1924', 'Mai 1928']);
    expect(WAHLEN.filter(([, q]) => (s(q) - q[0] - q[7]) * 2 <= s(q)).map(w => w[0])).toEqual(['Juli 1932', 'November 1932']);
    const a = WAHLEN[4][1]; expect(a[2] + a[3] + a[4] + a[5]).toBeGreaterThan(s(a) / 2); const b = WAHLEN[6][1]; expect(s(b) - b[7]).toBeGreaterThan(s(b) / 2);
  });
  it('Inflation: Halbierung in einer Woche ab August, im September kein Brot mehr nach wenigen Tagen', () => {
    const f = BROT.slice(0, -1).map((_, k) => 10 / jeTag(k) ** 7); console.log(f); const e = f.findIndex(x => x < 5); expect(e).toBeGreaterThan(1); expect(10 / jeTag(4) ** 14).toBeLessThan(1); expect(10 / jeTag(4)).toBeGreaterThan(1); expect(wortzahl(2.01e12)).toBe('2 Billionen'); expect(wortzahl(1512000)).toBe('1,5 Millionen');
  });
});
