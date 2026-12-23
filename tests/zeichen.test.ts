import { expect, it } from 'vitest'; import { bild, ZEICHEN } from '../src/seiten/zeichen';
it('jedes der neun Zeichen hat Wort, Bild und Bedeutung', () => {
  expect(new Set(ZEICHEN.map(z => z[0])).size).toBe(9);
  for (const [w, b, t] of ZEICHEN) { expect(bild(b), w).toContain('<svg'); expect(t.length, w).toBeGreaterThan(10); }
});
