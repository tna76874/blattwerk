import { describe, expect, it } from 'vitest'; import { fuegeEin, ohneMarke, STUFEN, suche } from '../src/notizbuch/bausteine';
const alle = STUFEN.flatMap(s => s.gruppen.flatMap(g => g.teile)), code = (id: string) => STUFEN.find(s => s.id === id)!.gruppen.flatMap(g => g.teile.map(b => ohneMarke(b.code))).join('\n'), P = { name: '', code: "print('‹Hallo›')" }, F = { name: '', code: 'for i in range(‹4›):\n    pass' }, T = { name: '', code: 'turtle.left(‹90›)', modul: 'turtle' };
const m = (r: { text: string; von: number; bis: number }) => r.text.slice(r.von, r.bis);
describe('Hilfsbausteine', () => {
  it('jeder Baustein hat genau eine Stelle zum Ändern und einen eigenen Namen', () => { for (const b of alle) { expect(b.code.match(/‹[^›\n]+›/g)?.length, b.name).toBe(1); expect(b.code).not.toContain('\t'); } });
  it('Namen sind je Stufe und Gruppe eindeutig', () => { for (const s of STUFEN) for (const g of s.gruppen) expect(new Set(g.teile.map(b => b.name)).size, g.name).toBe(g.teile.length); });
  it('nichts kommt früher vor als im Bildungsplan', () => { expect(code('6')).not.toMatch(/\b(if|while|input|def)\b|^\s*\w+ = /m); expect(code('8')).not.toMatch(/\b(input|def)\b|= \[|\{/); expect(code('10')).not.toMatch(/\bdef\b/); });
  it('Suche: eigene Stufe zuerst, nichts aus späteren Stufen', () => { expect(suche('def', '10')).toEqual([]); expect(suche('würfeln', '8')[0].b.name).toBe('Würfeln'); expect(suche('wuerfel', '6')).toEqual([]); expect(suche('schleife', '10')[0].wo).toContain('9/10'); expect(suche('while', '8').length).toBeGreaterThan(1); expect(suche('  ', '8')).toEqual([]); });
  it('leere Zelle', () => { const r = fuegeEin('', 0, P); expect(r.text).toBe("print('Hallo')"); expect(m(r)).toBe('Hallo'); });
  it('unter der aktuellen Zeile, der Rest bleibt', () => { const r = fuegeEin('a = 1\nb = 2', 2, P); expect(r.text).toBe("a = 1\nprint('Hallo')\nb = 2"); expect(m(r)).toBe('Hallo'); });
  it('nach einem Doppelpunkt eingerückt', () => { expect(fuegeEin('for i in range(3):', 18, F).text).toBe('for i in range(3):\n    for i in range(4):\n        pass'); expect(fuegeEin('if a:\n', 6, P).text).toBe("if a:\n    print('Hallo')"); expect(fuegeEin('if a:\n    b = 1', 15, P).text).toBe("if a:\n    b = 1\n    print('Hallo')"); });
  it('leere eingerückte Zeile wird benutzt', () => expect(fuegeEin('if a:\n    ', 10, P).text).toBe("if a:\n    print('Hallo')"));
  it('import nur, wenn er fehlt', () => { const r = fuegeEin('a = 1', 5, T); expect(r.text).toBe('import turtle\na = 1\nturtle.left(90)'); expect(m(r)).toBe('90'); expect(fuegeEin('import turtle\n', 14, T).text).toBe('import turtle\nturtle.left(90)'); expect(fuegeEin('', 0, T, true).text).toBe('turtle.left(90)'); });
  it('Marken verschwinden', () => { for (const b of alle) expect(fuegeEin('', 0, b).text).not.toMatch(/[‹›]/); expect(ohneMarke('‹a›')).toBe('a'); });
});
