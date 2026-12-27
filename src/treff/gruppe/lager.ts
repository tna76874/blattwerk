/** Was eine Gruppe in diesem Browser ablegt (IndexedDB): versiegelte Stücke von allen, damit niemand Zentrales sie aufbewahren muss.
 *  Schlüssel liegen nur dabei, wenn jemand „auf diesem Gerät merken“ wählt. Sonst bleibt hier nur Geheimtext. */
import type { Stueck } from './schluessel'; import { vergissWelt } from './weltlager';
/** einladung und wurzel fehlen, wenn das Gerät sich nichts merken soll. */
export interface Gemerkt { id: string; server: string[]; name?: string; einladung?: string; wurzel?: string }
export interface Lager {
  gruppen(): Promise<Gemerkt[]>; merke(g: Gemerkt): Promise<void>;
  stuecke(g: string): Promise<Stueck[]>; hole(g: string, a: string, p: string): Promise<Stueck | undefined>; setze(g: string, x: Stueck): Promise<void>;
  /** Ausweise der anderen, mit dem Torschlüssel der Gruppe verschlossen: Namen stehen nie offen auf der Platte. */
  karten(g: string): Promise<string[]>; setzeKarte(g: string, i: string, z: string): Promise<void>;
  loesche(g: string): Promise<void>;
}
const fertig = (t: IDBTransaction) => new Promise<void>((ja, nein) => { t.oncomplete = () => ja(); t.onerror = t.onabort = () => nein(t.error ?? new Error('Speicher voll')); });
const wert = <T>(r: IDBRequest<T>) => new Promise<T>((ja, nein) => { r.onsuccess = () => ja(r.result); r.onerror = () => nein(r.error); });
/** Zeigt beim Start, ob es hier überhaupt Gruppen gibt, ohne die Datenbank zu öffnen. */
export const GRUPPEN = 'iw-gruppen';
export class Datenbank implements Lager {
  private db = new Promise<IDBDatabase>((ja, nein) => { const r = indexedDB.open('blattwerk-gruppen', 1); r.onupgradeneeded = () => { for (const n of ['gruppen', 'stuecke', 'karten']) r.result.createObjectStore(n); }; r.onsuccess = () => ja(r.result); r.onerror = () => nein(r.error); });
  private async fach(n: string, art: IDBTransactionMode = 'readonly') { return (await this.db).transaction(n, art).objectStore(n); }
  private bereich = (g: string) => IDBKeyRange.bound([g], [g, []]);
  async gruppen() { return await wert((await this.fach('gruppen')).getAll()) as Gemerkt[]; }
  async merke(g: Gemerkt) { const s = await this.fach('gruppen', 'readwrite'); s.put(g, g.id); await fertig(s.transaction); try { localStorage.setItem(GRUPPEN, '1'); } catch { /* egal */ } }
  async stuecke(g: string) { return await wert((await this.fach('stuecke')).getAll(this.bereich(g))) as Stueck[]; }
  async hole(g: string, a: string, p: string) { return await wert((await this.fach('stuecke')).get([g, a, p])) as Stueck | undefined; }
  async setze(g: string, x: Stueck) { const s = await this.fach('stuecke', 'readwrite'); s.put(x, [g, x.a, x.p]); await fertig(s.transaction); }
  async karten(g: string) { return await wert((await this.fach('karten')).getAll(this.bereich(g))) as string[]; }
  async setzeKarte(g: string, i: string, z: string) { const s = await this.fach('karten', 'readwrite'); s.put(z, [g, i]); await fertig(s.transaction); }
  async loesche(g: string) { const t = (await this.db).transaction(['gruppen', 'stuecke', 'karten'], 'readwrite'); t.objectStore('gruppen').delete(g); t.objectStore('stuecke').delete(this.bereich(g)); t.objectStore('karten').delete(this.bereich(g)); await fertig(t); vergissWelt(g); }
}
/** Für Tests und Browser ohne Datenbank (privates Fenster): hält nur, solange der Tab offen ist. */
export class Kurzlager implements Lager {
  private g = new Map<string, Gemerkt>(); private s = new Map<string, Map<string, Stueck>>(); private k = new Map<string, Map<string, string>>();
  async gruppen() { return [...this.g.values()]; } async merke(g: Gemerkt) { this.g.set(g.id, g); }
  async stuecke(g: string) { return [...this.s.get(g)?.values() ?? []]; } async hole(g: string, a: string, p: string) { return this.s.get(g)?.get(`${a} ${p}`); }
  async setze(g: string, x: Stueck) { const m = this.s.get(g) ?? new Map<string, Stueck>(); this.s.set(g, m); m.set(`${x.a} ${x.p}`, x); }
  async karten(g: string) { return [...this.k.get(g)?.values() ?? []]; } async setzeKarte(g: string, i: string, z: string) { const m = this.k.get(g) ?? new Map<string, string>(); this.k.set(g, m); m.set(i, z); }
  async loesche(g: string) { this.g.delete(g); this.s.delete(g); this.k.delete(g); }
}
let eins: Lager | null = null;
export const lager = (): Lager => eins ??= 'indexedDB' in globalThis ? new Datenbank() : new Kurzlager();
