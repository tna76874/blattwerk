/** Das eine Netz dieses Tabs: Es läuft weiter, auch wenn man eine andere Seite ansieht, wird gemerkt und steckt sich in die Gruppe ein, sobald man in einer ist. */
import { eigen, speicher } from '../dom'; import { treff } from '../treff/treff'; import { fuehre } from './befehle'; import { GRUPPENNETZ, type Uebung } from './beispiele'; import { Gruppendose, KANAL } from './gruppe'; import { Gemeinsam, type Stueck } from './gemeinsam'; import { laufend } from './laufend'; import { Netz } from './netz'; import { leer, liesPlan, type Plan } from './plan';
export const TEMPO: [number, string][] = [[1000, 'Zeitlupe'], [400, 'langsam'], [120, 'normal'], [10, 'schnell']], PLATZ = 'netzwerk', LISTE = 'netzwerk:liste', MAX_LISTE = 20;
export interface Gemerkt { name: string; zeit: number; plan: Plan }
class Betrieb {
  /** Das eigene Netz. Es läuft auch weiter, während man am gemeinsamen baut. */ readonly eigenes = new Netz({ kabelzeit: 120 }); gemeinsam: Gemeinsam | null = null; meldung = ''; dose: Gruppendose | null = null; private wo = ''; private hoerer = new Set<() => void>(); private uhr = 0;
  /** Das Netz, das gerade auf der Fläche liegt. */
  get netz() { return this.gemeinsam?.netz ?? this.eigenes; }
  constructor() {
    this.eigenes.eilig = () => document.hidden; this.eigenes.kabelzeit = TEMPO.find(([t]) => t === speicher.lies('netzwerk:tempo', 120))?.[0] ?? 120; this.eigenes.hoere(a => { if (a === 'plan') this.merke(); });
    laufend.zugang = () => { const n = this.netz, an = this.gemeinsam ? [] : this.dose?.geraete().map(g => g[1]) ?? [], l = n.plan.geraete.filter(g => g.art !== 'router').map(g => n.rechner(g.id)).filter(r => r?.ips.length), r = l.find(x => x!.ips.some(ip => an.includes(ip))) ?? l[0]; return r ? { name: r.plan.name, fuehre: async z => { let t = ''; await fuehre(r, z, x => { t += x; }); return t; } } : null; };
    treff.hoere(a => { if (a === 'zustand' || a === 'raum') this.passe(); else if (a === 'stand' && !this.eigenes.plan.geraete.length) this.lade(); }); this.passe();
  }
  /** Zwischen dem eigenen und dem Netz der ganzen Gruppe wechseln. */
  wechsle(gemeinsam: boolean) {
    if (gemeinsam === !!this.gemeinsam) return; if (!gemeinsam) { this.gemeinsam!.zu(); this.gemeinsam = null; } else { if (this.gesperrt) throw new Error(this.gesperrt); const n = new Netz({ kabelzeit: this.eigenes.kabelzeit }); n.eilig = () => document.hidden; this.meldung = ''; this.gemeinsam = new Gemeinsam(n, treff.db<Stueck>(KANAL), treff.kanal(KANAL), treff.name, () => this.sag(), t => { this.meldung = t; this.sag(); }); this.gemeinsam.mitglieder(this.andere()); }
    this.sag();
  }
  private andere() { return treff.raum!.mitglieder.map(m => m.name).filter(n => n !== treff.name); }
  /** Jede Gruppe und das Üben allein haben ihren eigenen Speicher. */
  private passe() { const wo = `${eigen.an} ${treff.gruppe?.id ?? ''}`; if (wo !== this.wo) { clearTimeout(this.uhr); this.uhr = 0; this.dose?.zu(); this.dose = null; this.gemeinsam?.zu(); this.gemeinsam = null; this.wo = wo; this.lade(); } this.stecke(); }
  /** Darf man gerade ins Gruppennetz? Leer: ja. */
  get gesperrt() { const r = treff.raum; return !treff.verbunden || !r ? 'Du bist in keiner Gruppe.' : r.regeln.dienste[KANAL] === false && !treff.leitung ? 'Deine Lehrkraft hat das Gruppennetz ausgeschaltet.' : r.pause && !treff.leitung ? 'Gerade ist Pause.' : ''; }
  private stecke() { if (this.gesperrt) { if (this.gemeinsam) { this.gemeinsam.zu(); this.gemeinsam = null; this.sag(); } if (this.dose) { this.dose.zu(); this.dose = null; this.sag(); } return; } if (!this.dose) { this.dose = new Gruppendose(this.eigenes, treff.kanal(KANAL), () => this.sag()); this.sag(); } this.dose.mitglieder(this.andere()); this.gemeinsam?.mitglieder(this.andere()); }
  /** Meldet, wenn sich an der Gruppe etwas ändert. */
  hoere(f: () => void) { this.hoerer.add(f); return () => { this.hoerer.delete(f); }; }
  private sag() { for (const f of [...this.hoerer]) f(); }
  private lade() { let p = leer(); try { const x = speicher.lies<unknown>(PLATZ, null); if (x) p = liesPlan(x); } catch { /* unlesbar, dann leer */ } this.eigenes.lade(p); }
  private merke() { clearTimeout(this.uhr); this.uhr = window.setTimeout(() => this.sichere(), 600); }
  sichere() { clearTimeout(this.uhr); this.uhr = 0; if (!speicher.lies(PLATZ, null) && !this.eigenes.plan.geraete.length) return; speicher.setze(PLATZ, this.eigenes.plan); }
  tempo(t: number) { this.eigenes.kabelzeit = t; if (this.gemeinsam) { this.gemeinsam.netz.kabelzeit = t; this.gemeinsam.stellMichVor(); } speicher.setze('netzwerk:tempo', t); this.dose?.pruefe(); }
  get liste(): Gemerkt[] { return speicher.lies<Gemerkt[]>(LISTE, []); }
  sichereAls(name: string) { const l = this.liste.filter(x => x.name !== name); if (l.length >= MAX_LISTE) throw new Error(`Mehr als ${MAX_LISTE} Netze passen nicht. Lösche eins oder speichere als Datei.`); speicher.setze(LISTE, [{ name, zeit: Date.now(), plan: this.netz.plan }, ...l]); }
  vergiss(name: string) { speicher.setze(LISTE, this.liste.filter(x => x.name !== name)); }
  /** Freie Nummer im Gruppennetz: der eigene Platz in der Mitgliederliste, außer jemand benutzt die Adresse schon. */
  get nummer() { const l = (treff.raum?.alle ?? []).map(m => m.name).sort(), belegt = new Set([...this.dose?.anwesend.leute.values() ?? []].flatMap(p => p.geraete.map(g => g[1]))); let n = 10 + Math.max(0, l.indexOf(treff.name)) % 200; for (let i = 0; i < 200 && belegt.has(GRUPPENNETZ + n); i++) n = n >= 209 ? 10 : n + 1; return n; }
  starte(u: Uebung) { this.wechsle(false); this.eigenes.lade(u.baue(this.nummer)); }
}
let b: Betrieb | null = null; export const betrieb = () => b ??= new Betrieb();
if (typeof document !== 'undefined') document.addEventListener('visibilitychange', () => { if (document.hidden) b?.sichere(); });
