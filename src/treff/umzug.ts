/** Umzug: die eigene Sitzung auf ein anderes eigenes Gerät mitnehmen. Das alte Gerät zeigt einen QR-Code und darunter einen Einmalcode, das neue scannt oder tippt.
 *  Beide beweisen einander das Geheimnis aus dem Code (PAKE, krypto.ts), danach ist alles verschlüsselt. Der Server kennt nur die vier Zeichen der Tür, reicht
 *  durch und hebt nichts auf (blattwerk-treffpunkt/gruppen/umzug.go). Bevor etwas hinausgeht, vergleicht der Mensch eine Zahl auf beiden Geräten. */
import { speicher } from '../dom'; import { ablage, type Inhalt, pfad } from '../notizbuch/ablage';
import { aes, auf, b64, b64url, bytes, gleich, PinSeite, RUFZEICHEN, text, vonB64, wuerfle, zu } from './krypto'; import { type Kanal, oeffneKanal } from './leitung'; import { liesServer } from './adresse';

// ---- Was mitgeht
/** Nur der eigene Lernstand. Klassenberichte, Material, laufende Tests, Zustimmungen und alles zum Leiten einer Gruppe bleiben, wo sie sind. */
const MIT = /^(l:|m:|ueb:|uebstufe:|klasse:|frei:|labor:|los($|-)|sitzung-|netzwerk($|:)|notizbuch|(zuletzt|vorwissen|ansichten|tempo|korb|nb:hilfe|nb:stufe|nb:dateien|nb:befehle)$)/;
export const gehtMit = (k: string) => MIT.test(k);
export interface Paket { v: 1; /** Seite, auf der es weitergeht */ seite: string; werte: [string, string][]; dateien: [string, string][]; /** Eigener Platz in einer Gruppe: Dann kommt der Stand von dort. */ link?: string; name?: string; /** Kennungen und Stände der Einträge, die dort ankommen müssen */ stand?: [string, number][] }
const SEITE = /^#\/[\w./,~-]{0,200}$/;
export const seiteOk = (s: unknown): string => typeof s === 'string' && SEITE.test(s) && !/^#\/(umzug|t|treffpunkt|anmelden|lehrkraft|klassenbild|fachbericht|blatt|blaetter|auswertung|material|m)(\/|$)/.test(s) ? s : '#/';
export async function packeStand(seite: string): Promise<Paket> { const a = ablage(); await a.bereit; const werte: Paket['werte'] = []; for (const k of Object.keys(localStorage)) if (k.startsWith('iw:') && gehtMit(k.slice(3))) werte.push([k.slice(3), localStorage.getItem(k)!]); return { v: 1, seite: seiteOk(seite), werte, dateien: [...a.dateien].map(([p, i]) => [p, b64(i)]) }; }
/** Prüft, was von außen kommt. Alles Unbekannte fällt weg. */
export function liesPaket(t: string): Paket {
  const x = JSON.parse(t) as Paket, paare = (l: unknown) => Array.isArray(l) ? l.filter((e): e is [string, string] => Array.isArray(e) && e.length === 2 && typeof e[0] === 'string' && typeof e[1] === 'string') : []; if (x?.v !== 1) throw new Error('Das ist kein Stand aus Blattwerk.');
  return { v: 1, seite: seiteOk(x.seite), werte: paare(x.werte).filter(([k, w]) => { try { JSON.parse(w); return k.length < 200 && gehtMit(k); } catch { return false; } }), dateien: paare(x.dateien).filter(([p]) => p.length < 500 && pfad(p) === p.replace(/\/$/, '') && !!pfad(p)), ...(typeof x.link === 'string' ? { link: x.link.slice(0, 4000), name: String(x.name ?? '').slice(0, 80), stand: (Array.isArray(x.stand) ? x.stand : []).filter(e => Array.isArray(e) && typeof e[0] === 'string' && typeof e[1] === 'number') } : {}) };
}
/** In Worten, was in einem Paket steckt. */
export function inhalt(p: Paket): string[] {
  const j = <T>(w: string) => JSON.parse(w) as T | null, n = p.werte.filter(([k, w]) => /^[lm]:/.test(k) && j<{ ok?: boolean }>(w)?.ok).length, ueb = p.werte.filter(([k]) => k.startsWith('ueb:')).reduce((s, [, w]) => s + Object.values(j<Record<string, number>>(w) ?? {}).reduce((a, x) => a + (Number(x) || 0), 0), 0), los = p.werte.filter(([k, w]) => /^los(-(?!verlauf)|$)/.test(k) && (j<{ n?: number }>(w)?.n ?? 0) > 0).reduce((s, [, w]) => s + j<{ n: number }>(w)!.n, 0), d = p.dateien.filter(([x]) => !x.endsWith('/')).length;
  const l = [[n, 'gelöste Aufgabe', 'gelöste Aufgaben'], [ueb, 'richtige Antwort unter „Mehr üben“', 'richtige Antworten unter „Mehr üben“'], [los, 'Antwort aus „Wo stehe ich?“', 'Antworten aus „Wo stehe ich?“'], [d, 'Datei', 'Dateien']] as const; const t = l.filter(x => x[0]).map(([z, e, m]) => `${z} ${z === 1 ? e : m}`); if (p.werte.some(([k]) => /^(notizbuch|frei:|netzwerk)/.test(k))) t.push('deine Programme'); return t;
}
/** Führt zwei Stände zusammen: Gelöstes bleibt gelöst, beim Zählen gilt das Größere, sonst das Mitgebrachte. */
export function vereineWert(k: string, hier: string | null, neu: string): string {
  if (hier === null || hier === neu) return neu; try { const a = JSON.parse(hier), b = JSON.parse(neu);
    if (/^[lm]:/.test(k)) return a?.ok && !b?.ok ? hier : neu;
    if (k.startsWith('ueb:')) { const r: Record<string, number> = { ...a }; for (const [s, n] of Object.entries(b as Record<string, number>)) r[s] = Math.max(r[s] ?? 0, n); return JSON.stringify(r); }
    if (/^los($|-)/.test(k)) return (a?.n ?? 0) > (b?.n ?? 0) ? hier : neu;
    if (k === 'vorwissen' && Array.isArray(a) && Array.isArray(b)) return JSON.stringify([...new Map([...a, ...b].map(x => [JSON.stringify(x), x])).values()].slice(-8)); } catch { /* beschädigt: das Mitgebrachte */ } return neu;
}
/** Übernimmt ein Paket. Eine andere Datei mit gleichem Namen bleibt unter neuem Namen erhalten. */
export async function uebernimm(p: Paket) {
  for (const [k, w] of p.werte) { const da = speicher.lies<unknown>(k, null); speicher.setze(k, JSON.parse(vereineWert(k, da === null ? null : JSON.stringify(da), w))); }
  const a = ablage(); await a.bereit; const setze: [string, Inhalt][] = []; for (const [n, i] of p.dateien) { const b = vonB64(i) as Inhalt, da = a.dateien.get(n); if (da && !gleich(da, b)) { const m = n.match(/^(.*?)(\.[^./]*)?$/)!; let neu = '', z = 1; do neu = `${m[1]} (vorher${z > 1 ? ' ' + z : ''})${m[2] ?? ''}`; while (++z < 99 && a.dateien.has(neu)); setze.push([neu, da]); } setze.push([n, b]); } return setze.length ? a.uebernimm({ setze, weg: [] }) : [];
}
/** Entfernt den eigenen Stand aus diesem Browser, für den Computer in der Schule. */
export async function raeumeHier() { for (const k of Object.keys(localStorage)) if (k.startsWith('iw:') && gehtMit(k.slice(3))) localStorage.removeItem(k); const a = ablage(); await a.bereit; a.uebernimm({ setze: [], weg: [...a.dateien.keys()] }); }

// ---- Packen
const MAX = 80_000_000, STUECK = 400_000;
const lies = async (b: Uint8Array, s: CompressionStream | DecompressionStream) => { const r = (new Blob([b as Inhalt]).stream().pipeThrough(s as unknown as ReadableWritablePair<Uint8Array, Uint8Array>)).getReader(), t: Uint8Array[] = []; let n = 0; for (;;) { const { done, value } = await r.read(); if (done) break; n += value.length; if (n > MAX) { void r.cancel(); throw new Error('Das ist zu viel auf einmal.'); } t.push(value); } const aus = new Uint8Array(n); let i = 0; for (const x of t) { aus.set(x, i); i += x.length; } return aus; };
export const drueck = (p: Paket) => lies(bytes(JSON.stringify(p)), new CompressionStream('deflate-raw')), entfalte = async (b: Uint8Array) => liesPaket(text(await lies(b, new DecompressionStream('deflate-raw'))));
/** Ohne Server: Passt der Stand in einen QR-Code? Sonst ''. */
export async function alsLink(p: Paket) { const t = b64url(await drueck(p)); return t.length <= 1500 ? t : ''; }
export const ausLink = (t: string) => entfalte(vonB64(t));

// ---- Der Code
const GEHEIM = 4, TUER = 4, Z = RUFZEICHEN;
export const neuesGeheimnis = () => { let s = ''; while (s.length < GEHEIM) { const x = wuerfle(1)[0]; if (x < 250) s += Z[x % Z.length]; } return s; };
/** ABCD-EFGH, vorn die Tür, hinten das Geheimnis. Kleinbuchstaben, Leerzeichen und Striche sind egal. */
export function liesCode(t: string): { tuer: string; geheim: string } | null { const c = t.toUpperCase().replace(/[\s–-]/g, ''); return c.length === TUER + GEHEIM && [...c].every(x => Z.includes(x)) ? { tuer: c.slice(0, TUER), geheim: c.slice(TUER) } : null; }
/** Im QR-Code steht ein langes Geheimnis, das niemand raten kann. */
export const adresse = (server: string, tuer: string, lang: string) => `#/umzug/${server}/${tuer}.${lang}`;
export function liesAdresse(t: string): { server: string; tuer: string; geheim: string } | null { const m = t.match(/^(.+)\/([A-Z0-9]{4})\.([\w-]{22})$/); return m && liesServer(m[1]) ? { server: m[1], tuer: m[2], geheim: m[3] } : null; }

// ---- Verbindung
type Oeffner = (server: string) => Promise<Kanal>; interface Meldung { t: string; was?: string; id?: string; d?: string; f?: string }
const WEG = 'Die Verbindung zum anderen Gerät ist weg. Fang noch einmal an.', WO = (tuer: string) => 'umzug ' + tuer;
/** Nachrichten der Reihe nach lesen. */
class Post {
  private da: Meldung[] = []; private wach = () => {}; private aus = false;
  constructor(readonly k: Kanal) { k.ende = () => { this.aus = true; this.wach(); }; k.nimm = m => { try { this.da.push(JSON.parse(m) as Meldung); } catch { /* unlesbar */ } this.wach(); }; }
  async naechste(ms: number, ende = WEG): Promise<Meldung> { const bis = Date.now() + ms; for (;;) { const x = this.da.shift(); if (x?.t === 'nein') throw new Error(x.f || WEG); if (x) return x; if (this.aus || Date.now() >= bis) throw new Error(ende); await new Promise<void>(r => { const u = setTimeout(r, Math.max(1, bis - Date.now())); this.wach = () => { clearTimeout(u); r(); }; }); } }
  sag(was: string, x: object = {}) { return this.k.schreib(JSON.stringify({ t: 'umzug', was, ...x })); }
  schick(x: object) { return this.sag('p', { d: JSON.stringify(x) }); }
}
const ALT = 'Dieser Treffpunkt kann noch keinen Umzug. Er braucht eine neuere Fassung.';
async function verbinde(server: string, oeffne: Oeffner) { const p = new Post(await oeffne(server)); try { if ((await p.naechste(9000)).t !== 'frage') throw new Error(ALT); return p; } catch (e) { p.k.zu(); throw e; } }
async function paket<T>(p: Post, ms: number): Promise<T> { for (;;) { const m = await p.naechste(ms); if (m.t !== 'umzug') continue; if (m.was === 'weg') throw new Error(WEG); if (m.was === 'p' && typeof m.d === 'string') { const x = JSON.parse(m.d) as T & { f?: string }; if (x && typeof x === 'object' && typeof x.f === 'string') throw new Error(x.f.slice(0, 200)); return x; } } }
const festgelegt = async (y: Uint8Array) => b64(new Uint8Array(await crypto.subtle.digest('SHA-256', bytes('blattwerk umzug punkt ' + b64(y)))));
/** Zwei Ziffern, die nur zeigen kann, wer dasselbe Geheimnis kennt und an derselben Verbindung hängt. */
const zahlVon = async (u: Inhalt) => { const h = new Uint8Array(await crypto.subtle.digest('SHA-256', bytes('blattwerk umzug zahl ' + b64(u)))); return String(10 + ((h[0] << 16 | h[1] << 8 | h[2]) % 90)); };

export interface Angebot { tuer: string; code: string; lang: string; /** Wartet auf das andere Gerät. Falsche Versuche werden still abgewiesen. */ gast(): Promise<Gast>; zu(): void }
export interface Gast { zahl: string; schicke(p: Paket, fortschritt?: (teil: number) => void): Promise<void>; /** Wartet, bis dort alles da ist. */ fertig(ms?: number): Promise<void>; ablehnen(): Promise<void> }
/** Altes Gerät: Tür öffnen. */
export async function biete(server: string, oeffne: Oeffner = oeffneKanal): Promise<Angebot> {
  const p = await verbinde(server, oeffne), geheim = neuesGeheimnis(), lang = b64url(wuerfle(16)); await p.sag('auf'); const m = await p.naechste(9000, ALT).catch(e => { p.k.zu(); throw new Error((e as Error).message === WEG ? ALT : (e as Error).message); }); if (m.was !== 'tuer' || !m.id) { p.k.zu(); throw new Error(ALT); } const tuer = m.id; let falsch = 0;
  const pruefe = async (): Promise<Gast | null> => {
    const a = await paket<{ g: string; q?: number }>(p, 20_000), gast = vonB64(String(a.g)), host = wuerfle(16) as Inhalt; if (gast.length !== 16) return null; const s = await PinSeite.neu(a.q ? lang : geheim, WO(tuer), gast, host); await p.schick({ h: b64(host) });
    // Das neue Gerät legt sich auf seinen Punkt fest, bevor es den hiesigen sieht. Sonst könnte jemand dazwischen so lange rechnen, bis beide Zahlen gleich sind.
    const c = await paket<{ c: string }>(p, 20_000); await p.schick({ y: b64(s.y) });
    const b = await paket<{ y: string; b: string }>(p, 20_000), y = vonB64(String(b.y)); if (String(c.c) !== await festgelegt(y)) return null; const g = await s.geheimnis(y, y, s.y); if (!gleich(vonB64(String(b.b)), g.gast)) return null; const k = await aes(g.umschlag); await p.schick({ b: b64(g.host) });
    const lese = async (was: string, ms: number) => { const x = await paket<{ z: string }>(p, ms); if (text(await auf(k, vonB64(String(x.z)), 'gast ' + was)) !== was) throw new Error(WEG); };
    return { zahl: await zahlVon(g.umschlag), async schicke(x, fort) { const b = await drueck(x), n = Math.max(1, Math.ceil(b.length / STUECK)); for (let i = 0; i < n; i++) { await p.schick({ i, n, z: b64(await zu(k, b.slice(i * STUECK, (i + 1) * STUECK) as Inhalt, `host ${i} ${n}`)) }); await lese('da ' + i, 60_000); fort?.((i + 1) / n); } }, fertig: async (ms = 600_000) => { await lese('fertig', ms); }, ablehnen: async () => { await p.sag('raus'); } };
  };
  return { tuer, lang, code: `${tuer}-${geheim}`, zu: () => p.k.zu(), async gast() {
    for (;;) { const m = await p.naechste(6 * 60_000, 'Der Code ist abgelaufen.'); if (m.was !== 'da') continue; let g: Gast | null = null; try { g = await pruefe(); } catch (e) { if ((e as Error).message !== WEG) console.warn(e); } if (g) return g; if (++falsch >= 3) { p.k.zu(); throw new Error('Dreimal kam ein falscher Code. Nimm zur Sicherheit einen neuen.'); } await p.schick({ f: 'Der Code stimmt nicht. Schau noch einmal genau hin.' }).catch(() => 0); await p.sag('raus'); }
  } };
}
export interface Abholung { zahl: string; hole(fortschritt?: (teil: number) => void): Promise<Paket>; fertig(): Promise<void>; zu(): void }
/** Neues Gerät: mit dem Code anklopfen. */
export async function hole(server: string, tuer: string, geheim: string, oeffne: Oeffner = oeffneKanal): Promise<Abholung> {
  const p = await verbinde(server, oeffne); try {
    await p.sag('an', { id: tuer }); const m = await p.naechste(9000, ALT); if (m.was !== 'da') throw new Error(ALT); const gast = wuerfle(16) as Inhalt; await p.schick({ g: b64(gast), ...(geheim.length > GEHEIM ? { q: 1 } : {}) });
    const a = await paket<{ h: string }>(p, 20_000), s = await PinSeite.neu(geheim, WO(tuer), gast, vonB64(String(a.h))); await p.schick({ c: await festgelegt(s.y) }); const y = vonB64(String((await paket<{ y: string }>(p, 20_000)).y)), g = await s.geheimnis(y, s.y, y); await p.schick({ y: b64(s.y), b: b64(g.gast) }); const r = await paket<{ b: string }>(p, 20_000); if (!gleich(vonB64(String(r.b)), g.host)) throw new Error('Achtung: Hier antwortet nicht dein anderes Gerät.');
    const k = await aes(g.umschlag), sag = async (was: string) => p.schick({ z: b64(await zu(k, bytes(was) as Inhalt, 'gast ' + was)) });
    return { zahl: await zahlVon(g.umschlag), zu: () => p.k.zu(), fertig: () => sag('fertig'), async hole(fort) { const teile: Uint8Array[] = []; let n = 1; for (let i = 0; i < n; i++) { const x = await paket<{ i: number; n: number; z: string }>(p, i ? 60_000 : 5 * 60_000); if (x.i !== i || !(x.n >= 1 && x.n <= 200) || i && x.n !== n) throw new Error(WEG); n = x.n; teile.push(await auf(k, vonB64(x.z), `host ${i} ${n}`)); await sag('da ' + i); fort?.((i + 1) / n); } const b = new Uint8Array(teile.reduce((s, x) => s + x.length, 0)); let j = 0; for (const x of teile) { b.set(x, j); j += x.length; } return entfalte(b); } };
  } catch (e) { p.k.zu(); throw e; }
}
