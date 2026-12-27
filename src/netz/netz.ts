/** Nachrichten im Treffpunkt, so wie Chat, Post, Spiel, Webserver, Terminal und Python sie brauchen. Die Verbindung selbst steckt in src/treff/treff.ts.
 *  Chat, Post und Spiele stehen nicht in eigenen Speichern, sie werden immer aus den Nachrichten berechnet. */
import { type Mitglied, type Post, treff } from '../treff/treff';
export type Dienst = 'chat' | 'mail' | 'spiel' | 'text' | 'web';
export interface Nachricht { nr?: number; zeit: number; von: string; an: string; dienst: Dienst; inhalt?: string; geheim?: Record<string, string>; weg?: string[]; verpasst?: string[] }
export interface Raum { raum: string; leitung: string; leitname?: string; namen?: Record<string, string>; topologie: string; pause: boolean; mitglieder: Mitglied[]; kanten: [string, string][] | null }
export interface Ereignis { nr: number; n?: Nachricht }
export interface Stand { nr: number; ich: string; raum: Raum }
export interface Ping { ms: number; weg?: string[] }
type Hoerer = (neu: Ereignis[], stand: Stand | null) => void; const ereignis = (p: Post): Ereignis => ({ nr: p.nr, n: p as Nachricht });
class Netz {
  get stand(): Stand | null { return treff.raum && treff.verbunden ? { nr: treff.post.at(-1)?.nr ?? 0, ich: treff.name, raum: treff.raum } : null; }
  get post(): Ereignis[] { return treff.post.map(ereignis); }
  get ich() { return this.stand ? treff.name : ''; }
  get nachrichten(): Nachricht[] { return treff.post as Nachricht[]; }
  /** Meldet neue Nachrichten und jeden neuen Stand, zuerst sofort den jetzigen. */
  hoere(f: Hoerer) { queueMicrotask(() => f([], this.stand)); return treff.hoere((a, neu) => { if (a === 'post') f([ereignis(neu!)], this.stand); else if (a === 'raum' || a === 'zustand') f([], this.stand); }); }
  sende(an: string, dienst: Dienst, inhalt: string | object) { return treff.sende(an, dienst, typeof inhalt === 'string' ? inhalt : JSON.stringify(inhalt)); }
  ping(ziel: string): Promise<Ping> { return treff.ping(ziel); }
}
export const netz = new Netz();
/** Der jetzige Stand; Fehler, wenn man in keinem Treffpunkt ist. */
export async function imRaum(): Promise<Stand> { const s = netz.stand; if (!s) throw new Error('Dafür musst du in einem Treffpunkt sein. Öffne „Treffpunkt“ und wähle dich ein.'); return s; }
export const lies = <T>(n: Nachricht): Partial<T> | null => { try { const x = JSON.parse(n.inhalt ?? ''); return x && typeof x === 'object' ? x : null; } catch { return null; } };
export const kennung = () => Math.random().toString(36).slice(2, 10);
export const uhrzeit = (z: number) => new Date(z).toLocaleTimeString('de-DE', { hour: '2-digit', minute: '2-digit' });
/** So sieht der Inhalt für alle aus, die ihn unterwegs lesen. */
export const unterwegs = (n: Nachricht) => Object.values(n.geheim ?? {})[0] ?? '';
export const DIENSTE: Record<Dienst, string> = { chat: 'Chat', mail: 'E-Mail', spiel: 'Spiel', text: 'Text (Python, Terminal)', web: 'Webseite' };
