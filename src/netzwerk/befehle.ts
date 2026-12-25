/** Das Terminal der Geräte im Netz. Jeder Befehl arbeitet mit echten Paketen und schreibt, sobald etwas zu sagen ist. */
import { bits, hat, NULL_IP, zahl } from './adressen'; import { holeAdresse, holeSeite, liesUrl, loeseAuf } from './dienste'; import { DIENST } from './pakete'; import type { Rechner } from './rechner';
type Aus = (t: string) => void; type Befehl = (r: Rechner, a: string[], aus: Aus, halt: AbortSignal) => Promise<unknown> | unknown;
export const HILFE = `ping 192.168.0.2        Ist das Gerät erreichbar? (-n 2: nur zweimal)
traceroute 10.0.0.5     Über welche Router führt der Weg?
ipconfig                Eigene Adressen anzeigen
ipconfig /renew         Neue Adresse vom DHCP-Server holen
arp                     Welche MAC gehört zu welcher IP? (-d vergisst alles)
route                   Routingtabelle: Wohin geht welches Paket?
nslookup www.blatt.de   Den DNS-Server nach einer Adresse fragen
netstat                 Offene Ports und Verbindungen
curl http://name/       Eine Webseite als Text holen
hostname                Name dieses Geräts
clear                   Bildschirm leeren
`;
const ms = (n: number) => n < 1 ? 'unter 1 ms' : `${Math.round(n)} ms`, spalten = (z: string[][]) => { const w = z[0].map((_, i) => Math.max(...z.map(r => r[i].length))); return z.map(r => r.map((x, i) => x.padEnd(w[i])).join('  ').trimEnd() + '\n').join(''); };
const ping: Befehl = async (r, a, aus, halt) => {
  let n = 4; const i = a.findIndex(x => x === '-n' || x === '-c'); if (i >= 0) { n = Number(a[i + 1]); a = a.filter((_, j) => j !== i && j !== i + 1); if (!Number.isInteger(n) || n < 1 || n > 50) throw new Error('Bei -n geht eine Zahl von 1 bis 50'); } if (a.length !== 1) throw new Error('Aufruf: ping 192.168.0.2');
  const ip = await loeseAuf(r, a[0]); aus(`Ping an ${a[0]}${ip === a[0] ? '' : ` [${ip}]`}\n`); const z: number[] = []; let j = 0;
  while (j < n && !halt.aborted) { const p = await r.ping(ip, { folge: ++j }); if (halt.aborted) break; if (p.art === 'antwort') z.push(p.ms); aus(p.art === 'antwort' ? `Antwort von ${p.von}: Zeit ${ms(p.ms)}, TTL ${p.ttl}\n` : p.art === 'zeit' ? 'Zeitüberschreitung, keine Antwort\n' : p.art === 'fehler' ? `${p.text}\n` : `Antwort von ${p.von}: ${p.text}\n`); if (j < n) await r.schlaf(p.art === 'antwort' ? Math.max(200, r.netz.kabelzeit * 2) : 200); }
  aus(`${j} gesendet, ${z.length} beantwortet, ${Math.round(100 * (j - z.length) / Math.max(1, j))} % verloren\n`); if (z.length) aus(`Zeit: kürzeste ${ms(Math.min(...z))}, längste ${ms(Math.max(...z))}\n`);
};
const traceroute: Befehl = async (r, a, aus, halt) => {
  if (a.length !== 1) throw new Error('Aufruf: traceroute 192.168.0.2'); const ip = await loeseAuf(r, a[0]); aus(`Weg zu ${a[0]}${ip === a[0] ? '' : ` [${ip}]`}, höchstens 20 Schritte\n`); let stumm = 0;
  for (let ttl = 1; ttl <= 20 && !halt.aborted; ttl++) { const p = await r.ping(ip, { ttl }); if (halt.aborted) return; if (p.art === 'fehler') { aus(p.text + '\n'); return; } aus(`${String(ttl).padStart(2)}  ${p.art === 'zeit' ? '*  keine Antwort' : `${p.von}  ${ms(p.ms)}${p.art === 'weg' ? `  ${p.text}` : ''}`}\n`); if (p.art === 'antwort') { aus('Angekommen.\n'); return; } if (p.art === 'weg') return; if (p.art === 'zeit' && ++stumm >= 3) { aus('Hier geht es nicht weiter.\n'); return; } }
};
const ipconfig: Befehl = async (r, a, aus) => {
  if (a[0] === '/renew' || a[0] === '-renew') { const i = r.plan.karten.findIndex(k => k.dhcp); if (i < 0) throw new Error('Hier ist die Adresse fest eingetragen, DHCP ist aus'); aus('Ich frage per Rundruf nach einer Adresse …\n'); if (!await holeAdresse(r, i)) throw new Error('Kein DHCP-Server hat geantwortet'); }
  r.plan.karten.forEach((k, i) => { const x = r.adresse(i), l = k.dhcp ? r.lease[i] : null; aus(`Anschluss ${i + 1}\n${spalten([['  MAC-Adresse', k.mac], ['  IP-Adresse', x?.ip ?? (k.dhcp ? 'noch keine (DHCP)' : k.ip ? `${k.ip} (nicht brauchbar)` : 'keine')], ['  Netzmaske', x?.maske ?? k.maske], ...(l ? [['  DHCP-Server', l.server]] : [])])}`); }); aus(spalten([['Gateway', r.gateway || 'keins'], ['DNS-Server', r.dns || 'keiner']]));
};
const B: Record<string, Befehl> = {
  ping, traceroute, tracert: traceroute, ipconfig, ifconfig: ipconfig, ip: ipconfig,
  arp(r, a, aus) { if (a[0] === '-d') { r.arp.forEach(m => m.clear()); aus('Die ARP-Tabelle ist leer.\n'); return; } const l = r.arp.flatMap((m, i) => [...m].map(([ip, x]) => [ip, x.mac, String(i + 1)])); aus(l.length ? spalten([['IP-Adresse', 'MAC-Adresse', 'Anschluss'], ...l]) : 'Die ARP-Tabelle ist leer. Schicke erst einen Ping.\n'); },
  route(r, _, aus) { const l = r.tabelle(); aus(l.length ? spalten([['Ziel', 'Netzmaske', 'nächster Halt', 'Anschluss', 'Art'], ...l.map(w => [w.netz === NULL_IP && !bits(w.maske) ? 'alles andere' : w.netz, w.maske, w.ueber || 'direkt', w.karte < 0 ? 'nicht erreichbar' : String(w.karte + 1), w.art === 'fest' ? 'eingetragen' : w.art])]) : 'Die Routingtabelle ist leer, das Gerät hat keine IP-Adresse.\n'); },
  async nslookup(r, a, aus) { if (!a[0] || zahl(a[0]) !== null) throw new Error('Aufruf: nslookup www.blatt.de'); const ip = await loeseAuf(r, a[0]); aus(`Auskunft von ${r.dns}\nName: ${a[0].toLowerCase()}\nIP-Adresse: ${ip}\n`); },
  netstat(r, _, aus) { aus(spalten([['Protokoll', 'Port', 'Gegenseite', 'Zustand'], ...[...r.tcp.lauscher.keys()].map(p => ['TCP', `${p}${DIENST[p] ? ` (${DIENST[p]})` : ''}`, '', 'LISTEN']), ...r.udpPorts.map(p => ['UDP', `${p}${DIENST[p] ? ` (${DIENST[p]})` : ''}`, '', 'offen']), ...[...r.tcp.alle.values()].map(v => ['TCP', String(v.port), `${v.fern}:${v.fernPort}`, v.zustand])])); if (r.tcp.wiederholt) aus(`${r.tcp.wiederholt} Mal musste TCP etwas noch einmal schicken.\n`); },
  async curl(r, a, aus) { const z = a.length === 1 && liesUrl(a[0]); if (!z) throw new Error('Aufruf: curl http://192.168.0.2/'); const s = await holeSeite(r, z); aus(`HTTP ${s.status}, ${s.art}, ${ms(s.ms)}\n\n${s.text}\n`); },
  hostname(r, _, aus) { aus(r.plan.name + '\n'); }, hilfe(_r, _a, aus) { aus(HILFE); },
};
B.host = B.nslookup; B.wget = B.curl; B.help = B.hilfe; B['?'] = B.hilfe;
export const BEFEHLE = Object.keys(B).filter(n => !['?', 'help', 'ip', 'ifconfig'].includes(n)).concat('clear').sort();
export async function fuehre(r: Rechner, zeile: string, aus: Aus, halt: AbortSignal = new AbortController().signal): Promise<void> { const [n, ...a] = zeile.trim().slice(0, 500).split(/\s+/); if (!n) return; const f = hat(B, n.toLowerCase()) ? B[n.toLowerCase()] : null; if (!f) { aus(`Den Befehl „${n.slice(0, 30)}“ gibt es hier nicht. Tippe hilfe.\n`); return; } try { await f(r, a, aus, halt); } catch (e) { aus(`${n}: ${(e as Error).message}\n`); } }
