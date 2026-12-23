/** Leitung zum Treffpunkt: WebRTC zum Rechner der Lehrkraft im selben Netz oder WebSocket zu einem Server.
 *  Der Host spricht kein https. Darum baut der Browser dessen WebRTC-Antwort selbst zusammen, der Fingerabdruck in der Einladung sichert sie (direkt/direkt.go). */
import { b64, bytes, gleich, oeffneUmschlag, PinSeite, text, verbinde, vonB64, wuerfle } from './krypto';
export interface Ziel { art: 'host' | 'server'; adressen: string[]; finger: string }
/** Fingerabdruck des allgemein bekannten Zertifikats, mit dem die PIN-Einwahl beginnt. */
const OFFEN = '1ca065f6b6e9af9ae5af40a64b01e2d4161ec83838db293fb50449c7a1dceccc', WORT = 'blattwerkblattwerkblattwerk', STUECK = 16_000, MAX = 32_000_000;
const hex = (b: Uint8Array) => [...b].map(x => x.toString(16).padStart(2, '0')).join('');
interface Kanal { schreib(t: string): Promise<void>; zu(): void; nimm: (t: string) => void; ende: () => void }

function sdp(adresse: string, finger: string, offen: boolean) {
  const [ip, port] = adresse.split(':'); return `v=0\r\no=- 1 1 IN IP4 0.0.0.0\r\ns=-\r\nt=0 0\r\na=ice-lite\r\na=group:BUNDLE 0\r\nm=application 9 UDP/DTLS/SCTP webrtc-datachannel\r\nc=IN IP4 ${ip}\r\na=mid:0\r\na=ice-ufrag:${offen ? 'pin' : 'bw'}${hex(wuerfle(12))}\r\na=ice-pwd:${WORT}\r\na=fingerprint:sha-256 ${finger.match(/../g)!.join(':').toUpperCase()}\r\na=setup:passive\r\na=sctp-port:5000\r\na=max-message-size:65536\r\na=candidate:1 1 udp 2130706431 ${ip} ${port || 8766} typ host\r\na=end-of-candidates\r\n`;
}
async function funk(adresse: string, finger: string, offen: boolean, halt: AbortSignal): Promise<Kanal> {
  if (!('RTCPeerConnection' in globalThis)) throw new Error('Dieser Browser kann sich nicht direkt verbinden. Nimm einen aktuellen Firefox, Chrome, Edge oder Safari.');
  const pc = new RTCPeerConnection(), d = pc.createDataChannel('b', { negotiated: true, id: 0 }); d.binaryType = 'arraybuffer'; d.bufferedAmountLowThreshold = 200_000; let teile: Uint8Array[] = [], summe = 0, aus = false; const weg = () => { if (aus) return; aus = true; k.ende(); pc.close(); };
  const k: Kanal = { nimm: () => 0, ende: () => 0, zu: weg, async schreib(t) { const b = bytes(t); for (let i = 0; ; i += STUECK) { while (d.bufferedAmount > 800_000) { if (d.readyState !== 'open') throw new Error('getrennt'); await new Promise<void>(r => { const f = () => { d.removeEventListener('bufferedamountlow', f); clearTimeout(u); r(); }, u = setTimeout(f, 1000); d.addEventListener('bufferedamountlow', f); }); } const letztes = i + STUECK >= b.length; d.send(verbinde(new Uint8Array([letztes ? 1 : 0]), b.subarray(i, i + STUECK))); if (letztes) return; } } };
  await pc.setLocalDescription(await pc.createOffer()); await pc.setRemoteDescription({ type: 'answer', sdp: sdp(adresse, finger, offen) });
  await new Promise<void>((ja, nein) => { const f = () => { weg(); nein(new Error('keine Antwort')); }; d.onopen = () => ja(); pc.onconnectionstatechange = () => { if (/failed|closed/.test(pc.connectionState)) f(); }; halt.addEventListener('abort', f, { once: true }); if (halt.aborted) f(); });
  d.onmessage = e => { const b = new Uint8Array(e.data as ArrayBuffer); summe += b.length; if (summe > MAX) return weg(); teile.push(b.subarray(1)); if (b[0] === 1) { const t = text(verbinde(...teile)); teile = []; summe = 0; k.nimm(t); } }; d.onclose = weg; pc.onconnectionstatechange = () => { if (/failed|closed/.test(pc.connectionState)) weg(); }; return k;
}
const lokal = (a: string) => /^(localhost|127\.0\.0\.1)(:|$)/.test(a);
export const serverAdresse = (a: string) => (lokal(a) ? 'http://' : 'https://') + a;
function draht(adresse: string, halt: AbortSignal): Promise<Kanal> {
  return new Promise((ja, nein) => { const w = new WebSocket(`${lokal(adresse) ? 'ws' : 'wss'}://${adresse}/ws`), k: Kanal = { nimm: () => 0, ende: () => 0, zu: () => w.close(), async schreib(t) { if (w.readyState !== 1) throw new Error('getrennt'); w.send(t); } }; let da = false; w.onopen = () => { da = true; ja(k); }; w.onmessage = e => { if (typeof e.data === 'string') k.nimm(e.data); else void (e.data as Blob).text().then(t => k.nimm(t)); }; w.onclose = () => { if (da) k.ende(); else nein(new Error('keine Antwort')); }; halt.addEventListener('abort', () => w.close(), { once: true }); });
}

export class Leitung {
  private nr = 0; private wartet = new Map<number, { ja: (d: never) => void; nein: (e: Error) => void }>(); melde: (t: string, d: never) => void = () => 0; ende: () => void = () => 0; offen = true;
  private constructor(private k: Kanal) {
    k.nimm = t => { const a = JSON.parse(t) as { i?: number; t?: string; d?: never; f?: string }; if (!a.i) { this.melde(a.t ?? '', a.d as never); return; } const w = this.wartet.get(a.i); this.wartet.delete(a.i); if (a.f) w?.nein(new Error(a.f)); else w?.ja(a.d as never); };
    k.ende = () => { this.offen = false; for (const w of this.wartet.values()) w.nein(new Error('Die Verbindung zum Treffpunkt ist abgerissen.')); this.wartet.clear(); this.ende(); };
  }
  /** Probiert alle Adressen gleichzeitig, die erste gewinnt. offen: nur für die Einwahl mit PIN. */
  static async zu(z: Ziel, offen = false, geduld = 9000): Promise<Leitung> {
    const halt = z.adressen.map(() => new AbortController()), uhr = setTimeout(() => halt.forEach(h => h.abort()), geduld);
    try { const [k, i] = await Promise.any(z.adressen.map(async (a, i) => [z.art === 'server' ? await draht(a, halt[i].signal) : await funk(a, offen ? OFFEN : hex(vonB64(z.finger)), offen, halt[i].signal), i] as const)); halt.forEach((h, j) => { if (j !== i) h.abort(); }); return new Leitung(k); }
    catch (e) { const s = (e as AggregateError).errors?.map(x => (x as Error).message).find(t => t !== 'keine Antwort'); throw new Error(s ?? (z.art === 'server' ? 'Der Server antwortet nicht. Stimmt die Adresse, und bist du im Internet?' : 'Der Treffpunkt antwortet nicht. Ist er offen, stimmt die Adresse, und bist du im selben Netz? Fragt der Browser nach Zugriff auf das lokale Netz: erlauben.')); } finally { clearTimeout(uhr); }
  }
  frage<T>(t: string, d?: unknown, geduld = 40_000): Promise<T> { return new Promise<T>((ja, nein) => { if (!this.offen) { nein(new Error('Gerade gibt es keine Verbindung zum Treffpunkt.')); return; } const i = ++this.nr, uhr = setTimeout(() => { this.wartet.delete(i); nein(new Error('Der Treffpunkt antwortet nicht.')); }, geduld); this.wartet.set(i, { ja: x => { clearTimeout(uhr); ja(x as T); }, nein: e => { clearTimeout(uhr); nein(e); } }); this.k.schreib(JSON.stringify({ i, t, d })).catch(() => { this.wartet.delete(i); clearTimeout(uhr); nein(new Error('Die Verbindung zum Treffpunkt ist abgerissen.')); }); }); }
  zu() { this.k.zu(); }
}

/** Wählt sich mit der PIN ein. Beide Seiten beweisen, dass sie die PIN kennen, dabei kommt der echte Fingerabdruck an. */
export async function mitPin(z: Ziel, pin: string, raum: string): Promise<{ ziel: Ziel; schein: string }> {
  const l = await Leitung.zu(z, z.art === 'host'); try {
    const gast = wuerfle(16), a = await l.frage<{ id: string; host: string; y: string }>('pin.1', { raum, gast: b64(gast) }), s = await PinSeite.neu(pin, a.id, gast, vonB64(a.host)), k = await s.geheimnis(vonB64(a.y), s.y, vonB64(a.y));
    const r = await l.frage<{ beweis: string; umschlag: string }>('pin.2', { y: b64(s.y), beweis: b64(k.gast) }); if (!gleich(vonB64(r.beweis), k.host)) throw new Error('Achtung: Hier antwortet nicht der richtige Treffpunkt. Sag deiner Lehrkraft Bescheid.');
    const u = await oeffneUmschlag(k.umschlag, vonB64(r.umschlag)); return { ziel: { ...z, finger: u.ausweis }, schein: u.schein };
  } finally { l.zu(); }
}

// ---- Einladungen: #/t/h~10.1.2.3:8766,192.168.0.4:8766~FINGER~GEHEIM oder #/t/s~treff.schule.de~GEHEIM
const IP = /^(\d{1,3}\.){3}\d{1,3}(:\d{1,5})?$/, NAME = /^(localhost|127\.0\.0\.1|([a-z0-9-]+\.)+[a-z][a-z0-9-]+)(:\d{1,5})?$/;
export const schreibeEinladung = (z: Ziel, link: string) => z.art === 'host' ? `h~${z.adressen.join(',')}~${z.finger}~${link}` : `s~${z.adressen[0]}~${link}`;
export function liesEinladung(t: string): { ziel: Ziel; link: string } | null {
  const p = t.split('~'); if (!p.slice(p[0] === 'h' ? 2 : 2).every(x => /^[\w-]{20,60}$/.test(x))) return null;
  if (p[0] === 'h' && p.length === 4 && p[2].length === 43) { const a = p[1].split(','); return a.length <= 8 && a.every(x => IP.test(x)) ? { ziel: { art: 'host', adressen: a, finger: p[2] }, link: p[3] } : null; }
  return p[0] === 's' && p.length === 3 && NAME.test(p[1]) ? { ziel: { art: 'server', adressen: [p[1]], finger: '' }, link: p[2] } : null;
}
/** Versteht, was man von Hand eintippt: 10.1.2.3, 10.1.2.3:8766, treff.schule.de/7b oder einen ganzen Einladungslink. */
export function liesAdresse(t: string): { ziel: Ziel; raum: string; link?: string } | null {
  t = t.trim(); const e = t.match(/#\/t\/(\S+)$/); if (e) { const x = liesEinladung(e[1]); return x && { ...x, raum: '' }; }
  const [a, ...r] = t.replace(/^(https?|wss?):\/\//i, '').split('/'), raum = decodeURIComponent(r.join('/').replace(/%(?![0-9a-f]{2})/gi, '%25')).trim(), n = a.toLowerCase().replace(/\s/g, '');
  if (IP.test(n) && !lokal(n)) return { ziel: { art: 'host', adressen: [n.includes(':') ? n : n + ':8766'], finger: '' }, raum }; return NAME.test(n) ? { ziel: { art: 'server', adressen: [n], finger: '' }, raum } : null;
}
