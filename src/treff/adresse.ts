/** Wo ein Server steht. Im Internet genügt die Domain (TLS sichert sie), im Schulnetz sind es die Adressen des Rechners und der Fingerabdruck
 *  seines Ausweises: h~10.1.2.3:8766,192.168.0.4:8766~FINGER. Für alles Weitere sind beide gleich. */
const IP = /^(\d{1,3}\.){3}\d{1,3}(:\d{1,5})?$/, DOMAIN = /^(localhost|127\.0\.0\.1|([a-z0-9-]+\.)+[a-z][a-z0-9-]+)(:\d{1,5})?$/, LOKAL = /^(localhost|127\.0\.0\.1)(:|$)/;
export interface Ort { art: 'netz' | 'internet'; adressen: string[]; finger: string }
export function liesServer(t: string): Ort | null {
  const p = t.split('~'); if (p[0] === 'h' && p.length === 3) { const a = p[1].split(','); return a.length <= 6 && a.every(x => IP.test(x)) && /^([\w-]{43})?$/.test(p[2]) ? { art: 'netz', adressen: a, finger: p[2] } : null; }
  return p.length === 1 && DOMAIN.test(t) ? { art: 'internet', adressen: [t], finger: '' } : null;
}
export const schreibeServer = (adressen: string[], finger: string) => `h~${adressen.slice(0, 4).join(',')}~${finger}`;
export const istServer = (t: string) => { const o = liesServer(t); return !!o && (o.art === 'internet' || !!o.finger); };
/** Der Name steht in jeder Unterschrift, damit sie bei keinem anderen Server gilt. */
export const serverName = (t: string) => { const o = liesServer(t); return o?.finger || t; };
/** Trifft sich die Gruppe an dem Server, der oben ausgewählt ist? fehlt: Sie kennt ihn noch nicht. zu: Sie kennt ihn, ist dort aber nicht verbunden. */
export function amServer(wege: { server: string; an: boolean }[], server: string | undefined): 'fehlt' | 'zu' | 'da' | '' { if (!server) return ''; const w = wege.find(x => serverName(x.server) === serverName(server)); return !w ? 'fehlt' : w.an ? 'da' : 'zu'; }
/** Für Menschen: 10.1.2.3 oder treff.schule.de */
export const kurz = (t: string) => { const o = liesServer(t); return o ? o.adressen.map(a => a.replace(/:8766$/, '')).join(' oder ') : t; };
export const webAdresse = (domain: string, ws = false) => `${ws ? 'ws' : 'http'}${LOKAL.test(domain) ? '' : 's'}://${domain}`;
/** Was jemand von Hand eintippt. Eine IP hat noch keinen Fingerabdruck, den liefert erst die Einwahl mit PIN. */
export function getippt(t: string): string | null { const n = t.trim().toLowerCase().replace(/^(https?|wss?):\/\//, '').replace(/\/.*$/, '').replace(/\s/g, ''); return IP.test(n) && !LOKAL.test(n) ? `h~${n.includes(':') ? n : n + ':8766'}~` : DOMAIN.test(n) ? n : null; }
/** Fasst zusammen, was man über die Server einer Gruppe weiß. Früheres steht vorn. */
export function vereine(...l: string[][]): string[] {
  const m = new Map<string, string>(); for (const t of l.flat()) { const o = liesServer(t), da = m.get(serverName(t)); if (!o || !istServer(t)) continue; m.set(serverName(t), da && o.art === 'netz' ? `h~${[...new Set([...liesServer(da)!.adressen, ...o.adressen])].slice(0, 6).join(',')}~${o.finger}` : t); } return [...m.values()];
}
