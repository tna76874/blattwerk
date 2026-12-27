import { kurz as kurzeStufe } from './stufe'; import { speicher } from '../dom'; import type { Naechste, Signale } from '../lernmodell/kern'; import type { Vorlage } from '../ueben/ziehen'; import { karte } from './stapel'; import { sprache } from '../lernmodell/sprachen'; import { antwortAus, frageVon, zeilen } from './antworten';
export { kurz } from './antworten';
/** Aufgabenverlauf: welche Aufgabe, welche Antwort, wie lange. Er liegt als lesbare Tabelle im PDF, damit man die Ergebnisse nachrechnen und weitergeben kann. Ohne Namen, Datum und Uhrzeit. */
export const SPALTEN = ['nr', 'tag', 'aufgabe', 'fassung', 'zufallszahl', 'stufe', 'phase', 'grund', 'ergebnis', 'antwort', 'ms', 'ms_erste', 'tasten', 'geloescht', 'wechsel', 'ms_weg', 'modell', 'umweg', 'kehren', 'besucht', 'zurueck', 'ruhe', 'daneben', 'gleich', 'sprache'] as const;
export type Zeile = Record<typeof SPALTEN[number], string>;
const ANFANG = '#BLATTVERLAUF1', ENDE = '#ENDE', MAX = 5000;
interface Lager { /** Tag der ersten Aufgabe */ t0: number; /** Zahl aller Aufgaben, auch der nicht mehr gespeicherten */ n: number; z: string[] }
let ORT = 'los-verlauf', da: Lager | null = null; // bleibt auch erhalten, wenn der Browser nichts speichern darf
const lager = () => da ??= speicher.lies<Lager>(ORT, { t0: 0, n: 0, z: [] });
export function merke(tag: number, n: Naechste, v: Vorlage, anteil: number, antwort: string, s: Signale, modell: string, sprache = 0) {
  const l = lager(); if (!l.n) l.t0 = tag; l.n++; const r = (x: number) => Math.max(0, Math.round(x)) || 0;
  l.z.push([l.n, tag - l.t0, n.v, n.summe.toString(16), n.saat, v.s, n.phase, n.grund, r(anteil * 100), antwort, r(s.ms), r(s.erste), s.tasten, s.geloescht, s.wechsel, r(s.weg), modell, ...[s.umweg, s.kehren, s.besucht, s.zurueck, s.ruhe, s.daneben, s.gleich].map(x => r(x ?? 0)), sprache].join(';')); if (l.z.length > MAX) l.z.splice(0, l.z.length - MAX); speicher.setze(ORT, l);
}
/** Freies Üben und Klassentest führen getrennte Verläufe. */
export const waehle = (ort: string) => { ORT = ort; da = null; };
export const leere = () => { da = null; speicher.weg(ORT); };
/** Die Tabelle, wie sie als Anlage im PDF steht. Nur ASCII, damit sie in jedem Programm lesbar ist. */
export const tabelle = () => { const l = lager(); return l.z.length ? [ANFANG, SPALTEN.join(';'), ...l.z.map(z => z + ';'.repeat(Math.max(0, SPALTEN.length - z.split(';').length)) /* Zeilen aus einer älteren Fassung */).map(z => z.replace(/−/g, '-').replace(/[^\x20-\x7e]/g, '?')), ENDE].join('\n') + '\n' : ''; };
/** Tabelle in einem Text finden, null: keine oder abgeschnitten */
export function finde(s: string): string | null { const a = s.indexOf(ANFANG + '\n'), e = s.indexOf('\n' + ENDE, a); return a < 0 || e < 0 ? null : s.slice(a, e + ENDE.length + 2); }
export function lies(t: string): Zeile[] { const [, k, ...Z] = t.trim().split('\n'); if (!k) return []; const K = k.split(';'); return Z.filter(z => z[0] !== '#').map(z => z.split(';')).filter(z => z.length === K.length).map(z => Object.fromEntries(K.map((n, i) => [n, z[i]])) as Zeile); }
/** Aufgabentext, richtige und gegebene Antwort in Worten. Alles entsteht neu aus Kennung und Zufallszahl. */
export async function inWorten(z: Zeile, fach = 'mathe'): Promise<{ titel: string; frage: string; richtig: string; gegeben: string }> {
  const leer = { titel: '', frage: 'nicht mehr nachzubilden, die Aufgabe wurde geändert', richtig: '', gegeben: '' };
  try {
    const k = await karte({ v: z.aufgabe, saat: Number(z.zufallszahl), summe: parseInt(z.fassung, 16), phase: 'ueben', grund: 5 }, fach); if (!k.passt) return leer; const { u, v, folge } = k.g, a = antwortAus(z.antwort, k.g), Z = zeilen(k.g, a), teil = (t?: string) => t && u.typ !== 'reihenfolge' ? t + ': ' : '';
    if (u.typ === 'wahrfalsch') return { titel: v.t, frage: frageVon(u) + ' ' + u.aussagen.map((x, i) => `(${folge?.[i] ?? i}) ${x.a}`).join(' '), richtig: u.aussagen.map((x, i) => `${folge?.[i] ?? i}${x.w ? 'w' : 'f'}`).join(' '), gegeben: a === null ? 'Weiß ich nicht' : z.antwort };
    return { titel: v.t, frage: frageVon(u), richtig: Z.map(x => teil(x.teil) + x.richtig).join(' | '), gegeben: a === null ? 'Weiß ich nicht' : a === undefined ? z.antwort : Z.map(x => teil(x.teil) + (x.gegeben ?? '')).join(' | ') };
  } catch { return leer; }
}
const feld = (x: unknown) => { const s = String(x).replace(/!\[([^\]]*)\]\(skizze:\S*\)/g, '[$1]').replace(/\s+/g, ' ').trim(); return `"${(/^[=+@\t-]/.test(s) && !/^-?[\d.,]+$/.test(s) ? "'" + s : s).replace(/"/g, '""')}"`; };
/** Verläufe vieler Berichte als eine Tabelle. Die Berichte werden gemischt und neu durchnummeriert. */
export async function sammelCsv(V: string[], fach = 'mathe'): Promise<string> {
  const M = [...V]; for (let i = M.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1));[M[i], M[j]] = [M[j], M[i]]; }
  const kopf = ['Bericht', 'Nr', 'Tag', 'Aufgabe', 'Fassung', 'Zufallszahl', 'Klasse', 'Titel', 'Stufe', 'Phase', 'Grund', 'Aufgabentext', 'Richtige Antwort', 'Gegebene Antwort', 'Ergebnis in %', 'Sekunden', 'Sekunden bis zur ersten Eingabe', 'Tasten', 'Gelöscht', 'Geändert', 'Sekunden in anderem Tab', 'Modell', 'Mausweg (Zehntel der Luftlinie)', 'Kehrtwendungen', 'Angesehene Antworten', 'Zurück zu einer Antwort', 'Längste Ruhe in Sekunden', 'Klicks ins Leere', 'Dieselbe Stelle in Folge', 'Sprache'], GRUND: Record<string, string> = { 1: 'kennenlernen', 2: 'Grundlage', 3: 'Fehlermuster', 4: 'auffrischen', 5: 'weiter', 6: 'neues Thema', 7: 'knobeln' }, sek = (x: string) => (Number(x) / 1000).toFixed(1).replace('.', ','), aus = [kopf.map(feld).join(';')];
  for (const [i, t] of M.entries()) for (const z of lies(t)) { const w = await inWorten(z, fach); aus.push([i + 1, z.nr, z.tag, z.aufgabe, z.fassung, z.zufallszahl, kurzeStufe(z.aufgabe.split(':')[0].replace('d', '')), w.titel, z.stufe, z.phase === 'einstieg' ? 'Einstieg' : 'Üben', GRUND[z.grund] ?? z.grund, w.frage, w.richtig, w.gegeben, z.ergebnis, sek(z.ms), sek(z.ms_erste), z.tasten, z.geloescht, z.wechsel, sek(z.ms_weg), z.modell, z.umweg ?? '', z.kehren ?? '', z.besucht ?? '', z.zurueck ?? '', z.ruhe ? sek(z.ruhe) : '', z.daneben ?? '', z.gleich ?? '', Number(z.sprache) ? sprache(Number(z.sprache))?.deutsch ?? z.sprache : 'Deutsch'].map(feld).join(';')); }
  return '\ufeff' + aus.join('\r\n');
}
