/** Ordnet das Material so, wie man es im Unterricht sucht: eine Nummer, eine Zeile, alles dran. Ohne Bildschirm, damit es sich prüfen lässt. */
import type { Datei } from './blaetter'; import { FAECHER, nummer } from '../faecher'; import type { Ziel } from '../suchen';
export type Regal = 'fach' | 'querbeet' | 'luanti' | 'praktikum';
/** Querbeet heißt am Server vielleicht anders, seine Nummern beginnen immer mit FG. */
export const regalVon = (d: Pick<Datei, 'einheit'>): Regal => /\bFG\d+\b/.test(d.einheit) ? 'querbeet' : /^Luanti:/.test(d.einheit) ? 'luanti' : d.einheit === 'Praktikum' ? 'praktikum' : 'fach';
export interface Ort2 { fach: string; klasse: string }
/** Ein Blatt mit seiner Lösung. kurz: „Basis“, wenn sich die Blätter einer Nummer nur darin unterscheiden, sonst der ganze Titel. */
export interface Teil { blatt: string; kurz: string; titel: string; dateien: Datei[] }
export interface Reihe { /** ohne a und b: „2.3“, „FG46“ */ nr: string; titel: string; teile: Teil[] }
export interface Einheit { regal: Regal; /** wie am Server, zum Beispiel „2 Lineare Gleichungen“ */ name: string; /** für Menschen */ titel: string; /** „FG46“, „LU2“, „praktikum“, sonst die Nummer der Einheit */ nr: string; orte: Ort2[]; reihen: Reihe[]; /** Übersicht, Verlauf, Einstiege, Codes … */ dazu: Datei[]; alle: Datei[] }
const stamm = (b: string) => b.replace(/[a-z]$/, ''), teile = (t: string) => t.match(/^(.*) – ([^–]+)$/);
/** Sammelband und Übersicht von Querbeet liegen bei jeder Einheit, gehören aber zu allen. */
export const istBand = (d: Datei) => regalVon(d) === 'querbeet' && !d.blatt && !/\bFG\d+\b/.test(d.titel);
function reihen(D: Datei[]): Reihe[] {
  const m = new Map<string, Map<string, Datei[]>>(); for (const d of D) if (d.blatt) { const k = stamm(d.blatt), b = m.get(k) ?? new Map<string, Datei[]>(); b.set(d.blatt, [...b.get(d.blatt) ?? [], d]); m.set(k, b); }
  return [...m].map(([nr, B]) => {
    const T = [...B].map(([blatt, dateien]) => ({ blatt, titel: dateien[0].titel, dateien: dateien.sort((a, b) => Number(a.art === 'loesung') - Number(b.art === 'loesung')) })), v = T.map(t => teile(t.titel)), gleich = v.every(x => x && x[1] === v[0]![1]);
    return { nr, titel: gleich ? v[0]![1] : T.length === 1 ? T[0].titel : '', teile: T.map((t, i) => ({ ...t, kurz: gleich ? v[i]![2] : T.length === 1 ? '' : t.titel })) };
  });
}
/** Einheiten in der Reihenfolge des Servers. Was für mehrere Fächer bei jedem liegt, steht hier einmal und nennt alle Fächer. */
export function einheiten(D: Datei[]): Einheit[] {
  const m = new Map<string, Datei[]>(); for (const d of D) if (d.einheit) { const r = regalVon(d), k = r === 'querbeet' ? d.einheit : `${d.fach}|${d.klasse}|${d.einheit}`, l = m.get(k); if (l) l.push(d); else m.set(k, [d]); }
  return [...m.values()].map(l => {
    const a = l[0], regal = regalVon(a), orte = [...new Map(l.map(d => [d.fach + d.klasse, { fach: d.fach, klasse: d.klasse }])).values()], eigen = l.filter(d => d.fach === a.fach && d.klasse === a.klasse && !istBand(d)), R = reihen(eigen);
    const nr = regal === 'querbeet' ? a.einheit.match(/\bFG\d+\b/)![0] : regal === 'luanti' ? R[0]?.nr ?? '' : regal === 'praktikum' ? 'praktikum' : a.einheit.match(/^\d+/)?.[0] ?? '', name = regal === 'querbeet' ? a.einheit.split(nr)[1].trim() : a.einheit.replace(/^(\d+|Luanti:) /, '');
    if (regal === 'luanti') R.forEach(r => r.teile.forEach(t => { t.kurz = t.titel.replace(name + ': ', ''); }));
    return { regal, name: a.einheit, titel: name || (R[0]?.teile.map(t => t.titel).slice(0, 2).join(' · ') ?? '') || nr, nr, orte, reihen: R, dazu: eigen.filter(d => !d.blatt), alle: eigen };
  });
}
export const fachVon = (name: string) => FAECHER.find(f => name.startsWith(f.name));
/** Kurzer Name wie auf der Website: „Mathe“ statt „Mathematik“. */
export const fachName = (name: string) => fachVon(name)?.name ?? name;
/** Die Nummer, wie sie auf dem Blatt steht: „M7-2.3“, „FG46“. */
export const volleNummer = (e: Einheit, nr: string) => { const f = fachVon(e.orte[0].fach); return e.regal !== 'fach' || !f ? nr : nummer({ fach: f.id, klasse: e.orte[0].klasse, nr }); };
export interface Treffer { e: Einheit; /** fehlt, wenn die ganze Einheit gemeint ist */ r?: Reihe }
export const trefferliste = (E: Einheit[]): Treffer[] => E.flatMap(e => [...(e.regal === 'fach' ? [{ e }] : []), ...e.reihen.map(r => ({ e, r }))]);
export const zielVon = ({ e, r }: Treffer): Ziel => ({ nummer: r ? volleNummer(e, r.nr) : '', titel: r ? [e.regal === 'fach' ? '' : e.titel, r.titel, ...r.teile.map(t => t.kurz)].join(' ') : e.titel, rest: [r && e.regal === 'fach' ? e.titel : '', e.name, e.regal, ...e.orte.flatMap(o => [o.fach, fachName(o.fach)])].join(' '), klassen: [...new Set(e.orte.map(o => o.klasse))] });
