/** Vereinfachtes TCP: Verbindungsaufbau mit drei Paketen, Folgenummern, Quittungen, Wiederholung nach Ablauf der Geduld, Abbau mit FIN. Gezählt werden Zeichen statt Bytes. */
import { type Ip, type Kern, type Tcp, VOLL } from './pakete'; import type { Rechner } from './rechner';
export type Zustand = 'SYN_SENT' | 'SYN_RCVD' | 'ESTABLISHED' | 'FIN_WAIT_1' | 'FIN_WAIT_2' | 'CLOSING' | 'TIME_WAIT' | 'CLOSE_WAIT' | 'LAST_ACK' | 'CLOSED';
const FENSTER = 8, VERSUCHE = 6, STAU = 300_000, HOECHSTENS = 60, MODUL = 2 ** 40;
export class Verbindung {
  zustand: Zustand; /** Text ist angekommen. */ nimm: (t: string) => void = () => 0; /** Die Verbindung ist zu Ende, grund ist leer, wenn alles in Ordnung war. */ ende: (grund: string) => void = () => 0;
  private una: number; private nxt: number; private max: number; private rcv = 0; private puffer = ''; private will = false; private fin = -1; private versuche = 0; private stopp: (() => void) | null = null; private gemeldet = false;
  constructor(private t: TcpStapel, readonly port: number, readonly fern: string, readonly fernPort: number, private eigen: string, syn?: Tcp) {
    this.una = Math.floor(t.r.netz.zufall() * 1e6); this.nxt = this.max = this.una + 1; this.zustand = syn ? 'SYN_RCVD' : 'SYN_SENT'; if (syn) this.rcv = syn.seq + 1; this.gruss();
  }
  private gruss() { this.schick(this.zustand === 'SYN_SENT' ? 'S' : 'SA', this.una); this.warte(); }
  private schick(flags: string, seq = this.nxt, daten = '') { this.t.sende(this.eigen, this.fern, { vonPort: this.port, anPort: this.fernPort, seq, ack: flags.includes('A') ? this.rcv : 0, flags, daten }); }
  private get offen() { return this.zustand !== 'SYN_SENT' && this.zustand !== 'SYN_RCVD' && this.zustand !== 'CLOSED'; }
  schreib(t: string) { if (this.will || this.zustand === 'CLOSED') return; if (this.puffer.length + t.length > STAU) { this.brichAb('Zu viele Daten auf einmal'); return; } this.puffer += t; this.pumpe(); }
  /** Schickt den Rest und schließt dann. */
  zu() { if (this.will || this.zustand === 'CLOSED') return; if (this.zustand === 'SYN_SENT') { this.fertig(''); return; } this.will = true; this.pumpe(); }
  brichAb(grund: string) { if (this.zustand === 'CLOSED') return; if (this.zustand !== 'SYN_SENT') this.schick('AR'); this.fertig(grund); }
  /** Alles schicken, was ins Fenster passt. */
  private pumpe() {
    if (!this.offen) return; const ende = this.una + this.puffer.length;
    while (this.nxt < ende && this.nxt - this.una < FENSTER * VOLL) { const s = this.puffer.slice(this.nxt - this.una, this.nxt - this.una + VOLL); this.schick('A', this.nxt, s); this.nxt += s.length; }
    if (this.will && this.nxt === ende && (this.fin < 0 || this.nxt === this.fin)) { this.fin = this.nxt; this.schick('AF', this.nxt++); if (this.zustand === 'ESTABLISHED') this.zustand = 'FIN_WAIT_1'; else if (this.zustand === 'CLOSE_WAIT') this.zustand = 'LAST_ACK'; }
    this.max = Math.max(this.max, this.nxt); if (this.nxt > this.una && !this.stopp) this.warte();
  }
  private warte() { this.stopp?.(); this.stopp = this.t.r.netz.uhr.nach(this.t.r.netz.geduld(30), () => { this.stopp = null; if (++this.versuche >= VERSUCHE) { this.fertig('Zeitüberschreitung, es kommt keine Antwort'); return; } this.t.wiederholt++; if (!this.offen) this.gruss(); else { this.nxt = this.una; this.pumpe(); } }); }
  empfange(t: Tcp) {
    if (t.flags.includes('R')) { if (this.zustand === 'SYN_SENT' ? t.ack === this.una + 1 : t.seq === this.rcv) this.fertig(this.zustand === 'SYN_SENT' ? 'Verbindung abgelehnt, an diesem Port hört niemand zu' : 'Die Gegenseite hat abgebrochen'); return; }
    if (this.zustand === 'SYN_SENT') { if (t.flags !== 'SA' || t.ack !== this.una + 1) return; this.rcv = t.seq + 1; this.steht(); this.schick('A'); this.t.offen(this); this.pumpe(); return; }
    if (t.flags.includes('S')) { if (this.zustand === 'SYN_RCVD') this.schick('SA', this.una); else this.schick('A'); return; }
    if (this.zustand === 'SYN_RCVD') { if (t.ack !== this.una + 1) return; this.steht(); this.t.offen(this); }
    if (t.ack > this.una && t.ack <= this.max) { this.puffer = this.puffer.slice(t.ack - this.una); this.una = t.ack; if (this.nxt < this.una) this.nxt = this.una; this.versuche = 0; this.stopp?.(); this.stopp = null; if (this.fin >= 0 && this.una > this.fin) { if (this.zustand === 'LAST_ACK') { this.fertig(''); return; } if (this.zustand === 'FIN_WAIT_1') this.zustand = 'FIN_WAIT_2'; else if (this.zustand === 'CLOSING') this.ruhe(); } else if (this.nxt > this.una) this.warte(); }
    const ab = this.rcv - t.seq, neu = ab >= 0 ? t.daten.slice(ab) : '', fin = t.flags.includes('F'), passt = ab >= 0 && ab <= t.daten.length; let quittung = !!t.daten || fin;
    if (neu) { this.rcv += neu.length; this.schick('A'); quittung = false; try { this.nimm(neu); } catch (e) { console.error(e); } }
    if (fin && passt && !['CLOSE_WAIT', 'LAST_ACK', 'CLOSING', 'TIME_WAIT'].includes(this.zustand)) { this.rcv++; this.schick('A'); quittung = false; if (this.zustand === 'FIN_WAIT_2') this.ruhe(); else if (this.zustand === 'FIN_WAIT_1') this.zustand = 'CLOSING'; else { this.zustand = 'CLOSE_WAIT'; this.sagEnde(''); this.zu(); } }
    if (quittung) this.schick('A'); this.pumpe();
  }
  private steht() { this.zustand = 'ESTABLISHED'; this.una++; this.versuche = 0; this.stopp?.(); this.stopp = null; }
  /** Noch kurz da bleiben, falls die letzte Quittung verloren ging. */
  private ruhe() { this.zustand = 'TIME_WAIT'; this.sagEnde(''); this.stopp?.(); this.stopp = this.t.r.netz.uhr.nach(this.t.r.netz.geduld(30), () => this.fertig('')); }
  private sagEnde(g: string) { if (!this.gemeldet) { this.gemeldet = true; this.ende(g); } }
  fertig(grund: string) { this.stopp?.(); this.stopp = null; this.zustand = 'CLOSED'; this.t.weg(this); this.sagEnde(grund); }
}
export class TcpStapel {
  readonly alle = new Map<string, Verbindung>(); readonly lauscher = new Map<number, (v: Verbindung) => void>(); wiederholt = 0; private wartet = new Map<Verbindung, () => void>(); private naechster = 49152;
  constructor(readonly r: Rechner) {}
  sende(von: string, an: string, d: Tcp) { this.r.sendeIp({ von, an, prot: 'tcp', d }); }
  lausche(port: number, f: (v: Verbindung) => void) { if (this.lauscher.has(port)) throw new Error(`Port ${port} ist schon belegt`); this.lauscher.set(port, f); return () => { if (this.lauscher.get(port) === f) this.lauscher.delete(port); }; }
  freierPort() { this.naechster = this.naechster >= 65000 ? 49152 : this.naechster + 1; return this.naechster; }
  /** Baut eine Verbindung auf. Erst wenn sie steht, ist das Versprechen eingelöst. */
  verbinde(an: string, port: number): Promise<Verbindung> {
    return new Promise((ja, nein) => { const eigen = this.r.absenderFuer(an); if (!eigen) { nein(new Error(this.r.warumNicht(an))); return; } if (this.alle.size >= HOECHSTENS) { nein(new Error('Zu viele Verbindungen gleichzeitig')); return; }
      const p = this.freierPort(), v = new Verbindung(this, p, an, port, eigen); this.alle.set(`${p} ${an} ${port}`, v); v.ende = g => { this.wartet.delete(v); nein(new Error(g || 'Verbindung beendet')); }; this.wartet.set(v, () => { v.ende = () => 0; ja(v); }); });
  }
  offen(v: Verbindung) { const w = this.wartet.get(v); this.wartet.delete(v); if (w) w(); else { const f = this.lauscher.get(v.port); if (f) f(v); else v.brichAb('niemand da'); } }
  weg(v: Verbindung) { const k = `${v.port} ${v.fern} ${v.fernPort}`; if (this.alle.get(k) === v) this.alle.delete(k); }
  empfange(p: Ip & { prot: 'tcp' }) {
    const t = p.d, v = this.alle.get(`${t.anPort} ${p.von} ${t.vonPort}`); if (v) { v.empfange(t); return; } if (t.flags.includes('R')) return;
    if (t.flags === 'S' && this.lauscher.has(t.anPort)) { if (this.alle.size < HOECHSTENS) this.alle.set(`${t.anPort} ${p.von} ${t.vonPort}`, new Verbindung(this, t.anPort, p.von, t.vonPort, p.an, t)); return; }
    this.sende(p.an, p.von, { vonPort: t.anPort, anPort: t.vonPort, seq: t.ack % MODUL, ack: (t.seq + t.daten.length + (t.flags.includes('S') ? 1 : 0)) % MODUL, flags: 'AR', daten: '' });
  }
  /** Eine Fehlermeldung aus dem Netz. Nur beim Aufbau bricht sie ab, später könnte der Weg wiederkommen. */
  fehler(k: Kern, text: string) { const v = this.alle.get(`${k.vonPort} ${k.an} ${k.anPort}`); if (v?.zustand === 'SYN_SENT') v.fertig(text); }
  halt() { for (const v of [...this.alle.values()]) v.fertig('Das Gerät wurde neu gestartet'); this.alle.clear(); this.lauscher.clear(); }
}
