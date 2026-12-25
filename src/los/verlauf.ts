import { speicher } from '../dom'; import { fassungen, felderVon } from '../uebungen/rechnen'; import type { Antwort, Uebung } from '../uebungen/typen'; import type { Naechste, Signale } from '../lernmodell/kern'; import type { Vorlage } from '../ueben/ziehen'; import { karte } from './stapel';
/** Aufgabenverlauf: welche Aufgabe, welche Antwort, wie lange. Er liegt als lesbare Tabelle im PDF, damit man die Ergebnisse nachrechnen und weitergeben kann. Ohne Namen, Datum und Uhrzeit. */
export const SPALTEN = ['nr', 'tag', 'aufgabe', 'fassung', 'zufallszahl', 'stufe', 'phase', 'grund', 'ergebnis', 'antwort', 'ms', 'ms_erste', 'tasten', 'geloescht', 'wechsel', 'ms_weg', 'modell'] as const;
export type Zeile = Record<typeof SPALTEN[number], string>;
const ANFANG = '#BLATTVERLAUF1', ENDE = '#ENDE', MAX = 5000;
interface Lager { /** Tag der ersten Aufgabe */ t0: number; /** Zahl aller Aufgaben, auch der nicht mehr gespeicherten */ n: number; z: string[] }
let ORT = 'los-verlauf', da: Lager | null = null; // bleibt auch erhalten, wenn der Browser nichts speichern darf
const lager = () => da ??= speicher.lies<Lager>(ORT, { t0: 0, n: 0, z: [] });
/** Getippte Texte ohne Buchstaben, damit kein Name hineingerät. Bei allen anderen Aufgaben stehen Platznummern. */
const nurZahl = (s: unknown) => String(s ?? '').replace(/[^\d.,:/+*^()= x−-]/g, '?').slice(0, 24);
/** Antwort zum Ablegen: r richtig, w „Weiß ich nicht“, sonst Plätze der Vorlage oder getippte Zahlen */
export function kurz(u: Uebung, a: Antwort, folge?: number[]): string {
  if (a === null) return 'w'; if (u.typ === 'auswahl' && Array.isArray(a)) return (a as number[]).map(i => folge?.[i] ?? i).join(' ');
  if (u.typ === 'wahrfalsch' && Array.isArray(a)) return a.map((x, i) => `${folge?.[i] ?? i}${x === null ? '?' : x ? 'w' : 'f'}`).join(' '); if (u.typ === 'rechnen' && Array.isArray(a)) return a.slice(1).map(nurZahl).join(' | ');
  return Array.isArray(a) ? a.map(x => typeof x === 'number' ? x : nurZahl(x)).join(' ') : nurZahl(a);
}
export function merke(tag: number, n: Naechste, v: Vorlage, anteil: number, antwort: string, s: Signale, modell: string) {
  const l = lager(); if (!l.n) l.t0 = tag; l.n++; const r = (x: number) => Math.max(0, Math.round(x)) || 0;
  l.z.push([l.n, tag - l.t0, n.v, n.summe.toString(16), n.saat, v.s, n.phase, n.grund, r(anteil * 100), antwort, r(s.ms), r(s.erste), s.tasten, s.geloescht, s.wechsel, r(s.weg), modell].join(';')); if (l.z.length > MAX) l.z.splice(0, l.z.length - MAX); speicher.setze(ORT, l);
}
/** Freies Üben und Klassentest führen getrennte Verläufe. */
export const waehle = (ort: string) => { ORT = ort; da = null; };
export const leere = () => { da = null; speicher.weg(ORT); };
/** Die Tabelle, wie sie als Anlage im PDF steht. Nur ASCII, damit sie in jedem Programm lesbar ist. */
export const tabelle = () => { const l = lager(); return l.z.length ? [ANFANG, SPALTEN.join(';'), ...l.z.map(z => z.replace(/−/g, '-').replace(/[^\x20-\x7e]/g, '?')), ENDE].join('\n') + '\n' : ''; };
/** Tabelle in einem Text finden, null: keine oder abgeschnitten */
export function finde(s: string): string | null { const a = s.indexOf(ANFANG + '\n'), e = s.indexOf('\n' + ENDE, a); return a < 0 || e < 0 ? null : s.slice(a, e + ENDE.length + 2); }
export function lies(t: string): Zeile[] { const [, k, ...Z] = t.trim().split('\n'); if (!k) return []; const K = k.split(';'); return Z.filter(z => z[0] !== '#').map(z => z.split(';')).filter(z => z.length === K.length).map(z => Object.fromEntries(K.map((n, i) => [n, z[i]])) as Zeile); }
/** Aufgabentext, richtige und gegebene Antwort in Worten. Alles entsteht neu aus Kennung und Zufallszahl. */
export async function inWorten(z: Zeile, fach = 'mathe'): Promise<{ titel: string; frage: string; richtig: string; gegeben: string }> {
  const leer = { titel: '', frage: 'nicht mehr nachzubilden, die Aufgabe wurde geändert', richtig: '', gegeben: '' };
  try {
    const k = await karte({ v: z.aufgabe, saat: Number(z.zufallszahl), summe: parseInt(z.fassung, 16), phase: 'ueben', grund: 5 }, fach); if (!k.passt) return leer; const { u, v, folge } = k.g, weiss = z.antwort === 'w', aus = { titel: v.t, frage: u.text ?? '', richtig: '', gegeben: weiss ? 'Weiß ich nicht' : z.antwort };
    if (u.typ === 'auswahl') { const o = (p: string) => { const i = folge ? folge.indexOf(Number(p)) : Number(p); return u.optionen[i] ?? ''; }; aus.richtig = [u.richtig ?? []].flat().map(i => u.optionen[i]).join(' | '); if (!weiss) aus.gegeben = z.antwort.split(' ').map(o).join(' | '); }
    else if (u.typ === 'rechnen') { const f = fassungen(u)[0]; aus.frage = f.t; aus.richtig = f.l.map((x, i) => `${String(Math.round(x * 1e4) / 1e4).replace('.', ',')} ${felderVon(u)[i]?.einheit ?? ''}`.trim()).join(' | '); }
    else if (u.typ === 'wahrfalsch') { aus.frage += ' ' + u.aussagen.map((x, i) => `(${folge?.[i] ?? i}) ${x.a}`).join(' '); aus.richtig = u.aussagen.map((x, i) => `${folge?.[i] ?? i}${x.w ? 'w' : 'f'}`).join(' '); }
    return aus;
  } catch { return leer; }
}
const feld = (x: unknown) => { const s = String(x).replace(/\s+/g, ' ').trim(); return `"${(/^[=+@\t-]/.test(s) && !/^-?[\d.,]+$/.test(s) ? "'" + s : s).replace(/"/g, '""')}"`; };
/** Verläufe vieler Berichte als eine Tabelle. Die Berichte werden gemischt und neu durchnummeriert. */
export async function sammelCsv(V: string[], fach = 'mathe'): Promise<string> {
  const M = [...V]; for (let i = M.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1));[M[i], M[j]] = [M[j], M[i]]; }
  const kopf = ['Bericht', 'Nr', 'Tag', 'Aufgabe', 'Fassung', 'Zufallszahl', 'Klasse', 'Titel', 'Stufe', 'Phase', 'Grund', 'Aufgabentext', 'Richtige Antwort', 'Gegebene Antwort', 'Ergebnis in %', 'Sekunden', 'Sekunden bis zur ersten Eingabe', 'Tasten', 'Gelöscht', 'Geändert', 'Sekunden in anderem Tab', 'Modell'], GRUND: Record<string, string> = { 1: 'kennenlernen', 2: 'Grundlage', 3: 'Fehlermuster', 4: 'auffrischen', 5: 'weiter', 6: 'neues Thema', 7: 'knobeln' }, sek = (x: string) => (Number(x) / 1000).toFixed(1).replace('.', ','), aus = [kopf.map(feld).join(';')];
  for (const [i, t] of M.entries()) for (const z of lies(t)) { const w = await inWorten(z, fach); aus.push([i + 1, z.nr, z.tag, z.aufgabe, z.fassung, z.zufallszahl, z.aufgabe.split(':')[0].replace('d', ''), w.titel, z.stufe, z.phase === 'einstieg' ? 'Einstieg' : 'Üben', GRUND[z.grund] ?? z.grund, w.frage, w.richtig, w.gegeben, z.ergebnis, sek(z.ms), sek(z.ms_erste), z.tasten, z.geloescht, z.wechsel, sek(z.ms_weg), z.modell].map(feld).join(';')); }
  return '\ufeff' + aus.join('\r\n');
}
