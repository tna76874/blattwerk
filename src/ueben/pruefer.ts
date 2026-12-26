/**
 * Prüft gezogene Aufgaben. Dieselben schnellen Regeln laufen im Browser bei jeder Ziehung (zieheSicher),
 * die gründliche Prüfung mit vielen Ziehungen vor der Veröffentlichung (validiere). Regeln: docs/UEBEN.md
 */
import { bereich, fassungen, felderVon } from '../uebungen/rechnen'; import { erwarteteAusgabe, pruefe } from '../uebungen/pruefen'; import { term, type Werte } from '../mathe/term'; import type { Antwort, Uebung } from '../uebungen/typen'; import { ziehe, type Gezogen, type Vorlage, type Zufall } from './ziehen';
const komma = (x: number) => String(Math.round(x * 1e9) / 1e9).replace('.', ',');
/** Die richtige Antwort, so wie sie im Browser abgegeben wird. */
export function musterantwort(u: Uebung): Antwort { switch (u.typ) { case 'rechnen': return ['0', ...fassungen(u)[0].l.map(komma)]; case 'auswahl': return [u.richtig as number]; case 'wahrfalsch': return u.aussagen.map(a => a.w!); case 'zuordnen': return u.paare.map(p => p[1]); case 'reihenfolge': return u.zeilen; case 'eingabe': return String([u.loesung].flat()[0]); case 'ausgabe': return erwarteteAusgabe(u.code); case 'programm': return u.loesung!; default: throw new Error('Typ ' + u.typ); } }
/** Alles, was auf dem Bildschirm steht, als einzelne Texte. */
export function sichtbar({ u, weg }: Gezogen): string[] { const o = u as { optionen?: string[]; paare?: [string, string][]; aussagen?: { a: string; b?: string }[]; zeilen?: string[]; felder?: { name?: string }[] }; return [u.typ === 'rechnen' ? fassungen(u)[0].t : u.text ?? '', ...[(u as { hilfe?: string | string[] }).hilfe ?? []].flat(), weg ?? '', ...(o.optionen ?? []), ...(o.paare ?? []).flat(), ...(o.aussagen ?? []).flatMap(a => [a.a, a.b ?? '']), ...(o.zeilen ?? []), ...(o.felder ?? []).map(f => f.name ?? '')].map(String).filter(Boolean); }
const NACHKOMMA: [RegExp, number][] = [[/auf (?:eine|1) (?:Dezimale|Nachkommastelle)|auf Zehntel/i, 1], [/auf (?:zwei|2) (?:Dezimalen|Nachkommastellen)|auf Hundertstel|auf (?:ganze )?Cent/i, 2], [/auf (?:drei|3) (?:Dezimalen|Nachkommastellen)|auf Tausendstel/i, 3], [/auf (?:vier|4) (?:Dezimalen|Nachkommastellen)/i, 4], [/auf (?:eine )?ganze |auf Ganze|auf Einer\b/, 0]];
/** Schnelle Regeln: Text vollständig, Lösung endlich und eindeutig, richtige Antwort wird angenommen. */
export function maengel(g: Gezogen): string[] { try { return pruefeZiehung(g); } catch (e) { return ['keine brauchbare Aufgabe: ' + (e as Error).message]; } }
function pruefeZiehung(g: Gezogen): string[] {
  const m: string[] = [], { u } = g, T = sichtbar(g), s = T.join('\n');
  if (/NaN|undefined|Infinity|∞\d|\{=|\{\w+:[+kbzx]\}/.test(s) || /\{\w*\}/.test(s.replace(/\$[^$]*\$|`[^`]*`/g, ''))) m.push('Platzhalter oder ungültige Zahl im Text');
  for (const t of T) if ((t.match(/\$/g) ?? []).length % 2) m.push('Formel nicht geschlossen: ' + t.slice(0, 80));
  if (g.v.zahlen && /[+−-] ?[+−](?=[ \d])/.test(s.replace(/\(skizze:\S*\)/g, '').replace(/\$[^$]*\$/g, f => f.replace(/\\[a-z]+/g, '')))) m.push('zwei Vorzeichen hintereinander');
  if (u.typ === 'auswahl') { const o = u.optionen.map(x => String(x).trim()); if (o.length < 2) m.push('nur eine Antwort zur Auswahl'); if (new Set(o).size < o.length) m.push('gleiche Antworten zur Auswahl'); }
  if (u.typ === 'rechnen') for (const x of fassungen(u)[0].l) if (!Number.isFinite(x) || Math.abs(x) > 1e15) m.push('Lösung ist keine brauchbare Zahl');
  if (!m.length) try { const e = pruefe(u, musterantwort(u)); if (!e.ok) m.push('Die richtige Antwort wird abgelehnt: ' + e.meldung); } catch (e) { m.push('Fehler beim Prüfen: ' + (e as Error).message); }
  return m;
}
/** Zieht so lange, bis alle schnellen Regeln erfüllt sind. */
export function zieheSicher(v: Vorlage, z: Zufall = Math.random): Gezogen { let letzte: string[] = []; for (let i = 0; i < 40; i++) { const g = ziehe(v, z); if (!(letzte = maengel(g)).length) return g; } throw new Error(`„${v.t}“: ${letzte[0]}`); }

const zahlenIn = (t: string) => { const r = t.replace(/\\text\{[^}]*\}|\\[,;!:]| /g, '').replace(/\{,\}/g, ',').replace(/−/g, '-').replace(/(\d)\.(?=\d{3}(\D|$))/g, '$1'), b = [...r.matchAll(/(-?)\\[dt]?frac\{(-?[\d,]+)\}\{([\d,]+)\}/g)].map(m => (m[1] ? -1 : 1) * Number(m[2].replace(',', '.')) / Number(m[3].replace(',', '.'))); return [...b, ...(r.match(/-?\d+(?:,\d+)?/g) ?? []).flatMap(x => { const n = Number(x.replace(',', '.')); return [n, Math.abs(n)]; })]; };
export interface Bericht { titel: string; varianten: number; genau: boolean; fehler: string[]; hinweise: string[] }
/** Gründliche Prüfung: n Ziehungen mit allen Regeln. formel prüft eine LaTeX-Formel und liefert eine Fehlermeldung. */
export function validiere(v: Vorlage, z: Zufall, n = 300, formel?: (t: string) => string): Bericht {
  const f = new Map<string, string>(), h = new Map<string, string>(), da = new Set<string>(), geprueft = new Set<string>(), melde = (m: Map<string, string>, t: string, g?: Gezogen) => { const k = t.replace(/[\d.,]+/g, '#').slice(0, 60); if (!m.has(k)) m.set(k, t + (g ? ` | ${sichtbar(g)[0].slice(0, 160)}` : '')); };
  for (let i = 0; i < n; i++) {
    let g: Gezogen; try { g = ziehe(v, z); } catch (e) { melde(f, (e as Error).message); break; }
    const M = maengel(g); for (const m of M) melde(f, m); if (M.some(m => m.startsWith('keine brauchbare'))) continue;
    const T = sichtbar(g), { u } = g; da.add(JSON.stringify([T, (u as { code?: string }).code, (u as { loesung?: unknown }).loesung, (u as { karten?: unknown }).karten]));
    if (formel) for (const t of T) for (const m of t.matchAll(/\$([^$\n]+)\$/g)) if (!geprueft.has(m[1])) { geprueft.add(m[1]); const e = formel(m[1]); if (e) melde(f, 'Formel: ' + e, g); }
    if (u.typ !== 'rechnen') continue;
    const [{ t, l }] = fassungen(u), F = felderVon(u), alles = t + ' ' + F.map(x => x.name ?? '').join(' '), rund = NACHKOMMA.find(([r]) => r.test(alles))?.[1];
    // Wer wie verlangt rundet, bekommt recht. Wer deutlich danebenliegt, nicht.
    if (rund !== undefined && !pruefe(u, ['0', ...l.map(x => komma(Math.round((x + Math.sign(x) * 1e-9) * 10 ** rund) / 10 ** rund))]).ok) melde(f, `auf ${rund} Stellen gerundete Lösung wird abgelehnt`, g);
    if (pruefe(u, ['0', ...l.map(x => komma(x * 1.2 + (Math.abs(x) < 1 ? .5 : 0)))]).ok) melde(f, 'eine um 20 % falsche Lösung wird angenommen', g);
    if (rund === undefined && !F.some(x => x.toleranz) && !/runde/i.test(alles) && l.some(x => Math.abs(x * 1000 - Math.round(x * 1000)) > 1e-6)) melde(f, 'Lösung mit vielen Nachkommastellen, aber keine Angabe zum Runden', g);
    // Unabhängige Kontrolle: Das Ergebnis aus der Formel muss auch im Lösungsweg stehen.
    if (g.weg) { const Z = zahlenIn(g.weg); l.forEach((x, k) => { if (!Z.some(q => Math.abs(Math.abs(q) - Math.abs(x)) <= Math.max(F[k]?.toleranz ?? 0, Math.abs(x) * .006, rund === undefined ? 1e-6 : .51 * 10 ** -rund))) melde(h, `Ergebnis ${komma(x)} steht nicht im Lösungsweg „${g.weg!.slice(0, 90)}“`, g); }); }
  }
  let varianten = da.size, genau = da.size < n * .8;
  if (v.zahlen) { const B = Object.entries(v.zahlen).map(([k, b]) => [k, bereich(b)] as const), alle = B.reduce((p, [, b]) => p * b.length, 1), ok = v.wenn ? term(v.wenn) : null, D = Object.entries(v.dazu ?? {}).map(([k, t]) => [k, term(t)] as const); if (alle <= 60000) { let c = 0; for (let i = 0; i < alle; i++) { const w: Werte = {}; let r = i; for (const [k, b] of B) { w[k] = b[r % b.length]; r = Math.floor(r / b.length); } for (const [k, t] of D) w[k] = t(w); if (!ok || ok(w)) c++; } varianten = c; genau = true; } else { genau = false; varianten = Math.round(alle * (ok ? .1 : 1)); } if (varianten < (v.fragen ? 3 : 8)) melde(f, `nur ${varianten} Zahlenvarianten`); }
  return { titel: v.t, varianten, genau, fehler: [...f.values()], hinweise: [...h.values()] };
}
