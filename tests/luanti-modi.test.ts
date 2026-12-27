/** Die Themenwelten: Tabelle, Bauplan und Bilder gehören zusammen. */
import { existsSync, readFileSync } from 'node:fs'; import { describe, expect, it } from 'vitest'; import { MODI, modus, verteile } from '../src/luanti/modi';
const lua = readFileSync('werkzeuge/luanti/mod/welten.lua', 'utf8');
describe('Themenwelten', () => {
  it('haben je einen Bauplan und ein Bild', () => { for (const m of MODI) { expect(lua, m.id).toContain(`function T.${m.id}(`); expect(existsSync(`public/luanti/bild/${m.id}.svg`), m.id).toBe(true); } expect([...lua.matchAll(/^function T\.(\w+)/gm)].map(x => x[1]).sort()).toEqual(MODI.map(m => m.id).sort()); });
  it('haben Bauplätze, die sich nicht überschneiden und den Eingang frei lassen', () => { for (const m of MODI) m.plaetze.forEach(([x, z, r], i) => { expect(z - r, m.id).toBeGreaterThan(-21); for (const [a, b, c] of m.plaetze.slice(i + 1)) expect(Math.max(Math.abs(x - a), Math.abs(z - b)), m.id).toBeGreaterThan(r + c); }); });
  it('lassen sich gefahrlos in die Einstellungen des Spiels schreiben', () => { for (const m of MODI) expect(JSON.stringify([m.id, m.titel, m.frage, m.bloecke]), m.id).not.toMatch(/\\n|[=#{}]|"""/); });
  it('verteilen alle Kinder auf genau einen Platz', () => { const l = Array.from({ length: 27 }, (_, i) => 'kind' + i); for (const m of MODI.filter(x => x.plaetze.length)) for (const n of [1, 2, 5, 27]) expect(verteile(m, l.slice(0, n)).flatMap(p => p.darf).sort(), m.id).toEqual(l.slice(0, n).sort()); });
  it('kennen nur ihre eigenen Kennungen', () => { expect(modus('agora')?.titel).toBe('Agora'); expect(modus('')).toBeNull(); expect(modus({})).toBeNull(); });
});
