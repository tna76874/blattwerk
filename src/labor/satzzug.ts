/** Zug aus Satzteilen: Wagen antippen koppelt an oder ab, mit den Pfeilen rückt der gewählte Wagen. Für Deutsch und Englisch. */
import { h } from '../dom';
export interface Wagen { t: string; art: string; /** Verb: anders geformter Wagen */ verb?: boolean }
export const satzzug = (o: { sprache: string; male: () => void; vorn?: () => string; ende: () => string; leer: string; artAn: () => boolean }) => {
  let W: Wagen[] = [], bunt: number[] = [], gleis: number[] = [], wahl = -1; const zug = h('div', { class: 'satzzug', role: 'group', 'aria-label': 'Zug' }), lager = h('div', { class: 'satzzug lager', role: 'group', 'aria-label': 'Abstellgleis' });
  const wagen = (i: number, da: boolean) => h('button', { type: 'button', lang: o.sprache, class: 'wagen' + (W[i].verb ? ' verb' : '') + (wahl === i ? ' an' : ''), 'aria-pressed': String(wahl === i), onclick: () => { if (!da) { gleis.push(i); wahl = i; } else wahl = wahl === i ? -1 : i; male(true); } }, h('span', {}, W[i].t), o.artAn() ? h('small', { lang: 'de' }, W[i].art) : null);
  const rueck = (d: number) => { const p = gleis.indexOf(wahl), q = p + d; if (p < 0 || q < 0 || q >= gleis.length) return; [gleis[p], gleis[q]] = [gleis[q], gleis[p]]; male(true); };
  const links = h('button', { type: 'button', onclick: () => rueck(-1) }, '← nach vorn'), rechts = h('button', { type: 'button', onclick: () => rueck(1) }, 'nach hinten →'), ab = h('button', { type: 'button', onclick: () => { gleis = gleis.filter(i => i !== wahl); wahl = -1; male(true); } }, 'Abkoppeln');
  const male = (fokus = false) => {
    const v = o.vorn?.() ?? ''; zug.replaceChildren(h('span', { class: 'lok', 'aria-hidden': 'true' }), ...(v ? [h('span', { class: 'wagen fest', lang: o.sprache }, h('span', {}, v))] : []), ...gleis.map(i => wagen(i, true)), ...(gleis.length ? [h('b', { class: 'satzende' }, o.ende())] : [h('span', { class: 'hinweis' }, o.leer)]));
    const rest = bunt.filter(i => !gleis.includes(i)); lager.hidden = !rest.length; lager.replaceChildren(...rest.map(i => wagen(i, false))); const p = gleis.indexOf(wahl); links.disabled = p <= 0; rechts.disabled = p < 0 || p === gleis.length - 1; ab.disabled = p < 0;
    if (fokus) (zug.querySelector('.wagen.an') as HTMLElement | null)?.focus({ preventScroll: true }); o.male();
  };
  return { el: h('div', {}, zug, h('div', { class: 'reihe-regler' }, links, rechts, ab), lager), male, setze: (w: Wagen[], g: number[]) => { W = w; do bunt = mische(w.map((_, i) => i)); while (w.length > 1 && bunt.every((x, i) => x === i)); gleis = [...g]; wahl = -1; male(); }, folge: () => [...gleis], voll: () => gleis.length === W.length, satz: () => gleis.map(i => W[i].t).join(' ') };
};
/** Die Wagen im Abstellgleis stehen bunt durcheinander, sonst verraten sie die Lösung. */
const mische = (a: number[]) => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
/** Satz mit großem Anfang */
export const gross = (t: string) => t.charAt(0).toUpperCase() + t.slice(1);
