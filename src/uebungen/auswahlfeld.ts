import { h } from '../dom'; import { mdEl } from '../md';

/** Auswahlfeld mit derselben Schnittstelle wie <select> (value). Ein <option> kann nur reinen Text zeigen, deshalb gibt es für Formeln ein eigenes Feld. */
export type Wahlfeld = HTMLElement & { value: string };
const FORMAT = /\$[^$]+\$|\*\*|`/;
let nummer = 0;
export function auswahlfeld(worte: string[], melde: () => void, name: string): Wahlfeld {
  const alle = ['', ...worte];
  if (!worte.some(w => FORMAT.test(w))) return h('select', { onchange: melde, 'aria-label': name.replace(/\$/g, '') }, ...alle.map(x => h('option', { value: x }, x || '…'))) as unknown as Wahlfeld;
  const id = `wahl${++nummer}`, zeig = (x: string) => x ? mdEl(x, true) : h('span', {}, '…');
  let wert = '', an = 0, offen = false;
  const kopf = h('button', { type: 'button', class: 'wahlkopf', role: 'combobox', 'aria-haspopup': 'listbox', 'aria-expanded': 'false', 'aria-controls': id, 'aria-label': name.replace(/\$/g, '') });
  const punkte = alle.map((x, i) => h('li', { role: 'option', id: `${id}-${i}`, 'aria-selected': 'false', onclick: () => { nimm(i); zu(); kopf.focus(); }, onpointermove: () => { if (an !== i) { an = i; male(); } } }, zeig(x)));
  const liste = h('ul', { role: 'listbox', id, class: 'wahlliste', hidden: true, 'aria-label': 'Antworten', onmousedown: (e: Event) => e.preventDefault() }, ...punkte), el = h('span', { class: 'wahlfeld' }, kopf, liste);
  const male = () => { punkte.forEach((p, i) => { p.classList.toggle('an', offen && i === an); p.setAttribute('aria-selected', String(alle[i] === wert)); }); if (offen) kopf.setAttribute('aria-activedescendant', `${id}-${an}`); else kopf.removeAttribute('aria-activedescendant'); };
  const text = () => kopf.replaceChildren(zeig(wert), h('span', { class: 'pfeil', 'aria-hidden': 'true' }, '▾'));
  const draussen = (e: Event) => { if (!el.contains(e.target as Node)) zu(); };
  const auf = () => {
    if (offen) return; offen = true; an = Math.max(0, alle.indexOf(wert)); liste.hidden = false; kopf.setAttribute('aria-expanded', 'true'); document.addEventListener('pointerdown', draussen); male();
    liste.classList.remove('hoch', 'links'); const k = kopf.getBoundingClientRect(), l = liste.getBoundingClientRect(), rand = innerWidth <= 760 ? 80 : 8;
    liste.classList.toggle('hoch', k.bottom + l.height + rand > innerHeight && k.top > l.height + rand); liste.classList.toggle('links', k.left + l.width + 8 > innerWidth);
  };
  const zu = () => { if (!offen) return; offen = false; liste.hidden = true; kopf.setAttribute('aria-expanded', 'false'); document.removeEventListener('pointerdown', draussen); male(); };
  const nimm = (i: number) => { if (alle[i] === wert) return; wert = alle[i]; text(); male(); melde(); };
  kopf.addEventListener('click', () => offen ? zu() : auf());
  kopf.addEventListener('blur', () => zu());
  kopf.addEventListener('keydown', e => {
    const t = e.key, geh = (i: number) => { an = Math.min(alle.length - 1, Math.max(0, i)); male(); punkte[an].scrollIntoView({ block: 'nearest' }); };
    if (!offen) { if (['ArrowDown', 'ArrowUp', 'Enter', ' '].includes(t)) { e.preventDefault(); auf(); } return; }
    if (t === 'ArrowDown') geh(an + 1); else if (t === 'ArrowUp') geh(an - 1); else if (t === 'Home') geh(0); else if (t === 'End') geh(alle.length - 1);
    else if (t === 'Enter' || t === ' ') { nimm(an); zu(); } else if (t === 'Escape') zu(); else return;
    e.preventDefault(); e.stopPropagation();
  });
  Object.defineProperty(el, 'value', { get: () => wert, set: (v: string) => { wert = alle.includes(v) ? v : ''; text(); male(); } });
  text(); return el as unknown as Wahlfeld;
}
