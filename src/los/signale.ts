import type { Signale } from '../lernmodell/kern';
/** Beobachtet, wie eine Antwort entsteht: Zeiten, Tippen, Löschen, Mausweg, Zögern, Leerlauf. Der Weg selbst wird nicht aufgehoben, nur die Zahlen, die daraus entstehen. Gewertet werden sie allein vom Lernmodell. */
let vorige: { i: number; n: number; x: number; y: number } | null = null, reihe = 0;
/** Neue Person oder neuer Durchgang: Die Reihe „immer dieselbe Stelle“ beginnt von vorn. */
export const vergissStelle = () => { vorige = null; reihe = 0; };
export class Beobachter {
  private t0: number; private erste = 0; private tasten = 0; private geloescht = 0; private wechsel = 0; private weg = 0; private wegSeit = 0; private bei: number[]; private auf = -1; private seit = 0;
  private pfad = 0; private start: [number, number] | null = null; private ort: [number, number] | null = null; private zug: [number, number] = [0, 0]; private kehren = 0; private war = -1; private zurueck = 0; private regung: number; private ruhe = 0; private daneben = 0; private gleich = 0;
  constructor(optionen = 0, private uhr: () => number = () => performance.now()) { this.t0 = this.regung = uhr(); this.bei = Array(optionen).fill(0); }
  private los() { this.lebt(); if (!this.erste) this.erste = this.uhr() - this.t0 - this.weg; }
  /** Irgendeine Regung: Maus, Finger, Taste, Rollen. Auch der Beweis, dass jemand wieder da ist. */
  lebt() { const j = this.uhr(); if (this.wegSeit) { this.versteckt(false); return; } this.ruhe = Math.max(this.ruhe, j - this.regung); this.regung = j; }
  taste() { this.los(); this.tasten++; } loesche() { this.los(); this.geloescht++; } aendere() { this.los(); this.wechsel++; }
  /** Zeiger über Antwort i (Platz in der Vorlage), −1: über keiner. Ein Streifen unter 150 ms zählt nicht als Besuch. */
  zeige(i: number) {
    const j = this.uhr(); if (this.auf >= 0) { const d = j - this.seit; this.bei[this.auf] += d; if (d >= 150) { if (this.war >= 0 && this.war !== this.auf && this.besuche.has(this.auf)) this.zurueck++; this.besuche.add(this.auf); this.war = this.auf; } } this.auf = i < this.bei.length ? i : -1; this.seit = j;
  }
  private besuche = new Set<number>();
  /** Mausbewegung in Bildpunkten. Kleines Zittern unter 12 Punkten zählt nicht als Kehrtwende. */
  bewege(x: number, y: number) {
    this.lebt(); if (!this.ort) { this.start = this.ort = [x, y]; return; } const dx = x - this.ort[0], dy = y - this.ort[1]; if (Math.abs(dx) < 12 && Math.abs(dy) < 12) return; this.pfad += Math.hypot(dx, dy); if (dx * this.zug[0] + dy * this.zug[1] < 0) this.kehren++; this.zug = [dx, dy]; this.ort = [x, y];
  }
  /** Klick ins Leere */
  klickeDaneben() { this.lebt(); this.daneben++; }
  /** Klick auf die angezeigte Antwort i von n. Wer immer dieselbe Stelle trifft, ohne sich zu rühren, liest wohl nicht. */
  waehle(i: number, n: number, x: number, y: number) { this.lebt(); reihe = vorige && (x || y) && vorige.i === i && vorige.n === n && Math.hypot(vorige.x - x, vorige.y - y) < 40 ? reihe + 1 : 1; vorige = { i, n, x, y }; this.gleich = reihe; }
  versteckt(ja: boolean) { const j = this.uhr(); if (ja) { if (!this.wegSeit) { this.ruhe = Math.max(this.ruhe, j - this.regung); this.wegSeit = j; } } else if (this.wegSeit) { this.weg += j - this.wegSeit; this.wegSeit = 0; this.regung = j; } }
  fertig(): Signale {
    this.versteckt(false); this.lebt(); this.zeige(-1); const ms = this.uhr() - this.t0 - this.weg, gerade = this.start && this.ort ? Math.hypot(this.ort[0] - this.start[0], this.ort[1] - this.start[1]) : 0;
    return { ms, erste: this.erste || ms, tasten: this.tasten, geloescht: this.geloescht, wechsel: this.wechsel, weg: this.weg, optionen: this.bei, umweg: this.pfad ? Math.min(999, Math.round(10 * this.pfad / Math.max(gerade, 40))) : 0, kehren: this.kehren, besucht: this.besuche.size, zurueck: this.zurueck, ruhe: this.ruhe, daneben: this.daneben, gleich: this.gleich };
  }
}
