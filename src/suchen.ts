/** Suche in Wörtern, wie man sie tippt: „mathe 7 terme“, „M7-2“, „luanti“, „klasse 5 wetter“. Für Lernende durchsucht sie die Lektionen, für Lehrkräfte auch das Material. */
export const klar = (s: string) => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/ß/g, 'ss');
const FUELL = new Set(['klasse', 'kl', 'kl.', 'blatt', 'blatter', 'arbeitsblatt', 'arbeitsblatter', 'losung', 'losungen', 'fach', 'zu', 'zum', 'zur', 'und', 'mit', 'fur', 'im', 'in', 'der', 'die', 'das']), KURZ: Record<string, string> = { gk: 'gemeinschaftskunde', ium: 'informatik', erdkunde: 'geografie', geographie: 'geografie', wirtschaft: 'wbs' };
/** Die Suchwörter. Besteht die Eingabe nur aus Füllwörtern, zählen sie doch. */
export const suchworte = (q: string) => { const w = klar(q).split(/[\s,;:/()„“"–]+/).filter(Boolean), x = w.filter(y => !FUELL.has(y)); return (x.length ? x : w).map(y => KURZ[y] ?? y); };
export interface Ziel { /** „M7-2.3“, leer bei allem ohne Nummer */ nummer: string; titel: string; /** Fächer, Einheit, Art: zählt weniger als der Titel */ rest: string; klassen: string[] }
const KLASSE = /^(\d{1,2}|j[12])$/, NUMMER = /^([a-z]{0,2}j?\d+-[\d.]*[a-z]?|\d\.\d*[a-z]?|(fg|lu)\d*[a-z]?)$/;
/** 0: passt nicht. Jedes Wort muss irgendwo vorkommen. */
export function passung(z: Ziel, worte: string[]): number {
  const t = klar(z.titel), r = klar(z.rest), n = klar(z.nummer), T = t.split(/[^a-z0-9]+/), R = r.split(/[^a-z0-9]+/); let p = 0;
  for (const w of worte) {
    if (KLASSE.test(w) && z.klassen.some(k => k.toLowerCase() === w)) { p += 2; continue; }
    if (NUMMER.test(w)) { const kurz = n.replace(/^[^-]*-/, ''), ohne = w.replace(/[a-z]$/, ''); /* „2.3a“ meint die Zeile 2.3 */ if (ohne !== w && (n === ohne || kurz === ohne)) { p += 9; continue; } if (n && (n.startsWith(w) || /^\d/.test(w) && kurz.startsWith(w))) { p += n === w || kurz === w ? 9 : 6; continue; } }
    if (KLASSE.test(w)) return 0;
    if (T.some(x => x.startsWith(w))) p += T.includes(w) ? 5 : 4; else if (R.some(x => x.startsWith(w))) p += 2; else if (w.length > 3 && t.includes(w)) p += 3; else if (w.length > 3 && r.includes(w)) p += 1; else return 0;
  } return p;
}
/** Die besten Treffer, bei Gleichstand in der gegebenen Reihenfolge. */
export function finde<T>(L: T[], ziel: (x: T) => Ziel, q: string): T[] { const w = suchworte(q); return w.length ? L.map(x => [passung(ziel(x), w), x] as const).filter(x => x[0]).sort((a, b) => b[0] - a[0]).map(x => x[1]) : []; }
