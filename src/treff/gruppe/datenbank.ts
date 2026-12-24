/** Die Gruppe als gemeinsame Datenbank. Jeder Browser hält alles verschlüsselt und gleicht es mit den anderen ab, auch später, wenn man offline war.
 *  Eine Anwendung holt sich ihr Fach mit treff.db('name') und muss von Schlüsseln, Servern und Verbindungen nichts wissen.
 *
 *    const db = treff.db<{ text: string }>('pinnwand');
 *    await db.setze('gruss', { text: 'Hallo' });                 // für alle in der Gruppe
 *    await db.setze('entwurf', { text: '…' }, 'ich');            // nur für mich, an all meinen Geräten
 *    await db.setze('hilfe', { text: '…' }, ['anna', 'lehrkraft']);
 *    db.alle(); db.lies('gruss'); await db.loesche('gruss'); const aus = db.hoere(() => male());
 *
 *  Schreiben zwei denselben Schlüssel, gilt überall das Neuere. Was niemand anderes ändern soll, bekommt einen Schlüssel, der mit dem eigenen Namen und
 *  einem Schrägstrich beginnt (db.eigen('notiz')): Den nehmen alle nur von dieser Person oder der Leitung an. Geprüft wird in jedem Browser selbst. */
export interface Eintrag<T = unknown> { k: string; w: T; von: string; zeit: number; an: 'alle' | string[] }
export type An = 'alle' | 'ich' | string[];
export interface Sammlung<T> {
  setze(k: string, w: T, an?: An): Promise<void>; loesche(k: string): Promise<void>;
  /** Die neueste Fassung, mit von: die dieser Person. */
  lies(k: string, von?: string): Eintrag<T> | undefined;
  /** Je Schlüssel die neueste Fassung, das Älteste zuerst. */
  alle(): Eintrag<T>[];
  /** Was jede Person zuletzt unter diesem Schlüssel geschrieben hat, zum Beispiel für Abstimmungen. */
  jede(k: string): Eintrag<T>[];
  hoere(f: () => void): () => void; eigen(k: string): string; readonly ich: string;
}
export interface Traeger { readonly name: string; schreibeDb(app: string, k: string, w: unknown, an: An): Promise<void> }
export const APP = /^[a-z][a-z0-9_-]{0,30}$/;
type Fach = Map<string, Map<string, Eintrag<unknown>>>;
/** Hält die lesbaren Einträge aller Fächer im Speicher. null heißt gelöscht. */
export class Verzeichnis {
  private f = new Map<string, Fach>(); private orte = new Map<string, [string, string, string]>(); private hoerer = new Map<string, Set<() => void>>(); private bald = new Set<string>();
  constructor(private t: Traeger) {}
  /** ort: das Stück, aus dem der Eintrag stammt. Wird es durch eines ersetzt, das man nicht lesen darf, verschwindet der Eintrag hier. */
  nimm(ort: string, app: unknown, e: Eintrag<unknown>, chef: boolean) {
    this.vergiss(ort); if (typeof app !== 'string' || !APP.test(app) || typeof e.k !== 'string' || !e.k || e.k.length > 200) return; const i = e.k.indexOf('/'); if (i > 0 && e.k.slice(0, i) !== e.von && !chef) return;
    const fach = this.f.get(app) ?? new Map() as Fach, m = fach.get(e.k) ?? new Map<string, Eintrag<unknown>>(); this.f.set(app, fach); fach.set(e.k, m); const alt = m.get(e.von); if (alt && alt.zeit >= e.zeit) return; m.set(e.von, e); this.orte.set(ort, [app, e.k, e.von]); this.sag(app);
  }
  vergiss(ort: string) { const o = this.orte.get(ort); if (!o) return; this.orte.delete(ort); const m = this.f.get(o[0])?.get(o[1]); m?.delete(o[2]); if (!m?.size) this.f.get(o[0])?.delete(o[1]); this.sag(o[0]); }
  leere() { this.f.clear(); this.orte.clear(); }
  private sag(app: string) { if (this.bald.has(app)) return; this.bald.add(app); queueMicrotask(() => { this.bald.delete(app); for (const f of [...this.hoerer.get(app) ?? []]) f(); }); }
  fach<T>(app: string): Sammlung<T> {
    if (!APP.test(app)) throw new Error(`„${app}“ taugt nicht als Name eines Fachs`); const m = (k: string) => this.f.get(app)?.get(k), neu = (k: string) => { let b: Eintrag<unknown> | undefined; for (const e of m(k)?.values() ?? []) if (!b || e.zeit > b.zeit || e.zeit === b.zeit && e.von > b.von) b = e; return b; }, da = (e?: Eintrag<unknown>) => e && e.w !== null ? e as Eintrag<T> : undefined;
    return { ich: this.t.name, eigen: k => `${this.t.name}/${k}`, setze: (k, w, an = 'alle') => w === null || w === undefined ? Promise.reject(new Error('Zum Löschen gibt es loesche()')) : this.t.schreibeDb(app, k, w, an), loesche: async k => { const e = neu(k); if (da(e)) await this.t.schreibeDb(app, k, null, e!.an); },
      lies: (k, von) => da(von === undefined ? neu(k) : m(k)?.get(von)), alle: () => [...this.f.get(app)?.keys() ?? []].map(k => da(neu(k))).filter(e => !!e).sort((a, b) => a.zeit - b.zeit), jede: k => [...m(k)?.values() ?? []].map(da).filter(e => !!e), hoere: f => { const s = this.hoerer.get(app) ?? new Set(); this.hoerer.set(app, s); s.add(f); return () => { s.delete(f); }; } };
  }
}
