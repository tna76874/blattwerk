import { PyFehler } from '../python/baum';
import { zahl, alsText, typ, type Befehl, type Wert } from '../python/ausfuehren';

export interface Strecke { x1: number; y1: number; x2: number; y2: number; f: string; d: number }
export interface Welt { befehle: Record<string, Befehl>; zeichne(c: CanvasRenderingContext2D, b: number, h: number): void }
const braucht = (n: string, a: Wert[], k: number, art: 'zahl' | 'text' = 'zahl') => {
  if (a.length !== k) throw new PyFehler('TypeError', `${n}() braucht ${k === 0 ? 'keinen Wert' : k === 1 ? 'einen Wert' : k + ' Werte'} in der Klammer, bekommen hat es ${a.length}.`);
  for (const x of a) if (art === 'zahl' && !['int', 'float'].includes(typ(x))) throw new PyFehler('TypeError', `${n}() braucht eine Zahl, bekommen hat es ${alsText(x, true)}.`);
};

export class TurtleWelt implements Welt {
  x = 0; y = 0; r = 0; stift = true; farbe = 'black'; dicke = 2; strecken: Strecke[] = []; befehle: Record<string, Befehl> = {};
  constructor(public feld: [number, number] = [400, 300], public ziel: Strecke[] = [], start: number[] = [0, 0, 0]) {
    [this.x, this.y, this.r] = [start[0], start[1], start[2] ?? 0];
    const b = this.befehle, B = (namen: string, k: number, f: (a: number[]) => Wert | void) => namen.split(' ').forEach(n => { b['turtle.' + n] = a => { braucht('turtle.' + n, a, k); const w = f(a.map(zahl)); return w === undefined ? null : w; }; });
    B('forward fd', 1, ([s]) => this.gehe(s)); B('backward back bk', 1, ([s]) => this.gehe(-s));
    B('left lt', 1, ([w]) => { this.r = this.dreh(w); }); B('right rt', 1, ([w]) => { this.r = this.dreh(-w); }); B('setheading seth', 1, ([w]) => { this.r = ((w % 360) + 360) % 360; });
    B('goto setpos setposition', 2, ([x, y]) => this.nach(x, y)); B('home', 0, () => { this.nach(0, 0); this.r = 0; });
    B('penup up pu', 0, () => { this.stift = false; }); B('pendown down pd', 0, () => { this.stift = true; }); B('pensize width', 1, ([d]) => { this.dicke = d; });
    B('dot', 1, ([d]) => { this.strecken.push({ x1: this.x, y1: this.y, x2: this.x, y2: this.y, f: this.farbe, d }); });
    B('circle', 1, ([rad]) => { const s = 2 * Math.PI * rad / 36; for (let i = 0; i < 36; i++) { this.r = this.dreh(5); this.gehe(s); this.r = this.dreh(5); } });
    const n = (z: number) => Math.round(z * 1e6) / 1e6; B('xcor', 0, () => n(this.x)); B('ycor', 0, () => n(this.y)); B('heading', 0, () => n(this.r));
    b['turtle.pencolor'] = b['turtle.color'] = a => { braucht('turtle.pencolor', a, 1, 'text'); this.farbe = alsText(a[0]); return null; };
    b['turtle.speed'] = b['turtle.shape'] = b['turtle.hideturtle'] = b['turtle.showturtle'] = b['turtle.done'] = () => null;
  }
  private dreh(w: number) { return (((this.r + w) % 360) + 360) % 360; }
  private gehe(s: number) { const a = this.r * Math.PI / 180; this.nach(this.x + s * Math.cos(a), this.y + s * Math.sin(a)); }
  private nach(x: number, y: number) { if (this.stift) this.strecken.push({ x1: this.x, y1: this.y, x2: x, y2: y, f: this.farbe, d: this.dicke }); this.x = x; this.y = y; }
  zeichne(c: CanvasRenderingContext2D, b: number, h: number) {
    const m = Math.min(b / this.feld[0], h / this.feld[1]), P = (x: number, y: number): [number, number] => [b / 2 + x * m, h / 2 - y * m];
    c.fillStyle = '#fff'; c.fillRect(0, 0, b, h); c.lineWidth = 1;
    for (let g = -Math.floor(this.feld[0] / 40) * 20; g <= this.feld[0] / 2; g += 20) { c.strokeStyle = g ? '#e9eef3' : '#b9c7d4'; c.beginPath(); c.moveTo(...P(g, this.feld[1] / 2)); c.lineTo(...P(g, -this.feld[1] / 2)); c.stroke(); }
    for (let g = -Math.floor(this.feld[1] / 40) * 20; g <= this.feld[1] / 2; g += 20) { c.strokeStyle = g ? '#e9eef3' : '#b9c7d4'; c.beginPath(); c.moveTo(...P(-this.feld[0] / 2, g)); c.lineTo(...P(this.feld[0] / 2, g)); c.stroke(); }
    const male = (l: Strecke[], ziel: boolean) => l.forEach(s => {
      c.strokeStyle = c.fillStyle = ziel ? '#f5cf73' : s.f; c.lineCap = 'round'; c.lineWidth = ziel ? s.d * m + 7 : Math.max(1.5, s.d * m);
      c.beginPath(); if (s.x1 === s.x2 && s.y1 === s.y2) { c.arc(...P(s.x1, s.y1), s.d * m / 2 + (ziel ? 3 : 0), 0, 7); c.fill(); } else { c.moveTo(...P(s.x1, s.y1)); c.lineTo(...P(s.x2, s.y2)); c.stroke(); }
    });
    male(this.ziel, true); male(this.strecken, false);
    c.save(); c.translate(...P(this.x, this.y)); c.rotate(-this.r * Math.PI / 180); c.fillStyle = '#2f7f50'; c.strokeStyle = '#fff'; c.lineWidth = 1.5; c.beginPath(); c.moveTo(13, 0); c.lineTo(-9, 8); c.lineTo(-5, 0); c.lineTo(-9, -8); c.closePath(); c.fill(); c.stroke(); c.restore();
  }
}

/** Vergleicht zwei Zeichnungen unabhängig von Reihenfolge und Zerlegung der Strecken. */
export function gleichesBild(a: Strecke[], b: Strecke[]): boolean {
  const punkte = (l: Strecke[]) => { const p: number[][] = []; for (const s of l) { const n = Math.max(1, Math.ceil(Math.hypot(s.x2 - s.x1, s.y2 - s.y1) / 3)); for (let i = 0; i <= n; i++) p.push([s.x1 + (s.x2 - s.x1) * i / n, s.y1 + (s.y2 - s.y1) * i / n]); } return p; };
  const abstand = (p: number[], s: Strecke) => { const dx = s.x2 - s.x1, dy = s.y2 - s.y1, q = dx * dx + dy * dy, t = q ? Math.max(0, Math.min(1, ((p[0] - s.x1) * dx + (p[1] - s.y1) * dy) / q)) : 0; return Math.hypot(p[0] - s.x1 - t * dx, p[1] - s.y1 - t * dy); };
  const deckt = (x: Strecke[], y: Strecke[]) => punkte(x).every(p => y.some(s => abstand(p, s) < 2.5));
  return !!a.length === !!b.length && deckt(a, b) && deckt(b, a);
}

const RICHT = [[1, 0], [0, -1], [-1, 0], [0, 1]];
/** Karte als Textzeilen: # Wand, * Stern, Z Ziel, o anzumalendes Feld, > < ^ v Startposition. */
export class GitterWelt implements Welt {
  x = 0; y = 0; r = 0; wand = new Set<string>(); sterne = new Set<string>(); ziel = ''; soll = new Set<string>(); gemalt = new Set<string>(); b = 0; h = 0; befehle: Record<string, Befehl>;
  constructor(karte: string[]) {
    this.h = karte.length; this.b = Math.max(...karte.map(z => z.length));
    karte.forEach((z, y) => [...z].forEach((c, x) => { const k = `${x},${y}`; if (c === '#') this.wand.add(k); if (c === '*') this.sterne.add(k); if (c === 'Z') this.ziel = k; if (c === 'o') this.soll.add(k); const d = '>^<v'.indexOf(c); if (d >= 0) { this.x = x; this.y = y; this.r = d; } }));
    const B = (f: () => Wert): Befehl => a => { braucht('Dieser Befehl', a, 0); return f(); };
    this.befehle = {
      vor: B(() => { if (!this.frei()) throw new PyFehler('Aua', 'Der Roboter ist gegen eine Wand gelaufen.'); this.x += RICHT[this.r][0]; this.y += RICHT[this.r][1]; return null; }),
      links: B(() => { this.r = (this.r + 1) % 4; return null; }), rechts: B(() => { this.r = (this.r + 3) % 4; return null; }),
      nimm: B(() => { if (!this.sterne.delete(this.hier())) throw new PyFehler('Leer', 'Hier liegt kein Stern.'); return null; }), male: B(() => { this.gemalt.add(this.hier()); return null; }),
      vorne_frei: B(() => this.frei()), auf_stern: B(() => this.sterne.has(this.hier())), am_ziel: B(() => this.hier() === this.ziel),
    };
  }
  hier() { return `${this.x},${this.y}`; }
  frei() { const x = this.x + RICHT[this.r][0], y = this.y + RICHT[this.r][1]; return x >= 0 && y >= 0 && x < this.b && y < this.h && !this.wand.has(`${x},${y}`); }
  /** null, wenn geschafft, sonst was noch fehlt. */
  offen(): string | null {
    if (this.sterne.size) return this.sterne.size === 1 ? 'Ein Stern liegt noch da.' : `${this.sterne.size} Sterne liegen noch da.`;
    if ([...this.soll].some(k => !this.gemalt.has(k)) || [...this.gemalt].some(k => !this.soll.has(k))) return 'Es sind noch nicht genau die markierten Felder angemalt.';
    return this.ziel && this.hier() !== this.ziel ? 'Der Roboter steht noch nicht auf dem Zielfeld.' : null;
  }
  zeichne(c: CanvasRenderingContext2D, b: number, h: number) {
    const m = Math.min(b / this.b, h / this.h), ox = (b - m * this.b) / 2, oy = (h - m * this.h) / 2; c.fillStyle = '#dfe7ee'; c.fillRect(0, 0, b, h); c.textAlign = 'center'; c.textBaseline = 'middle';
    for (let y = 0; y < this.h; y++) for (let x = 0; x < this.b; x++) {
      const k = `${x},${y}`, X = ox + x * m, Y = oy + y * m; c.fillStyle = this.wand.has(k) ? '#5d6d7c' : this.gemalt.has(k) ? '#7fc6a4' : '#fff'; c.fillRect(X + 1, Y + 1, m - 2, m - 2);
      if (this.soll.has(k)) { c.strokeStyle = '#2f7f50'; c.lineWidth = 2; c.setLineDash([4, 3]); c.strokeRect(X + 5, Y + 5, m - 10, m - 10); c.setLineDash([]); }
      if (k === this.ziel) { c.fillStyle = '#c0392b'; c.beginPath(); c.moveTo(X + m * .3, Y + m * .85); c.lineTo(X + m * .3, Y + m * .15); c.lineTo(X + m * .8, Y + m * .35); c.lineTo(X + m * .36, Y + m * .55); c.lineTo(X + m * .36, Y + m * .85); c.fill(); }
      if (this.sterne.has(k)) { c.fillStyle = '#e8a90c'; c.beginPath(); for (let i = 0; i < 10; i++) { const q = i % 2 ? .15 : .34, a = i * Math.PI / 5 - Math.PI / 2; c.lineTo(X + m * (.5 + q * Math.cos(a)), Y + m * (.5 + q * Math.sin(a))); } c.fill(); }
    }
    c.save(); c.translate(ox + (this.x + .5) * m, oy + (this.y + .5) * m); c.rotate(-this.r * Math.PI / 2); c.fillStyle = '#1f5fa8'; c.beginPath(); c.arc(0, 0, m * .3, 0, 7); c.fill(); c.fillStyle = '#fff'; c.beginPath(); c.moveTo(m * .22, 0); c.lineTo(-m * .1, m * .14); c.lineTo(-m * .1, -m * .14); c.fill(); c.restore();
  }
}
export class LeereWelt implements Welt { befehle = {}; zeichne() { } }
