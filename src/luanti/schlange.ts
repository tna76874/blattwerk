/** Schickt die Schritte des Bauroboters der Reihe nach ans Spiel, gebündelt und immer nur ein Paket zur Zeit. Ein neuer Lauf wartet, bis der alte ganz angekommen ist:
 *  So stimmen Editor und Welt auch dann überein, wenn jemand schnell hintereinander startet. */
import type { Antwort, Robo } from './ordnung';
export class Schlange {
  private l: Robo[] = []; private laeuft = false; private war = false; private stand = 0;
  constructor(private frag: (x: Robo) => Promise<Antwort>, private fehler: (t: string) => void, private pause = 100) { }
  get leer() { return !this.laeuft && !this.l.some(x => x.was === 'folge'); }
  /** Ein neuer Lauf. Der Roboter geht zum Startfeld, sobald es etwas zu tun gibt, oder gleich, wenn er schon unterwegs war. */
  neu() { if (this.war) { this.l.push({ was: 'los' }); this.war = false; void this.los(); } else if (!this.l.some(x => x.was === 'los')) this.l.push({ was: 'los' }); }
  schritt(z: string) { this.war = true; const e = this.l.at(-1); if (e?.was === 'folge' && e.f!.length < 1000) e.f += z; else this.l.push({ was: 'folge', f: z }); void this.los(); }
  weg() { this.l = [{ was: 'los' }]; this.war = false; this.stand++; }
  private async los() {
    if (this.laeuft) return; this.laeuft = true;
    try { await new Promise(f => setTimeout(f, this.pause)); while (this.l.length) { const n = this.stand, x = this.l.shift()!, a = await this.frag(x); if (n !== this.stand) continue; if (!a.ok) { this.weg(); this.laeuft = false; this.fehler(a.t ?? 'Der Roboter antwortet nicht.'); return; } if (this.l.length) await new Promise(f => setTimeout(f, this.pause)); } } finally { this.laeuft = false; }
  }
}
