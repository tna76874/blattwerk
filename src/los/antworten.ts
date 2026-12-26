import { fassungen, felderVon } from '../uebungen/rechnen'; import { norm, pruefe } from '../uebungen/pruefen'; import type { Antwort, Ergebnis, Uebung, Zuordnen } from '../uebungen/typen'; import type { Gezogen } from '../ueben/ziehen';
/** Antworten kurz ablegen und wieder in Worte fassen. Abgelegt werden nur Platznummern und Zahlen, getippte Wörter nur, wenn sie zur Aufgabe gehören: So gerät kein Name hinein. */
const nurZahl = (s: unknown) => String(s ?? '').replace(/[^\d.,:/+*^()= x−-]/g, '?').slice(0, 24), WORT = 't:';
/** Antworten zur Auswahl beim Zuordnen, in fester Reihenfolge */
const ziele = (u: Zuordnen) => [...new Set([...u.paare.map(p => p[1]), ...(u.rechts ?? [])])];
/** Zahl der Buchstaben, die sich unterscheiden (Levenshtein) */
export function abstand(a: string, b: string): number { let z = Array.from({ length: b.length + 1 }, (_, i) => i); for (let i = 1; i <= a.length; i++) { const n = [i]; for (let j = 1; j <= b.length; j++) n[j] = Math.min(z[j] + 1, n[j - 1] + 1, z[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1)); z = n; } return z[b.length]; }
/** Gehört das getippte Wort zur Aufgabe? Es steht im Aufgabentext oder ist die Lösung mit höchstens einem Schreibfehler je vier Buchstaben. */
function gehoertDazu(a: string, u: Uebung): boolean {
  const w = norm(a); if (!w || w.length > 60) return false; const L = [(u as { loesung?: unknown }).loesung ?? []].flat().map(x => norm(x)); if (L.some(l => abstand(w, l) <= Math.max(1, Math.floor(l.length / 4)))) return true;
  const glatt = (s: string) => ' ' + s.toLowerCase().replace(/[^\p{L}\p{N}]+/gu, ' ').trim() + ' '; return glatt(w).trim() !== '' && glatt(u.text ?? '').includes(glatt(w));
}
/** Antwort zum Ablegen: w „Weiß ich nicht“, sonst Plätze der Vorlage, Zahlen oder „t:Wort“ */
export function kurz(u: Uebung, a: Antwort, folge?: number[]): string {
  if (a === null) return 'w'; const plaetze = (l: string[]) => (a as string[]).map(x => { const i = l.indexOf(x); return i < 0 ? '?' : i; }).join(' ');
  if (u.typ === 'auswahl' && Array.isArray(a)) return (a as number[]).map(i => folge?.[i] ?? i).join(' ');
  if (u.typ === 'wahrfalsch' && Array.isArray(a)) return a.map((x, i) => `${folge?.[i] ?? i}${x === null ? '?' : x ? 'w' : 'f'}`).join(' '); if (u.typ === 'rechnen' && Array.isArray(a)) return a.slice(1).map(nurZahl).join(' | ');
  if (u.typ === 'zuordnen' && Array.isArray(a)) return plaetze(ziele(u)); if (u.typ === 'reihenfolge' && Array.isArray(a)) return plaetze(u.zeilen);
  if (u.typ === 'eingabe' && !Array.isArray(a)) { const t = a.trim(); return /^[\d,-]+$/.test(t) ? t.slice(0, 24) : t && (nurZahl(t) === t || gehoertDazu(t, u)) ? WORT + encodeURIComponent(t) : nurZahl(a); }
  return Array.isArray(a) ? a.map(x => typeof x === 'number' ? x : nurZahl(x)).join(' ') : nurZahl(a);
}
/** Umkehrung von kurz(). undefined: nicht oder nur unleserlich abgelegt, etwa in alten Verläufen. */
export function antwortAus(k: string, { u, folge }: Gezogen): Antwort | undefined {
  if (!k) return undefined; if (k === 'w') return null; const teile = /\s/.test(k.trim()) ? k.trim().split(/\s+/) : /^\d+[wf]$/.test(k) ? [k] : [...k], nr = (x: string) => /^\d+$/.test(x) ? Number(x) : -1;
  if (u.typ === 'auswahl') { const i = teile.map(nr).map(p => folge ? folge.indexOf(p) : p); return i.length && i.every(x => x >= 0 && x < u.optionen.length) ? i : undefined; }
  if (u.typ === 'wahrfalsch') { const w = teile.map(x => /^(\d+w|1)$/.test(x) && !/^\d+f$/.test(x) ? true : /^(\d+f|0)$/.test(x) ? false : null); return w.length === u.aussagen.length ? w : undefined; }
  if (u.typ === 'rechnen') { const w = k.split('|').map(x => x.trim()); return w.length === felderVon(u).length ? ['0', ...w] : undefined; }
  if (u.typ === 'zuordnen') { const z = ziele(u); return teile.length === u.paare.length && teile.some(x => nr(x) >= 0) ? teile.map(x => z[nr(x)] ?? '') : undefined; }
  if (u.typ === 'reihenfolge') { return teile.length === u.zeilen.length && teile.every(x => u.zeilen[nr(x)] !== undefined) ? teile.map(x => u.zeilen[nr(x)]) : undefined; }
  if (u.typ === 'eingabe') { if (k.startsWith(WORT)) try { return decodeURIComponent(k.slice(WORT.length)); } catch { return undefined; } return k.includes('?') ? undefined : k; }
  return undefined;
}
/** Richtiger Teil einer Antwort, 0 bis 1 */
export const anteilVon = (u: Uebung, e: Ergebnis) => e.ok ? 1 : u.typ === 'auswahl' ? 0 : e.einzeln?.length ? e.einzeln.filter(Boolean).length / e.einzeln.length : 0;
/** Ein Teil einer Antwort in Worten. merk: gleiche falsche Antworten verschiedener Personen haben denselben Schlüssel, auch wenn die Zahlen andere sind. */
export interface Zeile { teil?: string; gegeben: string | null; richtig: string; ok: boolean; warum?: string; merk: string }
/** Verlangt die Aufgabe eine Rundung, steht die Lösung auch gerundet da. */
const stellen = (t: string) => { const m = /\b[Rr]unden?\b[^.]*?\b(eine|zwei|drei|vier) (?:Nachkomma|Dezimal)stelle/.exec(t); return m ? { eine: 1, zwei: 2, drei: 3, vier: 4 }[m[1]]! : /\b[Rr]unden?\b[^.]*(ganze|Ganze|Einer)/.test(t) ? 0 : /\b[Rr]unden?\b[^.]*Cent/.test(t) ? 2 : 4; };
const zahl = (x: number, n = 4) => String(Number(x.toFixed(n))).replace('.', ',').replace('-', '−'), mitEinheit = (t: string, e?: string) => e && t ? `${t} ${e}` : t;
const OHNE_TEXT: Partial<Record<Uebung['typ'], string>> = { zuordnen: 'Was passt zusammen?', wahrfalsch: 'Stimmt das?', reihenfolge: 'Bringe in die richtige Reihenfolge.' };
export const frageVon = (u: Uebung) => u.typ === 'rechnen' ? fassungen(u)[0].t : u.text || (OHNE_TEXT[u.typ] ?? '');
/** a undefined: Antwort unbekannt, null: „Weiß ich nicht“ */
export function zeilen(g: Gezogen, a: Antwort | undefined): Zeile[] {
  const { u, folge, fall } = g, da = a !== undefined && a !== null, e = da ? pruefe(u, a) : null, gut = (i: number) => !!e?.einzeln?.[i];
  switch (u.typ) {
    case 'auswahl': { const p = (a as number[] | null)?.[0]; return [{ gegeben: da ? u.optionen[p!] ?? null : null, richtig: [u.richtig ?? []].flat().map(i => u.optionen[i]).join(' | '), ok: !!e?.ok, merk: `${fall ?? 0}.${da ? folge?.[p!] ?? p : ''}` }]; }
    case 'wahrfalsch': return u.aussagen.map((x, i) => { const w = da ? (a as (boolean | null)[])[i] : null, wort = (y: boolean) => y ? 'stimmt' : 'stimmt nicht'; return { teil: x.a, gegeben: w === null ? null : wort(w), richtig: wort(!!x.w), ok: gut(i), warum: x.b, merk: 'a' + (folge?.[i] ?? i) }; });
    case 'rechnen': return fassungen(u)[0].l.map((x, i) => { const f = felderVon(u)[i], w = da ? (a as string[])[i + 1] : null; return { teil: f?.name, gegeben: w === null ? null : mitEinheit(w.replace(/-/g, '−'), f?.einheit), richtig: mitEinheit(zahl(x, stellen(frageVon(u))), f?.einheit), ok: gut(i), merk: `${i}=${frageVon(u)}=${w}` }; });
    case 'zuordnen': return u.paare.map((p, i) => { const w = da ? (a as string[])[i] : null; return { teil: p[0], gegeben: w || null, richtig: p[1], ok: gut(i), merk: `${p[0]}=${w}` }; });
    case 'reihenfolge': return u.zeilen.map((z, i) => { const w = da ? (a as string[])[i] : null; return { teil: `${i + 1}.`, gegeben: w, richtig: z, ok: w === z, merk: `${z}=${w}` }; });
    default: { const l = [(u as { loesung?: string | number }).loesung ?? []].flat()[0]; return [{ gegeben: da ? String(a) : null, richtig: typeof l === 'number' ? zahl(l, stellen(u.text ?? '')) : String(l ?? ''), ok: !!e?.ok, merk: norm(a) }]; }
  }
}
