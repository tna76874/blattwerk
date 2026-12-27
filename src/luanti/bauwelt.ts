/** Der Bauroboter als Welt für die Programmierumgebung. Die Bühne ist das Spiel: Jede Handlung geht als ein Zeichen an den Roboter dort (werkzeuge/luanti/mod/roboter.lua).
 *  Hier wird mitgerechnet, damit Bedingungen sofort eine Antwort haben und Fehler bei der richtigen Zeile stehen. Entscheiden tut immer das Spiel. */
import { PyFehler } from '../python/baum'; import { alsText, typ, type Befehl, type Wert } from '../python/ausfuehren'; import type { Welt } from '../umgebung/welten';
/** Zeichen je Block, in Lua dieselbe Liste. */
export const BLOCK: Record<string, string> = { rot: 'R', blau: 'B', gelb: 'G', grün: 'U', weiß: 'W', schwarz: 'S', orange: 'O', lila: 'L', türkis: 'T', rosa: 'P', glas: 'C', holz: 'H', stein: 'Q', ziegel: 'Z', licht: 'M' };
export const HOCH = 20, HOECHSTENS = 4000; const DX = [0, 1, 0, -1], DZ = [1, 0, -1, 0];
/** Bauplatz: seite Felder breit und tief. bloecke: "rechts,Schicht,hinten" -> Zeichen, bleibt über mehrere Läufe dieselbe Karte. */
export interface Platz { seite: number; bloecke: Map<string, string> }
/** Der Stand kommt als Text: je Block drei Ziffern zur Basis 36 und ein Zeichen. */
export const bloeckeAus = (t: unknown) => { const m = new Map<string, string>(); if (typeof t === 'string') for (const [, a, h, v, c] of t.matchAll(/([0-9a-z])([0-9a-z])([0-9a-z])([A-Z?])/g)) m.set([a, h, v].map(x => parseInt(x, 36)).join(','), c); return m; };
export class BauWelt implements Welt {
  a = 0; v = 0; h = 1; d = 0; zahl = 0; befehle: Record<string, Befehl>;
  constructor(readonly p: Platz, private melde: (zeichen: string) => void = () => 0) {
    const B = (n: string, k: 0 | 1, f: (x: Wert) => Wert): Befehl => a => { if (a.length !== k) throw new PyFehler('TypeError', `${n}() braucht ${k ? 'einen Wert' : 'keinen Wert'} in der Klammer.`); return f(a[0]); };
    const tut = (z: string) => { if (++this.zahl > HOECHSTENS) throw new PyFehler('Ende', `Nach ${HOECHSTENS} Schritten ist Schluss. Hört die Wiederholung wirklich auf?`); this.melde(z); return null; }, da = (a: number, h: number, v: number) => this.p.bloecke.has(`${a},${h},${v}`), drin = (a: number, v: number) => a >= 0 && v >= 0 && a < p.seite && v < p.seite;
    const geh = (z: string, da_: number, dh: number, dv: number) => { const a = this.a + da_, h = this.h + dh, v = this.v + dv; if (!drin(a, v)) throw new PyFehler('Rand', 'Hier endet euer Platz.'); if (h < 1) throw new PyFehler('Rand', 'Tiefer geht es nicht.'); if (h > HOCH) throw new PyFehler('Rand', 'Höher geht es nicht.'); if (da(a, h + 1, v)) throw new PyFehler('Aua', 'Da ist ein Block im Weg.'); this.a = a; this.h = h; this.v = v; return tut(z); };
    this.befehle = {
      vor: B('vor', 0, () => geh('v', DX[this.d], 0, DZ[this.d])), zurueck: B('zurueck', 0, () => geh('z', -DX[this.d], 0, -DZ[this.d])), hoch: B('hoch', 0, () => geh('h', 0, 1, 0)), runter: B('runter', 0, () => geh('t', 0, -1, 0)),
      links: B('links', 0, () => { this.d = (this.d + 3) % 4; return tut('l'); }), rechts: B('rechts', 0, () => { this.d = (this.d + 1) % 4; return tut('r'); }),
      setze: B('setze', 1, x => { const c = typ(x) === 'str' ? BLOCK[alsText(x).toLowerCase()] : undefined; if (!c) throw new PyFehler('ValueError', `${alsText(x, true)} kann der Roboter nicht setzen. Es gibt: ${Object.keys(BLOCK).join(', ')}.`); this.p.bloecke.set(`${this.a},${this.h},${this.v}`, c); return tut(c); }),
      entferne: B('entferne', 0, () => { if (!this.p.bloecke.delete(`${this.a},${this.h},${this.v}`)) throw new PyFehler('Leer', 'Unter dem Roboter liegt kein Block.'); return tut('n'); }),
      vorne_frei: B('vorne_frei', 0, () => { const a = this.a + DX[this.d], v = this.v + DZ[this.d]; return drin(a, v) && !da(a, this.h + 1, v); }), block_unten: B('block_unten', 0, () => da(this.a, this.h, this.v)),
    };
  }
  zeichne() { /* Die Bühne ist das Spiel. */ }
}
