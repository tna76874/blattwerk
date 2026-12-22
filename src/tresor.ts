/** Verschlüsselte Lösungen. Im Projekt liegt nur Geheimtext; ohne Code von der Lehrkraft ist er nicht lesbar.
 *  Jede Aufgabe hat einen eigenen AES-256-Schlüssel. Er ist zweimal eingepackt: mit dem Code der Aufgabe und mit dem Code des Blatts. */
export const RUNDEN = 2_000_000;
export interface Paket { iv: string; ct: string }
export interface Tresor { v: 2; blatt: string; titel: string; salz: string; runden: number; alles: Paket; aufgaben: { n: number; schluessel: Paket; inhalt: Paket }[] }
/** Fertiges HTML einer Aufgabe. Formeln stehen als LaTeX in span.fm. */
export interface Inhalt { html: string }
const enc = new TextEncoder(), dec = new TextDecoder();
/** Vor dem Verschlüsseln packen: Geheimtext lässt sich nicht mehr verkleinern. */
const strom = async (d: Uint8Array<ArrayBuffer>, s: CompressionStream | DecompressionStream) => new Uint8Array(await new Response(new Blob([d]).stream().pipeThrough(s)).arrayBuffer());
const b64 = (b: ArrayBuffer | Uint8Array) => { const u = new Uint8Array(b as ArrayBuffer); let s = ''; for (let i = 0; i < u.length; i += 32768) s += String.fromCharCode(...u.subarray(i, i + 32768)); return btoa(s); };
const roh = (s: string) => Uint8Array.from(atob(s), c => c.charCodeAt(0));
/** Kleinschreibung, Leerzeichen und fehlende Striche sind egal. Buchstaben, die es in Codes nicht gibt, werden als die ähnliche Ziffer gelesen. */
const GLEICH: Record<string, string> = { S: '5', B: '8', Z: '2', G: '6' };
export const saubererCode = (s: string) => s.toUpperCase().replace(/[^A-Z0-9]/g, '').replace(/[SBZG]/g, c => GLEICH[c]);
const aes = (k: Uint8Array<ArrayBuffer>) => crypto.subtle.importKey('raw', k, 'AES-GCM', false, ['encrypt', 'decrypt']);
async function ausCode(code: string, salz: Uint8Array<ArrayBuffer>, runden: number) { return crypto.subtle.deriveKey({ name: 'PBKDF2', hash: 'SHA-256', salt: salz, iterations: runden }, await crypto.subtle.importKey('raw', enc.encode(saubererCode(code)), 'PBKDF2', false, ['deriveKey']), { name: 'AES-GCM', length: 256 }, false, ['encrypt', 'decrypt']); }
/** Der Ort (Blatt und Aufgabe) ist mit gesichert: Pakete lassen sich nicht vertauschen. */
const auf = async (k: CryptoKey, p: Paket, ort: string) => new Uint8Array(await crypto.subtle.decrypt({ name: 'AES-GCM', iv: roh(p.iv), additionalData: enc.encode(ort) }, k, roh(p.ct)));
/** Öffnet mit einem Code, was dazu passt: alle Aufgaben, eine Aufgabe oder nichts (leere Map). */
export async function oeffne(t: Tresor, code: string): Promise<Map<number, Inhalt>> {
  const k = await ausCode(code, roh(t.salz), t.runden), r = new Map<number, Inhalt>(), lies = async (a: Tresor['aufgaben'][number], s: Uint8Array<ArrayBuffer>) => { r.set(a.n, JSON.parse(dec.decode(await strom(await auf(await aes(s), a.inhalt, `${t.blatt}/${a.n}`), new DecompressionStream('deflate-raw')))) as Inhalt); };
  const alles = await auf(k, t.alles, `${t.blatt}/alles`).catch(() => null);
  if (alles) { for (const [i, a] of t.aufgaben.entries()) await lies(a, alles.slice(i * 32, i * 32 + 32)); return r; }
  for (const a of t.aufgaben) { const s = await auf(k, a.schluessel, `${t.blatt}/${a.n}/schluessel`).catch(() => null); if (s) await lies(a, s); } return r;
}
/** Nur für das Erzeugen auf dem Rechner der Lehrkraft. haupt = Hauptschlüssel. Gleicher Inhalt ergibt dieselbe Datei. */
export async function verschliesse(blatt: string, titel: string, codes: { alles: string; aufgaben: string[] }, inhalte: Inhalt[], haupt: Uint8Array<ArrayBuffer>, runden = RUNDEN, alt?: Tresor): Promise<Tresor> {
  const mk = await crypto.subtle.importKey('raw', haupt, { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']), leite = async (z: string, d: Uint8Array = new Uint8Array()) => { const a = enc.encode(`tresor|${z}|${blatt}|`), b = new Uint8Array(a.length + d.length); b.set(a); b.set(d, a.length); return new Uint8Array(await crypto.subtle.sign('HMAC', mk, b)); };
  // Der Startwert hängt vom Klartext ab: Mit demselben Schlüssel wird nie zweimal Verschiedenes unter demselben Startwert verschlüsselt.
  const zu = async (k: CryptoKey, d: Uint8Array<ArrayBuffer>, ort: string): Promise<Paket> => { const iv = (await leite('iv|' + ort, d)).slice(0, 12); return { iv: b64(iv), ct: b64(await crypto.subtle.encrypt({ name: 'AES-GCM', iv, additionalData: enc.encode(ort) }, k, d)) }; };
  const salz = (await leite('salz')).slice(0, 16), s64 = b64(salz), gleich = alt?.salz === s64 && alt.runden === runden && alt.blatt === blatt;
  // Schlüssel einpacken kostet Rechenzeit. Der Startwert hängt vom Code und vom Schlüssel ab: Ist er gleich geblieben, gilt das alte Paket weiter.
  const packe = async (code: string, d: Uint8Array<ArrayBuffer>, ort: string, vorher?: Paket): Promise<Paket> => { const iv = (await leite(`iv|${ort}|${saubererCode(code)}`, d)).slice(0, 12); if (gleich && vorher?.iv === b64(iv)) return vorher; return { iv: b64(iv), ct: b64(await crypto.subtle.encrypt({ name: 'AES-GCM', iv, additionalData: enc.encode(ort) }, await ausCode(code, salz, runden), d)) }; };
  const ks = await Promise.all(inhalte.map((_, i) => leite('inhalt|' + (i + 1)))), alles = new Uint8Array(ks.length * 32); ks.forEach((s, i) => alles.set(s, i * 32));
  const aufgaben = await Promise.all(inhalte.map(async (inh, i) => { const n = i + 1; return { n, schluessel: await packe(codes.aufgaben[i], ks[i], `${blatt}/${n}/schluessel`, alt?.aufgaben[i]?.schluessel), inhalt: await zu(await aes(ks[i]), await strom(enc.encode(JSON.stringify(inh)), new CompressionStream('deflate-raw')), `${blatt}/${n}`) }; }));
  return { v: 2, blatt, titel, salz: s64, runden, alles: await packe(codes.alles, alles, `${blatt}/alles`, alt?.alles), aufgaben };
}
