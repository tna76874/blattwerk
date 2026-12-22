/**
 * Prüfwerte statt Lösungen: Der Katalog enthält nur Streuwerte (Hashes). Die Seite kann eine Antwort damit prüfen,
 * die Lösung steht aber nirgends im Klartext. Das ist kein Schutz gegen gezieltes Durchprobieren.
 */
export function streu(s: string, saat = 0): number {
  let a = 0xdeadbeef ^ saat, b = 0x41c6ce57 ^ saat;
  for (let i = 0; i < s.length; i++) { const c = s.charCodeAt(i); a = Math.imul(a ^ c, 2654435761); b = Math.imul(b ^ c, 1597334677); }
  a = Math.imul(a ^ (a >>> 16), 2246822507) ^ Math.imul(b ^ (b >>> 13), 3266489909); b = Math.imul(b ^ (b >>> 16), 2246822507) ^ Math.imul(a ^ (a >>> 13), 3266489909);
  return 4294967296 * (2097151 & b) + (a >>> 0);
}
export const siegel = (salz: string, s: string) => streu(`${salz}\u0001${s}`).toString(36);
/** Zahl mit Toleranz: Jede Eingabe fällt in ein Raster, alle erlaubten Rasterfelder werden versiegelt. */
const raster = (t: number) => t / 4;
export const zahlWort = (x: number, t = 0) => Number.isNaN(x) ? '' : t > 0 ? 'z' + (Math.round(x / raster(t)) || 0) : 'z' + (Number(x.toPrecision(10)) || 0);
export function zahlWorte(x: number, t = 0): string[] {
  if (!(t > 0)) return [zahlWort(x)]; const g = raster(t), aus: string[] = [];
  for (let i = Math.ceil((x - t) / g - 1e-6); i <= Math.floor((x + t) / g + 1e-6); i++) aus.push('z' + (i || 0)); return aus;
}
/** Erklärungen sind mit der richtigen Antwort verschlossen und erst danach lesbar. */
const strom = (s: string, n: number) => { const r = new Uint8Array(n); for (let i = 0; i < n; i += 4) { const x = streu(s, i + 1) >>> 0; for (let j = 0; j < 4 && i + j < n; j++) r[i + j] = x >>> (8 * j); } return r; };
export function schliesse(schluessel: string, text: string) { const b = new TextEncoder().encode(text), k = strom(schluessel, b.length); let s = ''; b.forEach((x, i) => { s += String.fromCharCode(x ^ k[i]); }); return btoa(s); }
export function oeffne(schluessel: string, zu: string) { const b = Uint8Array.from(atob(zu), c => c.charCodeAt(0)), k = strom(schluessel, b.length); return new TextDecoder().decode(b.map((x, i) => x ^ k[i])); }
export function wuerfel(saat: string) { let i = 0; return () => (streu(`${saat}|${i++}`) >>> 0) / 4294967296; }
export function mischeFest<T>(a: T[], saat: string): T[] { const w = wuerfel(saat), r = [...a]; for (let i = r.length - 1; i > 0; i--) { const j = Math.floor(w() * (i + 1));[r[i], r[j]] = [r[j], r[i]]; } return r; }
