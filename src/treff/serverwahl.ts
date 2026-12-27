/** Welcher Treffpunkt? Kennt die Website ihren eigenen, steht er fertig da und niemand muss etwas tippen. Mit × verschwindet er, dann ist Platz für eine andere Adresse, zum Beispiel im Schulnetz. */
import { h } from '../dom'; import { feld, knopf } from '../netz/seite'; import { kurz } from './adresse';
export interface Serverwahl { el: HTMLElement; wert: () => string; /** Es gilt der Treffpunkt der Website, nichts Getipptes. */ fest: () => boolean }
export function serverwahl(o: { eigen: string; gemerkt: string; beispiel: string; titel: string }): Serverwahl {
  let fest = !!o.eigen; const el = h('div', { class: 'serverwahl' }), eingabe = h('input', { type: 'text', autocomplete: 'off', autocapitalize: 'off', spellcheck: false, required: true, placeholder: o.beispiel, value: o.gemerkt === o.eigen ? '' : o.gemerkt });
  const male = (blick = false) => {
    if (fest) { const weg = h('button', { type: 'button', class: 'sweg', 'aria-label': `${kurz(o.eigen)} entfernen und eine andere Adresse eingeben`, title: 'Andere Adresse eingeben', onclick: () => { fest = false; male(true); } }, '×'); el.replaceChildren(h('div', { class: 'sfest' }, h('span', {}, 'Treffpunkt: ', h('b', {}, kurz(o.eigen))), weg)); if (blick) weg.focus(); return; }
    el.replaceChildren(feld(o.titel, eingabe), ...(o.eigen ? [knopf(`Wieder ${kurz(o.eigen)} nehmen`, () => { fest = true; male(true); }, 'klein')] : [])); if (blick) eingabe.focus();
  };
  male(); return { el, wert: () => fest ? o.eigen : eingabe.value.trim(), fest: () => fest };
}
