import { describe, expect, it } from 'vitest'; import { fuegeEin, GRUPPEN, ohneMarke } from '../src/notizbuch/bausteine';
const alle = GRUPPEN.flatMap(g => g.teile), P = { name: '', code: "print('‹Hallo›')" }, F = { name: '', code: 'for i in range(‹4›):\n    pass' }, T = { name: '', code: 'turtle.left(‹90›)', modul: 'turtle' };
const m = (r: { text: string; von: number; bis: number }) => r.text.slice(r.von, r.bis);
describe('Hilfsbausteine', () => {
  it('jeder Baustein hat genau eine Stelle zum Ändern und einen eigenen Namen', () => { for (const b of alle) { expect(b.code.match(/‹[^›\n]+›/g)?.length, b.name).toBe(1); expect(b.code).not.toContain('\t'); } expect(new Set(alle.map(b => b.name)).size).toBe(alle.length); });
  it('leere Zelle', () => { const r = fuegeEin('', 0, P); expect(r.text).toBe("print('Hallo')"); expect(m(r)).toBe('Hallo'); });
  it('unter der aktuellen Zeile, der Rest bleibt', () => { const r = fuegeEin('a = 1\nb = 2', 2, P); expect(r.text).toBe("a = 1\nprint('Hallo')\nb = 2"); expect(m(r)).toBe('Hallo'); });
  it('nach einem Doppelpunkt eingerückt', () => { expect(fuegeEin('for i in range(3):', 18, F).text).toBe('for i in range(3):\n    for i in range(4):\n        pass'); expect(fuegeEin('if a:\n', 6, P).text).toBe("if a:\n    print('Hallo')"); expect(fuegeEin('if a:\n    b = 1', 15, P).text).toBe("if a:\n    b = 1\n    print('Hallo')"); });
  it('leere eingerückte Zeile wird benutzt', () => expect(fuegeEin('if a:\n    ', 10, P).text).toBe("if a:\n    print('Hallo')"));
  it('import nur, wenn er fehlt', () => { const r = fuegeEin('a = 1', 5, T); expect(r.text).toBe('import turtle\na = 1\nturtle.left(90)'); expect(m(r)).toBe('90'); expect(fuegeEin('import turtle\n', 14, T).text).toBe('import turtle\nturtle.left(90)'); expect(fuegeEin('', 0, T, true).text).toBe('turtle.left(90)'); });
  it('Marken verschwinden', () => { for (const b of alle) expect(fuegeEin('', 0, b).text).not.toMatch(/[‹›]/); expect(ohneMarke('‹a›')).toBe('a'); });
});
