// @vitest-environment jsdom
import { describe, expect, it } from 'vitest'; import { stufenHinweis, stufenSatz } from '../src/seiten/bericht'; import type { Einordnung } from '../src/lernmodell/kern'; import type { Ergebnis } from '../src/los/einzel';
const x = (o: Partial<Einordnung>): Einordnung => ({ lage: 0, jahre: 0, bis: 7, frueher: [12, 9], danach: [8, 5], ...o }), e = (einordnung?: Einordnung) => ({ klasse: 8, einordnung }) as Ergebnis, t = (o: Partial<Einordnung>, l: boolean) => stufenHinweis(e(x(o)), l)?.textContent ?? '';
describe('Andere Stufe als die Klasse', () => {
  it('Lehrkraft: Klasse bleibt, Stufe und Zahlen stehen dabei', () => {
    const a = t({ lage: -1, jahre: 1, danach: [9, 2] }, true); expect(a).toContain('Zugeordnet: Klasse 8'); expect(a).toContain('bis Klasse 7, etwa ein Jahr zurück'); expect(a).toContain('9 von 12'); expect(a).toContain('Stoff aus Klasse 8: 2 von 9'); expect(a).toContain('Schätzung');
    const b = t({ lage: -1, jahre: 2, bis: 6, danach: [14, 4] }, true); expect(b).toContain('bis Klasse 6, etwa zwei Jahre zurück'); expect(b).toContain('Klasse 7 und 8: 4 von 14');
    expect(t({ lage: -1, jahre: 1, frueher: [55, 44], danach: [2, 1] }, true)).toContain('Aus Klasse 8 kamen deshalb nur 2 Aufgaben'); expect(stufenSatz(x({ lage: -1, jahre: 1, danach: [1, 0] }), 8)).toContain('kam deshalb kaum etwas');
    expect(t({}, true)).toContain('Kein deutlicher Unterschied'); expect(t({ danach: [2, 1] }, true)).toContain('zu wenige Aufgaben'); expect(t({ lage: 1 }, true)).toContain('über den Stoff von Klasse 8 hinaus');
  });
  it('steht nicht auf dem Ausdruck der Lehrkraft, den das Kind bekommen kann', () => { expect(stufenHinweis(e(x({ lage: -1, jahre: 1 })), true)!.classList.contains('nichtdrucken')).toBe(true); });
  it('Kind: ermutigend, ohne Rückstand, sonst nichts', () => { const a = t({ lage: -1, jahre: 1, danach: [9, 2] }, false); expect(a).toContain('klappen bei dir'); expect(a).not.toMatch(/zurück|Schätzung|Jahr/); expect(t({}, false)).toBe(''); expect(stufenHinweis(e(), true)).toBeNull(); });
  it('kurzer Satz fürs Klassenbild', () => { expect(stufenSatz(x({ lage: -1, jahre: 1, danach: [9, 2] }), 8)).toBe('Stoff bis Klasse 7 gelingt (9 von 12 gelöst), aus Klasse 8 noch wenig (2 von 9), etwa ein Jahr zurück'); });
});
