/** Der Netzwerkstapel eines Rechners oder Routers: ARP, IP mit Wegewahl, ICMP, UDP und TCP. Ein Router ist ein Rechner mit mehreren Karten, der Pakete weitergibt. */
import { ALLE, bits, geraeteadresse, imNetz, istIp, NULL_IP, netzVon, rundruf, RUNDRUF } from './adressen'; import { ANTWORT, type Arp, type Icmp, type Ip, type Kern, kernVon, type Rahmen, type Tcp, type Udp } from './pakete';
import type { Geraet, Netz } from './netz'; import type { GeraetPlan } from './plan'; import { TcpStapel } from './tcp'; import { holeAdresse, starteDienste } from './dienste';
export interface Weg { netz: string; maske: string; /** leer: das Netz hängt direkt an der Karte */ ueber: string; karte: number; art: 'direkt' | 'fest' | 'gelernt' | 'Gateway' }
export interface Lease { ip: string; maske: string; gateway: string; dns: string; server: string }
export interface Pong { art: 'antwort' | 'ttl' | 'weg' | 'zeit' | 'fehler'; von: string; ms: number; ttl: number; text: string }
type Inhalt = { prot: 'icmp'; d: Icmp } | { prot: 'udp'; d: Udp } | { prot: 'tcp'; d: Tcp };
type Sendung = Inhalt & { an: string; von?: string; ttl?: number; /** Nur für Rundrufe nötig. */ karte?: number };
const ARP_HAELT = 120_000, ARP_VIEL = 300, SCHLANGE = 40;
export class Rechner implements Geraet {
  readonly arp: Map<string, { mac: string; zeit: number }>[]; readonly lease: (Lease | null)[]; readonly tcp = new TcpStapel(this); readonly gelernt = new Map<string, { netz: string; maske: string; ueber: string; kosten: number; zeit: number }>();
  /** Diese Adresse benutzt noch jemand: IP und fremde MAC. */ doppelt: { ip: string; mac: string } | null = null; /** Schluss mit allem, was in früheren Einstellungen lief. */ lauf = 0;
  private wartet: Map<string, { p: Ip[]; stopp: () => void }>[]; private udp = new Map<number, (d: Udp, p: Ip, karte: number) => void>(); private echos = new Map<string, (p: Pong) => void>(); private nr = 0; private dienste: (() => void) | null = null;
  constructor(readonly netz: Netz, readonly plan: GeraetPlan) { this.arp = plan.karten.map(() => new Map()); this.wartet = plan.karten.map(() => new Map()); this.lease = plan.karten.map(() => null); }
  get router() { return this.plan.art === 'router'; }
  // ---- Einstellungen, auch die vom DHCP-Server
  adresse(i: number): { ip: string; maske: string } | null { const k = this.plan.karten[i], a = k?.dhcp ? this.lease[i] : k; return a && geraeteadresse(a.ip, a.maske) ? { ip: a.ip, maske: a.maske } : null; }
  get ips() { return this.plan.karten.map((_, i) => this.adresse(i)?.ip).filter(x => !!x) as string[]; }
  private ausLease(k: 'gateway' | 'dns') { return this.plan.karten[0]?.dhcp ? this.lease[0]?.[k] ?? '' : this.plan[k]; }
  get gateway() { return this.ausLease('gateway'); } get dns() { return this.ausLease('dns'); }
  start() { this.lauf++; this.dienste = starteDienste(this); this.plan.karten.forEach((k, i) => { if (k.dhcp) void holeAdresse(this, i); else this.stelleVor(i); }); }
  /** Nur die Programme neu starten, Adressen und Tabellen bleiben. */
  dienstNeu() { this.dienste?.(); this.dienste = starteDienste(this); this.netz.sag('zustand'); }
  halt() { this.lauf++; this.dienste?.(); this.dienste = null; this.tcp.halt(); this.udp.clear(); this.gelernt.clear(); this.doppelt = null; for (const f of [...this.echos.values()]) f({ art: 'fehler', von: '', ms: 0, ttl: 0, text: 'Das Gerät wurde neu gestartet' }); this.arp.forEach(m => m.clear()); for (const m of this.wartet) { m.forEach(w => w.stopp()); m.clear(); } this.lease.fill(null); }
  /** Nach dem Einschalten sagt ein Gerät allen, welche Adresse es hat. So fällt eine doppelte auf. */
  stelleVor(i: number) { const a = this.adresse(i); if (a) this.schickArp(i, ALLE, { op: 1, vonMac: this.plan.karten[i].mac, vonIp: a.ip, anMac: '00:00:00:00:00:00', anIp: a.ip }); }

  // ---- Wegewahl
  tabelle(): Weg[] {
    const l: Weg[] = [], ueber = (u: string) => this.plan.karten.findIndex((_, i) => { const a = this.adresse(i); return !!a && u !== a.ip && imNetz(a.ip, u, a.maske); }); this.plan.karten.forEach((_, i) => { const a = this.adresse(i); if (a) l.push({ netz: netzVon(a.ip, a.maske), maske: a.maske, ueber: '', karte: i, art: 'direkt' }); });
    if (this.router) { for (const r of this.plan.routen) l.push({ netz: netzVon(r.netz, r.maske), maske: r.maske, ueber: r.ueber, karte: ueber(r.ueber), art: 'fest' }); for (const r of this.gelernt.values()) l.push({ netz: r.netz, maske: r.maske, ueber: r.ueber, karte: ueber(r.ueber), art: 'gelernt' }); }
    if (this.gateway) l.push({ netz: NULL_IP, maske: NULL_IP, ueber: this.gateway, karte: ueber(this.gateway), art: 'Gateway' }); return l;
  }
  /** Der genaueste passende Eintrag gewinnt. */
  weg(ziel: string): { karte: number; ueber: string } | null { let b: Weg | null = null; for (const w of this.tabelle()) if (w.karte >= 0 && imNetz(w.netz, ziel, w.maske) && (!b || bits(w.maske)! > bits(b.maske)!)) b = w; return b && { karte: b.karte, ueber: b.ueber || ziel }; }
  absenderFuer(an: string): string | null { if (this.selbst(an)) return an; const w = this.weg(an); return w && this.adresse(w.karte)!.ip; }
  warumNicht(an: string): string { if (!istIp(an)) return 'Das ist keine IP-Adresse'; if (!this.ips.length) return 'Dieses Gerät hat noch keine gültige IP-Adresse'; return `Kein Weg zu ${an}: Das Ziel liegt nicht im eigenen Netz${this.router ? ', und in der Routingtabelle steht dazu nichts' : this.gateway ? `, und das Gateway ${this.gateway} auch nicht` : ', und es ist kein Gateway eingetragen'}`; }
  private selbst(ip: string) { return ip.startsWith('127.') || this.ips.includes(ip); }

  // ---- Senden
  sendeIp(s: Sendung): string {
    const { karte: k = 0, von, an, ttl = 64, ...inhalt } = s; if (this.selbst(an)) { const p = { ...inhalt, von: von || an, an, ttl } as Ip; const l = this.lauf; this.netz.uhr.nach(0, () => { if (l === this.lauf) this.fuerMich(p, -1); }); return ''; }
    if (an === RUNDRUF) { this.raus(k, ALLE, { ...inhalt, von: von ?? this.adresse(k)?.ip ?? NULL_IP, an, ttl } as Ip); return ''; }
    const w = this.weg(an); if (!w) return this.warumNicht(an); this.aufLeitung(w, { ...inhalt, von: von || this.adresse(w.karte)!.ip, an, ttl } as Ip); return '';
  }
  private raus(karte: number, mac: string, d: Ip) { this.netz.leite(this.plan.id, karte, { id: this.netz.kennung(), von: this.plan.karten[karte].mac, an: mac, typ: 'ip', d }); }
  private schickArp(karte: number, an: string, d: Arp) { this.netz.leite(this.plan.id, karte, { id: this.netz.kennung(), von: this.plan.karten[karte].mac, an, typ: 'arp', d }); }
  private aufLeitung(w: { karte: number; ueber: string }, p: Ip) {
    const a = this.adresse(w.karte)!, m = this.arp[w.karte]; if (w.ueber === rundruf(a.ip, a.maske)) { this.raus(w.karte, ALLE, p); return; } const da = m.get(w.ueber); if (da && this.netz.uhr.jetzt() - da.zeit < ARP_HAELT) { this.raus(w.karte, da.mac, p); return; } m.delete(w.ueber);
    const offen = this.wartet[w.karte].get(w.ueber); if (offen) { if (offen.p.length < SCHLANGE) offen.p.push(p); return; } if (this.wartet[w.karte].size >= 60) return; const e = { p: [p], stopp: () => {} }; this.wartet[w.karte].set(w.ueber, e);
    const frage = (n: number) => { this.schickArp(w.karte, ALLE, { op: 1, vonMac: this.plan.karten[w.karte].mac, vonIp: a.ip, anMac: '00:00:00:00:00:00', anIp: w.ueber }); e.stopp = this.netz.uhr.nach(this.netz.geduld(14, 250), () => { if (n < 3) { frage(n + 1); return; } this.wartet[w.karte].delete(w.ueber); for (const x of e.p) this.unzustellbar(x, 3, 1); }); }; frage(1);
  }
  /** Ein Paket lässt sich nicht zustellen: Der Absender erfährt es, bei eigenen Paketen das Programm. */
  private unzustellbar(p: Ip, typ: 3 | 11, code: number) { if (p.prot === 'icmp' && (p.d.typ === 3 || p.d.typ === 11) || p.an === RUNDRUF || p.von === NULL_IP) return; const k = kernVon(p); if (this.ips.includes(p.von)) { this.meldung(k, typ, code, p.von, 64); return; } this.sendeIp({ an: p.von, prot: 'icmp', d: { typ, code, id: 0, folge: 0, daten: '', zu: k } }); }
  private meldung(k: Kern, typ: number, code: number, von: string, ttl: number) {
    const text = typ === 11 ? 'TTL abgelaufen' : ANTWORT[code] ?? 'Ziel nicht erreichbar'; if (k.prot === 'icmp') this.echos.get(`${k.id} ${k.folge}`)?.({ art: typ === 11 ? 'ttl' : 'weg', von, ms: 0, ttl, text }); else if (k.prot === 'tcp') this.tcp.fehler(k, text); else this.udpFehler.get(k.vonPort ?? 0)?.(text);
  }
  readonly udpFehler = new Map<number, (text: string) => void>();

  // ---- Empfangen
  empfange(karte: number, r: Rahmen) {
    const mac = this.plan.karten[karte]?.mac; if (!mac || r.von === mac || r.an !== mac && r.an !== ALLE) return; if (r.typ === 'arp') { this.nimmArp(karte, r.d); return; }
    const p = r.d, a = this.adresse(karte), an = p.an, alle = an === RUNDRUF || !!a && an === rundruf(a.ip, a.maske); if (alle || this.ips.includes(an)) { this.fuerMich(p, karte, alle); return; }
    if (!this.router || r.an === ALLE || !a) return; if (p.ttl <= 1) { this.unzustellbar(p, 11, 0); return; } const w = this.weg(an); if (!w) { this.unzustellbar(p, 3, 0); return; } this.aufLeitung(w, { ...p, ttl: p.ttl - 1 });
  }
  private nimmArp(karte: number, d: Arp) {
    const a = this.adresse(karte), m = this.arp[karte], ich = this.plan.karten[karte].mac; if (!a || d.vonMac === ich) return; if (d.vonIp === a.ip) { if (this.doppelt?.mac !== d.vonMac) { this.doppelt = { ip: a.ip, mac: d.vonMac }; this.netz.sag('zustand'); if (d.op === 1 && d.anIp === d.vonIp) this.stelleVor(karte); } return; }
    const fuerMich = d.anIp === a.ip; if (d.vonIp !== NULL_IP && imNetz(a.ip, d.vonIp, a.maske) && (fuerMich || m.has(d.vonIp)) && (m.size < ARP_VIEL || m.has(d.vonIp))) { m.set(d.vonIp, { mac: d.vonMac, zeit: this.netz.uhr.jetzt() }); const w = this.wartet[karte].get(d.vonIp); if (w) { w.stopp(); this.wartet[karte].delete(d.vonIp); for (const p of w.p) this.raus(karte, d.vonMac, p); } }
    if (d.op === 1 && fuerMich) this.schickArp(karte, d.vonMac, { op: 2, vonMac: ich, vonIp: a.ip, anMac: d.vonMac, anIp: d.vonIp });
  }
  private fuerMich(p: Ip, karte: number, alle = false) {
    if (p.prot === 'tcp') { if (!alle) this.tcp.empfange(p); return; } if (p.prot === 'udp') { const f = this.udp.get(p.d.anPort); if (f) f(p.d, p, karte); else if (!alle) this.unzustellbar(p, 3, 3); return; }
    const d = p.d; if (d.typ === 8) { if (!alle) this.sendeIp({ von: p.an, an: p.von, prot: 'icmp', d: { typ: 0, code: 0, id: d.id, folge: d.folge, daten: d.daten } }); } else if (d.typ === 0) this.echos.get(`${d.id} ${d.folge}`)?.({ art: 'antwort', von: p.von, ms: 0, ttl: p.ttl, text: '' }); else if (d.zu && this.ips.includes(d.zu.von)) this.meldung(d.zu, d.typ, d.code, p.von, p.ttl);
  }

  // ---- Für Programme auf dem Gerät
  ping(an: string, o: { ttl?: number; folge?: number } = {}): Promise<Pong> {
    const id = this.nr = this.nr % 60_000 + 1, folge = o.folge ?? 1, k = `${id} ${folge}`, start = this.netz.uhr.jetzt();
    return new Promise(ja => { const fertig = (p: Pong) => { stopp(); this.echos.delete(k); ja({ ...p, ms: this.netz.uhr.jetzt() - start }); }, stopp = this.netz.uhr.nach(this.netz.geduld(48, 1100), () => fertig({ art: 'zeit', von: '', ms: 0, ttl: 0, text: 'Zeitüberschreitung' })); this.echos.set(k, fertig); const f = this.sendeIp({ an, ttl: o.ttl, prot: 'icmp', d: { typ: 8, code: 0, id, folge, daten: 'abcdefghijklmnop' } }); if (f) fertig({ art: 'fehler', von: '', ms: 0, ttl: 0, text: f }); });
  }
  lauscheUdp(port: number, f: (d: Udp, p: Ip, karte: number) => void) { if (this.udp.has(port)) throw new Error(`Port ${port} ist schon belegt`); this.udp.set(port, f); return () => { if (this.udp.get(port) === f) this.udp.delete(port); }; }
  sendeUdp(an: string, vonPort: number, anPort: number, daten: string, karte = 0) { return this.sendeIp({ an, karte, prot: 'udp', d: { vonPort, anPort, daten } }); }
  get udpPorts() { return [...this.udp.keys()]; }
  schlaf(ms: number) { return new Promise<void>(ja => { this.netz.uhr.nach(ms, ja); }); }
}
