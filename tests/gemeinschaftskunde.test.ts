import { describe, expect, it } from 'vitest';
import { beschluss, BLOCKS, gini, grenze, kreise, LOHN, netto, sitze, weiter } from '../src/labor/gemeinschaftskunde';
const fahre = (i: (p: number, y: number) => number, n = 12) => { let p = 6, y = 1, u = 4; for (let k = 0; k < n; k++) { [p, y] = weiter(p, y, i(p, y)); u = Math.max(u, 5 - y); } return { p, u }; };
describe('Labore Gemeinschaftskunde', () => {
  it('Sitzverteilung nach Sainte-Laguë mit Hürde', () => { expect(sitze([310, 240, 170, 130, 110, 40], 100)).toEqual([32, 25, 18, 14, 11, 0]); expect(sitze([50, 30, 20], 10, 0)).toEqual([5, 3, 2]); expect(sitze([0, 0], 10)).toEqual([0, 0]); const q = sitze([440, 400, 40, 40, 40, 40], 100); expect(q[0]).toBeGreaterThan(50); });
  it('Wahlkreise: 0 bis 3 Sitze für dieselben Stimmen', () => {
    expect(BLOCKS.filter(Boolean)).toHaveLength(10); expect(kreise(BLOCKS.map((_, i) => i % 5))).toEqual({ schlecht: 0, siege: 2 }); expect(kreise(BLOCKS.map((_, i) => Math.floor(i / 5)))).toEqual({ schlecht: 0, siege: 0 });
    expect(kreise([0, 0, 0, 3, 4, 0, 0, 1, 3, 4, 1, 1, 1, 3, 4, 1, 2, 2, 3, 4, 2, 2, 2, 3, 4])).toEqual({ schlecht: 0, siege: 3 });
    expect(kreise([0, 0, 1, 1, 1, 0, 0, 1, 1, 2, 0, 2, 2, 2, 2, 3, 3, 3, 3, 3, 4, 4, 4, 4, 4])).toEqual({ schlecht: 0, siege: 1 }); expect(kreise(BLOCKS.map(() => 0)).schlecht).toBe(5);
  });
  it('Sicherheitsrat', () => { const v = Array(15).fill(1); expect(beschluss(v).ok).toBe(true); v[3] = -1; expect(beschluss(v)).toEqual({ ja: 14, veto: true, ok: false }); expect(beschluss([0, 0, 0, 0, 0, ...Array(9).fill(1), -1]).ok).toBe(true); expect(beschluss([1, 1, 1, 1, 1, 1, 1, 1, 1, ...Array(6).fill(-1)]).ok).toBe(true); expect(beschluss(Array(15).fill(0)).ok).toBe(false); });
  it('Umverteilung: Summe bleibt, alle Aufgaben lösbar', () => {
    const s = (l: number[]) => l.reduce((a, b) => a + b, 0), l: [number, number][] = []; for (let a = 0; a <= 100; a += 5) for (let f = 0; f <= 5000; f += 500) { l.push([a, f]); expect(s(netto(a, f))).toBeCloseTo(s(LOHN)); }
    expect(gini([1, 1, 1])).toBeCloseTo(0); expect(gini(LOHN)).toBeGreaterThan(.45); expect(gini(netto(100, 0))).toBeCloseTo(0);
    expect(l.some(([a, f]) => { const n = netto(a, f); return n.every(v => v >= grenze(n)) && n[4] >= 8000; })).toBe(true); expect(l.some(([a, f]) => gini(netto(a, f)) <= .23 && a < 100)).toBe(true); expect(l.some(([a, f]) => a > 0 && netto(a, f).slice(0, 4).every((v, i) => v > LOHN[i]))).toBe(true);
  });
  it('Zinspolitik: Ziel mit und ohne hohe Arbeitslosigkeit, Deflation, hohe Inflation', () => {
    const sanft = fahre((p, y) => Math.max(0, Math.min(12, p + 1 + (p - 2) + .5 * y))); expect(Math.abs(sanft.p - 2)).toBeLessThan(.5); expect(sanft.u).toBeLessThan(7); expect(fahre(() => 12).p).toBeLessThan(0); expect(fahre(() => 0).p).toBeGreaterThan(10);
  });
});
