/** Lernmodell. Der Rechenkern mit dem Wissen zu allen Fächern liegt fertig übersetzt in lernmodell.wasm, sein Quelltext gehört nicht zu diesem Projekt.
 *  Er wählt Aufgaben aus und deutet Antworten. Fehlt er oder ist die Adresse der Seite nicht freigegeben (localhost ist es nicht), liefert lade() null, und Blattwerk läuft ohne ihn weiter. */
const DATEI = import.meta.glob<string>('./lernmodell.wasm', { query: '?url', import: 'default' });
const QUELLE = DATEI['./lernmodell.wasm'];
let rohP: Promise<ArrayBuffer | null> | undefined;
/** Die eine Wasm-Datei, einmal geladen (oder null, wenn es sie nicht gibt). */
function roh(): Promise<ArrayBuffer | null> { return (rohP ??= (async () => { try { if (!QUELLE) return null; const a = await fetch(await QUELLE()); return a.ok ? await a.arrayBuffer() : null; } catch (e) { console.warn('Lernmodell nicht geladen', e); return null; } })()); }
/** Fächer, die die eine Wasm hier öffnen kann. Erst nach bereiteModelle() gefüllt. */
export const MODELLE: string[] = [];
const KANDIDATEN = ['mathe', 'deutsch', 'englisch', 'informatik', 'physik', 'biologie', 'chemie', 'geografie', 'gemeinschaftskunde', 'musik', 'geschichte', 'wbs'];
const BEGINN: Record<string, number> = { informatik: 6, physik: 7, geschichte: 7, chemie: 8, gemeinschaftskunde: 8, wbs: 8 };
/** Klassenstufen, die man vor dem Selbsttest antippen kann, siehe los/stufe.ts. letzte: höchste Stufe des Lernmodells im Fach. Endet es mit Klasse 11, steht 12 für J1 und J2, und es beginnt dann mit Klasse 11. */
export const stufenVon = (fach: string, letzte = 11): number[] => [5, 6, 7, 8, 9, 10, 11, 12, 13].filter(k => k >= (BEGINN[fach] ?? 5) && k <= Math.max(letzte, 12));
let modelleP: Promise<void> | undefined;
/** Bestimmt einmal, welche Fächer verfügbar sind: Die Wasm einmal übersetzen, je Fach öffnen. */
export function bereiteModelle(host: string = location.hostname): Promise<void> { return (modelleP ??= (async () => { const b = await roh(); if (!b) return; const mod = await WebAssembly.compile(b); const enc = new TextEncoder(); for (const f of KANDIDATEN) { const r = (await WebAssembly.instantiate(mod, {})).exports as unknown as Roh; const s = enc.encode(host + '\t' + f); const o = r.platz(s.length); new Uint8Array(r.memory.buffer, o, s.length).set(s); if (r.oeffne(s.length)) MODELLE.push(f); } })()); }
/** 0 zu wenig Aufgaben, 1 noch nicht, 2 wird, 3 klappt, 4 sitzt, 5 auffrischen */
export type Stufe = 0 | 1 | 2 | 3 | 4 | 5;
/** 1 kennenlernen, 2 Grundlage, 3 Fehlermuster, 4 auffrischen, 5 weiter, 6 neu, 7 knobeln, 8 Lesecheck */
export type Grund = 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8;
/** v: Kennung der Vorlage, „10:1.2:3“ oder „d7:3.2:0“. summe: Prüfsumme der Vorlage, siehe summe(). */
export interface Naechste { /** Nummer aus sprachen.ts, in der die Aufgabe erscheinen soll, 0 Deutsch */ sprache?: number; v: string; saat: number; phase: 'einstieg' | 'ueben'; grund: Grund; summe: number }
/** Zeiten in Millisekunden. erste: bis zur ersten Eingabe, wechsel: wie oft die Antwort geändert wurde, weg: Zeit in einem anderen Tab, optionen: Verweildauer je Antwort vor dem Mischen, Stelle 0 ist die richtige. */
export interface Signale { ms: number; erste: number; tasten: number; geloescht: number; wechsel: number; weg: number; optionen: number[]; /** Mausweg im Verhältnis zur Luftlinie in Zehnteln */ umweg?: number; /** Kehrtwendungen */ kehren?: number; /** angesehene Antworten */ besucht?: number; /** Rückkehr zu einer schon verlassenen Antwort */ zurueck?: number; /** längste Zeit ohne Regung in Millisekunden */ ruhe?: number; /** Klicks ins Leere */ daneben?: number; /** wie oft in Folge dieselbe Stelle */ gleich?: number }
/** eingaben: getippte Texte je Feld; sonst „r“ richtig (genauer „r2“ mit Nummer der Frage, Aussage oder Variante), „q2.1“ Frage und falsche Antwort, „a4“ falsch beurteilte Aussage, „f1“ Fehlervariante, „x“ sonst falsch. werte: zahlen und dazu. */
export interface Antwort { v: string; anteil: number; angesehen: boolean; werte: Record<string, number | string>; eingaben: string[]; signale: Signale; /** gezeigte Sprache, 0 Deutsch */ sprache?: number }
export interface Rueckmeldung { /** 0 bis 1000: wie gut das Bild vom Lernstand schon ist. Zählt ernsthafte Antworten, egal ob richtig. */ punkte: number; /** Wahrscheinlichkeit, dass die letzte Antwort ernst gemeint war */ ernst: number; satz?: string; hilfe?: string; /** Wie weit die Einstiegsdiagnose ist, 0 bis 1. */ fortschritt: number }
export interface Thema { name: string; stand: Stufe; /** erwartete Lösungsquote in Prozent */ quote: number; n: number }
export interface Stand { punkte: number; /** zufällige Nummer dieses Durchgangs, bestimmt die Farben der Flagge */ karte: number; klasse: number; /** 0 bis 1 */ klasse_sicher: number; /** −1 bis 1, 0 ist mittel für die Klasse */ niveau: number; antworten: number; themen: (Thema & { klasse: number })[]; bereiche: (Thema & { nr: string })[]; kompetenzen: { nr: string; stand: Stufe; n: number }[]; muster: { name: string; satz: string; hilfe: string }[]; /** Bausteine anderer Fächer, an denen es hier wahrscheinlich hakt, etwa Lesen bei Textaufgaben */ anderswo: { fach: string; name: string }[]; /** Starke Hinweise auf Schwierigkeiten beim Lesen oder Rechtschreiben, nie eine Diagnose. proben: beantwortete Aufgaben aus dem Lesecheck */ lesen?: { lesen: boolean; schreiben: boolean; sprache?: boolean; proben: number; /** Anteil richtiger Sätze */ saetze?: number; /** Aufgaben mit Text: in der gewählten Sprache, auf Deutsch */ n?: [number, number]; /** davon gelöst, 0 bis 1 */ quote?: [number, number] }; /** Verdichtung fürs Kind: höchstens drei und zwei Einträge, Namen und fertige Sätze. */ kind: { kann: { name: string; satz: string }[]; naechstes: { name: string; satz: string; schritt: string }[] } }
/** anteil: geschätzter Anteil der Klasse, der es verstanden hat, in Prozent, auf Fünfer gerundet. von, bis: In diesem Bereich liegt er in etwa vier von fünf Fällen. n: Berichte mit eigenen Aufgaben dazu, nie unter 5. */
export interface Klassenzeile { n: number; anteil: number; von: number; bis: number }
export interface Klassenbild { /** Brauchbare Berichte. Unter 5 bleiben alle Listen leer. */ anzahl: number; /** Genau gleiche Berichte, zählen nur einmal. */ doppelt: number; /** Beschädigt oder aus einer anderen Fassung. */ unlesbar: number; /** Berichte mit weniger als fünf ernsthaften Antworten, zählen nicht. */ wenig: number; /** Berichte, bei denen die Flagge oben war. Der Rest sind Zwischenstände. */ fertig: number; /** gewählte oder gemeinsam geschätzte Klassenstufe */ klasse: number; /** 0 bis 1: wie viele Themen der letzten zwei Jahre schon genug Kinder bearbeitet haben */ schaerfe: number; themen: (Klassenzeile & { name: string; klasse: number })[]; kompetenzen: (Klassenzeile & { nr: string })[]; /** Inhaltsbereiche des Fachs, in Mathe die Leitideen */ leitideen: (Klassenzeile & { name: string })[]; /** Prozessbezogene Bereiche. anteil: Lösungsquote bei mittelschweren Aufgaben, wenn der Stoff verstanden ist. Hängt daher nicht von der Klassenstufe ab. */ bereiche: (Klassenzeile & { nr: string; name: string })[]; muster: { name: string; anzahl: number }[] }
/** Eine Antwort aus einem Bericht. y: grobes Ergebnis 0 bis 1, ernst: 0 zählt nicht bis 3, weiss: „Weiß ich nicht“, saat: Startwert zum Nachbilden der Aufgabe (ab Fassung 4), komp: Nummern des Bildungsplans, bereiche: Plätze in Einzelbericht.bereiche, fehler: nur, wenn die Antwort einen Fehler eindeutig gezeigt hat. */
export interface Einzelfrage { v: string; summe: number; y: number; ernst: number; weiss: boolean; saat?: number; komp: string[]; bereiche: number[]; fehler?: { name: string; satz: string; hilfe: string }; /** ungefähre Lesemenge */ zeichen?: number; /** Lesecheck, zählt nicht für das Fach */ probe?: boolean; /** Leitperspektive, Kürzel */ leit?: string; /** in dieser Sprache gezeigt, fehlt bei Deutsch */ sprache?: number; /** 1 unsicher, 2 lange keine Regung, 4 wohl wahllos geklickt, auch zusammen */ wie?: number }
/** Starke Hinweise eines Durchgangs, nie eine Diagnose. sprache: Das Fach gelingt in einer anderen Sprache, auf Deutsch nicht. */
export interface Hinweise { lesen: boolean; schreiben: boolean; sprache: boolean }
/** Vergleich mit der angegebenen Klasse, eine Schätzung. lage: −1 arbeitet sicher auf Stoff früherer Klassen, 0 passt oder unklar, 1 ist weiter. jahre: ungefähr. frueher und danach: [gezählte Aufgaben, ganz gelöst] aus den Klassen bis `bis` und aus den späteren bis zur eigenen. */
export interface Einordnung { lage: -1 | 0 | 1; jahre: number; bis: number; frueher: [number, number]; danach: [number, number] }
/** karte: zufällige Nummer des Durchgangs. gesamt: alle Aufgaben des Durchgangs, der Bericht enthält nur die letzten. bereiche: erst die prozessbezogenen mit nr, dann die Inhaltsbereiche. null: Aufgabe gibt es nicht mehr. */
export interface Einzelbericht { karte: number; punkte: number; /** zu dieser Klasse zählt der Bericht */ klasse: number; /** im Test angegeben, bei alten Berichten geschätzt */ angabe: number; gesamt: number; bereiche: { nr: string; name: string }[]; fragen: (Einzelfrage | null)[]; einordnung?: Einordnung; /** ab Fassung 5 */ hinweise?: Hinweise; /** zuletzt gewählte andere Sprache, 0 keine */ sprache?: number }
export interface Kern {
  /** Erste und letzte Stufe, die das Lernmodell in diesem Fach kennt. 12 und 13 sind J1 und J2, siehe los/stufe.ts. */
  umfang: [number, number];
  /** Prüfsumme der Moduldatei, damit man Ergebnisse einer Fassung zuordnen kann */
  fassung: string;
  /** klasse: aus dem Link der Lehrkraft, oder vor dem Selbsttest angetippt. Ohne Angabe findet das Lernmodell sie selbst heraus, mit Angabe verschiebt es sie, wenn die Antworten nicht passen. */
  neu(saat: number, klasse?: number): void;
  /** Der ganze Verlauf als Bytes, zum Speichern im Browser. */
  sichern(): Uint8Array<ArrayBuffer>;
  laden(b: Uint8Array): boolean;
  /** Gesicherten Stand eines anderen Fachs einbringen, vor neu() oder laden(). */
  verbinde(fach: string, b: Uint8Array, tag: number): boolean;
  /** Aufgaben in einer anderen Sprache, 0 = Deutsch. Gegenproben auf Deutsch streut das Lernmodell selbst ein. */
  sprache(nr: number): void;
  /** tag: Tage seit 1970 */
  naechste(tag: number): Naechste;
  antwort(tag: number, a: Antwort): Rueckmeldung;
  stand(tag: number): Stand;
  /** Anonymer Bericht für PDF und QR-Code. */
  bericht(tag: number, antworten?: number): Uint8Array<ArrayBuffer>;
  klasse(berichte: Uint8Array[], klasse?: number, tag?: number): Klassenbild;
  /** Ein Bericht, Antwort für Antwort. null: beschädigt oder aus einer fremden Fassung. */
  /** klasse: von der Lehrkraft festgelegt, geht vor. 0: wie im Test angegeben. */
  einzel(bericht: Uint8Array, klasse?: number, tag?: number): Einzelbericht | null;
}
/** Prüfsumme (FNV-1a) einer Vorlage aus der YAML-Datei. */
export function summe(v: unknown): number { let x = 0x811c9dc5; for (const b of new TextEncoder().encode(JSON.stringify(v))) x = Math.imul(x ^ b, 0x01000193) >>> 0; return x; }
/** Tage seit 1970 nach der Uhr im Gerät. */
export const heute = (d = new Date()) => Math.floor((d.getTime() - d.getTimezoneOffset() * 60000) / 864e5);
interface Roh { memory: WebAssembly.Memory; platz(n: number): number; ort(): number; oeffne(n: number): number; umfang(): number; neu(s: number, k: number): void; sprache(n: number): void; sichern(): number; laden(n: number): number; verbinde(n: number, t: number): number; naechste(t: number): number; antwort(t: number, n: number): number; stand(t: number): number; bericht(t: number, n: number): number; klasse(n: number, k: number, t: number): number; einzel(n: number, k: number, t: number): number }
export async function lade(fach = 'mathe', host: string = location.hostname): Promise<Kern | null> { const b = await roh(); return b ? ausBytes(b, host, fach) : null; }
export async function ausBytes(wasm: BufferSource, host: string, fach = 'mathe'): Promise<Kern | null> {
  const r = (await WebAssembly.instantiate(wasm, {})).instance.exports as unknown as Roh, rein = (b: Uint8Array) => { const o = r.platz(b.length); new Uint8Array(r.memory.buffer, o, b.length).set(b); return b.length; }, raus = (n: number) => new Uint8Array(r.memory.buffer, r.ort(), n).slice(), json = <T>(n: number) => JSON.parse(new TextDecoder().decode(raus(n))) as T, text = (s: string) => rein(new TextEncoder().encode(s)), sauber = (s: unknown) => String(s).replace(/[\t\n]/g, ' ');
  if (!r.oeffne(text(host + '\t' + fach))) return null; const um = r.umfang();
  const B = new Uint8Array(ArrayBuffer.isView(wasm) ? wasm.buffer.slice(wasm.byteOffset, wasm.byteOffset + wasm.byteLength) : wasm); let pz = 0x811c9dc5; for (let i = 0; i < B.length; i++) pz = Math.imul(pz ^ B[i], 0x01000193) >>> 0;
  return {
    umfang: [um >> 8, um & 255], fassung: pz.toString(16).padStart(8, '0'), neu: (s, k = 0) => r.neu(s >>> 0, k), sprache: n => r.sprache(n), sichern: () => raus(r.sichern()), laden: b => !!r.laden(rein(b)), verbinde: (f, b, t) => { const n = new TextEncoder().encode(f), g = new Uint8Array(1 + n.length + b.length); g[0] = n.length; g.set(n, 1); g.set(b, 1 + n.length); return !!r.verbinde(rein(g), t); }, naechste: t => json(r.naechste(t)), stand: t => json(r.stand(t)), bericht: (t, n = 60) => raus(r.bericht(t, n)), einzel: (b, k = 0, t = heute()) => json(r.einzel(rein(b), k, t)),
    antwort: (t, a) => { const s = a.signale; return json(r.antwort(t, text([a.v, a.anteil, a.angesehen ? 1 : 0, [s.ms, s.erste, s.tasten, s.geloescht, s.wechsel, s.weg, s.umweg, s.kehren, s.besucht, s.zurueck, s.ruhe, s.daneben, s.gleich].map(x => Math.round(x ?? 0) || 0).join('\t'), s.optionen.map(x => Math.round(x) || 0).join('\t'), Object.entries(a.werte).map(([k, w]) => `${k}=${sauber(w)}`).join('\t'), a.eingaben.map(sauber).join('\t'), a.sprache ?? 0].join('\n')))); },
    klasse: (B, k = 0, t = heute()) => { const g = new Uint8Array(B.reduce((n, b) => n + 2 + b.length, 0)); let o = 0; for (const b of B) { g[o] = b.length & 255; g[o + 1] = b.length >> 8; g.set(b, o + 2); o += 2 + b.length; } return json(r.klasse(rein(g), k, t)); },
  };
}
