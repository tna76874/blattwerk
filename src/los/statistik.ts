import type { Klassenbild } from '../lernmodell/kern'; import type { Ergebnis, Posten, Urteil } from './einzel';
/** Zusammenfassungen aus Einzelberichten. Alles wird im Browser gerechnet. Antworten, die nach Raten aussehen, zählen nirgends mit. */
export interface Zahlen { /** Antworten, die zählen */ n: number; /** Personen, von denen sie stammen */ kinder: number; richtig: number; teilweise: number; falsch: number; uebersprungen: number; /** ganz richtig gelöst, in Prozent aller Antworten, die zählen */ quote: number }
export interface Falsch { gegeben: string; richtig: string; frage: string; n: number; fehler?: string }
export interface FrageStatistik extends Zahlen { v: string; titel: string; /** Beispiel: Zahlen und Fassungen wechseln von Person zu Person */ frage: string | null; fluechtig: number; komp: string[]; falsche: Falsch[]; aus: Fund[] }
export interface KompetenzStatistik extends Zahlen { nr: string; fehler: { name: string; n: number }[]; falsche: Falsch[]; aus: Fund[] }
export interface BereichStatistik extends Zahlen { name: string; nr: string; prozess: boolean; /** die Fragen, aus denen die Zahlen stammen */ aus: Fund[] }
export const MIND = 5;
export interface Fund { p: Posten; wer: number }
export function zaehle(F: Fund[]): Zahlen { const Z = F.filter(x => x.p.zaehlt), n = Z.length, c = (u: Urteil) => Z.filter(x => x.p.urteil === u).length; return { n, kinder: new Set(Z.map(x => x.wer)).size, richtig: c('richtig'), teilweise: c('teilweise'), falsch: c('falsch'), uebersprungen: c('uebersprungen'), quote: n ? Math.round(100 * c('richtig') / n) : 0 }; }
/** Je Bereich, für eine Person oder eine ganze Gruppe */
export const jeBereich = (E: Ergebnis[]): BereichStatistik[] => (E[0]?.bereiche ?? []).map((b, i) => { const aus = E.flatMap((e, wer) => e.posten.filter(p => p.bereiche.includes(i)).map(p => ({ p, wer }))); return { ...b, aus, ...zaehle(aus) }; });
/** Derselbe Durchgang wurde zweimal abgegeben: gleiche Kennung. Bei alten Codes ohne Kennung: gleiche Nummer, und die letzten Fragen des einen Stands stehen auch im anderen. Es zählt der längere Stand, bei gleicher Länge der mit mehr Antworten. */
export function ohneDoppelte<T extends Ergebnis>(E: T[]): T[] {
  const gleich = (a: T, b: T) => { if (a.sitzung && b.sitzung) return a.sitzung.id === b.sitzung.id; if (a.karte !== b.karte) return false; const [k, l] = [a, b].map(e => e.posten.map(p => p.v)).sort((x, y) => x.length - y.length), ende = k.slice(-8).join(), s = l.map((_, i) => l.slice(i, i + Math.min(8, k.length)).join()); return s.includes(ende) || (a.gesamt !== b.gesamt && k.slice(0, 8).join() === l.slice(0, 8).join()); }, wert = (e: T) => e.gesamt * 1000 + e.posten.filter(p => !p.unbekannt).length;
  const aus: T[] = []; for (const e of E) { const i = aus.findIndex(x => gleich(x, e)); if (i < 0) aus.push(e); else if (wert(e) > wert(aus[i])) aus[i] = e; } return aus;
}
/** Mindestens fünf Antworten, die zählen. Dieselbe Grenze benutzt das Klassenbild. */
export const brauchbar = (e: Ergebnis) => e.posten.filter(p => p.zaehlt).length >= MIND;
const zeigeZeile = (teil: string | undefined, t: string) => teil && !/^\d+\.$/.test(teil) ? `${teil}: ${t}` : t;
/** Falsche Antworten, häufigste zuerst. Gleiche Antwort heißt: gleicher Platz in der Aufgabe, auch bei anderen Zahlen. Bei Rechnungen mit erkanntem Fehler zählt der Fehler. */
export function falscheAntworten(F: Fund[], hoechstens = 3): Falsch[] {
  const M = new Map<string, Falsch & { wer: Set<number> }>();
  for (const { p, wer } of F) if (p.zaehlt && !p.unbekannt && p.frage !== null && (p.urteil === 'falsch' || p.urteil === 'teilweise')) {
    const Z = p.zeilen.filter(z => !z.ok && z.gegeben), reihe = Z.length && p.zeilen.every(z => /^\d+\.$/.test(z.teil ?? '')); if (!Z.length) continue;
    for (const z of reihe ? [{ gegeben: p.zeilen.map(x => x.gegeben).join(' → '), richtig: p.zeilen.map(x => x.richtig).join(' → '), merk: p.zeilen.map(x => x.gegeben).join('|'), teil: undefined }] : Z) { const k = p.v + ' ' + (p.fehler && z.merk.includes('=') ? 'F' + z.merk.split('=')[0] + p.fehler.name : z.merk), da = M.get(k); if (da) { da.n++; da.wer.add(wer); } else M.set(k, { gegeben: zeigeZeile(z.teil, z.gegeben!), richtig: z.richtig, frage: p.frage, n: 1, wer: new Set([wer]), ...(p.fehler ? { fehler: p.fehler.name } : {}) }); }
  }
  return [...M.values()].sort((a, b) => b.n - a.n).slice(0, hoechstens).map(({ wer: _, ...x }) => x);
}
const alle = (E: Ergebnis[]): Fund[] => E.flatMap((e, wer) => e.posten.filter(p => !p.probe).map(p => ({ p, wer }))), gruppiere = (F: Fund[], k: (p: Posten) => string[]) => { const M = new Map<string, Fund[]>(); for (const f of F) for (const s of k(f.p)) M.set(s, [...M.get(s) ?? [], f]); return M; };
export const jeFrage = (E: Ergebnis[]): FrageStatistik[] => [...gruppiere(alle(E), p => [p.v])].map(([v, F]) => ({ v, titel: F[0].p.titel, frage: F.find(x => x.p.frage !== null)?.p.frage ?? null, komp: F[0].p.komp, fluechtig: F.filter(x => x.p.urteil === 'fluechtig').length, falsche: falscheAntworten(F), aus: F, ...zaehle(F) })).sort((a, b) => b.n - a.n || a.quote - b.quote);
/** Ohne Nummer im Bildungsplan: „nicht zugeordnet“ */
export const OHNE = 'nicht zugeordnet';
export const jeKompetenz = (E: Ergebnis[]): KompetenzStatistik[] => [...gruppiere(alle(E), p => p.komp.length ? p.komp : [OHNE])].map(([nr, F]) => { const f = new Map<string, number>(); for (const { p } of F) if (p.zaehlt && p.fehler) f.set(p.fehler.name, (f.get(p.fehler.name) ?? 0) + 1); return { nr, fehler: [...f].map(([name, n]) => ({ name, n })).sort((a, b) => b.n - a.n).slice(0, 3), falsche: falscheAntworten(F), aus: F, ...zaehle(F) }; }).filter(z => z.n).sort((a, b) => a.nr.localeCompare(b.nr, 'de', { numeric: true }));

/** Eine Zeile für die Schulleitung. null: zu wenige Personen, der Wert bleibt zurück. */
export interface Leitungszeile { name: string; nr: string; prozess: boolean; kinder: number | null; geloest: string | null; stand: string | null }
/** Auf Fünfer gerundet. Ganz oben und ganz unten steht nur die Grenze, sonst wüsste man etwas über jede einzelne Person. */
export const grob = (x: number) => { const r = Math.round(x / 5) * 5; return r >= 95 ? 'über 90 %' : r <= 5 ? 'unter 10 %' : `${r} %`; };
const spanne = (von: number, bis: number) => von >= 90 ? 'über 90 %' : bis <= 10 ? 'unter 10 %' : von === bis ? grob(von) : `${von} bis ${bis} %`;
/** Zahlen für die Schulleitung: nur Bereiche, keine Themen, Fragen oder Personen. null: Gruppe zu klein. geloest ist der Mittelwert über die Personen, damit niemand mit vielen Aufgaben stärker zählt. */
export function fuerLeitung(E: Ergebnis[], bild: Klassenbild): Leitungszeile[] | null {
  const G = E.filter(brauchbar); if (G.length < MIND || bild.anzahl < MIND) return null; return uebersicht(G[0].bereiche, G.map(zeileAus), schaetzung(G[0].bereiche, bild));
}
/** Je Bereich: Antworten, die zählen, und davon ganz richtige */
export type Personenzahlen = [n: number, richtig: number][];
export const zeileAus = (e: Ergebnis): Personenzahlen => e.bereiche.map((_, i) => { const p = e.posten.filter(p => p.zaehlt && p.bereiche.includes(i)); return [p.length, p.filter(x => x.urteil === 'richtig').length]; });
/** Einschätzung des Lernmodells je Bereich. null: zu wenige Personen */
export type Schaetzung = ({ n: number; anteil: number; von: number; bis: number } | null)[];
export const schaetzung = (B: Ergebnis['bereiche'], bild: Klassenbild): Schaetzung => B.map(b => { const s = b.prozess ? bild.bereiche.find(x => x.nr === b.nr) : bild.leitideen.find(x => x.name === b.name); return s && s.n >= MIND ? { n: s.n, anteil: s.anteil, von: s.von, bis: s.bis } : null; });
/** Tabelle je Bereich aus den Zahlen beliebig vieler Personen */
export function uebersicht(B: Ergebnis['bereiche'], P: Personenzahlen[], S: Schaetzung): Leitungszeile[] {
  return B.map((b, i) => { const Q = P.map(z => z[i]).filter(z => z?.[0]).map(([n, r]) => 100 * r / n), genug = Q.length >= MIND, s = S[i]; return { ...b, kinder: genug ? Q.length : null, geloest: genug ? grob(Q.reduce((a, x) => a + x, 0) / Q.length) : null, stand: genug && s ? spanne(s.von, s.bis) : null }; });
}
/** Zahlen je Frage für die Fragenpflege: nur Summen, keine Person, keine Kennung, kein Datum. Damit prüft werkzeug/fragen.mjs, ob eine Frage zu leicht, zu schwer oder missverständlich ist.
 *  trennt: Lösen sie eher die, die auch sonst schwere Fragen schaffen? −1 bis 1. Jede Person bekommt passende Fragen, deshalb zählt nicht die Quote, sondern wie schwer die übrigen Fragen waren und ob sie gelangen. */
export function fragenpflege(E: Ergebnis[], fach: string): string {
  const wert = (p: Posten) => Number(/^d?(\d+)/.exec(p.v)?.[1] ?? 0) + .3 * (p.stufe - 2) + (p.urteil === 'richtig' ? .5 : -.5), G = E.filter(brauchbar), M = new Map<string, Fund[]>();
  G.forEach((e, wer) => e.posten.filter(p => !p.probe).forEach(p => { const k = `${p.v} ${p.fassung}`; M.set(k, [...M.get(k) ?? [], { p, wer }]); }));
  const trennt = (F: Fund[]) => { const P = F.filter(x => x.p.zaehlt).map(({ p, wer }) => { const R = G[wer].posten.filter(q => q !== p && q.zaehlt).map(wert); return [p.urteil === 'richtig' ? 1 : 0, R.reduce((a, b) => a + b, 0) / Math.max(1, R.length)]; }), n = P.length; if (n < 10) return null; const m = [0, 1].map(i => P.reduce((a, x) => a + x[i], 0) / n), s = (i: number, j: number) => P.reduce((a, x) => a + (x[i] - m[i]) * (x[j] - m[j]), 0), d = Math.sqrt(s(0, 0) * s(1, 1)); return d > 1e-9 ? Math.round(1000 * s(0, 1) / d) / 1000 : null; };
  return JSON.stringify({ art: 'blattwerk-fragenpflege', fassung: 1, fach, berichte: G.length, fragen: [...M].map(([k, F]) => { const z = zaehle(F); return { v: k.split(' ')[0], fassung: Number(k.split(' ')[1]), n: z.n - z.uebersprungen, richtig: z.richtig, teilweise: z.teilweise, falsch: z.falsch, uebersprungen: z.uebersprungen, fluechtig: F.filter(x => x.p.urteil === 'fluechtig').length, trennt: trennt(F) }; }).sort((a, b) => a.v.localeCompare(b.v, 'de', { numeric: true })) });
}
/** Die Klasse, die die meisten angegeben haben. Einzelne vertippen sich, deshalb gilt sie, solange die Lehrkraft keine festgelegt hat. Bei Gleichstand die höhere, 0 ohne Angabe. */
export function haeufigste(K: number[]): number { const M = new Map<number, number>(); for (const k of K) if (k) M.set(k, (M.get(k) ?? 0) + 1); return [...M].sort((a, b) => b[1] - a[1] || b[0] - a[0])[0]?.[0] ?? 0; }
