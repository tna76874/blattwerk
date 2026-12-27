/** Kleiner Rechner für Terme in Material: 'a*x^2 + sqrt(2)', 'x > 3 and a != b'. Kein eval, also auch für fremdes Material sicher. */
export type Werte = Record<string, number>;
export type Term = (w: Werte) => number;
const ggt = (a: number, b: number): number => b ? ggt(b, a % b) : Math.abs(a);
/** Φ(z) der Standardnormalverteilung: Reihe in der Mitte, Kettenbruch am Rand. */
export const phi = (z: number): number => {
  const x = Math.abs(z), g = Math.exp(-x * x / 2) / Math.sqrt(2 * Math.PI); let q: number;
  if (x < 3) { let s = x, t = x; for (let n = 1; n < 80; n++) s += t *= x * x / (2 * n + 1); q = 0.5 - g * s; } else { let k = x; for (let n = 60; n > 0; n--) k = x + n / k; q = g / k; }
  return z > 0 ? 1 - q : q;
};
const invphi = (p: number): number => { if (!(p > 0 && p < 1)) return NaN; let a = -9, b = 9; for (let i = 0; i < 60; i++) { const m = (a + b) / 2; if (phi(m) < p) a = m; else b = m; } return (a + b) / 2; };
/** P(X ≤ k) der Binomialverteilung. */
export const binsum = (n: number, p: number, k: number): number => { if (k < 0) return 0; if (k >= n) return 1; let l = 0, s = 0; for (let i = 0; i <= k; i++) { if (i) l += Math.log((n - i + 1) / i); s += Math.exp(l + i * Math.log(p) + (n - i) * Math.log(1 - p)); } return s; };
const F: Record<string, (...a: number[]) => number> = { sqrt: Math.sqrt, sin: Math.sin, cos: Math.cos, tan: Math.tan, asin: Math.asin, acos: Math.acos, atan: Math.atan, ln: Math.log, lg: Math.log10, exp: Math.exp, abs: Math.abs, bin: x => Number(Math.round(x).toString(2)), min: Math.min, max: Math.max, floor: Math.floor, ceil: Math.ceil, ggt, phi, invphi, binsum, round: (x, n = 0) => { const p = 10 ** n; return Math.sign(x) * Math.round(Math.abs(x) * p + 1e-9) / p; }, log: (a, b) => Math.log(b) / Math.log(a), median: (...a) => { const s = [...a].sort((x, y) => x - y), n = s.length; return n % 2 ? s[(n - 1) / 2] : (s[n / 2 - 1] + s[n / 2]) / 2; } };
const K: Werte = { pi: Math.PI, e: Math.E };
export function term(text: string): Term {
  const z = String(text).match(/\d+(?:\.\d+)?|[A-Za-z_]\w*|\*\*|[<>=!]=|[-+*/^(),<>%]|\S/g) ?? []; let i = 0;
  const nimm = (...t: string[]) => t.includes(z[i]) ? z[i++] : '', fehler = (): never => { throw new Error(`Der Term „${text}“ ist bei „${z[i] ?? 'Ende'}“ nicht verständlich.`); };
  const oder = (): Term => { let a = und(); while (nimm('or')) { const l = a, r = und(); a = w => l(w) || r(w) ? 1 : 0; } return a; };
  const und = (): Term => { let a = vergl(); while (nimm('and')) { const l = a, r = vergl(); a = w => l(w) && r(w) ? 1 : 0; } return a; };
  const vergl = (): Term => { const l = summe(), o = nimm('==', '!=', '<=', '>=', '<', '>'); if (!o) return l; const r = summe(); return w => { const a = l(w), b = r(w), g = Math.abs(a - b) < 1e-9; return +(o === '==' ? g : o === '!=' ? !g : o === '<' ? a < b && !g : o === '>' ? a > b && !g : o === '<=' ? a < b || g : a > b || g); }; };
  const summe = (): Term => { let a = produkt(); for (let o; (o = nimm('+', '-'));) { const l = a, r = produkt(), p = o === '+'; a = w => p ? l(w) + r(w) : l(w) - r(w); } return a; };
  const produkt = (): Term => { let a = vorz(); for (let o; (o = nimm('*', '/', '%'));) { const l = a, r = vorz(), q = o; a = w => q === '*' ? l(w) * r(w) : q === '/' ? l(w) / r(w) : ((l(w) % r(w)) + r(w)) % r(w); } return a; };
  const vorz = (): Term => { if (nimm('-')) { const a = vorz(); return w => -a(w); } if (nimm('+')) return vorz(); return hoch(); };
  const hoch = (): Term => { const a = kern(); if (!nimm('^', '**')) return a; const b = vorz(); return w => a(w) ** b(w); };
  const kern = (): Term => {
    const t = z[i++] ?? ''; if (/^\d/.test(t)) { const n = Number(t); return () => n; }
    if (t === '(') { const a = oder(); if (!nimm(')')) fehler(); return a; }
    if (/^[A-Za-z_]/.test(t)) { if (Object.hasOwn(F, t) && z[i] === '(') { i++; const a = [oder()]; while (nimm(',')) a.push(oder()); if (!nimm(')')) fehler(); return w => F[t](...a.map(x => x(w))); } return w => { if (Object.hasOwn(w, t)) return w[t]; if (Object.hasOwn(K, t)) return K[t]; throw new Error(`Im Term „${text}“ ist „${t}“ unbekannt.`); }; }
    i--; return fehler();
  };
  const r = oder(); if (i < z.length) fehler(); return r;
}
/** Zahl in deutscher Schreibweise mit echtem Minus. */
export const de = (x: number, stellen = 6) => (Math.round(x * 10 ** stellen) / 10 ** stellen || 0).toLocaleString('de-DE', { maximumFractionDigits: stellen, useGrouping: Math.abs(x) >= 10000 }).replace('-', '−');
