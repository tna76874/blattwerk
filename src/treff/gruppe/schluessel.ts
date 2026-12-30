/** Schlüssel, Einladungen und versiegelte Stücke einer Gruppe.
 *  Alles hängt an der Wurzel, 32 zufälligen Bytes im Browser der Lehrkraft. Daraus entstehen der Schlüssel der Gruppe und je
 *  Mitglied zwei unabhängige Schlüssel: einer öffnet den Server, einer (Ende zu Ende) die Inhalte. Beide stehen nur im
 *  Einladungslink hinter dem #, den der Browser keinem Server zeigt. Gegenstück: blattwerk-treffpunkt/gruppen/gruppen.go. */
import { istServer } from '../adresse'; import { ed25519, x25519 } from '@noble/curves/ed25519.js';
import { auf, b64, b64url, bytes, text, verbinde, vonB64, wuerfle, zu } from '../krypto';
export type B = Uint8Array<ArrayBuffer>;
const K = crypto.subtle;
const hash = async (b: B) => new Uint8Array(await K.digest('SHA-256', b));
export const aes = (k: B) => K.importKey('raw', k, 'AES-GCM', false, ['encrypt', 'decrypt']);
export async function leite(k: B, zweck: string): Promise<B> {
  const q = await K.importKey('raw', k, 'HKDF', false, ['deriveBits']);
  return new Uint8Array(await K.deriveBits({ name: 'HKDF', hash: 'SHA-256', salt: bytes('blattwerk gruppe v1'), info: bytes(zweck) }, q, 256));
}
/** Was unterschrieben wird: jedes Teil mit seiner Länge davor, damit sich nichts verschieben lässt. */
export function satz(...teile: (string | Uint8Array)[]): B {
  return verbinde(...teile.flatMap(t => { const b = typeof t === 'string' ? bytes(t) : t, l = new Uint8Array(4); new DataView(l.buffer).setUint32(0, b.length); return [l, b]; })) as B;
}
const zeichne = (saat: B, ...t: (string | Uint8Array)[]) => ed25519.sign(satz(...t), saat) as B;
const stimmt = (z: Uint8Array, pub: Uint8Array, ...t: (string | Uint8Array)[]) => { try { return ed25519.verify(z, satz(...t), pub); } catch { return false; } };
/** Kennung der Gruppe: Hash des öffentlichen Schlüssels, darum kann niemand einen anderen unterschieben. */
export const kennung = async (pub: Uint8Array) => b64url((await hash(verbinde(bytes('blattwerk gruppe v1'), pub) as B)).subarray(0, 16));
export const serverZeichen = (saat: B, zweck: string, ...t: (string | Uint8Array)[]) => b64(zeichne(saat, 'blattwerk server v1 ' + zweck, ...t));

// ---- Mitglieder
/** Ausweis eines Mitglieds, von der Leitung unterschrieben. l: Leitung. */
export interface Karte { i: string; n: string; s: string; d: string; l?: 1; z: string }
const kartentext = (gruppe: string, k: Omit<Karte, 'z'>) => ['blattwerk karte', gruppe, k.i, k.n, k.s, k.d, k.l ? 'leitung' : ''] as const;
export const pruefeKarte = (gruppe: string, pub: Uint8Array, k: Karte) => typeof k?.i === 'string' && typeof k.n === 'string' && k.n.length <= 40 && stimmt(vonB64(k.z), pub, ...kartentext(gruppe, k));

/** Die geheimen Schlüssel eines Mitglieds, abgeleitet aus dem Ende-zu-Ende-Schlüssel der Einladung. */
export class Ich {
  private constructor(readonly id: string, private saat: B, private tausch: B, readonly s: string, readonly d: string) {}
  static async aus(id: string, e2e: B) { const saat = await leite(e2e, 'unterschrift'), t = await leite(e2e, 'tausch'); return new Ich(id, saat, t, b64(ed25519.getPublicKey(saat)), b64(x25519.getPublicKey(t))); }
  zeichne(...t: (string | Uint8Array)[]) { return b64(zeichne(this.saat, ...t)); }
  private paare = new Map<string, { roh: B; umschlag: Promise<CryptoKey> }>();
  private mit(d: string) { let p = this.paare.get(d); if (!p) { const roh = x25519.getSharedSecret(this.tausch, vonB64(d)) as B; p = { roh, umschlag: leite(roh, 'umschlag').then(aes) }; this.paare.set(d, p); } return p; }
  umschlag(d: string) { return this.mit(d).umschlag; }
  /** Ort eines Eintrags der Datenbank. Wie er heißt, sieht nur, wer ihn lesen darf. */
  async platz(t: string) { return b64url((await leite(this.saat, 'platz ' + t)).subarray(0, 16)); }
  /** Woran nur Absender und Empfänger erkennen, für wen ein Stück ist. Alle anderen, die es aufbewahren, sehen Zufall. */
  async marke(d: string, wozu: string) { return b64((await leite(this.mit(d).roh, 'marke ' + wozu)).subarray(0, 12)); }
}
export const pruefeZeichen = (k: Karte, z: string, ...t: (string | Uint8Array)[]) => stimmt(vonB64(z), vonB64(k.s), ...t);

/** server: wo sich die Gruppe trifft, meist einer, siehe adresse.ts. */
export interface Einladung { server: string[]; pub: B; name: string; id: string; tuer: B; pass: B; e2e: B; daten: B; tor: B; e: number; raum: B; karte: Karte; echt: string }
const packe = (...t: (string | Uint8Array)[]) => verbinde(...t.flatMap(x => { const b = typeof x === 'string' ? bytes(x) : x; if (b.length > 255) throw new Error('zu lang'); return [new Uint8Array([b.length]), b]; }));
export function schreibeEinladung(e: Einladung): string { return b64url(packe('1', serverText(e.server), e.pub, e.name, e.id, e.tuer, e.pass, e.e2e, e.daten, e.tor, String(e.e), e.raum, e.karte.n, e.karte.l ? 'l' : '', vonB64(e.karte.z), e.echt)); }
/** Was in einen Link passt: höchstens 255 Zeichen Adressen. */
const serverText = (l: string[]) => { let t = ''; for (const x of l) if ((t + ' ' + x).length <= 250) t = t ? t + ' ' + x : x; return t; };
/** Liest und prüft eine Einladung; null, wenn irgendetwas daran nicht stimmt. */
export async function liesEinladung(t: string): Promise<Einladung | null> {
  try {
    if (!/^[\w-]{300,1200}$/.test(t)) return null; const b = vonB64(t), l: B[] = []; for (let i = 0; i < b.length;) { const n = b[i]; if (i + 1 + n > b.length) return null; l.push(b.slice(i + 1, i + 1 + n)); i += 1 + n; }
    if (l.length !== 16 || text(l[0]) !== '1') return null; const [, server, pub, name, id, tuer, pass, e2e, daten, tor, e, raum, n, leitung, z, echt] = l; if ([pub, tuer, e2e, daten, tor, raum].some(x => x.length !== 32) || !text(server).split(' ').every(istServer) || !/^\d{1,6}$/.test(text(e))) return null;
    const ich = await Ich.aus(text(id), e2e), karte: Karte = { i: ich.id, n: text(n), s: ich.s, d: ich.d, ...(leitung.length ? { l: 1 as const } : {}), z: b64(z) }, g = await kennung(pub); if (!pruefeKarte(g, pub, karte) || !stimmt(pass, pub, 'blattwerk server v1 pass', g, ich.id, ed25519.getPublicKey(tuer))) return null;
    return { server: text(server).split(' '), pub, name: text(name), id: ich.id, tuer, pass, e2e, daten, tor, e: Number(text(e)), raum, karte, echt: text(echt) };
  } catch { return null; }
}
export const tuerPub = (tuer: B) => ed25519.getPublicKey(tuer);

/** Die Wurzel gibt es nur bei der Lehrkraft. Wer sie hat, leitet die Gruppe. */
export class Wurzel {
  private constructor(readonly saat: B, private schluessel: B, readonly pub: B, readonly gruppe: string, readonly leitung: string) {}
  static async aus(saat: B) { const k = await leite(saat, 'gruppe'), pub = ed25519.getPublicKey(k) as B; return new Wurzel(saat, k, pub, await kennung(pub), b64url((await leite(saat, 'leitung')).subarray(0, 12))); }
  static neu() { return Wurzel.aus(wuerfle(32) as B); }
  server(zweck: string, ...t: string[]) { return serverZeichen(this.schluessel, zweck, ...t); }
  /** Die Gruppe ist gelöscht: Schlüssel und Unterschrift. Nur damit entfernen die Browser, was sie haben. */
  quittung() { return b64(verbinde(this.pub, zeichne(this.schluessel, 'blattwerk server v1 geloescht', this.gruppe))); }
  raum(e: number) { return leite(this.saat, `raum ${e}`); }
  /** person bleibt gleich, wenn jemand einen neuen Link bekommt; so bleibt der Arbeitsstand lesbar. */
  async einladung(server: string[], name: string, m: { id: string; name: string; echt: string; person: string }, e: number): Promise<Einladung> {
    const leitung = m.id === this.leitung, tuer = await leite(this.saat, `tuer ${m.id}`), e2e = await this.e2e(m.id), ich = await Ich.aus(m.id, e2e), k = { i: m.id, n: m.name, s: ich.s, d: ich.d, ...(leitung ? { l: 1 as const } : {}) };
    return { server, pub: this.pub, name, id: m.id, tuer, pass: zeichne(this.schluessel, 'blattwerk server v1 pass', this.gruppe, m.id, tuerPub(tuer)), e2e, daten: await leite(this.saat, `daten ${m.person}`), tor: await leite(this.saat, 'tor'), e, raum: await this.raum(e), karte: { ...k, z: b64(zeichne(this.schluessel, ...kartentext(this.gruppe, k))) }, echt: m.echt };
  }
  e2e(id: string) { return leite(this.saat, `e2e ${id}`); }
}
/** Hat wirklich die Leitung gelöscht? Der Server allein kann das nicht behaupten. Der Schlüssel muss zur Kennung der Gruppe passen. */
export async function echteQuittung(gruppe: string, q: unknown): Promise<boolean> { if (typeof q !== 'string' || q.length > 200) return false; try { const b = vonB64(q), pub = b.slice(0, 32); return b.length === 96 && await kennung(pub) === gruppe && stimmt(b.slice(32), pub, 'blattwerk server v1 geloescht', gruppe); } catch { return false; } }
export const neueKennung = () => b64url(wuerfle(12));

// ---- Versiegelte Stücke: Sie liegen bei allen, lesen kann sie nur, wer in „an“ steht (leer: die ganze Gruppe).
/** a: von wem, p: Platz (Neueres ersetzt Älteres), z: Zeit, e: Nummer des Gruppenschlüssels, an: Marke je Empfänger (kein Name), w: Schlüssel je Empfänger, c: Inhalt, s: Unterschrift. */
export interface Stueck { a: string; p: string; z: number; e: number; an: string[]; w: string[]; c: string; s: string }
export interface Klartext { t: string; [k: string]: unknown }
const kopf = (g: string, x: Pick<Stueck, 'a' | 'p' | 'z' | 'e' | 'an'>) => b64(satz('blattwerk stueck', g, x.a, x.p, String(x.z), String(x.e), x.an.join(',')));
const wozu = (g: string, x: { a: string; p: string; z: number }) => `${g} ${x.a} ${x.p} ${x.z}`;
const siegel = (g: string, x: Omit<Stueck, 's'>) => ['blattwerk siegel', kopf(g, x), x.w.join(','), x.c] as const;
export async function versiegle(g: string, ich: Ich, x: { p: string; z: number; e: number; an: Karte[] }, raum: CryptoKey, klar: Klartext, dazu: Uint8Array = new Uint8Array()): Promise<Stueck> {
  const an = (await Promise.all(x.an.map(async m => ({ d: m.d, t: await ich.marke(m.d, wozu(g, { ...x, a: ich.id })) })))).sort((a, b) => a.t < b.t ? -1 : 1), h = { a: ich.id, p: x.p, z: x.z, e: x.e, an: an.map(k => k.t) }, k = kopf(g, h), b = verbinde(bytes(JSON.stringify(klar)), new Uint8Array(1), dazu) as B; let w: string[] = [], schl = raum;
  if (an.length) { const roh = wuerfle(32) as B; schl = await aes(roh); w = await Promise.all(an.map(async m => b64(await zu(await ich.umschlag(m.d), roh, k)))); }
  const y = { ...h, w, c: b64(await zu(schl, b, k)) }; return { ...y, s: ich.zeichne(...siegel(g, y)) };
}
export const echt = (g: string, x: Stueck, von: Karte) => x.a === von.i && x.w.length === x.an.length && pruefeZeichen(von, x.s, ...siegel(g, x));
export async function oeffne(g: string, ich: Ich, x: Stueck, von: Karte, raum?: CryptoKey): Promise<{ klar: Klartext; dazu: B } | null> {
  const k = kopf(g, x); let schl = raum; if (x.an.length) { const i = x.an.indexOf(await ich.marke(von.d, wozu(g, x))); if (i < 0) return null; schl = await aes(await auf(await ich.umschlag(von.d), vonB64(x.w[i]), k)); } if (!schl) return null;
  const b = await auf(schl, vonB64(x.c), k), i = b.indexOf(0); return { klar: JSON.parse(text(b.subarray(0, i))) as Klartext, dazu: b.slice(i + 1) as B };
}

// ---- Verbindung zwischen zwei Browsern über einen Server: eigener Schlüssel je Verbindung, nach dem Trennen vergessen.
export class Fluechtig {
  private geheim = x25519.utils.randomSecretKey() as B; readonly pub = b64(x25519.getPublicKey(this.geheim));
  async mit(fremd: string, a: string, b: string) { const l = [`${a} ${this.pub}`, `${b} ${fremd}`].sort(); return aes(await leite(x25519.getSharedSecret(this.geheim, vonB64(fremd)) as B, 'sitzung ' + l.join('|'))); }
}
