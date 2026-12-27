/** Stufen: Das Lernmodell zählt 5 bis 13. Ab 12 heißen sie überall J1 und J2, in Adressen, Dateinamen und Texten. Diese Datei ist die einzige Stelle, die das umrechnet. */
export const kurz = (n: number | string) => +n > 11 ? 'J' + (+n - 11) : String(+n);
/** Zum Anzeigen: „Klasse 9“, „J1“ */
export const stufenName = (n: number) => n > 11 ? kurz(n) : `Klasse ${n}`;
/** „9“ → 9, „J1“ → 12, „0“ → 0 (offen), sonst null */
export const stufeAus = (s: string): number | null => { const n = [0, 5, 6, 7, 8, 9, 10, 11, 12, 13].find(n => kurz(n) === s.toUpperCase()); return n ?? null; };
