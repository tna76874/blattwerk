import { dreiklang, schreibe } from '../src/labor/musik';
import { describe, expect, it } from 'vitest'; import { readFileSync, readdirSync } from 'node:fs'; import { klangfolge, liesNoten } from '../src/ueben/noten'; import { skizze } from '../src/ueben/skizze';
const alle = () => ['training/musik', ...readdirSync('katalog/musik').map(k => `katalog/musik/${k}`)].flatMap(o => readdirSync(o).filter(f => /\.(ya?ml|md)$/.test(f)).map(f => readFileSync(`${o}/${f}`, 'utf8')));
describe('Noten', () => {
  it('liest Takte und rechnet Notenwerte in Klang um', () => { const T = liesNoten("c'4_d'8_e'!g'2"); expect(T.length).toBe(2); expect(klangfolge(T, 60).length).toBeGreaterThan(10); });
  it('zeichnet jede Angabe im Musik-Katalog und im Training', () => { const A = new Set(alle().flatMap(t => [...t.replace(/''/g, "'").matchAll(/skizze:((?:noten|hoer)\?[^)\s]+)\)/g)].map(m => m[1]))); expect(A.size).toBeGreaterThan(40); for (const a of A) expect(skizze(a, 'Noten'), a).toMatch(/^<svg/); });
  it('nennt zu jedem fremden Stück Komponist oder Herkunft und „Gemeinfrei“', () => { for (const t of alle()) for (const m of t.matchAll(/&q=([^)&\s]+)/g)) expect(m[1]).toMatch(/Musik.*Gemeinfrei/); });
});
describe('Labor Akkorde', () => {
  it.each([[[64, 68, 71], 'E-Dur', 'e gis h'], [[60, 63, 67], 'c-Moll', 'c es g'], [[67, 72, 76], 'C-Dur', 'g c e'], [[70, 73, 77], 'b-Moll', 'b des f'], [[59, 62, 65], 'h vermindert', 'h d f'], [[68, 72, 75], 'As-Dur', 'as c es'], [[61, 65, 68], 'Cis-Dur', 'cis eis gis'], [[62, 66, 69], 'D-Dur', 'd fis a'], [[63, 66, 70], 'es-Moll', 'es ges b']] as [number[], string, string][])('%j', (t, n, s) => { expect(dreiklang(t)).toBe(n); expect(schreibe(t).join(' ')).toBe(s); });
  it('kein Dreiklang', () => { expect(dreiklang([60, 62, 67])).toBeNull(); expect(dreiklang([60, 64])).toBeNull(); });
});
