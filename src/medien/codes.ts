/** Mediencodes: vier Zeichen und ein Prüfzeichen. Das Gegenstück steht im Medienkatalog (codes.py), beide laufen gegen tests/medien-proben.json. */
const ZEICHEN = '3479ACDEFHJKMNPRTWX';
/** „med 7k4p-x“ → „7K4PX“, sonst null. Verwechseltes wird nicht geraten. Ein Punkt gehört zu Blattnummern, nie zu einem Code. */
export function liesCode(s: string): string | null {
  let t = s.replace(/[\s\-–]/g, '').toUpperCase(); if (t.length === 8 && t.startsWith('MED')) t = t.slice(3);
  if (t.length !== 5 || [...t].some(c => !ZEICHEN.includes(c))) return null;
  return ZEICHEN[[...t.slice(0, 4)].reduce((a, c, i) => a + (i + 1) * ZEICHEN.indexOf(c), 0) * 3 % ZEICHEN.length] === t[4] ? t : null;
}
