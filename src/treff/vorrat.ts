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

const TAFEL = Uint32Array.from({ length: 256 }, (_, n) => { for (let i = 0; i < 8; i++) n = n & 1 ? 0xedb88320 ^ (n >>> 1) : n >>> 1; return n >>> 0; });
export const crc = (d: Uint8Array) => { let c = ~0; for (const b of d) c = TAFEL[(c ^ b) & 255] ^ (c >>> 8); return ~c >>> 0; };
/** ZIP ohne Verkleinern, bei PDFs lohnt es nicht. */
export function packe(D: { name: string; daten: Daten }[]): Daten {
  const teile: Daten[] = [], ende: Daten[] = []; let ort = 0;
  const kopf = (n: number, f: (v: DataView) => void) => { const b = new Uint8Array(n); f(new DataView(b.buffer)); return b; };
  for (const { name, daten } of D) {
    const n = new TextEncoder().encode(name), p = crc(daten), gleich = (v: DataView, a: number) => { v.setUint16(a, 20, true); v.setUint16(a + 2, 0x800, true); v.setUint16(a + 8, 0x5c21, true); v.setUint32(a + 10, p, true); v.setUint32(a + 14, daten.length, true); v.setUint32(a + 18, daten.length, true); v.setUint16(a + 22, n.length, true); };
    ende.push(kopf(46, v => { v.setUint32(0, 0x02014b50, true); v.setUint16(4, 20, true); gleich(v, 6); v.setUint32(42, ort, true); }), n); teile.push(kopf(30, v => { v.setUint32(0, 0x04034b50, true); gleich(v, 4); }), n, daten); ort += 30 + n.length + daten.length;
  }
  const l = ende.reduce((s, x) => s + x.length, 0); teile.push(...ende, kopf(22, v => { v.setUint32(0, 0x06054b50, true); v.setUint16(8, D.length, true); v.setUint16(10, D.length, true); v.setUint32(12, l, true); v.setUint32(16, ort, true); }));
  const z = new Uint8Array(ort + l + 22); let i = 0; for (const x of teile) { z.set(x, i); i += x.length; } return z;
}
