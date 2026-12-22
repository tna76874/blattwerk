import { readFileSync } from 'node:fs'; import { expect, it } from 'vitest';
/** <option> zeigt nur reinen Text. Antworten aus Aufgaben gehen deshalb immer durch auswahlfeld(), Lösungen durch mdEl(). */
it('Antworten aus Aufgaben stehen nie in einem einfachen <option>', () => {
  const s = readFileSync(new URL('../src/uebungen/anzeige.ts', import.meta.url), 'utf8');
  expect(s).not.toMatch(/h\('option'/); expect(s.match(/auswahlfeld\(/g)?.length).toBe(2); expect(s).not.toMatch(/' → ' \+ p\[1\]/);
});
