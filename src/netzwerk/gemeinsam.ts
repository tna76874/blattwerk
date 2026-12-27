/** Ein Netz für die ganze Gruppe: Alle sehen denselben Plan und bauen zusammen daran. Geräte und Kabel stehen einzeln in der Datenbank der Gruppe, jede Änderung
 *  kommt bei allen an. Jedes Gerät läuft in genau einem Browser: bei der Person, die es benutzt, sonst bei der ersten, die gerade dabei ist. Führt ein Kabel zu einem
 *  Gerät in einem anderen Browser, reist der Rahmen über den Kanal der Gruppe. Alles von anderen sind fremde Daten und wird geprüft. */
import type { Sammlung } from '../treff/gruppe/datenbank'; import { istIp } from './adressen'; import { LANGSAM, type Leitung } from './gruppe'; import type { Netz } from './netz'; import { fasse, type Kurz, liesRahmen, type Rahmen } from './pakete'; import { type GeraetPlan, type KabelPlan, liesPlan, neueKarte, type Plan } from './plan'; import { Rechner } from './rechner';
export const G_BREITE = 1920, G_HOEHE = 1080, G_GERAETE = 150; const RASTER = { breite: G_BREITE, hoehe: G_HOEHE, geraete: G_GERAETE }, FARBEN: Kurz['farbe'][] = ['arp', 'icmp', 'fehler', 'dhcp', 'dns', 'udp', 'tcp'], ZUSEHEN = 6;
export interface Stueck { g?: GeraetPlan; wer?: string; k?: KabelPlan }
const kabelName = (k: KabelPlan) => { const [x, y] = [`${k.a}.${k.ap}`, `${k.b}.${k.bp}`].sort(); return `k-${x}-${y}`; }, ding = (x: unknown) => x && typeof x === 'object' && !Array.isArray(x) ? x as Record<string, unknown> : {};
export class Gemeinsam {
  /** Wer gerade am gemeinsamen Netz sitzt, mich eingeschlossen. */ readonly dabei = new Map<string, number>(); /** Adressen, die Geräte anderswo per DHCP bekommen haben. */ readonly ips = new Map<string, string[]>();
  private wer = new Map<string, string>(); private stand = new Map<string, string>(); /** Kabel, die ich gesteckt habe. */ private meine = new Set<string>(); private offen = new Map<string, string | null>(); private ab: (() => void)[] = []; private zuletzt = ''; private da: string[] | null = null; private eimer = ZUSEHEN; private eimerZeit = 0; private aus = false; private wendetAn = false; private warte: Promise<unknown> = Promise.resolve();
  constructor(readonly netz: Netz, private db: Sammlung<Stueck>, private l: Leitung, private ich: string, private neu: () => void = () => 0, private fehler: (t: string) => void = () => 0) {
    netz.breite = G_BREITE; netz.hoehe = G_HOEHE; netz.hoechstens = G_GERAETE; netz.fern = id => this.laeuftBei(id) !== this.ich; netz.aufFern = (id, port, r) => this.sende(id, port, r); this.dabei.set(ich, 0);
    this.ab = [db.hoere(() => this.hole()), l.hoere((von, d) => this.nimm(von, ding(d))), netz.hoere(a => { if (a === 'plan' && !this.wendetAn) { this.merke(); this.stellMichVor(); } else if (a === 'zustand') this.stellMichVor(); })]; this.hole(true); l.an('alle', { t: 'gwer' }); this.stellMichVor(true);
  }
  /** In wessen Browser das Gerät läuft. Alle rechnen dasselbe aus. */
  laeuftBei(id: string): string { const w = this.wer.get(id); if (w && this.dabei.has(w)) return w; if (!w && !this.stand.has('g-' + id)) return this.ich; return [...this.dabei.keys()].sort()[0]; }
  besitzer(id: string) { return this.wer.get(id) ?? ''; }
  /** Ab jetzt läuft das Gerät hier, zum Beispiel weil ich sein Terminal benutzen will. */
  uebernimm(id: string) { if (this.wer.get(id) === this.ich && !this.netz.fern(id)) return; this.wer.set(id, this.ich); this.merke(); this.verteile(); }

  // ---- Plan und Datenbank
  /** Vergleicht die Fläche mit dem, was alle haben, und schreibt nur die Unterschiede. */
  private merke() {
    if (this.aus) return; const jetzt = new Map<string, [string, Stueck]>(); for (const g of this.netz.plan.geraete) { if (!this.wer.has(g.id)) this.wer.set(g.id, this.ich); const w = { g, wer: this.wer.get(g.id)! }; jetzt.set('g-' + g.id, [JSON.stringify(w), w]); } for (const k of this.netz.plan.kabel) jetzt.set(kabelName(k), [JSON.stringify({ k }), { k }]);
    for (const [k, [t]] of jetzt) if (this.stand.get(k) !== t) { if (k.startsWith('k-') && !this.stand.has(k)) this.meine.add(k); this.stand.set(k, t); this.schreibe(k, t); } for (const k of [...this.stand.keys()]) if (!jetzt.has(k)) { this.stand.delete(k); this.meine.delete(k); if (k.startsWith('g-')) this.wer.delete(k.slice(2)); this.schreibe(k, null); }
  }
  /** Nacheinander. Kommt für dasselbe Stück schon das Nächste, entfällt das Alte. */
  private schreibe(k: string, t: string | null) { const da = this.offen.has(k); this.offen.set(k, t); if (da) return; this.warte = this.warte.then(async () => { let zuletzt: string | null | undefined; try { while (zuletzt !== this.offen.get(k)) { zuletzt = this.offen.get(k)!; if (zuletzt === null) await this.db.loesche(k); else await this.db.setze(k, JSON.parse(zuletzt) as Stueck); } } catch (e) { this.fehler((e as Error).message); } finally { this.offen.delete(k); if (!this.aus) this.hole(); } }); }
  /** Was andere geändert haben, kommt auf die Fläche. Eigenes, das noch unterwegs ist, bleibt. */
  private hole(erst = false) {
    if (this.aus) return; if (!erst) this.merke(); const geraete: GeraetPlan[] = [], kabel: KabelPlan[] = [], wer = new Map<string, string>(), lokal = new Map<string, Stueck>(); for (const g of this.netz.plan.geraete) lokal.set('g-' + g.id, { g, wer: this.wer.get(g.id) }); for (const k of this.netz.plan.kabel) lokal.set(kabelName(k), { k });
    const nimm = (k: string, w: Stueck) => { const x = ding(w), g = ding(x.g); if (k === 'g-' + String(g.id) && g.art !== 'dose') { geraete.push(g as unknown as GeraetPlan); wer.set(String(g.id), typeof x.wer === 'string' ? x.wer.slice(0, 60) : ''); } else if (x.k && k === kabelName(ding(x.k) as unknown as KabelPlan)) kabel.push(x.k as KabelPlan); };
    for (const e of [...this.db.alle()].sort((a, b) => a.k < b.k ? -1 : 1)) if (!this.offen.has(e.k)) nimm(e.k, e.w); for (const [k, t] of this.offen) if (t !== null && lokal.has(k)) nimm(k, lokal.get(k)!);
    let p: Plan; try { p = liesPlan({ v: 1, geraete, kabel }, RASTER); } catch { return; } this.wer = new Map(p.geraete.map(g => [g.id, wer.get(g.id)!])); const s = new Map<string, string>(); for (const g of p.geraete) s.set('g-' + g.id, JSON.stringify({ g, wer: wer.get(g.id) })); for (const k of p.kabel) s.set(kabelName(k), JSON.stringify({ k }));
    this.steckeUm(kabel, p, s); const gleich = s.size === this.stand.size && [...s].every(([k, t]) => this.stand.get(k) === t); this.stand = s; if (gleich && !erst) return; this.wende(p); this.neu();
  }
  /** Zwei Personen haben zugleich denselben Anschluss belegt. Alle behalten dasselbe Kabel, das andere steckt um, wer es gesteckt hat. */
  private steckeUm(kabel: KabelPlan[], p: Plan, gilt: Map<string, string>) {
    for (const n of [...this.meine]) { if (gilt.has(n) || this.offen.has(n)) continue; this.meine.delete(n); const k = kabel.find(x => kabelName(x) === n); if (!k) continue; this.schreibe(n, null); if (![k.a, k.b].every(id => p.geraete.some(g => g.id === id))) continue;
      setTimeout(() => { if (this.aus) return; try { this.netz.verbinde(k.a, k.b); } catch (e) { this.fehler((e as Error).message); } }, 0); }
  }
  private wende(p: Plan) { this.wendetAn = true; this.netz.gleicheAn(p); /* sag() meldet gesammelt im nächsten Schritt */ queueMicrotask(() => queueMicrotask(() => { this.wendetAn = false; this.stellMichVor(); })); }
  /** Jemand kam oder ging, oder ein Gerät wechselt den Browser. */
  private verteile() { this.merke(); this.wende({ ...this.netz.plan, geraete: this.netz.plan.geraete.map(g => ({ ...g })), kabel: this.netz.plan.kabel.map(k => ({ ...k })) }); this.neu(); }
  /** Stellt ein anderes Netz dazu, mit neuen Kennungen an einen freien Platz. Die Gruppendose bleibt weg, hier hängt ohnehin alles zusammen. */
  fuegeEin(p: Plan) {
    const l = p.geraete.filter(g => g.art !== 'dose'); if (!l.length) throw new Error('In deinem Netz steht noch nichts.'); if (l.length + this.netz.plan.geraete.length > G_GERAETE) throw new Error(`Mehr als ${G_GERAETE} Geräte passen nicht auf die Fläche.`);
    const x0 = Math.min(...l.map(g => g.x)), y0 = Math.min(...l.map(g => g.y)), b = Math.max(...l.map(g => g.x)) - x0, h = Math.max(...l.map(g => g.y)) - y0, stoert = (x: number, y: number) => l.reduce((n, g) => n + this.netz.plan.geraete.filter(q => Math.abs(q.x - (g.x - x0 + x)) < 110 && Math.abs(q.y - (g.y - y0 + y)) < 100).length, 0); let best = [80, 80], n = Infinity;
    for (const f of [.5, .75, 1]) for (let y = 80; y + h <= G_HOEHE * f - 80 && n; y += 60) for (let x = 80; x + b <= G_BREITE * f - 80 && n; x += 60) { const s = stoert(x, y); if (s < n) { n = s; best = [x, y]; } }
    const id = new Map(l.map(g => [g.id, g.art[0] + Math.floor(this.netz.zufall() * 36 ** 6).toString(36).padStart(6, '0')])), da = new Set(this.netz.plan.geraete.map(g => g.name)), name = (t: string) => { let x = t; for (let i = 2; da.has(x); i++) x = `${t.slice(0, 20)} ${i}`; da.add(x); return x; };
    const neu = l.map(g => ({ ...structuredClone(g), id: id.get(g.id)!, name: name(g.name), x: g.x - x0 + best[0], y: g.y - y0 + best[1], karten: g.karten.map(k => ({ ...k, mac: neueKarte(this.netz.zufall).mac })) })); neu.forEach(g => this.wer.set(g.id, this.ich));
    this.netz.gleicheAn({ v: 1, geraete: [...this.netz.plan.geraete, ...neu], kabel: [...this.netz.plan.kabel, ...p.kabel.filter(k => id.has(k.a) && id.has(k.b)).map(k => ({ ...k, a: id.get(k.a)!, b: id.get(k.b)! }))] });
  }

  // ---- Wer dabei ist
  private vorstellung() { const i: Record<string, string[]> = {}; for (const g of this.netz.plan.geraete) if (g.karten.some(k => k.dhcp)) { const r = this.netz.rechner(g.id); if (r?.ips.length) i[g.id] = r.ips; } return { t: 'gda', k: Math.min(LANGSAM, Math.round(this.netz.kabelzeit)), i }; }
  stellMichVor(immer = false) { if (this.aus) return; const v = this.vorstellung(), t = JSON.stringify(v); if (!immer && t === this.zuletzt) return; this.zuletzt = t; this.l.an('alle', v); }
  /** Neue Mitglieder in der Gruppe erfahren, dass ich hier bin. Wer die Gruppe verlässt, ist auch hier weg. */
  mitglieder(da: string[]) { const alt = this.da; this.da = da; let weg = false; for (const n of [...this.dabei.keys()]) if (n !== this.ich && !da.includes(n)) { this.dabei.delete(n); weg = true; } if (alt && da.some(n => !alt.includes(n))) this.stellMichVor(true); if (weg) this.verteile(); }
  private nimm(von: string, d: Record<string, unknown>) {
    if (this.aus || von === this.ich) return;
    if (d.t === 'gwer') this.l.an(von, this.vorstellung());
    else if (d.t === 'gda') { const neu = !this.dabei.has(von); if (neu && this.dabei.size > 400) return; this.dabei.set(von, typeof d.k === 'number' && d.k >= 0 ? Math.min(LANGSAM, d.k) : 0); this.netz.fremdzeit = Math.max(...this.dabei.values()); for (const [id, l] of Object.entries(ding(d.i)).slice(0, G_GERAETE)) if (Array.isArray(l) && this.laeuftBei(id) === von) this.ips.set(id, l.filter(istIp).slice(0, 4)); if (neu) this.verteile(); else this.neu(); }
    else if (d.t === 'gweg') { if (this.dabei.delete(von)) this.verteile(); }
    else if (d.t === 'gr' && typeof d.z === 'string' && Number.isInteger(d.p)) { const port = d.p as number, nachbar = this.netz.nachbar(d.z, port); if (!nachbar || this.laeuftBei(nachbar) !== von) return; const r = liesRahmen(d.r); if (r) this.netz.vonFern(d.z, port, r); }
    else if (d.t === 'gf' && typeof d.z === 'string' && Number.isInteger(d.p) && this.netz.fern(d.z)) { const n = this.netz.nachbar(d.z, d.p as number); if (n && this.netz.fern(n) && typeof d.x === 'string' && FARBEN.includes(d.f as never)) this.netz.zeigeFlug(n, this.portZu(n, d.z, d.p as number), { protokoll: d.x.slice(0, 6), farbe: d.f as Kurz['farbe'], quelle: '', ziel: '', text: d.q === 1 ? 'Pong' : '' }); }
  }
  private portZu(n: string, id: string, port: number) { const k = this.netz.plan.kabel.find(x => x.a === id && x.ap === port || x.b === id && x.bp === port); return !k ? -1 : k.a === n ? k.ap : k.bp; }
  private sende(id: string, port: number, r: Rahmen) { this.l.an(this.laeuftBei(id), { t: 'gr', z: id, p: port, r }); this.zeigAllen(id, port, r); }
  /** Damit auch die anderen sehen, dass etwas läuft: wenige Hinweise je Sekunde, ohne Inhalt. */
  private zeigAllen(id: string, port: number, r: Rahmen) { const j = Date.now(); this.eimer = Math.min(ZUSEHEN, this.eimer + (j - this.eimerZeit) * ZUSEHEN / 1000); this.eimerZeit = j; if (this.eimer < 1 || this.dabei.size < 3) return; this.eimer--; const k = fasse(r), dort = this.laeuftBei(id); for (const n of this.dabei.keys()) if (n !== this.ich && n !== dort) this.l.an(n, { t: 'gf', z: id, p: port, x: k.protokoll, f: k.farbe, ...(k.text.startsWith('Pong') ? { q: 1 } : {}) }); }
  adressen(g: GeraetPlan): string[] { const x = this.netz.geraet(g.id); return x instanceof Rechner ? x.ips : g.karten.some(k => k.dhcp) ? this.ips.get(g.id) ?? [] : g.karten.map(k => k.ip).filter(Boolean); }
  /** Alles ist verschickt. */
  async fertig() { while (this.offen.size) await this.warte; }
  zu() { if (this.aus) return; this.l.an('alle', { t: 'gweg' }); this.aus = true; this.ab.forEach(f => f()); this.netz.halt(); this.netz.aufFern = null; }
}
