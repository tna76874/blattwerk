/** Klassennetz: Verbindung der Website zum Raum. Alles läuft über die Blattwerk-Brücke auf dem eigenen Rechner (werkzeuge/bruecke/programm/netz.go).
 *  Chat, Post und Spiele stehen nicht in eigenen Speichern, sie werden immer aus den Nachrichten berechnet. */
import { bereit, netzweg } from '../notizbuch/bruecke';
export type Dienst = 'chat' | 'mail' | 'spiel' | 'text' | 'web';
export interface Nachricht { nr?: number; zeit: number; von: string; an: string; dienst: Dienst; inhalt?: string; geheim?: Record<string, string>; weg?: string[]; verpasst?: string[] }
export interface Mitglied { name: string; adresse?: string; aus?: boolean; pruef?: string }
export interface Raum { raum: string; leitung: string; topologie: string; pause: boolean; ende: boolean; mitglieder: Mitglied[]; kanten: [string, string][] | null }
export interface Ereignis { nr: number; n?: Nachricht; text?: string }
export interface Stand { nr: number; ich: string; leitung: boolean; code?: string; adresse?: string; raum?: Raum; lokal: boolean; rechner?: string; netze?: { name: string; adresse: string; netz: string }[]; post: Ereignis[] }
export interface Ping { ms: number; weg?: string[] }

export async function rufe<T = Stand>(pfad: string, body?: object, signal?: AbortSignal): Promise<T> {
  let a: Response; try { a = await fetch(netzweg.bruecke + '/netz' + pfad, body ? { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body), signal } : { signal }); } catch (e) { if (signal?.aborted) throw e; throw new Error('Die Brücke antwortet nicht. Läuft das Programm noch?'); }
  if (!a.ok) throw new Error(await a.text()); return await a.json() as T;
}
type Hoerer = (neu: Ereignis[], stand: Stand | null) => void;
class Netz {
  stand: Stand | null = null; post: Ereignis[] = []; private hoerer = new Set<Hoerer>(); private laeuft = false; private raum = '';
  get ich() { return this.stand?.raum ? this.stand.ich : ''; }
  get nachrichten(): Nachricht[] { return this.post.flatMap(e => e.n ? [e.n] : []); }
  name(n: string) { return this.stand?.raum?.mitglieder.find(m => m.name === n); }
  /** Meldet neue Nachrichten und jeden neuen Stand. Solange jemand zuhört, bleibt die Verbindung bestehen. */
  hoere(f: Hoerer) { this.hoerer.add(f); void this.laufe(); return () => { this.hoerer.delete(f); }; }
  private uebernimm(s: Stand | null, still = false) {
    const raum = s?.raum ? `${s.raum.raum}|${s.raum.leitung}|${s.ich}` : ''; if (raum !== this.raum) { this.post = []; this.raum = raum; }
    const neu = s?.post ?? []; this.post = [...this.post, ...neu.filter(e => !this.post.some(p => p.nr === e.nr))].slice(-1500); this.stand = s; this.hoerer.forEach(f => f(still ? [] : neu, s));
  }
  private async laufe() {
    if (this.laeuft) return; this.laeuft = true; let erstes = true;
    while (this.hoerer.size) {
      try { const s = this.stand && !erstes ? await rufe(`/post?ab=${this.stand.nr}`) : await rufe('?ab=0'); this.uebernimm(s, erstes); erstes = false; }
      catch { if (this.stand || erstes) this.uebernimm(null, true); erstes = true; await new Promise(r => setTimeout(r, 2000)); }
    }
    this.laeuft = false; this.stand = null;
  }
  sende(an: string, dienst: Dienst, inhalt: string | object) { return rufe('/sende', { an, dienst, inhalt: typeof inhalt === 'string' ? inhalt : JSON.stringify(inhalt) }); }
}
export const netz = new Netz();
/** Wartet auf den ersten Stand; Fehler, wenn man in keinem Raum ist. */
export async function imRaum(): Promise<Stand> { if (!await bereit('netz')) throw new Error('Dafür muss die Blattwerk-Brücke laufen. Öffne „Klassennetz“.'); const s = await rufe('?ab=' + 2 ** 52); if (!s.raum) throw new Error('Du bist in keinem Raum. Öffne „Klassennetz“ und tritt bei.'); return s; }
export const lies = <T>(n: Nachricht): Partial<T> | null => { try { const x = JSON.parse(n.inhalt ?? ''); return x && typeof x === 'object' ? x : null; } catch { return null; } };
export const kennung = () => Math.random().toString(36).slice(2, 10);
export const uhrzeit = (z: number) => new Date(z).toLocaleTimeString('de-DE', { hour: '2-digit', minute: '2-digit' });
/** So sieht der Inhalt für alle aus, die ihn unterwegs lesen. */
export const unterwegs = (n: Nachricht) => n.geheim ? Object.values(n.geheim)[0] ?? '' : n.inhalt ?? '';
export const DIENSTE: Record<Dienst, string> = { chat: 'Chat', mail: 'E-Mail', spiel: 'Spiel', text: 'Text (Python, Terminal)', web: 'Webseite' };
