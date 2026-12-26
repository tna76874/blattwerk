import { ausText } from './bericht'; import { idAus, idBytes, type Sitzung } from './sitzung';
/**
 * Kurzer Code mit Antworten: Bericht des Lernmodells und dazu jede Antwort in wenigen Zeichen.
 * Er benutzt nur Zeichen, die ein QR-Code besonders dicht packt (je drei Zeichen für zwei Byte) und die in einer Adresse stehen dürfen.
 * Aufbau: „*“, dann 1 Byte Fassung, ab Fassung 2 Kennung (5 Byte) und Zeit (4 Byte), Länge und Bytes des Berichts, Antworten in halben Bytes, 2 Byte Prüfsumme, zuletzt „E“.
 * Alte Codes (Base64, ohne Stern) enthalten nur den Bericht und bleiben lesbar.
 */
const Z = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ$+-.:*', FASSUNG = 2;
/** Erstes Byte eines Klassenberichts, siehe gruppe.ts */
export const GRUPPE = 0x47;
export const MUSTER = /(?:\*[0-9A-Z$+.:*-]+E|[\w-]{8,})/;
export function dicht(b: Uint8Array): string { let s = ''; for (let i = 0; i < b.length; i += 2) { const einer = i + 1 >= b.length; let x = einer ? b[i] : b[i] << 8 | b[i + 1]; for (let j = einer ? 2 : 3; j; j--) { s += Z[x % 42]; x = Math.floor(x / 42); } } return s; }
export function weit(s: string): Uint8Array { const o: number[] = [], kaputt = () => new Error('Der Code ist unvollständig.'); for (let i = 0; i < s.length; i += 3) { const t = [...s.slice(i, i + 3)].map(c => Z.indexOf(c)); if (t.length === 1 || t.includes(-1)) throw kaputt(); const x = t.reduceRight((a, b) => a * 42 + b, 0); if (t.length === 3) { if (x > 65535) throw kaputt(); o.push(x >> 8, x & 255); } else { if (x > 255) throw kaputt(); o.push(x); } } return Uint8Array.from(o); }
export const pruef = (b: Uint8Array) => { let x = 0x811c9dc5; for (const c of b) x = Math.imul(x ^ c, 0x01000193) >>> 0; return (x ^ x >>> 16) & 0xffff; };

// Halbe Bytes: 0–9 sich selbst, dann , - | / , 14 = freier Text folgt, 15 = Ende der Antwort
const ZEICHEN = '0123456789,-|/', FREI = 14, ENDE = 15;
/** Eine Antwort aus dem Verlauf (siehe kurz() in antworten.ts). Leer: unbekannt oder „Weiß ich nicht“, das steht schon im Bericht. */
export function halbeBytes(a: string): number[] {
  if (a === 'w' || /^[? ]*$/.test(a)) return [ENDE]; let s = a.trim().replace(/−/g, '-').replace(/\s*\|\s*/g, '|');
  if (/^\d+[wf?]( \d+[wf?])*$/.test(s) && !/^\d+\?$/.test(s)) s = s.split(' ').map(x => ({ w: '1', f: '0', '?': '-' })[x.at(-1)!]).join(''); else if (/^[\d?]( [\d?])+$/.test(s)) s = s.replace(/ /g, '').replace(/\?/g, '-');
  if ([...s].every(c => ZEICHEN.includes(c))) return [...[...s].map(c => ZEICHEN.indexOf(c)), ENDE];
  const b = new TextEncoder().encode(s).subarray(0, 255); return [FREI, b.length >> 4, b.length & 15, ...[...b].flatMap(x => [x >> 4, x & 15]), ENDE];
}
function liesHalbe(h: number[], n: number): string[] { const aus: string[] = []; let i = 0; while (aus.length < n) { if (i >= h.length) throw new Error('Der Code ist unvollständig.'); if (h[i] === FREI) { const l = h[i + 1] << 4 | h[i + 2], b = Uint8Array.from({ length: l }, (_, j) => h[i + 3 + 2 * j] << 4 | h[i + 4 + 2 * j]); aus.push(new TextDecoder().decode(b)); i += 4 + 2 * l; continue; } let s = ''; while (h[i] !== ENDE) { if (i >= h.length || h[i] === FREI) throw new Error('Der Code ist beschädigt.'); s += ZEICHEN[h[i++]]; } i++; aus.push(s); } return aus; }

export const vier = (n: number) => [n >>> 24, n >>> 16 & 255, n >>> 8 & 255, n & 255], ausVier = (b: Uint8Array, i: number) => (b[i] << 24 | b[i + 1] << 16 | b[i + 2] << 8 | b[i + 3]) >>> 0;
/** bericht: Bytes des Lernmodells. antworten: zu den letzten Fragen, in deren Reihenfolge. */
export function packeCode(bericht: Uint8Array, antworten: string[], s?: Sitzung): string {
  const h = antworten.flatMap(halbeBytes); if (h.length % 2) h.push(ENDE); const b = [...(s ? [FASSUNG, ...idBytes(s.id), ...vier(s.zeit)] : [1]), bericht.length & 255, bericht.length >> 8, ...bericht, antworten.length & 255, antworten.length >> 8]; for (let i = 0; i < h.length; i += 2) b.push(h[i] << 4 | h[i + 1]); const p = pruef(Uint8Array.from(b)); b.push(p >> 8, p & 255); return '*' + dicht(Uint8Array.from(b)) + 'E';
}
/** Alter oder neuer Code. antworten null: Es ist ein alter Code, die Antworten stehen nicht darin. */
export function liesCode(s: string): { bericht: Uint8Array; antworten: string[] | null; sitzung?: Sitzung } {
  if (s[0] !== '*') return { bericht: ausText(s), antworten: null }; if (s.at(-1) !== 'E') throw new Error('Der Code ist unvollständig.');
  const b = weit(s.slice(1, -1)), e = b.length - 2; if (e < 5 || pruef(b.subarray(0, e)) !== (b[e] << 8 | b[e + 1])) throw new Error('Der Code ist beschädigt.'); if (b[0] === GRUPPE) throw new Error('Das ist ein Klassenbericht. Er gehört auf die Seite für den Fachvorsitz.'); if (b[0] !== 1 && b[0] !== FASSUNG) throw new Error('Der Code stammt aus einer neueren Fassung von Blattwerk. Lade die Seite neu.');
  const v = b[0] === 1 ? 1 : 10, n = b[v] | b[v + 1] << 8, o = v + 2 + n, k = b[o] | b[o + 1] << 8; if (o + 2 > e) throw new Error('Der Code ist beschädigt.'); return { ...(v > 1 ? { sitzung: { id: idAus(b.subarray(1, 6)), zeit: ausVier(b, 6) } } : {}), bericht: b.slice(v + 2, o), antworten: liesHalbe([...b.subarray(o + 2, e)].flatMap(x => [x >> 4, x & 15]), k) };
}
/** Eigene Nummer und Punkte (0 bis 1000, Zahl der ernsthaften Antworten) eines Durchgangs, aus dem Kopf des Berichts */
const kopf = (b: Uint8Array) => ({ karte: b[6] | b[7] << 8, punkte: b[4] | b[5] << 8 });
/** Ab so vielen Punkten ersetzt ein neu angefangener Durchgang den alten. Darunter war es wohl nur ein Fehlklick. */
const GENUG = 300;
export interface Mehrfach { id: string; /** verschiedene Durchgänge unter dieser Kennung */ durchgaenge: number }
/** Von mehreren Codes desselben Durchgangs bleibt der neueste. Wurde in derselben Sitzung neu angefangen, zählt der letzte brauchbare Durchgang, sonst der mit den meisten ernsthaften Antworten. mehr: bei gleicher Zeit gewinnt der mit mehr Inhalt.
 *  beide: Kennungen, unter denen laut Lehrkraft verschiedene Menschen abgegeben haben, dort bleibt jeder Durchgang. Codes ohne Kennung (vor dem 26.12.2026) bleiben alle stehen. */
export function sichte(C: string[], mehr: (c: string) => number = c => c.length, beide: string[] = []): { codes: string[]; mehrfach: Mehrfach[] } {
  type E = { c: string; zeit: number; karte: number; punkte: number }; const M = new Map<string, Map<number, E>>();
  for (const c of new Set(C)) { let k = c, e: E = { c, zeit: 0, karte: 0, punkte: 0 }; try { const l = liesCode(c); if (l.sitzung) { k = l.sitzung.id; e = { c, zeit: l.sitzung.zeit, ...kopf(l.bericht) }; } } catch { /* zählt später als unlesbar */ }
    const D = M.get(k) ?? new Map<number, E>(); M.set(k, D); const da = D.get(e.karte); if (!da || e.zeit > da.zeit || (e.zeit === da.zeit && mehr(c) > mehr(da.c))) D.set(e.karte, e); }
  const codes: string[] = [], mehrfach: Mehrfach[] = []; for (const [id, D] of M) { const E = [...D.values()].sort((a, b) => b.zeit - a.zeit); if (E.length > 1) mehrfach.push({ id, durchgaenge: E.length }); if (beide.includes(id)) codes.push(...E.map(e => e.c)); else codes.push((E.find(e => e.punkte >= GENUG) ?? E.reduce((a, b) => b.punkte > a.punkte ? b : a)).c); }
  return { codes, mehrfach };
}
export const neueste = (C: string[], mehr?: (c: string) => number): string[] => sichte(C, mehr).codes;
/** Was hinter einem gescannten Text steckt. null: nicht aus Blattwerk */
export function liesAdresse(t: string): { art: 'einzel' | 'gruppe'; fach: string; code: string } | null { const m = t.match(new RegExp(`#/(klassenbild|fachbericht)/(?:([a-z]+)/)?(${MUSTER.source})$`)); return m ? { art: m[1] === 'klassenbild' ? 'einzel' : 'gruppe', fach: m[2] ?? 'mathe', code: m[3] } : null; }
