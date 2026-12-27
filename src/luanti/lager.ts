/** Spielstände in diesem Browser: je Gruppe eine eigene Datenbank. So ist mit der Gruppe auch die Welt weg, und andere Anwendungen verlieren keinen Platz.
 *  Alles darin ist mit dem Gruppenschlüssel verschlossen. */
import type { Teilelager } from './welt';
const name = (g: string) => 'blattwerk-welt-' + g, wert = <T>(r: IDBRequest<T>) => new Promise<T>((ja, nein) => { r.onsuccess = () => ja(r.result); r.onerror = () => nein(r.error ?? new Error('Speicher')); });
const fertig = (t: IDBTransaction) => new Promise<void>((ja, nein) => { t.oncomplete = () => ja(); t.onerror = t.onabort = () => nein(t.error ?? new Error('Der Speicher dieses Browsers ist voll')); });
export class Weltlager implements Teilelager {
  private da = new Set<string>(); private constructor(private db: IDBDatabase, private w: string) {}
  static async oeffne(gruppe: string, welt: string): Promise<Weltlager> {
    const r = indexedDB.open(name(gruppe), 1); r.onupgradeneeded = () => { for (const n of ['teile', 'notizen']) r.result.createObjectStore(n); }; const db = await wert(r); db.onversionchange = () => db.close();
    const l = new Weltlager(db, welt), t = db.transaction(['teile', 'notizen'], 'readwrite'); for (const n of ['teile', 'notizen']) { const s = t.objectStore(n), alle = await wert(s.getAllKeys()) as [string, string][]; for (const k of alle) if (k[0] !== welt) s.delete(k); else if (n === 'teile') l.da.add(k[1]); } await fertig(t); return l; // eine frühere Welt braucht niemand mehr
  }
  zu() { this.db.close(); }
  async hat(a: string) { return this.da.has(a); } async liste() { return [...this.da]; }
  async hole(a: string) { return this.da.has(a) ? await wert(this.db.transaction('teile').objectStore('teile').get([this.w, a])) as Uint8Array | undefined ?? null : null; }
  /** strict: erst fertig, wenn es wirklich auf der Platte liegt. */
  async setze(l: [string, Uint8Array][]) { if (!l.length) return; const t = this.db.transaction('teile', 'readwrite', { durability: 'strict' }), s = t.objectStore('teile'); for (const [a, b] of l) s.put(b, [this.w, a]); await fertig(t); for (const [a] of l) this.da.add(a); }
  async loesche(l: string[]) { const t = this.db.transaction('teile', 'readwrite'), s = t.objectStore('teile'); for (const a of l) { s.delete([this.w, a]); this.da.delete(a); } await fertig(t); }
  async notiz<T>(k: string) { return await wert(this.db.transaction('notizen').objectStore('notizen').get([this.w, k])) as T | undefined ?? null; }
  async setzeNotiz(k: string, w: unknown) { const t = this.db.transaction('notizen', 'readwrite', { durability: 'strict' }), s = t.objectStore('notizen'); if (w === null) s.delete([this.w, k]); else s.put(w, [this.w, k]); await fertig(t); }
}
export class Kurzweltlager implements Teilelager {
  private t = new Map<string, Uint8Array>(); private n = new Map<string, unknown>(); zu() { /* nichts */ }
  async hat(a: string) { return this.t.has(a); } async hole(a: string) { return this.t.get(a) ?? null; } async setze(l: [string, Uint8Array][]) { for (const [a, b] of l) this.t.set(a, b.slice()); } async liste() { return [...this.t.keys()]; } async loesche(l: string[]) { l.forEach(a => this.t.delete(a)); }
  async notiz<T>(k: string) { return structuredClone(this.n.get(k) ?? null) as T | null; } async setzeNotiz(k: string, w: unknown) { this.n.set(k, structuredClone(w)); }
}
