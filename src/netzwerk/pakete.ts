/** Was über die Kabel läuft: Rahmen mit ARP oder IP darin. Rahmen aus der Gruppe sind fremde Daten, liesRahmen baut sie nur aus geprüften Teilen neu auf. */
import { ALLE, istIp, istMac, RUNDRUF } from './adressen';
export interface Arp { op: 1 | 2; vonMac: string; vonIp: string; anMac: string; anIp: string }
export interface Kern { von: string; an: string; prot: Ip['prot']; id?: number; folge?: number; vonPort?: number; anPort?: number }
export interface Icmp { typ: 0 | 3 | 8 | 11; code: number; id: number; folge: number; daten: string; /** Worum es bei einer Fehlermeldung geht. */ zu?: Kern }
export interface Udp { vonPort: number; anPort: number; daten: string }
export interface Tcp { vonPort: number; anPort: number; seq: number; ack: number; /** S: Verbindung öffnen, A: Quittung, F: schließen, R: abweisen */ flags: string; daten: string }
interface IpKopf { von: string; an: string; ttl: number }
export type Ip = IpKopf & ({ prot: 'icmp'; d: Icmp } | { prot: 'udp'; d: Udp } | { prot: 'tcp'; d: Tcp });
export type Rahmen = { id: string; von: string; an: string } & ({ typ: 'arp'; d: Arp } | { typ: 'ip'; d: Ip });
/** So viele Zeichen passen höchstens in ein Paket. */
export const VOLL = 1400;

const ganz = (x: unknown, bis: number): x is number => typeof x === 'number' && Number.isInteger(x) && x >= 0 && x <= bis, kurz = (x: unknown, n = VOLL): x is string => typeof x === 'string' && x.length <= n, port = (x: unknown): x is number => ganz(x, 65535) && x > 0;
type Roh = Record<string, unknown>; const ding = (x: unknown): Roh | null => x && typeof x === 'object' && !Array.isArray(x) ? x as Roh : null;
function liesKern(x: unknown): Kern | undefined { const k = ding(x); if (!k || !istIp(k.von) || !istIp(k.an) || k.prot !== 'icmp' && k.prot !== 'udp' && k.prot !== 'tcp') return; const r: Kern = { von: k.von, an: k.an, prot: k.prot }; for (const n of ['id', 'folge', 'vonPort', 'anPort'] as const) if (ganz(k[n], 65535)) r[n] = k[n] as number; return r; }
function liesInhalt(prot: unknown, x: unknown): Pick<Ip, 'prot' | 'd'> | null {
  const d = ding(x); if (!d || !kurz(d.daten)) return null; const daten = d.daten;
  if (prot === 'icmp') { if (![0, 3, 8, 11].includes(d.typ as number) || !ganz(d.code, 255) || !ganz(d.id, 65535) || !ganz(d.folge, 65535)) return null; const zu = liesKern(d.zu); return { prot, d: { typ: d.typ as 0, code: d.code, id: d.id, folge: d.folge, daten, ...(zu ? { zu } : {}) } }; }
  if (!port(d.vonPort) || !port(d.anPort)) return null; const p = { vonPort: d.vonPort, anPort: d.anPort, daten };
  if (prot === 'udp') return { prot, d: p }; if (prot !== 'tcp' || !ganz(d.seq, 2 ** 40) || !ganz(d.ack, 2 ** 40) || !kurz(d.flags, 3) || !/^S?A?F?R?$/.test(d.flags)) return null; return { prot, d: { ...p, seq: d.seq, ack: d.ack, flags: d.flags } };
}
export function liesRahmen(x: unknown): Rahmen | null {
  const r = ding(x), d = r && ding(r.d); if (!r || !d || typeof r.id !== 'string' || !/^[\w-]{1,24}$/.test(r.id) || !istMac(r.von) || r.von === ALLE || !istMac(r.an)) return null; const kopf = { id: r.id, von: r.von, an: r.an };
  if (r.typ === 'arp') return (d.op === 1 || d.op === 2) && istMac(d.vonMac) && istIp(d.vonIp) && istMac(d.anMac) && istIp(d.anIp) ? { ...kopf, typ: 'arp', d: { op: d.op, vonMac: d.vonMac, vonIp: d.vonIp, anMac: d.anMac, anIp: d.anIp } } : null;
  if (r.typ !== 'ip' || !istIp(d.von) || !istIp(d.an) || !ganz(d.ttl, 64) || !d.ttl) return null; const i = liesInhalt(d.prot, d.d); return i ? { ...kopf, typ: 'ip', d: { von: d.von, an: d.an, ttl: d.ttl, ...i } as Ip } : null;
}
export const kernVon = (p: Ip): Kern => ({ von: p.von, an: p.an, prot: p.prot, ...(p.prot === 'icmp' ? { id: p.d.id, folge: p.d.folge } : { vonPort: p.d.vonPort, anPort: p.d.anPort }) });

// ---- Für Menschen
export const DIENST: Record<number, string> = { 25: 'SMTP', 53: 'DNS', 67: 'DHCP', 68: 'DHCP', 80: 'HTTP', 110: 'POP3', 520: 'RIP' };
export const flaggen = (f: string) => [...f].map(x => ({ S: 'SYN', A: 'ACK', F: 'FIN', R: 'RST' })[x]).join(', ');
export type Farbe = 'arp' | 'icmp' | 'fehler' | 'dhcp' | 'dns' | 'udp' | 'tcp';
export interface Kurz { quelle: string; ziel: string; protokoll: string; text: string; farbe: Farbe }
const json = (t: string): Roh => { try { return ding(JSON.parse(t)) ?? {}; } catch { return {}; } }, wort = (x: unknown) => typeof x === 'string' ? x.slice(0, 60) : '?';
export const ANTWORT: Record<number, string> = { 0: 'Netz nicht erreichbar', 1: 'Rechner nicht erreichbar', 3: 'Port geschlossen' };
function anwendung(p: number, t: string): string {
  if (p === 53) { const d = json(t); return 'frage' in d ? `Welche IP hat ${wort(d.frage)}?` : 'ip' in d ? `${wort(d.name)} hat ${wort(d.ip)}` : `${wort(d.name)} ist unbekannt`; }
  if (p === 67 || p === 68) { const d = json(t); return ({ discover: 'Discover: Wer gibt mir eine Adresse?', offer: `Offer: Ich biete dir ${wort(d.ip)} an`, request: `Request: Ich möchte ${wort(d.ip)}`, ack: `Ack: ${wort(d.ip)} gehört jetzt dir`, nak: 'Nak: Diese Adresse bekommst du nicht' } as Record<string, string>)[String(d.t)] ?? ''; }
  if (p === 520) { const n = json(t).netze; return `Ich kenne den Weg zu ${Array.isArray(n) ? n.length : 0} Netzen`; } return t.split(/\r?\n/)[0].slice(0, 70);
}
export function fasse(r: Rahmen): Kurz {
  if (r.typ === 'arp') return { quelle: r.d.vonIp, ziel: r.d.anIp, protokoll: 'ARP', farbe: 'arp', text: r.d.op === 2 ? `${r.d.vonIp} hat die MAC ${r.d.vonMac}` : r.d.vonIp === r.d.anIp ? `Ich habe ab jetzt die Adresse ${r.d.vonIp}` : `Wer hat ${r.d.anIp}? Sag es ${r.d.vonIp}` };
  const p = r.d, k = { quelle: p.von, ziel: p.an }; if (p.prot === 'icmp') return { ...k, protokoll: 'ICMP', ...(p.d.typ === 8 ? { farbe: 'icmp' as const, text: `Ping Nr. ${p.d.folge}: Bist du da?` } : p.d.typ === 0 ? { farbe: 'icmp' as const, text: `Pong Nr. ${p.d.folge}: Ja, bin da.` } : { farbe: 'fehler' as const, text: p.d.typ === 11 ? 'TTL abgelaufen, Paket weggeworfen' : ANTWORT[p.d.code] ?? 'Ziel nicht erreichbar' }) };
  const n = DIENST[p.d.anPort] ? p.d.anPort : p.d.vonPort, name = DIENST[n];
  if (p.prot === 'udp') return { ...k, protokoll: name ?? 'UDP', farbe: name === 'DNS' ? 'dns' : name === 'DHCP' ? 'dhcp' : 'udp', text: anwendung(n, p.d.daten) };
  return { ...k, farbe: p.d.flags.includes('R') ? 'fehler' : 'tcp', ...(p.d.daten ? { protokoll: name ?? 'TCP', text: anwendung(0, p.d.daten) } : { protokoll: 'TCP', text: ({ S: 'Verbindung öffnen? (SYN)', SA: 'Ja, gern. (SYN, ACK)', A: 'Quittung (ACK)', AF: 'Ich bin fertig. (FIN, ACK)', AR: 'Hier nimmt niemand an. (RST)', R: 'Abgebrochen (RST)' } as Record<string, string>)[p.d.flags] ?? flaggen(p.d.flags) }) };
}
export interface Schicht { name: string; was: string; zeilen: [string, string][] }
/** Von oben nach unten wie im Modell mit vier Schichten. */
export function schichten(r: Rahmen): Schicht[] {
  const l: Schicht[] = [], netzzugang: Schicht = { name: 'Netzzugang', was: 'Ethernet', zeilen: [['Von MAC', r.von], ['An MAC', r.an === ALLE ? `${ALLE} (an alle)` : r.an], ['Inhalt', r.typ === 'arp' ? 'ARP' : 'IP']] };
  if (r.typ === 'arp') return [{ name: 'Vermittlung', was: 'ARP', zeilen: [['Art', r.d.op === 1 ? 'Frage' : 'Antwort'], ['Absender', `${r.d.vonIp}, ${r.d.vonMac}`], ['Gesucht', r.d.op === 1 ? r.d.anIp : `${r.d.anIp}, ${r.d.anMac}`]] }, netzzugang];
  const p = r.d; if (p.prot !== 'icmp') {
    const name = DIENST[p.d.anPort] ?? DIENST[p.d.vonPort] ?? 'eigenes Protokoll'; if (p.d.daten) l.push({ name: 'Anwendung', was: name, zeilen: [['Inhalt', p.d.daten]] });
    l.push({ name: 'Transport', was: p.prot.toUpperCase(), zeilen: [['Von Port', String(p.d.vonPort)], ['An Port', String(p.d.anPort)], ...(p.prot === 'tcp' ? [['Flags', flaggen(p.d.flags)], ['Folgenummer', String(p.d.seq)], ['Quittung bis', p.d.flags.includes('A') ? String(p.d.ack) : 'noch keine']] as [string, string][] : [])] });
  }
  l.push({ name: 'Vermittlung', was: p.prot === 'icmp' ? 'IP und ICMP' : 'IP', zeilen: [['Von IP', p.von], ['An IP', p.an === RUNDRUF ? `${RUNDRUF} (an alle)` : p.an], ['TTL', String(p.ttl)], ...(p.prot === 'icmp' ? [['ICMP', fasse(r).text], ...(p.d.zu ? [['Es ging um', `${p.d.zu.von} → ${p.d.zu.an}`]] : [])] as [string, string][] : [])] }, netzzugang); return l;
}
