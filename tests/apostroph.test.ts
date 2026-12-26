import { describe, expect, it } from 'vitest'; import { norm, pruefe } from '../src/uebungen/pruefen';
// Englisch: Apostrophe unterscheiden Wörter. Anführungszeichen und die Schreibweise des Apostrophs zählen nicht.
describe('Apostroph in getippten Antworten', () => {
  it('unterscheidet Wörter', () => { expect(norm("it's")).not.toBe(norm('its')); expect(norm("the girl's room")).not.toBe(norm("the girls' room")); expect(norm("my parents' car")).not.toBe(norm('my parents car')); });
  it('nimmt jede Schreibweise', () => { for (const z of ['’', '‘', '´', '`']) expect(norm(`it${z}s`)).toBe(norm("it's")); expect(norm('my parents’ car')).toBe(norm("my parents' car")); });
  it('lässt Anführungszeichen weiter weg', () => { expect(norm("'Haus'")).toBe('haus'); expect(norm('‚Glas‘')).toBe('glas'); expect(norm('„Pass auf!“')).toBe('pass auf!'); expect(norm("['Haus', 'Glas']")).toBe('[haus, glas]'); });
  it('sagt, woran es lag', () => { const u = { typ: 'eingabe', text: 'x', loesung: ["it's"] } as never; expect(pruefe(u, 'its')).toMatchObject({ ok: false, meldung: 'Fast! Achte auf den Apostroph.' }); expect(pruefe(u, 'It’s').ok).toBe(true); });
});
