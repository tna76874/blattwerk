// @vitest-environment jsdom
import { describe, expect, it } from 'vitest'; import { term } from '../src/mathe/term'; import { MATHE_KURS, schnitt, summe } from '../src/labor/mathe_kurs';
const w = (t: string) => term(t)({});
describe('Kursstufe Mathematik', () => {
  it('rechnet mit Normal- und Binomialverteilung', () => {
    for (const [z, p] of [[0, .5], [1, .8413447461], [1.96, .9750021049], [2.99, .9986051], [3.01, .9986938], [5, .9999997133]]) { expect(w(`phi(${z})`)).toBeCloseTo(p, 7); expect(w(`phi(-${z})`)).toBeCloseTo(1 - p, 7); }
    expect(w('invphi(0.95)')).toBeCloseTo(1.6448536, 6); expect(w('invphi(0.01)')).toBeCloseTo(-2.3263479, 6); expect(w('binsum(10,0.5,3)')).toBeCloseTo(.171875, 9); expect(w('binsum(100,0.2,20)')).toBeCloseTo(.5594616, 6); expect(w('binsum(5,0.3,-1)')).toBe(0); expect(w('binsum(5,0.3,5)')).toBe(1);
  });
  it('schachtelt das Integral ein', () => { const f = (x: number) => x * x / 4 + 1, S = (a: string, n: number) => summe(f, 4, n, a).reduce((x, y) => x + y, 0) * 4 / n, I = 64 / 12 + 4; expect(S('Untersumme', 4)).toBeCloseTo(7.5, 9); expect(S('Obersumme', 4)).toBeCloseTo(11.5, 9); expect(S('Untersumme', 60)).toBeLessThan(I); expect(S('Obersumme', 60)).toBeGreaterThan(I); });
  it('schneidet die Ebene mit dem Würfel', () => { expect(schnitt([0, 0, 1], 3)).toHaveLength(4); expect(schnitt([1, 1, 1], 0)).toHaveLength(6); expect(schnitt([0, 0, 1], 9)).toEqual([]); for (const p of schnitt([2, 3, 4], 12)) expect(2 * p[0] + 3 * p[1] + 4 * p[2]).toBeCloseTo(12, 6); });
  it('zeigt alle vier Labore', () => { for (const n of ['integral', 'glocke', 'test', 'ebene']) { const e = MATHE_KURS[n]({ seite: true, zeigen: true }); expect(e.querySelector('svg')).toBeTruthy(); expect(e.textContent).not.toMatch(/NaN|undefined|Infinity/); for (const r of e.querySelectorAll('input[type=range]')) for (const x of ['min', 'max'] as const) { (r as HTMLInputElement).value = (r as HTMLInputElement)[x]; r.dispatchEvent(new Event('input', { bubbles: true })); expect(e.textContent).not.toMatch(/NaN|undefined|Infinity/); } } });
});
