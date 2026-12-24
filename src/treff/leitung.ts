/** Verbindung zu einem Server: WebRTC zu einem Rechner im selben Netz oder WebSocket ins Internet. Danach ist beides dasselbe.
 *  Der Rechner im Schulnetz spricht kein https. Darum baut der Browser dessen WebRTC-Antwort selbst zusammen, der Fingerabdruck sichert sie (direkt/direkt.go). */
import { liesServer, webAdresse } from './adresse'; import { bytes, text, verbinde, vonB64, wuerfle } from './krypto';
/** Fingerabdruck des allgemein bekannten Zertifikats, mit dem die PIN-Einwahl beginnt. */
const OFFEN = '1ca065f6b6e9af9ae5af40a64b01e2d4161ec83838db293fb50449c7a1dceccc', WORT = 'blattwerkblattwerkblattwerk', STUECK = 16_000, MAX = 32_000_000;
const hex = (b: Uint8Array) => [...b].map(x => x.toString(16).padStart(2, '0')).join('');
export interface Kanal { schreib(t: string): Promise<void>; stau(): number; zu(): void; nimm: (t: string) => void; ende: () => void }

function sdp(adresse: string, finger: string, offen: boolean) {
  const [ip, port] = adresse.split(':'); return `v=0\r\no=- 1 1 IN IP4 0.0.0.0\r\ns=-\r\nt=0 0\r\na=ice-lite\r\na=group:BUNDLE 0\r\nm=application 9 UDP/DTLS/SCTP webrtc-datachannel\r\nc=IN IP4 ${ip}\r\na=mid:0\r\na=ice-ufrag:${offen ? 'pin' : 'bw'}${hex(wuerfle(12))}\r\na=ice-pwd:${WORT}\r\na=fingerprint:sha-256 ${finger.match(/../g)!.join(':').toUpperCase()}\r\na=setup:passive\r\na=sctp-port:5000\r\na=max-message-size:65536\r\na=candidate:1 1 udp 2130706431 ${ip} ${port || 8766} typ host\r\na=end-of-candidates\r\n`;
}
async function funk(adresse: string, finger: string, offen: boolean, halt: AbortSignal): Promise<Kanal> {
  if (!('RTCPeerConnection' in globalThis)) throw new Error('Dieser Browser kann sich nicht direkt verbinden. Nimm einen aktuellen Firefox, Chrome, Edge oder Safari.');
  const pc = new RTCPeerConnection(), d = pc.createDataChannel('b', { negotiated: true, id: 0 }); d.binaryType = 'arraybuffer'; d.bufferedAmountLowThreshold = 200_000; let teile: Uint8Array[] = [], summe = 0, aus = false; const weg = () => { if (aus) return; aus = true; k.ende(); pc.close(); };
  const k: Kanal = { nimm: () => 0, ende: () => 0, stau: () => d.bufferedAmount, zu: weg, async schreib(t) { const b = bytes(t); for (let i = 0; ; i += STUECK) { while (d.bufferedAmount > 800_000) { if (d.readyState !== 'open') throw new Error('getrennt'); await new Promise<void>(r => { const f = () => { d.removeEventListener('bufferedamountlow', f); clearTimeout(u); r(); }, u = setTimeout(f, 1000); d.addEventListener('bufferedamountlow', f); }); } const letztes = i + STUECK >= b.length; d.send(verbinde(new Uint8Array([letztes ? 1 : 0]), b.subarray(i, i + STUECK))); if (letztes) return; } } };
  await pc.setLocalDescription(await pc.createOffer()); await pc.setRemoteDescription({ type: 'answer', sdp: sdp(adresse, finger, offen) });
  await new Promise<void>((ja, nein) => { const f = () => { weg(); nein(new Error('keine Antwort')); }; d.onopen = () => ja(); pc.onconnectionstatechange = () => { if (/failed|closed/.test(pc.connectionState)) f(); }; halt.addEventListener('abort', f, { once: true }); if (halt.aborted) f(); });
  d.onmessage = e => { const b = new Uint8Array(e.data as ArrayBuffer); summe += b.length; if (summe > MAX) return weg(); teile.push(b.subarray(1)); if (b[0] === 1) { const t = text(verbinde(...teile)); teile = []; summe = 0; k.nimm(t); } }; d.onclose = weg; pc.onconnectionstatechange = () => { if (/failed|closed/.test(pc.connectionState)) weg(); }; return k;
}
function draht(adresse: string, halt: AbortSignal): Promise<Kanal> {
  return new Promise((ja, nein) => { const w = new WebSocket(webAdresse(adresse, true) + '/ws'), k: Kanal = { nimm: () => 0, ende: () => 0, stau: () => w.bufferedAmount, zu: () => w.close(), async schreib(t) { if (w.readyState !== 1) throw new Error('getrennt'); w.send(t); } }; let da = false; w.onopen = () => { da = true; ja(k); }; w.onmessage = e => k.nimm(String(e.data)); w.onclose = () => { if (da) k.ende(); else nein(new Error('keine Antwort')); }; halt.addEventListener('abort', () => w.close(), { once: true }); });
}

/** Verbindet sich mit einem Server. Alle Adressen werden gleichzeitig probiert, die erste gewinnt. pin: Den Fingerabdruck kennt man erst nach der Einwahl.
 *  Nachrichten laufen der Reihe nach hinaus, und was ankommt, bevor jemand zuhört, wartet. */
export async function oeffneKanal(server: string, pin = false, geduld = 9000): Promise<Kanal> {
  const o = liesServer(server); if (!o) throw new Error('Diese Adresse verstehe ich nicht.'); const halt = o.adressen.map(() => new AbortController()), uhr = setTimeout(() => halt.forEach(h => h.abort()), geduld); let k: Kanal;
  try { const [x, i] = await Promise.any(o.adressen.map(async (a, i) => { const x = o.art === 'internet' ? await draht(a, halt[i].signal) : await funk(a, pin ? OFFEN : hex(vonB64(o.finger)), pin, halt[i].signal); const fr: string[] = []; x.nimm = t => fr.push(t); return [{ x, fr }, i] as const; })); halt.forEach((h, j) => { if (j !== i) h.abort(); }); k = warteschlange(x.x, x.fr); }
  catch (e) { const s = (e as AggregateError).errors?.map(x => (x as Error).message).find(t => t !== 'keine Antwort'); throw new Error(s ?? (o.art === 'internet' ? 'Der Server antwortet nicht. Stimmt die Adresse, und bist du im Internet?' : 'Der Server antwortet nicht. Läuft er, stimmt die Adresse, und bist du im selben Netz? Fragt der Browser nach Zugriff auf das lokale Netz: erlauben.')); } finally { clearTimeout(uhr); } return k;
}
function warteschlange(x: Kanal, frueh: string[]): Kanal {
  let reihe: Promise<unknown> = Promise.resolve(), wartet = 0, vorbei = false, hoert: ((t: string) => void) | null = null, beiEnde = () => {}; x.nimm = t => { if (hoert) hoert(t); else frueh.push(t); }; x.ende = () => { vorbei = true; beiEnde(); };
  return { schreib: t => { wartet += t.length; const r = reihe.then(() => x.schreib(t)).finally(() => { wartet -= t.length; }); reihe = r.catch(() => 0); return r; }, stau: () => wartet + x.stau(), zu: () => x.zu(), get nimm() { return hoert ?? (() => 0); }, set nimm(f) { hoert = f; frueh.splice(0).forEach(f); }, get ende() { return beiEnde; }, set ende(f) { beiEnde = f; if (vorbei) f(); } };
}
