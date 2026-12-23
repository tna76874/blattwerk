/** Blattwerk-Brücke für den Entwicklungsserver (vite.config.ts). Für die veröffentlichte Website gibt es das Programm in programm/. */
import { lookup } from 'node:dns/promises'; import { BlockList } from 'node:net'; import { Readable } from 'node:stream';
import { bruecke } from './bruecke.mjs';
const intern = new BlockList();
for (const [n, b] of [['0.0.0.0', 8], ['10.0.0.0', 8], ['100.64.0.0', 10], ['127.0.0.0', 8], ['169.254.0.0', 16], ['172.16.0.0', 12], ['192.0.0.0', 24], ['192.168.0.0', 16], ['198.18.0.0', 15], ['224.0.0.0', 3]]) intern.addSubnet(n, b, 'ipv4');
for (const [n, b] of [['::', 96], ['64:ff9b::', 96], ['fc00::', 7], ['fe80::', 10], ['ff00::', 8]]) intern.addSubnet(n, b, 'ipv6');
export const istIntern = (a, f) => intern.check(a, f === 6 ? 'ipv6' : 'ipv4');
/** Namen, die ins eigene Netz zeigen, werden abgelehnt. */
const vorher = async host => { for (const { address, family } of await lookup(host, { all: true })) if (istIntern(address, family)) throw new Error('internes Netz'); };
export async function bediene(q, r, { pfad = '/', herkunft }) {
  const teile = []; let n = 0; for await (const t of q) { n += t.length; if (n > 2e6) { r.writeHead(413).end(); return; } teile.push(t); }
  const headers = new Headers(); for (const k of ['origin', 'accept', 'content-type']) if (q.headers[k]) headers.set(k, String(q.headers[k]));
  const a = await bruecke(new Request('http://bruecke' + q.url, { method: q.method, headers, body: q.method === 'POST' ? Buffer.concat(teile) : undefined }), { pfad, herkunft, vorher });
  r.writeHead(a.status, Object.fromEntries(a.headers)); if (a.body) Readable.fromWeb(a.body).on('error', () => r.destroy()).pipe(r); else r.end();
}
