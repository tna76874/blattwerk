import { speicher } from '../dom';
/** Kennung eines Durchgangs: 40 zufällige Bit, einmal beim Start gewürfelt. Sie steht auf dem Blatt und im Code, damit niemand doppelt zählt. Sie sagt nichts über die Person oder das Gerät. */
export interface Sitzung { /** acht Zeichen */ id: string; /** Zeitpunkt des Codes in Minuten seit 1970 */ zeit: number }
const Z = '0123456789ABCDEFGHJKMNPQRSTVWXYZ'; // ohne I, L, O und U, damit man sie sicher abschreiben kann
export const idAus = (b: ArrayLike<number>): string => { let x = 0n, s = ''; for (let i = 0; i < 5; i++) x = x << 8n | BigInt(b[i]); for (let i = 0; i < 8; i++) { s = Z[Number(x & 31n)] + s; x >>= 5n; } return s; };
export const idBytes = (s: string): number[] => { let x = 0n; for (const c of s) x = x << 5n | BigInt(Math.max(0, Z.indexOf(c))); return [32n, 24n, 16n, 8n, 0n].map(n => Number(x >> n & 255n)); };
export const neueId = () => idAus(crypto.getRandomValues(new Uint8Array(5)));
export const gueltig = (s: unknown): s is string => typeof s === 'string' && s.length === 8 && [...s].every(c => Z.includes(c));
export const zeigeId = (s: string) => s.length === 8 ? s.slice(0, 4) + '-' + s.slice(4) : s;
export const jetzt = () => Math.floor(Date.now() / 60000);
export const zeigeZeit = (m: number) => new Date(m * 60000).toLocaleString('de-DE', { day: '2-digit', month: '2-digit', year: 'numeric', hour: '2-digit', minute: '2-digit' });
/** Kennung eines gespeicherten Durchgangs. Stände aus der Zeit davor bekommen hier eine. */
export function sitzungVon(ort: string): Sitzung { const l = speicher.lies<{ id?: string }>(ort, {}); if (!gueltig(l.id)) { l.id = neueId(); speicher.setze(ort, l); } return { id: l.id!, zeit: jetzt() }; }
/** So lange nach der letzten Antwort gilt „Neu anfangen“ als derselbe Mensch: eine Doppelstunde. */
export const SITZUNG = 90;
interface Merk { id: string; zeit: number }
/** Hält die Kennung am Leben, bei jeder Antwort. Sie steht je Fach neben den Ständen und überlebt so „Neu anfangen“, den Wechsel der Klassenstufe, Neuladen und einen geschlossenen Tab. */
export const halte = (fach: string, id: string, zeit = jetzt()) => speicher.setze('sitzung-' + fach, { id, zeit } satisfies Merk);
/** Kennung für einen neuen Durchgang. Wer in derselben Sitzung neu anfängt, behält seine, ohne gefragt zu werden: Beim Einsammeln zählt dann nur ein Durchgang. Später oder ohne Vorgeschichte gibt es eine neue. */
export function idFuerNeustart(fach: string, zeit = jetzt()): string { const m = speicher.lies<Merk | null>('sitzung-' + fach, null); return m && gueltig(m.id) && zeit >= m.zeit && zeit - m.zeit <= SITZUNG ? m.id : neueId(); }
/** Eigene Kennung für einen zweiten Menschen, der am selben Gerät unter derselben Kennung abgegeben hat. Immer dieselbe für denselben Durchgang. */
export const getrennt = (id: string, karte: number) => { const b = idBytes(id); return idAus([b[0] ^ 0xa5, b[1] ^ karte & 255, b[2] ^ karte >> 8, b[3] ^ 0x3c, b[4]]); };
