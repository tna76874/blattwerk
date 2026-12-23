// @vitest-environment jsdom
import { expect, it } from 'vitest'; import { stufeVon, zieheFuer } from '../src/treff/runde'; import { heft } from '../src/seiten/ueben';
const roh = (o: unknown) => JSON.stringify(o);
it('zieht aus derselben Saat überall dieselben Aufgaben', async () => { const m = await heft('mathe', '7'), nr = Object.keys(m).slice(0, 3), h = Object.fromEntries(nr.map(n => ['M7-' + n, m[n]])), r = { themen: Object.keys(h), stufe: 0, anzahl: 12, saat: 'abc' }; const zug = (x: typeof r) => Array.from({ length: 12 }, (_, i) => roh(zieheFuer(x, i, h))); const a = zug(r); expect(zug({ ...r })).toEqual(a); expect(zug({ ...r, saat: 'abd' })).not.toEqual(a); expect(new Set(a).size).toBeGreaterThan(9); });
it('wird gleichmäßig schwerer, wie in kern/runde.go', () => { expect([0, 1, 2, 3, 4, 5].map(i => stufeVon({ stufe: 0, anzahl: 6 }, i))).toEqual([1, 1, 2, 2, 3, 3]); expect(stufeVon({ stufe: 2, anzahl: 6 }, 0)).toBe(2); });
