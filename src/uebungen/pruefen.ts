import { lies } from '../python/lesen';
import { schreibe } from '../python/schreiben';
import { fuehreAus, type Schritt } from '../python/ausfuehren';
import { PyFehler, type Anweisung } from '../python/baum';
import { GitterWelt, LeereWelt, TurtleWelt, gleichesBild, type Strecke, type Welt } from '../umgebung/welten';
import { oeffne, siegel, zahlWort } from './siegel'; import { fassungen, felderVon } from './rechnen';
import type { Punkte, Rechnen, Antwort, Ergebnis, Programm, Uebung } from './typen';

export const LUECKE = /\[\[([^\]]*)\]\]/g;
export const karte = (k: string) => k.replace(/^\n+|\s+$/g, '').split('\n').map(z => z.trimEnd());
export const neueWelt = (u: Pick<Programm, 'welt' | 'feld' | 'startpunkt' | 'karten'>, k = 0, ziel: Strecke[] = []): Welt => u.welt === 'turtle' ? new TurtleWelt(u.feld, ziel, u.startpunkt) : u.welt === 'gitter' ? new GitterWelt(karte(u.karten?.[k] ?? '>...\n....')) : new LeereWelt();

export function starte(text: string, welt: Welt, eingaben: string[] = [], maxSchritte = 100000) {
  const aus: string[] = [], e = [...eingaben], g = fuehreAus(lies(text), { befehle: welt.befehle, drucke: t => aus.push(t), maxSchritte }); let r: IteratorResult<Schritt, unknown> = g.next();
  while (!r.done) r = r.value.art === 'eingabe' ? g.next(e.shift() ?? '') : g.next();
  return aus.join('\n');
}
/** Ausgabe ohne Leerzeichen am Rand der Zeilen. */
export const glatt = (s: string) => s.split('\n').map(z => z.trim()).join('\n').trim();
export const zielbild = (u: Programm): Strecke[] => { if (u.zielbild) return u.zielbild; if (u.welt !== 'turtle' || !u.loesung || u.frei) return []; const w = neueWelt(u) as TurtleWelt; starte(u.loesung, w); return w.strecken; };
export const erwarteteAusgabe = (code: string) => starte(code, new LeereWelt());

function zaehle(p: Anweisung[], f: (a: Anweisung) => void) { for (const a of p) { f(a); if ('k' in a) zaehle(a.k, f); if (a.t === 'wenn') zaehle(a.s, f); } }
export const anzahl = (p: Anweisung[]) => { let n = 0; zaehle(p, a => { if (!['pass', 'import'].includes(a.t)) n++; }); return n; };
const WORT: Record<string, string> = { for: 'eine Zählschleife (for)', while: 'eine Schleife mit Bedingung (while)', if: 'eine Verzweigung (if)', def: 'eine eigene Funktion (def)' };
const ART: Record<string, string> = { for: 'fuer', while: 'solange', if: 'wenn', def: 'def' };

export function pruefeProgramm(u: Programm, code: string, streng = true): Ergebnis {
  const max = u.punkte ?? 3, nein = (meldung: string): Ergebnis => ({ punkte: 0, max, ok: false, meldung });
  let p: Anweisung[]; try { p = lies(code); } catch (e) { return nein(`Zeile ${(e as PyFehler).zeile}: ${(e as Error).message}`); }
  const arten = new Set<string>(); zaehle(p, a => arten.add(a.t)); const text = schreibe(p).text;
  if (!anzahl(p)) return nein('Hier steht noch kein Programm.');
  try {
    if (u.frei) { starte(code, neueWelt(u), u.eingaben?.[0]); }
    else if (u.welt === 'gitter') for (let i = 0; i < (u.karten?.length ?? 1); i++) { const w = neueWelt(u, i) as GitterWelt; try { starte(code, w); } catch (e) { if (e instanceof PyFehler) e.message = ((u.karten?.length ?? 1) > 1 ? `Feld ${i + 1}: ` : '') + e.message; throw e; } const o = w.offen(); if (o) return nein(((u.karten?.length ?? 1) > 1 ? `Feld ${i + 1}: ` : '') + o); }
    else if (u.welt === 'turtle') { const w = neueWelt(u) as TurtleWelt; starte(code, w); if (!gleichesBild(w.strecken, zielbild(u))) return nein('Die Zeichnung stimmt noch nicht mit der gelben Vorlage überein.'); }
    else for (const [i, e] of (u.eingaben ?? [[]]).entries()) {
      const ist = starte(code, new LeereWelt(), e), norm = glatt;
      if (u.pruef) { if (siegel(u.salz + 'e' + i, norm(ist)) !== u.pruef[i]?.[0]) return nein((e.length ? `Bei der Eingabe ${e.join(', ')} ` : 'Das Programm ') + `gibt es „${ist.replace(/\n/g, ' | ') || 'nichts'}“ aus. Das passt noch nicht zur Aufgabe.`); continue; }
      const soll = u.loesung ? starte(u.loesung, new LeereWelt(), e) : ist;
      if (norm(ist) !== norm(soll)) return nein((e.length ? `Bei der Eingabe ${e.join(', ')} ` : 'Das Programm ') + `gibt es „${ist.replace(/\n/g, ' | ') || 'nichts'}“ aus` + (streng ? `, erwartet wird „${soll.replace(/\n/g, ' | ')}“.` : '. Das passt noch nicht.'));
    }
  } catch (e) { if (e instanceof PyFehler) return nein((e.zeile ? `Zeile ${e.zeile}: ` : '') + e.message); throw e; }
  const halb = (meldung: string): Ergebnis => ({ punkte: Math.floor(max / 2), max, ok: false, meldung });
  for (const m of u.muss ?? []) if (!(ART[m] ? arten.has(ART[m]) : text.includes(m))) return halb(`Das Ergebnis stimmt. Benutze jetzt noch ${WORT[m] ?? `„${m}“`}.`);
  for (const m of u.verboten ?? []) if (ART[m] ? arten.has(ART[m]) : text.includes(m)) return halb(`Das Ergebnis stimmt. Versuche es jetzt ohne ${WORT[m]?.replace('eine ', '') ?? `„${m}“`}.`);
  if (u.max && anzahl(p) > u.max) return halb(`Das Ergebnis stimmt. Dein Programm hat ${anzahl(p)} Anweisungen, ${u.max} reichen.`);
  return { punkte: max, max, ok: true, meldung: u.frei ? 'Das Programm läuft ohne Fehler.' : 'Richtig!' };
}

export function punkteVon(u: Uebung): number {
  if (u.punkte !== undefined) return u.punkte;
  switch (u.typ) { case 'programm': return 3; case 'ausgabe': return 2; case 'auswahl': return Array.isArray(u.richtig) || (u as { mehrere?: boolean }).mehrere ? 2 : 1; case 'wahrfalsch': return u.aussagen.length; case 'luecken': return [...u.inhalt.matchAll(LUECKE)].length; case 'zuordnen': return u.paare.length; case 'reihenfolge': case 'offen': case 'punkte': return 2; case 'rechnen': return felderVon(u).length; case 'labor': return 0; default: return 1; }
}
/** Anführungszeichen zählen nicht. Apostrophe im Wort zählen, gleich in welcher Schreibweise: it's ist nicht its, my parents' room ist nicht my parents room. */
export const norm = (s: unknown, gross = false) => {
  let t = String(s ?? '').trim().replace(/\s+/g, ' ').replace(/(\p{L})['’‘´`](?=\p{L})/gu, '$1\uE000'); if (!/(^|\s)['‚‘]/.test(t)) t = t.replace(/s['’](?=[\s.,!?]|$)/g, 's\uE000');
  t = t.replace(/[„“”"'‚‘’]/g, '').replace(/\uE000/g, "'"); return gross ? t : t.toLowerCase();
};
export const alsZahl = (s: unknown) => { const t = String(s ?? '').trim().replace(/[\s\u202f]/g, '').replace('−', '-'), b = t.match(/^(-?\d+)\/([1-9]\d*)$/); if (b) return Number(b[1]) / Number(b[2]); return /^-?\d{1,3}(\.\d{3})+(,\d+)?$/.test(t) ? Number(t.replace(/\./g, '').replace(',', '.')) : /^-?\d+([.,]\d+)?$/.test(t) ? Number(t.replace(',', '.')) : NaN; };

/** Zeichen, das für die Antwort eines Felds versiegelt wird. Reihenfolge = Felder der Übung. */
export function worte(u: Uebung, a: Antwort): string[] {
  const t = (i: number) => (a as string[] | null)?.[i];
  switch (u.typ) {
    case 'auswahl': return [((a ?? []) as number[]).slice().sort((x, y) => x - y).join(',')];
    case 'wahrfalsch': return u.aussagen.map((_, i) => String((a as (boolean | null)[] | null)?.[i]));
    case 'luecken': return [...u.inhalt.matchAll(LUECKE)].map((_, i) => norm(t(i)));
    case 'eingabe': return [norm(a, true), norm(a), zahlWort(alsZahl(a), u.toleranz)];
    case 'zuordnen': return u.paare.map((_, i) => t(i) ?? '');
    case 'reihenfolge': return [((a ?? []) as string[]).join('\n')];
    case 'punkte': return [punkteWort(u, a)];
    default: return [];
  }
}
/** Antworten stehen als 'x|y'. Gerade: Steigung und Achsenabschnitt, egal welche zwei Punkte. */
export function punkteWort(u: Punkte, a: Antwort): string {
  const p = ((a ?? []) as string[]).map(s => s.split('|').map(Number)), r = (x: number) => String(Math.round(x * 1e4) / 1e4 || 0);
  if (u.art === 'gerade' || u.gerade) { if (p.length !== 2 || p[0][0] === p[1][0]) return ''; const m = (p[1][1] - p[0][1]) / (p[1][0] - p[0][0]); return `${r(m)};${r(p[0][1] - m * p[0][0])}`; }
  return p.map(q => q.map(r).join('|')).sort().join(' ');
}
/** Antwort bei rechnen: [Nummer der Fassung, Wert 1, Wert 2 …] */
function pruefeRechnen(u: Rechnen, a: Antwort): boolean[] {
  const w = (a ?? []) as string[], n = Number(w[0] ?? 0) || 0, f = felderVon(u);
  if (u.varianten?.[n]?.p) return f.map((x, i) => u.varianten![n].p![i].includes(siegel(`${u.salz}v${n}f${i}`, zahlWort(alsZahl(w[i + 1]), x.toleranz ?? .005))));
  const l = fassungen(u)[n]?.l ?? []; return f.map((x, i) => Math.abs(alsZahl(w[i + 1]) - l[i]) <= (x.toleranz ?? .005) + 1e-9);
}
/** Prüft eine Antwort; braucht die Fassung mit Lösungen. */
export function pruefe(u: Uebung, a: Antwort): Ergebnis {
  const max = punkteVon(u), erg = (einzeln: boolean[], meldung = ''): Ergebnis => { const g = einzeln.filter(Boolean).length, ok = g === einzeln.length; return { punkte: Math.round(2 * max * g / Math.max(1, einzeln.length)) / 2, max, ok, einzeln, meldung: meldung || (ok ? 'Richtig!' : einzeln.length === 1 ? 'Das stimmt noch nicht.' : `${g} von ${einzeln.length} richtig.`) }; };
  if (u.pruef && u.typ !== 'programm') {
    const w = worte(u, a), gut = u.typ === 'eingabe' ? [w.some(x => x !== '' && u.pruef![0].includes(siegel(u.salz + 'f0', x)))] : w.map((x, i) => u.pruef![i].includes(siegel(`${u.salz}f${i}`, x)));
    const e = erg(gut), g = w.map((x, i) => gut[i] && u.geheim?.[i] ? oeffne(`${u.salz}g${i}${x}`, u.geheim[i]) : ''); if (u.typ === 'auswahl' && (u as { mehrere?: boolean }).mehrere && !e.ok) e.meldung = 'Noch nicht ganz. Es können mehrere Antworten stimmen.'; return { ...e, gruende: g };
  }
  switch (u.typ) {
    case 'rechnen': return erg(pruefeRechnen(u, a));
    case 'punkte': return erg([punkteWort(u, a) !== '' && punkteWort(u, a) === (u.gerade ? `${u.gerade.map(x => Math.round(x * 1e4) / 1e4 || 0).join(';')}` : punkteWort({ ...u, art: 'punkte' }, (u.loesung ?? []).map(p => p.join('|'))))]);
    case 'programm': return { ...pruefeProgramm(u, String(a ?? ''), true), max };
    case 'ausgabe': return erg([norm(String(a ?? '').split('\n').map(z => z.trim()).join('|'), true).replace(/\|+$/, '') === norm(erwarteteAusgabe(u.code).split('\n').map(z => z.trim()).join('|'), true)]);
    case 'auswahl': { const r = [u.richtig ?? []].flat(), w = (Array.isArray(a) ? a : []) as number[]; if (!Array.isArray(u.richtig)) return erg([w.length === 1 && w[0] === r[0]]); const e = u.optionen.map((_, i) => r.includes(i) === w.includes(i)); return { ...erg(e), punkte: e.every(Boolean) ? max : e.filter(Boolean).length === e.length - 1 && w.length ? max / 2 : 0, meldung: e.every(Boolean) ? 'Richtig!' : 'Noch nicht ganz. Es können mehrere Antworten stimmen.' }; }
    case 'wahrfalsch': return erg(u.aussagen.map((x, i) => (a as (boolean | null)[] | null)?.[i] === x.w), '');
    case 'luecken': return erg([...u.inhalt.matchAll(LUECKE)].map((m, i) => m[1].split('/').some(x => norm(x) === norm((a as string[] | null)?.[i]))));
    case 'eingabe': { const L = [u.loesung ?? []].flat(), ok = L.some(l => typeof l === 'number' ? Math.abs(alsZahl(a) - l) <= (u.toleranz ?? 1e-9) : norm(l, u.gross) === norm(a, u.gross)), ohne = (x: unknown) => norm(x, u.gross).replace(/'/g, ''); return erg([ok], !ok && ohne(a) && L.some(l => typeof l === 'string' && ohne(l) === ohne(a)) ? 'Fast! Achte auf den Apostroph.' : ''); }
    case 'zuordnen': return erg(u.paare.map((p, i) => (a as string[] | null)?.[i] === p[1]));
    case 'reihenfolge': { const w = (a ?? []) as string[]; return erg([u.zeilen.every((z, i) => w[i] === z)]); }
    case 'offen': return { punkte: 0, max, ok: false, offen: true, meldung: '' };
    case 'labor': return { punkte: 0, max: 0, ok: true, meldung: '' };
  }
}
