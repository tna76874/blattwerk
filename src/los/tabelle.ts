import { FAECHER } from '../faecher'; import { hinweisText, URTEILE } from './rueckmeldung'; import type { Ergebnis } from './einzel'; import { sprache } from '../lernmodell/sprachen';
/** Was beim Antworten zu beobachten war. Nur Umstände, kein Urteil über die Person. */
export const umstaende = (w = 0) => [w & 1 ? 'unsicher' : '', w & 2 ? 'lange keine Regung' : '', w & 4 ? 'wohl wahllos geklickt' : ''].filter(Boolean).join(', ');
/** Jede Frage eines oder vieler Berichte als Zeile: Aufgabe, Antwort, Einordnung und Rückmeldung. Mit Aufgabe, Fassung und Zufallszahl lässt sich jede Frage genau so wieder erzeugen. */
const feld = (x: unknown) => { const s = String(x ?? '').replace(/!\[([^\]]*)\]\(skizze:\S*\)/g, '[Bild: $1]').replace(/\s+/g, ' ').trim(); return `"${(/^[=+@\t-]/.test(s) && !/^-?[\d.,]+$/.test(s) ? "'" + s : s).replace(/"/g, '""')}"`; };
export const KOPF = ['Bericht-ID', 'Stand (Uhrzeit des Codes)', 'Fach', 'Frage Nr.', 'Aufgabe', 'Fassung', 'Zufallszahl', 'Titel', 'Schwierigkeit', 'Fragetext', 'Gegebene Antwort', 'Richtige Antwort', 'Einordnung', 'Zählt mit', 'Kompetenzen', 'Kompetenzbereiche', 'Fehlertyp', 'Rückmeldung', 'Lesemenge (Zeichen)', 'Leitperspektive', 'Gezeigte Sprache', 'Beobachtung'];
const STUFE = ['', 'leicht', 'mittel', 'schwer'];
export function frageTabelle(E: Ergebnis[], fach: string): string {
  const name = FAECHER.find(f => f.id === fach)?.name ?? fach, aus = [KOPF.map(feld).join(';')];
  for (const e of E) for (const p of e.posten) { const teil = (t?: string) => t ? t + ': ' : '', leer = p.urteil === 'uebersprungen' ? 'Weiß ich nicht' : 'nicht übertragen';
    aus.push([e.nummer, e.sitzung ? new Date(e.sitzung.zeit * 60000).toISOString().slice(0, 16).replace('T', ' ') + ' UTC' : '', name, p.nr, p.v, p.fassung.toString(16), p.saat ?? '', p.titel, STUFE[p.stufe] ?? '', p.frage ?? 'nicht mehr nachzubilden', p.unbekannt || p.urteil === 'uebersprungen' ? leer : p.zeilen.map(z => teil(z.teil) + (z.gegeben ?? 'keine')).join(' | '), p.zeilen.map(z => teil(z.teil) + z.richtig).join(' | '), URTEILE[p.urteil].name, p.probe ? 'nein, Lesecheck' : p.zaehlt ? 'ja' : 'nein', p.komp.join(', '), p.bereiche.map(i => { const b = e.bereiche[i]; return b ? `${b.nr} ${b.name}`.trim() : ''; }).join(', '), p.fehler?.name ?? '', hinweisText(p).join(' '), p.zeichen ?? '', p.leit ?? '', p.sprache ? sprache(p.sprache)?.deutsch ?? p.sprache : 'Deutsch', umstaende(p.wie)].map(feld).join(';')); }
  return '\ufeff' + aus.join('\r\n');
}
