import { h } from '../dom'; import type { Sprache } from '../lernmodell/sprachen';
/** Knopf mit Weltkugel. Jede Sprache steht in ihrer eigenen Schrift da, damit man sie findet, ohne Deutsch zu können. */
const KUGEL = '<svg viewBox="0 0 24 24" width="1.300em" height="1.300em" fill="none" stroke="currentColor" stroke-width="1.800" aria-hidden="true"><circle cx="12" cy="12" r="9.500"/><path d="M2.500 12h19M12 2.500c3.200 3 4.200 6 4.200 9.500s-1 6.500-4.200 9.500c-3.200-3-4.200-6-4.200-9.500s1-6.500 4.200-9.500M4.200 6.800q7.800 3 15.600 0M4.200 17.200q7.800-3 15.600 0"/></svg>';
export function sprachwahl(S: Sprache[], jetzt: number, wechsle: (nr: number) => void): { el: HTMLElement; setze(nr: number): void } {
  const name = h('span', {}), kugel = h('span', { class: 'kugel' }); kugel.innerHTML = KUGEL; const alle = [{ nr: 0, kurz: 'de', eigen: 'Deutsch', rtl: false }, ...S];
  const zu = () => { liste.hidden = true; knopf.setAttribute('aria-expanded', 'false'); }, knopf = h('button', { type: 'button', class: 'sprachknopf', 'aria-label': 'Sprache, language, язык, dil, لغة', 'aria-expanded': 'false', onclick: () => { liste.hidden = !liste.hidden; knopf.setAttribute('aria-expanded', String(!liste.hidden)); } }, kugel, name);
  const K = alle.map(s => h('button', { type: 'button', lang: s.kurz, dir: s.rtl ? 'rtl' : null, onclick: () => { zu(); wechsle(s.nr); knopf.focus(); } }, s.eigen)), liste = h('div', { class: 'sprachliste', hidden: true, role: 'group' }, ...K), el = h('div', { class: 'sprachwahl', onkeydown: (e: Event) => { if ((e as KeyboardEvent).key === 'Escape') { zu(); knopf.focus(); } }, onfocusout: (e: Event) => { const z = (e as FocusEvent).relatedTarget as Node | null; if (z && !el.contains(z)) zu(); } }, knopf, liste);
  const setze = (nr: number) => { alle.forEach((s, i) => K[i].setAttribute('aria-pressed', String(s.nr === nr))); name.textContent = alle.find(s => s.nr === nr)?.eigen ?? 'Deutsch'; }; setze(jetzt); return { el, setze };
}
/** In Schriften von rechts nach links dreht der Browser „−8“ zu „8−“ und vertauscht Rechnungen. Jeder Rechenausdruck, jede Zahl und jede Größe bekommt deshalb eine eigene Richtung (unsichtbare Zeichen LRI und PDI). */
export const halteRichtung = (t: string) => t.replace(/[−+\-(]*[\d\p{Script=Latin}\p{Script=Greek}□](?:[^\p{Script=Arabic}\n؟،]*[\d\p{Script=Latin}\p{Script=Greek})%°€²³□])?/gu, z => {
  let a = 0, b = z.length; const offen = () => { let n = 0; for (const c of z.slice(a, b)) n += c === '(' ? 1 : c === ')' ? -1 : 0; return n; }; while (offen() < 0 && z[b - 1] === ')') b--; while (offen() > 0 && z[a] === '(') a++; return z.slice(0, a) + '\u2066' + z.slice(a, b) + '\u2069' + z.slice(b);
});
/** Übersetzt feste Texte der Oberfläche in einem fertigen Stück Seite. Aufgabentexte kommen schon übersetzt an und stehen nicht in der Tafel. richtung: Teil, der die Leserichtung der Sprache bekommt. */
export function uebersetzeEl(el: HTMLElement, tr: ((t: string) => string) | null, s?: Sprache, richtung: HTMLElement = el): void {
  if (s) { richtung.lang = s.kurz; if (s.rtl) richtung.dir = 'rtl'; } if (!tr) return;
  const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT); for (let n = w.nextNode(); n; n = w.nextNode()) { const t = n.nodeValue!, kern = t.trim(); if (kern && !n.parentElement?.closest('.katex')) { const u = tr(kern); if (u !== kern) n.nodeValue = t.replace(kern, () => u); if (s?.rtl && !n.parentElement?.closest('svg')) n.nodeValue = halteRichtung(n.nodeValue!); } }
  for (const x of el.querySelectorAll('[aria-label],[placeholder]')) for (const a of ['aria-label', 'placeholder']) { const t = x.getAttribute(a); if (t) x.setAttribute(a, tr(t)); }
}
