import { describe, expect, it } from 'vitest';
import { angebot, gewinn, grenzsatz, nachfrage, raten, schwelle, steuer, teich, verkauft } from '../src/labor/wbs';
const preise = Array.from({ length: 24 }, (_, i) => (i + 1) / 2);
describe('Labore WBS', () => {
  it('Markt: jede Aufgabe hat genau einen Preis', () => {
    const gleich = (n: number, a: number) => preise.filter(p => nachfrage(p, n) === angebot(p, a));
    expect(gleich(0, 0)).toEqual([6]); expect(gleich(16, 0)).toEqual([7]); expect(gleich(0, -16)).toEqual([7]); expect(preise.filter(p => nachfrage(p) - angebot(p) === 32)).toEqual([4]);
  });
  it('Schülerfirma: bester Preis, Verlust trotz vieler Verkäufe, Schwelle 25', () => {
    const P = Array.from({ length: 21 }, (_, i) => 5 + i), g = P.map(p => gewinn(p, 200, 8)); expect(P[g.indexOf(Math.max(...g))]).toBe(17);
    expect(P.some(p => p > 8 && verkauft(p) > 80 && gewinn(p, 200, 8) < 0)).toBe(true); expect(schwelle(16, 200, 8)).toBe(25); expect(schwelle(8, 200, 8)).toBe(Infinity);
  });
  it('Fischteich: 20 Tonnen halten den Bestand, mehr nicht', () => {
    expect(teich(4, 5).summe).toBeCloseTo(300); expect(teich(4, 5).bestand[15]).toBeCloseTo(70); expect(teich(10, 2).bestand[15]).toBeCloseTo(70); expect(teich(2, 10).bestand[15]).toBeCloseTo(70);
    expect(teich(5, 5).bestand[15]).toBeLessThan(1); expect(teich(5, 5).summe).toBeLessThan(300); expect(teich(3, 7).bestand[15]).toBeLessThan(69.95); 
  });
  it('Ratenkauf: 18 Euro decken nur die Zinsen', () => {
    expect(raten(1200, 1.5, 15).fertig).toBe(false); expect(raten(1200, 1.5, 15).rest[1]).toBeGreaterThan(1200); expect(raten(1200, 1.5, 20).rest[1]).toBeLessThan(1200);
    const r = (x: number) => raten(1200, 1.5, x); expect(r(200).gezahlt).toBeGreaterThan(1200);  expect(r(115).rest.length - 1).toBeLessThanOrEqual(12); expect(r(110).rest.length - 1).toBeGreaterThan(12);
  });
  it('Steuertarif 2026: Werte wie auf dem Blatt, stetig, mehr Lohn bringt immer mehr Netto', () => {
    expect([12000, 20000, 30000, 42000].map(x => Math.floor(steuer(x)))).toEqual([0, 1570, 4217, 7849]); expect(grenzsatz(69000)).toBeLessThan(42); expect(grenzsatz(70000)).toBe(42);
    for (let x = 1000; x <= 300000; x += 1000) { expect(x - steuer(x)).toBeGreaterThan(x - 1000 - steuer(x - 1000)); expect(Math.abs((steuer(x + 1) - steuer(x)) * 100 - grenzsatz(x))).toBeLessThan(.6); }
    expect(Math.abs(steuer(69878) - steuer(69879))).toBeLessThan(1); expect(Math.abs(steuer(277825) - steuer(277826))).toBeLessThan(1);
  });
});
