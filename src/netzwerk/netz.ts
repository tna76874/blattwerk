/** Das ganze Netz in diesem Browser: Geräte nach Plan, Kabel mit Laufzeit, Mitschnitt. Was in die Gruppendose geht, nimmt aufGruppe mit (gruppe.ts). */
import { type Kurz, fasse, type Rahmen } from './pakete'; import { type Art, BREITE, type GeraetPlan, HOEHE, type KabelPlan, leer, MAX_GERAETE, neuesGeraet, type Plan, ports, SWITCHPORTS } from './plan'; import { ART } from './plan'; import { Rechner } from './rechner'; import { echteUhr, type Uhr } from './uhr'; import { ALLE } from './adressen';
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
/** Steht im Plan, läuft aber im Browser einer anderen Person (gemeinsam.ts). */
class Fern implements Geraet { constructor(readonly plan: GeraetPlan) {} start() {} halt() {} empfange() {} }
export class Netz {
  /** Gemeinsames Netz: Läuft dieses Gerät woanders? Dann gehen Rahmen dorthin mit aufFern. */ fern: (id: string) => boolean = () => false; aufFern: ((id: string, port: number, r: Rahmen) => void) | null = null; breite = BREITE; hoehe = HOEHE; hoechstens = MAX_GERAETE;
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
  private setzeEin(g: GeraetPlan) { const x: Geraet = this.fern(g.id) ? new Fern(g) : g.art === 'switch' ? new Switch(this, g) : g.art === 'dose' ? new Dose(this, g) : new Rechner(this, g); this.geraete.set(g.id, x); return x; }
  private verkabele() { this.kabel.clear(); for (const k of this.plan.kabel) { this.kabel.set(`${k.a} ${k.ap}`, { k, hin: true }); this.kabel.set(`${k.b} ${k.bp}`, { k, hin: false }); } }
  /** Übernimmt eine neue Fassung des Plans, ohne anzuhalten, was gleich geblieben ist. Verschobene oder umbenannte Geräte laufen weiter, geänderte starten neu. */
  gleicheAn(p: Plan) {
    const kern = (g: GeraetPlan) => JSON.stringify({ ...g, x: 0, y: 0, name: '' }), alt = new Map(this.plan.geraete.map(g => [g.id, g])), start: Geraet[] = [], schluessel = (k: KabelPlan) => `${k.a} ${k.ap} ${k.b} ${k.bp}`, altK = new Map(this.plan.kabel.map(k => [schluessel(k), k]));
    const geraete = p.geraete.map(g => { const a = alt.get(g.id), x = this.geraete.get(g.id); if (a) alt.delete(g.id); if (a && x && kern(a) === kern(g) && x instanceof Fern === this.fern(g.id)) { a.x = g.x; a.y = g.y; a.name = g.name; return a; } x?.halt(); const da = a ? Object.assign(a, g) : g; if (a && !g.rip) delete a.rip; start.push(this.setzeEin(da)); return da; });
    for (const id of alt.keys()) { this.geraete.get(id)?.halt(); this.geraete.delete(id); } const neuK = new Set<string>(), kabel = p.kabel.map(k => { const a = altK.get(schluessel(k)); if (!a) { neuK.add(k.a).add(k.b); return k; } altK.delete(schluessel(k)); if (k.verlust) a.verlust = k.verlust; else delete a.verlust; return a; });
    for (const k of altK.values()) for (const id of [k.a, k.b]) { const g = this.geraete.get(id); if (g instanceof Switch) g.halt(); } this.plan = { ...p, geraete, kabel }; this.verkabele(); for (const g of start) g.start();
    for (const k of kabel) if (neuK.has(k.a) && neuK.has(k.b)) for (const [id, port] of [[k.a, k.ap], [k.b, k.bp]] as const) { const r = this.rechner(id); if (r && !start.includes(r)) { if (r.plan.karten[port]?.dhcp && !r.lease[port]) this.neustart(id); else r.stelleVor(port); } } this.sag('plan');
  }
  geraet(id: string) { return this.geraete.get(id); }
  rechner(id: string): Rechner | null { const g = this.geraete.get(id); return g instanceof Rechner ? g : null; }
  get dose() { return this.plan.geraete.find(g => g.art === 'dose'); }
  get doseSteckt() { const d = this.dose; return !!d && this.kabel.has(`${d.id} 0`); }
  neu(art: Art, x: number, y: number, name = ''): GeraetPlan {
    if (this.plan.geraete.length >= this.hoechstens) throw new Error(`Mehr als ${this.hoechstens} Geräte passen nicht auf die Fläche.`); if (art === 'dose' && this.dose) throw new Error('Eine Gruppendose reicht. Stecke einen Switch an, wenn mehrere Geräte zur Gruppe sollen.');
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
    const w = this.kabel.get(`${id} ${port}`); if (!w) return; if (this.unterwegs.size >= FLUG) { this.verworfen++; return; } const { k, hin } = w, dauer = this.eilig() ? 0 : this.kabelzeit, [zu, zuPort] = hin ? [k.b, k.bp] : [k.a, k.ap], weit = this.geraete.get(zu) instanceof Fern, tot = !weit && !!k.verlust && this.zufall() * 100 < k.verlust, u: Unterwegs = { nr: ++this.nr, kabel: k, hin, start: this.uhr.jetzt(), dauer, kurz: fasse(r), tot }; this.unterwegs.add(u); if (!(this.geraete.get(id) instanceof Fern)) this.merke(id, port, false, r); this.sag('paket'); if (weit) this.aufFern?.(zu, zuPort, r);
    this.uhr.nach(dauer, () => { if (!this.unterwegs.delete(u) || tot || this.kabel.get(`${id} ${port}`)?.k !== k) return; const [ziel, zp] = hin ? [k.b, k.bp] : [k.a, k.ap], g = this.geraete.get(ziel); if (!g || weit) return; this.merke(ziel, zp, true, r); g.empfange(zp, r); });
  }
  /** Ein geprüfter Rahmen kommt von einem Gerät, das woanders läuft, und will zu Anschluss port von id. Er fährt hier noch durch das Kabel. */
  vonFern(id: string, port: number, r: Rahmen) { const w = this.kabel.get(`${id} ${port}`); if (!w || this.geraete.get(id) instanceof Fern) return; const [von, vp] = w.hin ? [w.k.b, w.k.bp] : [w.k.a, w.k.ap]; if (this.geraete.get(von) instanceof Fern) this.leite(von, vp, r); }
  /** Was am anderen Ende steckt. */
  nachbar(id: string, port: number) { const w = this.kabel.get(`${id} ${port}`); return w ? w.hin ? w.k.b : w.k.a : ''; }
  /** Nur zum Zusehen: Zwischen zwei anderen Personen läuft ein Paket. */
  zeigeFlug(id: string, port: number, kurz: Kurz) { const w = this.kabel.get(`${id} ${port}`); if (!w || this.unterwegs.size >= FLUG / 4 || this.eilig()) return; const u: Unterwegs = { nr: ++this.nr, kabel: w.k, hin: w.hin, start: this.uhr.jetzt(), dauer: this.kabelzeit, kurz, tot: false }; this.unterwegs.add(u); this.sag('paket'); this.uhr.nach(u.dauer, () => { this.unterwegs.delete(u); }); }
  /** Ein geprüfter Rahmen kommt aus der Gruppe. */
  ausGruppe(r: Rahmen) { const d = this.dose; if (d) this.leite(d.id, 0, r); }
}
