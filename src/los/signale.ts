import type { Signale } from '../lernmodell/kern';
/** Beobachtet, wie eine Antwort entsteht: Zeiten, Tippen, Löschen, Zögern bei einer Antwort. Alles bleibt in diesem Browser und wird nur vom Lernmodell gelesen. */
export class Beobachter {
  private t0: number; private erste = 0; private tasten = 0; private geloescht = 0; private wechsel = 0; private weg = 0; private wegSeit = 0; private bei: number[]; private auf = -1; private seit = 0;
  constructor(optionen = 0, private uhr: () => number = () => performance.now()) { this.t0 = uhr(); this.bei = Array(optionen).fill(0); }
  private los() { if (!this.erste) this.erste = this.uhr() - this.t0 - this.weg; }
  taste() { this.los(); this.tasten++; } loesche() { this.los(); this.geloescht++; } aendere() { this.los(); this.wechsel++; }
  /** Zeiger über Antwort i (Platz in der Vorlage), −1: über keiner */
  zeige(i: number) { const j = this.uhr(); if (this.auf >= 0) this.bei[this.auf] += j - this.seit; this.auf = i < this.bei.length ? i : -1; this.seit = j; }
  versteckt(ja: boolean) { if (ja) { if (!this.wegSeit) this.wegSeit = this.uhr(); } else if (this.wegSeit) { this.weg += this.uhr() - this.wegSeit; this.wegSeit = 0; } }
  fertig(): Signale { this.versteckt(false); this.zeige(-1); const ms = this.uhr() - this.t0 - this.weg; return { ms, erste: this.erste || ms, tasten: this.tasten, geloescht: this.geloescht, wechsel: this.wechsel, weg: this.weg, optionen: this.bei }; }
}
