/** Das ganze Netz in diesem Browser: Geräte nach Plan, Kabel mit Laufzeit, Mitschnitt. Was in die Gruppendose geht, nimmt aufGruppe mit (gruppe.ts). */
import { type Kurz, fasse, type Rahmen } from './pakete'; import { type Art, type GeraetPlan, type KabelPlan, leer, MAX_GERAETE, neuesGeraet, type Plan, ports, SWITCHPORTS } from './plan'; import { ART } from './plan'; import { Rechner } from './rechner'; import { echteUhr, type Uhr } from './uhr'; import { ALLE } from './adressen';
export interface Geraet { readonly plan: GeraetPlan; empfange(port: number, r: Rahmen): void; start(): void; halt(): void }
export interface Unterwegs { nr: number; kabel: KabelPlan; /** von a nach b */ hin: boolean; start: number; dauer: number; kurz: Kurz; tot: boolean }
export interface Mitschnitt { nr: number; zeit: number; geraet: string; port: number; rein: boolean; r: Rahmen }
export type Anlass = 'plan' | 'zustand' | 'paket' | 'mitschnitt';
const FLUG = 400, MERKE = 3000;
/** Lernt, an welchem Port welche MAC-Adresse hängt (SAT). Unbekanntes geht an alle anderen Ports. */
export class Switch implements Geraet {
  readonly sat = new Map<string, { port: number; zeit: number }>(); /** Ein Rahmen kam auf zwei Wegen an: Irgendwo ist ein Kreis aus Kabeln. */ schleife = 0; private gesehen = new Map<string, number>();
  constructor(readonly netz: Netz, readonly plan: GeraetPlan) {}
  start() {} halt() { this.sat.clear(); this.gesehen.clear(); this.schleife = 0; }
  empfange(port: number, r: Rahmen) {
    // Schleifenschutz: Jeder Rahmen geht nur einmal durch, sonst liefe ein Rundruf ewig im Kreis und vermehrte sich.
    const alt = this.gesehen.get(r.id); if (alt !== undefined) { if (alt !== port) { const neu = !this.schleife; this.schleife = this.netz.uhr.jetzt() || 1; if (neu) this.netz.sag('zustand'); } return; } this.gesehen.set(r.id, port); if (this.gesehen.size > 600) this.gesehen.delete(this.gesehen.keys().next().value!);
    const kannte = this.sat.get(r.von); this.sat.delete(r.von); this.sat.set(r.von, { port, zeit: this.netz.uhr.jetzt() }); if (this.sat.size > 500) this.sat.delete(this.sat.keys().next().value!); if (kannte?.port !== port) this.netz.sag('zustand');
    const z = r.an === ALLE ? undefined : this.sat.get(r.an); if (z) { if (z.port !== port) this.netz.leite(this.plan.id, z.port, r); return; } for (let p = 0; p < SWITCHPORTS; p++) if (p !== port) this.netz.leite(this.plan.id, p, r);
  }
}
class Dose implements Geraet { constructor(readonly netz: Netz, readonly plan: GeraetPlan) {} start() {} halt() {} empfange(_: number, r: Rahmen) { this.netz.aufGruppe?.(r); } }
export class Netz {
  plan: Plan = leer(); readonly geraete = new Map<string, Geraet>(); readonly uhr: Uhr; readonly zufall: () => number; /** So lange braucht ein Paket durch ein Kabel. */ kabelzeit: number; /** Das langsamste Netz in der Gruppe: Auf dessen Antworten muss man länger warten. */ fremdzeit = 0;
  /** Im Hintergrund wird nichts gezeichnet, dann laufen Pakete sofort durch. */ eilig = () => false; aufGruppe: ((r: Rahmen) => void) | null = null; unterwegs = new Set<Unterwegs>(); mitschnitt: Mitschnitt[] = []; verworfen = 0;
  private hoerer = new Set<(a: Anlass) => void>(); private kabel = new Map<string, { k: KabelPlan; hin: boolean }>(); private nr = 0; private vor: string; private bald = new Set<Anlass>();
  constructor(o: { uhr?: Uhr; zufall?: () => number; kabelzeit?: number } = {}) { this.uhr = o.uhr ?? echteUhr; this.zufall = o.zufall ?? Math.random; this.kabelzeit = o.kabelzeit ?? 80; this.vor = Math.floor(this.zufall() * 36 ** 8).toString(36); }
  kennung() { return `${this.vor}-${(++this.nr).toString(36)}`; }
  /** Wie lange man auf eine Antwort wartet, die über n Kabel läuft. Wächst mit der eingestellten Langsamkeit. */
  geduld(n: number, dazu = 600) { return dazu + n * Math.max(this.kabelzeit, this.fremdzeit); }
  hoere(f: (a: Anlass) => void) { this.hoerer.add(f); return () => { this.hoerer.delete(f); }; }
  /** Meldungen werden gesammelt, damit viele Pakete die Oberfläche nicht aufhalten. */
  sag(a: Anlass) { if (this.bald.has(a)) return; this.bald.add(a); queueMicrotask(() => { this.bald.delete(a); for (const f of [...this.hoerer]) f(a); }); }

  // ---- Aufbau
  lade(p: Plan) { this.halt(); this.plan = p; for (const g of p.geraete) this.setzeEin(g); this.verkabele(); this.mitschnitt = []; for (const g of this.geraete.values()) g.start(); this.sag('plan'); }
  halt() { for (const g of this.geraete.values()) g.halt(); this.geraete.clear(); this.unterwegs.clear(); this.kabel.clear(); }
  private setzeEin(g: GeraetPlan) { const x: Geraet = g.art === 'switch' ? new Switch(this, g) : g.art === 'dose' ? new Dose(this, g) : new Rechner(this, g); this.geraete.set(g.id, x); return x; }
  private verkabele() { this.kabel.clear(); for (const k of this.plan.kabel) { this.kabel.set(`${k.a} ${k.ap}`, { k, hin: true }); this.kabel.set(`${k.b} ${k.bp}`, { k, hin: false }); } }
  geraet(id: string) { return this.geraete.get(id); }
  rechner(id: string): Rechner | null { const g = this.geraete.get(id); return g instanceof Rechner ? g : null; }
  get dose() { return this.plan.geraete.find(g => g.art === 'dose'); }
  get doseSteckt() { const d = this.dose; return !!d && this.kabel.has(`${d.id} 0`); }
  neu(art: Art, x: number, y: number, name = ''): GeraetPlan {
    if (this.plan.geraete.length >= MAX_GERAETE) throw new Error(`Mehr als ${MAX_GERAETE} Geräte passen nicht auf die Fläche.`); if (art === 'dose' && this.dose) throw new Error('Eine Gruppendose reicht. Stecke einen Switch an, wenn mehrere Geräte zur Gruppe sollen.');
    if (!name) { const n = ART[art].name; let i = 1; while (this.plan.geraete.some(g => g.name === (art === 'dose' ? n : `${n} ${i}`))) i++; name = art === 'dose' ? n : `${n} ${i}`; } const g = neuesGeraet(art, name, x, y, this.zufall); this.plan.geraete.push(g); this.setzeEin(g).start(); this.sag('plan'); return g;
  }
  /** Nach einer Änderung der Einstellungen startet das Gerät neu und vergisst, was es gelernt hat. */
  neustart(id: string) { const g = this.plan.geraete.find(x => x.id === id); this.geraete.get(id)?.halt(); if (!g) return; const k = this.plan.kabel.length; this.plan.kabel = this.plan.kabel.filter(y => !(y.a === id && y.ap >= ports(g) || y.b === id && y.bp >= ports(g))); if (k !== this.plan.kabel.length) this.verkabele(); this.setzeEin(g).start(); this.sag('plan'); }
  loesche(id: string) { this.geraete.get(id)?.halt(); this.geraete.delete(id); this.plan.geraete = this.plan.geraete.filter(g => g.id !== id); this.plan.kabel = this.plan.kabel.filter(k => k.a !== id && k.b !== id); this.verkabele(); this.sag('plan'); }
  freierPort(id: string) { const g = this.plan.geraete.find(x => x.id === id); if (g) for (let p = 0; p < ports(g); p++) if (!this.kabel.has(`${id} ${p}`)) return p; return -1; }
  verbinde(a: string, b: string, ap = this.freierPort(a), bp = this.freierPort(b)): KabelPlan { const n = (id: string) => this.plan.geraete.find(g => g.id === id)?.name; if (a === b) throw new Error('Ein Kabel braucht zwei verschiedene Geräte.'); for (const [id, p] of [[a, ap], [b, bp]] as const) if (p < 0 || this.kabel.has(`${id} ${p}`)) throw new Error(`An ${n(id)} ist kein Anschluss mehr frei.`); const k: KabelPlan = { a, ap, b, bp }; this.plan.kabel.push(k); this.verkabele(); for (const [id, p] of [[a, ap], [b, bp]] as const) this.eingesteckt(id, p); this.sag('plan'); return k; }
  /** Wer ein Kabel bekommt, meldet sich im Netz und fragt neu nach einer Adresse. */
  private eingesteckt(id: string, port: number) { const r = this.rechner(id); if (!r) return; if (r.plan.karten[port]?.dhcp) this.neustart(id); else r.stelleVor(port); }
  trenne(k: KabelPlan) { this.plan.kabel = this.plan.kabel.filter(x => x !== k); this.verkabele(); for (const id of [k.a, k.b]) { const g = this.geraete.get(id); if (g instanceof Switch) g.halt(); } this.sag('plan'); }

  // ---- Betrieb
  private merke(geraet: string, port: number, rein: boolean, r: Rahmen) { this.mitschnitt.push({ nr: ++this.nr, zeit: this.uhr.jetzt(), geraet, port, rein, r }); if (this.mitschnitt.length > MERKE) this.mitschnitt.splice(0, MERKE / 5); this.sag('mitschnitt'); }
  /** Schickt einen Rahmen aus einem Port in das Kabel, das dort steckt. */
  leite(id: string, port: number, r: Rahmen) {
    const w = this.kabel.get(`${id} ${port}`); if (!w) return; if (this.unterwegs.size >= FLUG) { this.verworfen++; return; } const { k, hin } = w, dauer = this.eilig() ? 0 : this.kabelzeit, tot = !!k.verlust && this.zufall() * 100 < k.verlust, u: Unterwegs = { nr: ++this.nr, kabel: k, hin, start: this.uhr.jetzt(), dauer, kurz: fasse(r), tot }; this.unterwegs.add(u); this.merke(id, port, false, r); this.sag('paket');
    this.uhr.nach(dauer, () => { if (!this.unterwegs.delete(u) || tot || this.kabel.get(`${id} ${port}`)?.k !== k) return; const [ziel, zp] = hin ? [k.b, k.bp] : [k.a, k.ap], g = this.geraete.get(ziel); if (!g) return; this.merke(ziel, zp, true, r); g.empfange(zp, r); });
  }
  /** Ein geprüfter Rahmen kommt aus der Gruppe. */
  ausGruppe(r: Rahmen) { const d = this.dose; if (d) this.leite(d.id, 0, r); }
}
