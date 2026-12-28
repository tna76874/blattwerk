import { expect, it } from 'vitest'; import { brauchtTitel } from '../src/los/stapel'; import type { Vorlage } from '../src/ueben/ziehen';
// Karten, die ihre Frage nur im Titel nennen, zeigen ihn im Selbsttest an.
it('Titel nur, wenn die Karte ohne ihn unverständlich ist', () => {
  const v = { s: 1, t: 'Datentyp', fragen: [] } as unknown as Vorlage;
  for (const t of ['`17`', 'Buch', '`5 != 4 && 1 < 2`', '`x = 3.5`', '$4{,}8 \\cdot 2{,}1$']) expect(brauchtTitel(v, t), t).toBe(true);
  for (const t of ['Was gibt das Programm aus? `x`', 'Berechne den Wert.', 'Ergänze: a', '']) expect(brauchtTitel(v, t), t).toBe(false);
  expect(brauchtTitel({ s: 1, t: 'x', text: 'y' } as unknown as Vorlage, 'y')).toBe(false);
});
