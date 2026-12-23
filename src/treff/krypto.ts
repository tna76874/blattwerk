/** Verschlüsselung für den Treffpunkt. Passwort, Rettungscode und Schlüssel verlassen den Browser nie im Klartext.
 *  Gegenstück: blattwerk-treffpunkt/kern (pin.go, sitzung.go). */
import { ristretto255, ristretto255_hasher } from '@noble/curves/ed25519.js';
type B = Uint8Array<ArrayBuffer>;
export const bytes = (t: string) => new TextEncoder().encode(t) as B, text = (b: Uint8Array) => new TextDecoder().decode(b), wuerfle = (n: number) => crypto.getRandomValues(new Uint8Array(n));
export const b64 = (b: Uint8Array) => { let s = ''; for (let i = 0; i < b.length; i += 8192) s += String.fromCharCode(...b.subarray(i, i + 8192)); return btoa(s); };
export const vonB64 = (s: string) => Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/')), c => c.charCodeAt(0)) as B;
export const b64url = (b: Uint8Array) => b64(b).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
const K = crypto.subtle, hash = async (b: B, art = 'SHA-256') => new Uint8Array(await K.digest(art, b));
export const sha = async (t: string) => b64url(await hash(bytes(t)));
export const verbinde = (...t: Uint8Array[]) => { const r = new Uint8Array(t.reduce((s, x) => s + x.length, 0)); let i = 0; for (const x of t) { r.set(x, i); i += x.length; } return r; };
const hmac = async (k: B, t: string) => new Uint8Array(await K.sign('HMAC', await K.importKey('raw', k, { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']), bytes(t)));
const hkdf = async (k: B, zweck: string) => { const q = await K.importKey('raw', k, 'HKDF', false, ['deriveBits']); return new Uint8Array(await K.deriveBits({ name: 'HKDF', hash: 'SHA-256', salt: bytes('blattwerk-treffpunkt v1'), info: bytes(zweck) }, q, 256)); };
const aes = (k: B) => K.importKey('raw', k, 'AES-GCM', false, ['encrypt', 'decrypt']);
export async function zu(k: CryptoKey, klar: B, dazu: string): Promise<B> { const iv = wuerfle(12); return verbinde(iv, new Uint8Array(await K.encrypt({ name: 'AES-GCM', iv, additionalData: bytes(dazu) }, k, klar))); }
export async function auf(k: CryptoKey, b: B, dazu: string): Promise<B> { return new Uint8Array(await K.decrypt({ name: 'AES-GCM', iv: b.slice(0, 12), additionalData: bytes(dazu) }, k, b.slice(12))); }

// ---- Einwahl mit PIN (Muster CPace über ristretto255)
const PIN = 'blattwerk-treffpunkt pin v1', mitLaenge = (...t: Uint8Array[]) => verbinde(...t.flatMap(x => { const l = new Uint8Array(4); new DataView(l.buffer).setUint32(0, x.length); return [l, x]; }));
export class PinSeite {
  y: B; private x: bigint;
  private constructor(g: InstanceType<typeof ristretto255.Point>, saat: Uint8Array, private gast: Uint8Array, private host: Uint8Array) { let n = 0n; for (let i = 63; i >= 0; i--) n = n << 8n | BigInt(saat[i]); this.x = n % ristretto255.Point.Fn.ORDER; this.y = g.multiply(this.x).toBytes() as B; }
  static async neu(pin: string, raum: string, gast: Uint8Array, host: Uint8Array, saat: Uint8Array = wuerfle(64)) { return new PinSeite(ristretto255_hasher.deriveToCurve!(await hash(mitLaenge(bytes(PIN), bytes(pin), bytes(raum), gast, host), 'SHA-512')) as InstanceType<typeof ristretto255.Point>, saat, gast, host); }
  /** Drei Schlüssel: Beweis des Gasts, Beweis des Hosts, Umschlag. yGast und yHost in dieser Reihenfolge. */
  async geheimnis(fremd: Uint8Array, yGast: Uint8Array, yHost: Uint8Array) {
    const p = ristretto255.Point.fromBytes(fremd); if (p.is0()) throw new Error('unzulässiger Punkt');
    const h = await hash(mitLaenge(bytes(PIN + ' schluessel'), this.gast, this.host, p.multiply(this.x).toBytes(), yGast, yHost), 'SHA-512'); return { gast: await hmac(h, 'gast'), host: await hmac(h, 'host'), umschlag: await hmac(h, 'umschlag') };
  }
}
export const gleich = (a: Uint8Array, b: Uint8Array) => a.length === b.length && a.reduce((s, x, i) => s | (x ^ b[i]), 0) === 0;
export const oeffneUmschlag = async (k: B, b: B) => JSON.parse(text(await auf(await aes(k), b, ''))) as { schein: string; ausweis: string };

// ---- Konto
export const RUNDEN = 1_000_000; const RUFZEICHEN = 'ACDEFHJKLMNPQRTUVWXY34679';
/** Aus dem Passwort werden zwei unabhängige Schlüssel: einer zum Anmelden, einer schließt das Bündel auf. */
export async function ausPasswort(pass: string, raum: string, name: string, runden = RUNDEN) {
  const q = await K.importKey('raw', bytes(pass.normalize('NFC')), 'PBKDF2', false, ['deriveBits']), m = new Uint8Array(await K.deriveBits({ name: 'PBKDF2', hash: 'SHA-256', salt: await hash(bytes(`blattwerk-treffpunkt|${raum}|${name}`)), iterations: runden }, q, 256));
  return { nachweis: b64(await hkdf(m, 'anmelden')), riegel: await aes(await hkdf(m, 'buendel')) };
}
export function neuerRettungscode() { let s = ''; while (s.length < 20) { const x = wuerfle(1)[0]; if (x < 250) s += RUFZEICHEN[x % 25]; } return s.match(/.{4}/g)!.join('-'); }
export async function ausRettung(code: string, raum: string, name: string) { const m = await hash(bytes(`rettung|${raum}|${name}|${code.toUpperCase().replace(/[^A-Z0-9]/g, '')}`)); return { nachweis: b64(await hkdf(m, 'retten')), riegel: await aes(await hkdf(m, 'rettung')) }; }
export interface Bund { daten: string; privat: JsonWebKey; pub: string }
export async function neuerBund(): Promise<Bund> { const p = await K.generateKey({ name: 'ECDH', namedCurve: 'P-256' }, true, ['deriveBits']); return { daten: b64(wuerfle(32)), privat: await K.exportKey('jwk', p.privateKey), pub: b64(new Uint8Array(await K.exportKey('raw', p.publicKey))) }; }
export const packe = async (b: Bund, riegel: CryptoKey) => b64(await zu(riegel, bytes(JSON.stringify(b)), 'buendel'));
export const packeAus = async (s: string, riegel: CryptoKey) => JSON.parse(text(await auf(riegel, vonB64(s), 'buendel'))) as Bund;

/** Alles, was ein angemeldetes Konto verschlüsselt: eigener Arbeitsstand und Nachrichten an andere. */
export class Schluessel {
  private paare = new Map<string, Promise<CryptoKey>>();
  private constructor(private lager: CryptoKey, private namen: B, private privat: CryptoKey, readonly pub: string) {}
  static async aus(b: Bund) { const d = vonB64(b.daten); return new Schluessel(await aes(await hkdf(d, 'stand')), await hkdf(d, 'namen'), await K.importKey('jwk', b.privat, { name: 'ECDH', namedCurve: 'P-256' }, false, ['deriveBits']), b.pub); }
  /** So heißt ein Eintrag beim Treffpunkt: ohne Schlüssel nicht zu erraten. */
  async name(k: string) { return b64url(await hmac(this.namen, k)); }
  async packe(k: string, art: 'j' | 'b' | 'weg', inhalt: Uint8Array) { return b64(await zu(this.lager, verbinde(bytes(JSON.stringify({ k, art })), new Uint8Array(1), inhalt), await this.name(k))); }
  async packeAus(name: string, w: string) { const b = await auf(this.lager, vonB64(w), name), i = b.indexOf(0), { k, art } = JSON.parse(text(b.subarray(0, i))) as { k: string; art: 'j' | 'b' | 'weg' }; return { k, art, inhalt: b.slice(i + 1) as B }; }
  private paar(pub: string) { let p = this.paare.get(pub); if (!p) { p = (async () => aes(await hkdf(new Uint8Array(await K.deriveBits({ name: 'ECDH', public: await K.importKey('raw', vonB64(pub), { name: 'ECDH', namedCurve: 'P-256' }, false, []) }, this.privat, 256)), 'nachricht')))(); this.paare.set(pub, p); } return p; }
  async schreibe(pub: string, dazu: string, t: string) { return b64(await zu(await this.paar(pub), bytes(t), dazu)); }
  async lies(pub: string, dazu: string, c: string) { return text(await auf(await this.paar(pub), vonB64(c), dazu)); }
  /** Prüfzeichen für zwei Personen: Steht bei beiden dasselbe, hat niemand die Schlüssel vertauscht. */
  async pruefzeichen(pub: string) { const h = await hash(bytes([this.pub, pub].sort().join('|'))); return [...h.slice(0, 8)].map(x => RUFZEICHEN[x % 25]).join('').replace(/^(.{4})/, '$1-'); }
}
