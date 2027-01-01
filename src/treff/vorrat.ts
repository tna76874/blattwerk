/** Was einmal vom Treffpunkt-Server kam, bleibt in diesem Browser und wird nicht noch einmal geladen. Es liegt verschlüsselt da: Den Schlüssel gibt der
 *  Server nur nach der Anmeldung heraus, er bleibt im Arbeitsspeicher. An einem gemeinsamen Rechner kommt sonst niemand an die Lösungen. */
const NAME = 'blattwerk-material', ORT = (k: string) => new URL('vorrat/' + k, location.href.split('#')[0]).href;
type Daten = Uint8Array<ArrayBuffer>;
export const ausB64 = (s: string): Daten => Uint8Array.from(atob(s), c => c.charCodeAt(0));
export class Vorrat {
  private laeuft = new Map<string, Promise<Daten>>(); private schluessel: Promise<CryptoKey>;
  constructor(schluessel: Daten) { this.schluessel = crypto.subtle.importKey('raw', schluessel, 'AES-GCM', false, ['encrypt', 'decrypt']); this.schluessel.catch(() => 0); }
  /** Private Fenster und volle Platten: Dann gibt es keinen Vorrat, geladen wird trotzdem. */
  private lager = () => 'caches' in globalThis ? caches.open(NAME).catch(() => null) : Promise.resolve(null);
  /** Aus dem Vorrat, sonst mit lade(). Wer dasselbe zugleich will, wartet auf denselben Abruf. */
  nimm(kennung: string, lade: () => Promise<Daten>): Promise<Daten> {
    const da = this.laeuft.get(kennung); if (da) return da;
    const p = (async () => { const alt = await this.lies(kennung); if (alt) return alt; const neu = await lade(); await this.lege(kennung, neu); return neu; })().finally(() => this.laeuft.delete(kennung)); this.laeuft.set(kennung, p); return p;
  }
  private async lies(k: string): Promise<Daten | null> {
    const c = await this.lager(), a = await c?.match(ORT(k)); if (!a) return null;
    try { const b = new Uint8Array(await a.arrayBuffer()); return new Uint8Array(await crypto.subtle.decrypt({ name: 'AES-GCM', iv: b.subarray(0, 12), additionalData: new TextEncoder().encode(k) }, await this.schluessel, b.subarray(12))); } catch { await c?.delete(ORT(k)); return null; }
  }
  private async lege(k: string, d: Daten) {
    try { const c = await this.lager(); if (!c) return; const iv = crypto.getRandomValues(new Uint8Array(12)), z = await crypto.subtle.encrypt({ name: 'AES-GCM', iv, additionalData: new TextEncoder().encode(k) }, await this.schluessel, d); await c.put(ORT(k), new Response(new Blob([iv, z]), { headers: { 'Content-Length': String(12 + z.byteLength) } })); } catch { /* kein Platz: beim nächsten Mal wieder laden */ }
  }
  /** Entfernt, was es beim Server nicht mehr gibt. */
  async raeume(gilt: Set<string>) { const c = await this.lager(); for (const q of await c?.keys() ?? []) if (!gilt.has(decodeURIComponent(q.url.split('/').pop()!))) await c!.delete(q); }
}
/** Wie viel in diesem Browser liegt. */
export async function vorratGroesse(): Promise<number> { if (!('caches' in globalThis) || !await caches.has(NAME)) return 0; const c = await caches.open(NAME); let n = 0; for (const q of await c.keys()) n += Number((await c.match(q))?.headers.get('Content-Length') ?? 0); return n; }
export const leereVorrat = async () => { if ('caches' in globalThis) await caches.delete(NAME); };
