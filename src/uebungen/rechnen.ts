import { de, term, type Werte } from '../mathe/term'; import { wuerfel } from './siegel'; import type { Rechnen } from './typen';
export const ANZAHL = 12;
/** '2..9' ganze Zahlen, '0.5..4/0.5' mit Schritt, oder Liste. */
export function bereich(b: string | number | number[]): number[] {
  if (Array.isArray(b)) return b; if (typeof b === 'number') return [b]; const m = b.match(/^\s*(-?[\d.]+?)\.\.(-?[\d.]+)(?:\/([\d.]+))?\s*$/); if (!m) throw new Error(`Der Zahlenbereich „${b}“ ist nicht verständlich. Beispiel: 2..9 oder 10..100/5`);
  const [a, e, s] = [Number(m[1]), Number(m[2]), Number(m[3] ?? 1)], r: number[] = []; for (let i = 0; a + i * s <= e + 1e-9; i++) r.push(Number((a + i * s).toFixed(8))); return r;
}
/** {a} Zahl, {a:+} mit Rechenzeichen, {a:k} mit Klammer, falls negativ, {=a*2} ausgerechnet, {a:b} binär, {a:z} ASCII-Zeichen, {a:x} für Programme; in $…$ mit {,} als Komma. */
export function fuelle(t: string, w: Werte): string {
  let formel = false; return t.split(/(\$)/).map(s => { if (s === '$') { formel = !formel; return s; } return s.replace(/\{(=[^{}:]+|[A-Za-z]\w*)(?::([+kbzx]))?\}/g, (g, n: string, f) => { if (n[0] !== '=' && !(n in w)) return g; const x = n[0] === '=' ? term(n.slice(1))(w) : w[n]; if (f === 'b') return Math.round(x).toString(2); if (f === 'z') return String.fromCharCode(x); if (f === 'x') return String(x); let r = f === '+' ? `${x < 0 ? '−' : '+'} ${de(Math.abs(x))}` : f === 'k' && x < 0 ? `(${de(x)})` : de(x); if (formel) { r = r.replace(/,/g, '{,}').replace(/\./g, '\\,').replace(/−/g, '-'); if (!f) r = `{${r}}`; } return r; }); }).join('');
}
export const felderVon = (u: Rechnen) => u.felder ?? [{ loesung: u.loesung, einheit: u.einheit, toleranz: u.toleranz }];
export interface Fassung { t: string; l: number[] }
/** Feste Reihe von Zahlenvarianten: gleiche Aufgabe, gleiche Reihe. */
export function fassungen(u: Rechnen): Fassung[] {
  if (!u.zahlen) return []; const w = wuerfel(u.text + JSON.stringify(u.zahlen)), namen = Object.entries(u.zahlen).map(([n, b]) => [n, bereich(b)] as const), ok = u.wenn ? term(u.wenn) : null, dazu = Object.entries(u.dazu ?? {}).map(([n, t]) => [n, term(t)] as const), l = felderVon(u).map(f => term(String(f.loesung))), aus: Fassung[] = [], da = new Set<string>();
  const versuche = namen.every(([, b]) => b.length === 1) ? 1 : 4000; for (let i = 0; i < versuche && aus.length < ANZAHL; i++) { const z: Werte = {}; for (const [n, b] of namen) z[n] = b[Math.floor(w() * b.length)]; for (const [n, t] of dazu) z[n] = t(z); if (ok && !ok(z)) continue; const t = fuelle(u.text ?? '', z); if (da.has(t)) continue; const e = l.map(x => x(z)); if (e.some(x => !Number.isFinite(x))) continue; da.add(t); aus.push({ t, l: e }); }
  if (!aus.length) throw new Error('Zu dieser Rechenaufgabe gibt es keine passenden Zahlen. Prüfe „zahlen“ und „wenn“.'); return aus;
}
