/** Die Gruppendose: Alle Dosen einer Gruppe hängen an einem gemeinsamen, verteilten Switch. Jeder Browser merkt sich selbst, bei wem welche MAC-Adresse steckt,
 *  und schickt Rahmen nur dorthin; Unbekanntes und Rundrufe gehen an alle, die eingesteckt sind. Rahmen von anderen sind fremde Daten und werden geprüft. */
import { ALLE, istIp } from './adressen'; import type { Netz } from './netz'; import { liesRahmen, type Rahmen } from './pakete'; import { ports } from './plan';
/** Wie treff.kanal('netzwerk'). */
export interface Leitung { an(wem: string, d: unknown): number; hoere(f: (von: string, d: unknown) => void): () => void }
export interface Person { name: string; /** Name und Adresse der Geräte, die direkt an der Dose hängen. */ geraete: [string, string][]; kabelzeit: number }
export const KANAL = 'netzwerk', LANGSAM = 1200; const MAX_GERAETE = 12, MAX_MACS = 400;
const ding = (x: unknown) => x && typeof x === 'object' ? x as Record<string, unknown> : {};
function liesPerson(name: string, d: Record<string, unknown>): Person { return { name, kabelzeit: typeof d.k === 'number' && d.k >= 0 ? Math.min(LANGSAM, d.k) : 0, geraete: (Array.isArray(d.g) ? d.g : []).slice(0, MAX_GERAETE).flatMap((g: unknown) => Array.isArray(g) && typeof g[0] === 'string' && istIp(g[1]) ? [[g[0].replace(/[\p{Cc}\p{Cf}]/gu, '').slice(0, 24), g[1]] as [string, string]] : []) }; }

/** Wer gerade eingesteckt ist. Auch die Leitung benutzt das für ihre Übersicht, ohne selbst ein Netz zu haben. */
export class Anwesende {
  readonly leute = new Map<string, Person>(); private ab: () => void;
  constructor(l: Leitung, private neu: () => void, private sonst: (von: string, d: Record<string, unknown>) => void = () => 0) { this.ab = l.hoere((von, x) => { const d = ding(x); if (d.t === 'da') { if (this.leute.size < 400 || this.leute.has(von)) { this.leute.set(von, liesPerson(von, d)); this.neu(); } } else if (d.t === 'weg') { if (this.leute.delete(von)) this.neu(); } this.sonst(von, d); }); l.an('alle', { t: 'wer' }); }
  /** Nur wer noch in der Gruppe da ist, zählt. */
  nur(da: string[]) { let n = false; for (const x of [...this.leute.keys()]) if (!da.includes(x)) { this.leute.delete(x); n = true; } if (n) this.neu(); }
  zu() { this.ab(); this.leute.clear(); }
}
export class Gruppendose {
  readonly anwesend: Anwesende; readonly macs = new Map<string, string>(); private ab: () => void; private zuletzt = ''; private steckt = false;
  constructor(private netz: Netz, private l: Leitung, private neu: () => void = () => 0) {
    this.anwesend = new Anwesende(l, () => this.leuteNeu(), (von, d) => { if (d.t === 'wer') { if (this.steckt) this.stellMichVor(von); } else if (d.t === 'da') { if (this.steckt && d.neu) this.stellMichVor(von); } else if (d.t === 'r') this.empfange(von, d.r); });
    this.ab = netz.hoere(a => { if (a === 'plan' || a === 'zustand') this.pruefe(); }); netz.aufGruppe = r => this.sende(r); this.pruefe();
  }
  private leuteNeu() { this.netz.fremdzeit = Math.max(0, ...[...this.anwesend.leute.values()].map(p => p.kabelzeit)); for (const [m, n] of this.macs) if (!this.anwesend.leute.has(n)) this.macs.delete(m); this.neu(); }
  /** Geräte, die ohne Router dazwischen an der Dose hängen. */
  geraete(): [string, string][] {
    const p = this.netz.plan, d = this.netz.dose, l: [string, string][] = []; if (!d) return l; const da = new Set([d.id]), reihe = [d.id]; while (reihe.length) { const x = reihe.shift()!; for (const k of p.kabel) for (const [von, an, port] of [[k.a, k.b, k.bp], [k.b, k.a, k.ap]] as const) { if (von !== x) continue; const g = p.geraete.find(y => y.id === an)!; if (g.art === 'switch') { if (!da.has(an)) { da.add(an); reihe.push(an); } } else if (port < ports(g)) { const ip = this.netz.rechner(an)?.adresse(port)?.ip; if (ip) l.push([g.name, ip]); } } } return l.slice(0, MAX_GERAETE);
  }
  private vorstellung() { return { t: 'da', g: this.geraete(), k: Math.min(LANGSAM, Math.round(this.netz.kabelzeit)) }; }
  private stellMichVor(wem: string) { this.l.an(wem, this.vorstellung()); }
  /** Hat sich an der Dose etwas geändert, erfahren es alle. */
  pruefe() { const s = this.netz.doseSteckt, v = JSON.stringify(this.vorstellung()); if (!s) { if (this.steckt) { this.steckt = false; this.zuletzt = ''; this.l.an('alle', { t: 'weg' }); this.neu(); } return; } const neu = !this.steckt; if (!neu && v === this.zuletzt) return; this.steckt = true; this.zuletzt = v; this.l.an('alle', { ...this.vorstellung(), ...(neu ? { neu: 1 } : {}) }); this.neu(); }
  get dran() { return this.steckt; }
  private sende(r: Rahmen) { if (!this.steckt) return; const n = r.an === ALLE ? undefined : this.macs.get(r.an); if (n) this.l.an(n, { t: 'r', r }); else for (const x of this.anwesend.leute.keys()) this.l.an(x, { t: 'r', r }); }
  private empfange(von: string, x: unknown) { if (!this.steckt || !this.anwesend.leute.has(von)) return; const r = liesRahmen(x); if (!r) return; this.macs.delete(r.von); this.macs.set(r.von, von); if (this.macs.size > MAX_MACS) this.macs.delete(this.macs.keys().next().value!); this.netz.ausGruppe(r); }
  /** Neue Mitglieder in der Gruppe: Sie sollen wissen, dass hier jemand eingesteckt ist. */
  mitglieder(da: string[]) { const neu = da.filter(n => !this.da.includes(n)); this.da = da; this.anwesend.nur(da); if (this.steckt) neu.forEach(n => this.stellMichVor(n)); } private da: string[] = [];
  zu() { if (this.steckt) this.l.an('alle', { t: 'weg' }); this.ab(); this.anwesend.zu(); this.netz.aufGruppe = null; this.netz.fremdzeit = 0; this.steckt = false; }
}
