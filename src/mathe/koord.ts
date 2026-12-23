import { h } from '../dom'; import { de } from './term';
export interface Achsen { x: [number, number]; y: [number, number]; schritt?: [number, number]; xname?: string; yname?: string; gleich?: boolean; pi?: boolean; hoehe?: number }
const schoen = (l: number) => { const p = 10 ** Math.floor(Math.log10(l / 12)), q = l / 12 / p; return (q <= 1 ? 1 : q <= 2 ? 2 : q <= 5 ? 5 : 10) * p; };
const NS = 'http://www.w3.org/2000/svg';
export const s = (t: string, a: Record<string, string | number>, text = '') => { const e = document.createElementNS(NS, t); for (const [k, v] of Object.entries(a)) e.setAttribute(k, String(v)); if (text) e.textContent = text; return e; };
/** Koordinatensystem als SVG. oben/unten: Ebenen für bewegliche Teile. */
export class Koord {
  b = 600; h = 420; /** Rand links */ l = 34; svg; ebene = s('g', {}); el;
  constructor(public a: Achsen, titel = 'Koordinatensystem') {
    const [x0, x1] = a.x, [y0, y1] = a.y; if (x0 >= 0) this.l = Math.max(34, 14 + 13 * Math.max(...[y0, y1, a.schritt?.[1] ?? 0].map(v => de(v).length))); this.h = a.gleich ? Math.round((this.b - 26 - this.l) * (y1 - y0) / (x1 - x0) + 52) : a.hoehe ?? 400; this.svg = s('svg', { viewBox: `0 0 ${this.b} ${this.h}`, role: 'img', 'aria-label': titel }) as SVGSVGElement;
    const [sx, sy] = a.schritt ?? [schoen(x1 - x0), schoen(y1 - y0)], g = s('g', { class: 'gitter' }), nx = Math.min(Math.max(0, x0), x1), ny = Math.min(Math.max(0, y0), y1), n = (v: number, d: number) => Math.round(v / d) * d;
    for (let v = n(Math.ceil(x0 / sx - 1e-9) * sx, sx); v <= x1 + 1e-9; v += sx) { g.append(s('line', { x1: this.X(v), x2: this.X(v), y1: this.Y(y0), y2: this.Y(y1) })); if (Math.abs(v) > 1e-9) g.append(s('text', { x: this.X(v), y: this.Y(ny) + 17, 'text-anchor': 'middle' }, a.pi ? this.pi(v) : de(v))); }
    for (let v = n(Math.ceil(y0 / sy - 1e-9) * sy, sy); v <= y1 + 1e-9; v += sy) { g.append(s('line', { x1: this.X(x0), x2: this.X(x1), y1: this.Y(v), y2: this.Y(v) })); if (Math.abs(v) > 1e-9) g.append(s('text', { x: this.X(nx) - 7, y: this.Y(v) + 5, 'text-anchor': 'end' }, de(v))); }
    g.append(s('path', { class: 'achse', d: `M${this.X(x0)} ${this.Y(ny)}H${this.X(x1) + 14}m-8 -5l8 5l-8 5M${this.X(nx)} ${this.Y(y0)}V${this.Y(y1) - 14}m-5 8l5 -8l5 8` }), s('text', { class: 'name', x: this.b - 4, y: this.Y(ny) - 9, 'text-anchor': 'end' }, a.xname ?? 'x'), s('text', { class: 'name', x: this.X(nx) + 11, y: 15 }, a.yname ?? 'y'));
    this.svg.append(g, this.ebene); this.el = h('div', { class: 'koord' }); this.el.append(this.svg);
  }
  private pi(v: number) { const z = Math.round(v / Math.PI * 2); return z % 2 ? `${z === 1 ? '' : z === -1 ? '−' : z < 0 ? '−' + -z : z}π/2` : `${z === 2 ? '' : z === -2 ? '−' : de(z / 2)}π`; }
  X(x: number) { return this.l + (x - this.a.x[0]) / (this.a.x[1] - this.a.x[0]) * (this.b - 26 - this.l); }
  Y(y: number) { return this.h - 26 - (y - this.a.y[0]) / (this.a.y[1] - this.a.y[0]) * (this.h - 52); }
  leer() { this.ebene.replaceChildren(); }
  graph(f: (x: number) => number, klasse = 'k1') {
    let d = '', an = false, vor = NaN; const [y0, y1] = this.a.y, H = y1 - y0;
    for (let i = 0; i <= 600; i++) { const x = this.a.x[0] + (this.a.x[1] - this.a.x[0]) * i / 600, y = f(x), ok = Number.isFinite(y) && y > y0 - H && y < y1 + H && !(Math.abs(y - vor) > H * .8 && y * vor < 0); if (ok) d += `${an ? 'L' : 'M'}${this.X(x).toFixed(1)} ${this.Y(y).toFixed(1)}`; an = ok; vor = y; }
    const id = 'c' + Math.random().toString(36).slice(2), c = s('clipPath', { id }); c.append(s('rect', { x: this.X(this.a.x[0]), y: this.Y(y1) - 2, width: this.X(this.a.x[1]) - this.X(this.a.x[0]), height: this.Y(y0) - this.Y(y1) + 4 })); this.ebene.append(c, s('path', { d, class: 'kurve ' + klasse, 'clip-path': `url(#${id})` }));
  }
  linie(x1: number, y1: number, x2: number, y2: number, klasse = 'k2') { this.ebene.append(s('line', { x1: this.X(x1), y1: this.Y(y1), x2: this.X(x2), y2: this.Y(y2), class: 'kurve ' + klasse })); }
  punkt(x: number, y: number, name = '', klasse = '') { this.ebene.append(s('circle', { cx: this.X(x), cy: this.Y(y), r: 7, class: 'punkt ' + klasse })); if (name) this.ebene.append(s('text', { x: this.X(x) + 10, y: this.Y(y) - 10, class: 'name' }, name)); }
  ort(e: PointerEvent | MouseEvent): [number, number] { const m = this.svg.getScreenCTM()!.inverse(), p = new DOMPoint(e.clientX, e.clientY).matrixTransform(m); return [this.a.x[0] + (p.x - this.l) / (this.b - 26 - this.l) * (this.a.x[1] - this.a.x[0]), this.a.y[0] + (this.h - 26 - p.y) / (this.h - 52) * (this.a.y[1] - this.a.y[0])]; }
}
/** Griff zum Ziehen mit Maus, Finger oder Pfeiltasten. */
export function griff(k: Koord, name: string, hole: () => [number, number], setze: (x: number, y: number) => void, schritt = .5): SVGElement {
  const [x, y] = hole(), g = s('g', { class: 'griff', tabindex: 0, role: 'button', 'aria-label': `Punkt ${name}, mit Pfeiltasten verschieben` }); g.append(s('circle', { cx: k.X(x), cy: k.Y(y), r: 24, class: 'hof' }), s('circle', { cx: k.X(x), cy: k.Y(y), r: 9 }), s('text', { x: k.X(x) + 13, y: k.Y(y) - 12, class: 'name' }, name));
  g.addEventListener('pointerdown', e => { e.preventDefault(); const z = (m: PointerEvent) => setze(...k.ort(m)), ende = () => { removeEventListener('pointermove', z); removeEventListener('pointerup', ende); removeEventListener('pointercancel', ende); }; addEventListener('pointermove', z); addEventListener('pointerup', ende); addEventListener('pointercancel', ende); });
  g.addEventListener('keydown', e => { const d = ({ ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, 1], ArrowDown: [0, -1] } as Record<string, number[]>)[e.key]; if (!d) return; e.preventDefault(); const [a, b] = hole(); setze(a + d[0] * schritt, b + d[1] * schritt); (k.svg.querySelector(`[aria-label^="Punkt ${name},"]`) as SVGElement | null)?.focus(); }); return g;
}
