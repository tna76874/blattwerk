/** Gemeinsame Dateiablage von Python-Notizbuch und Terminal. Liegt im Browser (IndexedDB), nichts wird hochgeladen.
 *  Pfade sind relativ zum Arbeitsordner; Ordner enden mit „/“ und haben keinen Inhalt. */
import { eigen } from '../dom';
export type Inhalt = Uint8Array<ArrayBuffer>; export type Stand = Map<string, Inhalt>;
export interface Aenderung { setze: [string, Inhalt][]; weg: string[] }
export const WURZEL = '/arbeit', GRENZE = 5_000_000, PAKET = 40_000_000, GESAMT = 100_000_000;
/** Dateien, die git nach ihrem Inhalt benennt: Sie ändern sich nie, und die Pakete dürfen größer sein. */
const gitDatei = (p: string) => /(^|\/)\.git\/objects\//.test(p), grenze = (p: string) => gitDatei(p) ? PAKET : GRENZE;
export const gleich = (a?: Uint8Array, b?: Uint8Array) => a === b || (!!a && !!b && a.length === b.length && a.every((x, i) => x === b[i]));
/** Was muss man tun, damit aus alt neu wird? */
export function unterschied(alt: Stand, neu: Stand): Aenderung { return { setze: [...neu].filter(([p, i]) => !alt.has(p) || (gitDatei(p) ? alt.get(p)!.length !== i.length : !gleich(alt.get(p), i))), weg: [...alt.keys()].filter(p => !neu.has(p)) }; }
export function wende(s: Stand, a: Aenderung): Stand { a.weg.forEach(p => s.delete(p)); a.setze.forEach(([p, i]) => s.set(p, i)); return s; }
/** Macht aus einem Namen einen sicheren Pfad im Arbeitsordner; '' heißt ungültig. */
export function pfad(name: string): string { const t = name.normalize('NFC').replace(/\\/g, '/').split('/').map(x => x.trim()).filter(x => x && x !== '.'); return t.some(x => x === '..' || /[\0-\x1f]/.test(x)) ? '' : t.join('/'); }
export const alsText = (i: Uint8Array): string | null => { if (i.includes(0)) return null; try { return new TextDecoder('utf-8', { fatal: true }).decode(i); } catch { return null; } };
export const alsBytes = (t: string): Inhalt => new TextEncoder().encode(t) as Inhalt;
export const groesse = (n: number) => n < 1000 ? `${n} Byte` : n < 1e6 ? `${(n / 1000).toFixed(n < 1e4 ? 1 : 0).replace('.', ',')} kB` : `${(n / 1e6).toFixed(1).replace('.', ',')} MB`;

const oeffneDb = () => new Promise<IDBDatabase>((ja, nein) => { const r = indexedDB.open('blattwerk-ablage', 1); r.onupgradeneeded = () => { r.result.createObjectStore('dateien'); }; r.onsuccess = () => ja(r.result); r.onerror = () => nein(r.error); });
export class Ablage {
  dateien: Stand = new Map(); fehler = ''; private hoerer = new Set<() => void>(); private db: Promise<IDBDatabase> | null = null; bereit: Promise<void>;
  /** Meldet geänderte Pfade, damit der Treffpunkt sie sichern kann. */
  geaendert: (p: string[]) => void = () => 0;
  /** An- und Abmelden im Treffpunkt: eigene Dateien nur im Arbeitsspeicher oder wieder die dieses Browsers. */
  wechsle(dauerhaft: boolean) { this.dateien.clear(); this.fehler = ''; this.db = null; this.bereit = dauerhaft ? this.lade() : Promise.resolve(); this.melde(); return this.bereit; }
  constructor(dauerhaft = true) { this.bereit = dauerhaft ? this.lade() : Promise.resolve(); }
  private async lade() {
    try { this.db = oeffneDb(); const s = (await this.db).transaction('dateien').objectStore('dateien'), k = s.getAllKeys(), w = s.getAll(); await new Promise<void>((ja, nein) => { s.transaction.oncomplete = () => ja(); s.transaction.onerror = () => nein(s.transaction.error); }); k.result.forEach((p, i) => { if (!this.dateien.has(String(p))) this.dateien.set(String(p), w.result[i] as Inhalt); }); } catch { this.db = null; this.fehler = 'Dieser Browser merkt sich die Dateien nur, solange die Seite offen ist.'; }
    this.melde();
  }
  hoere(f: () => void) { this.hoerer.add(f); return () => { this.hoerer.delete(f); }; }
  private melde() { this.hoerer.forEach(f => f()); }
  /** Übernimmt Änderungen; was zu groß ist, bleibt draußen und wird genannt. */
  uebernimm(a: Aenderung): string[] {
    const zuviel: string[] = [], ok: [string, Inhalt][] = []; let summe = [...this.dateien].filter(([p]) => !a.weg.includes(p)).reduce((s, [, i]) => s + i.length, 0);
    for (const [p, i] of a.setze) { const n = summe + i.length - (this.dateien.get(p)?.length ?? 0); if (i.length > grenze(p) || n > GESAMT) zuviel.push(p); else { summe = n; ok.push([p, i]); } }
    wende(this.dateien, { setze: ok, weg: a.weg }); this.fehler = zuviel.length ? `Zu groß (höchstens 5 MB je Datei, 100 MB zusammen): ${zuviel.join(', ')}` : '';
    if ((ok.length || a.weg.length) && this.db) void this.db.then(d => { const s = d.transaction('dateien', 'readwrite').objectStore('dateien'); a.weg.forEach(p => s.delete(p)); ok.forEach(([p, i]) => s.put(i, p)); s.transaction.onerror = () => { this.fehler = 'Der Speicher des Browsers ist voll.'; this.melde(); }; }).catch(() => 0);
    if (ok.length || a.weg.length) this.geaendert([...ok.map(([p]) => p), ...a.weg]); if (ok.length || a.weg.length || zuviel.length) this.melde(); return zuviel;
  }
  schreibe(p: string, t: string | Inhalt) { return this.uebernimm({ setze: [[p, typeof t === 'string' ? alsBytes(t) : t]], weg: [] }); }
  /** Löscht eine Datei oder einen Ordner mit allem darin. */
  loesche(p: string) { this.uebernimm({ setze: [], weg: [...this.dateien.keys()].filter(x => x === p || (p.endsWith('/') && x.startsWith(p))) }); }
  /** Alle Einträge samt den Ordnern, die nur in Pfaden vorkommen, nach Namen sortiert. */
  liste(): string[] { const s = new Set(this.dateien.keys()); for (const p of this.dateien.keys()) p.split('/').slice(0, -1).forEach((_, i, t) => { s.add(t.slice(0, i + 1).join('/') + '/'); }); return [...s].sort((a, b) => a.localeCompare(b, 'de')); }
}
let eine: Ablage | null = null;
export const ablage = () => eine ??= new Ablage(!eigen.an);
/** Beispiele zum Einlesen und Auswerten. */
export const BEISPIELE: [string, string][] = [
  ['noten.csv', 'name;fach;note\nAli;Mathe;2\nBea;Mathe;1\nCem;Mathe;3\nAli;Deutsch;3\nBea;Deutsch;2\nCem;Deutsch;1\n'],
  ['wetter.csv', 'tag;temperatur;regen\nMontag;12.5;0\nDienstag;14.0;2.5\nMittwoch;9.5;11.0\nDonnerstag;11.0;4.5\nFreitag;15.5;0\nSamstag;18.0;0\nSonntag;16.5;1.5\n'],
  ['geschichte.txt', 'Der Roboter Pixel wohnte in einer Schublade.\nJeden Morgen zählte Pixel die Blätter auf dem Tisch.\nEines Tages fehlte ein Blatt.\nPixel suchte unter dem Tisch, hinter dem Regal und im Papierkorb.\nDas Blatt klebte an Pixels Rücken.\n'],
  ['tiere.json', '[\n  {"name": "Igel", "beine": 4, "nachtaktiv": true},\n  {"name": "Amsel", "beine": 2, "nachtaktiv": false},\n  {"name": "Kreuzspinne", "beine": 8, "nachtaktiv": true}\n]\n'],
  ['hallo.py', "import sys\nname = sys.argv[1] if len(sys.argv) > 1 else 'Welt'\nprint('Hallo', name)\n"],
  ['zaehle.sh', '# Zählt, wie viele Zeilen jede Textdatei hat\nfor datei in *.txt *.csv; do\n  echo "$datei: $(wc -l < "$datei") Zeilen"\ndone\n'],
];
