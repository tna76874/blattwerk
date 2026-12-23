import { h, speicher } from '../dom'; import { mdEl } from '../md'; import { FAECHER, nummer } from '../faecher'; import { symbol } from '../bilder'; import { LABORE } from '../labor/liste'; import { labor } from '../labor'; import { liesLaborhefte, liesQuelle } from '../ueben/labore'; import { heft, runde } from './ueben'; import roh from '../../training/labore.yaml?raw'; import type { Eintrag } from '../main';
const HEFTE = liesLaborhefte(roh), kachel = ([n, t, , u, k]: (typeof LABORE)[number]) => h('a', { class: 'kachel laborkachel', href: '#/labor/' + n }, h('span', {}, h('b', {}, t), h('small', {}, u)), k ? h('span', { class: 'stufe' }, /^\d|ab \d/.test(k) ? k.replace(/(\d+)/, 'Kl. $1') : k) : null);
/** #/labore */
export function laboreSeite() {
  const teile = FAECHER.map(f => { const l = LABORE.filter(x => x[2] === f.id).map(x => ({ el: kachel(x), t: x.join(' ').toLowerCase() })), el = h('section', { class: 'f-' + f.id }, h('h2', { class: 'laborfach' }, symbol(f.id), f.name), h('div', { class: 'kacheln klein' }, ...l.map(x => x.el))); return { el, l }; }), leer = h('p', { class: 'meldung info', hidden: true }, 'Dazu gibt es noch kein Labor. Versuche ein anderes Wort.');
  const such = h('input', { type: 'search', placeholder: 'Suchen, z. B. Winkel oder Bits', 'aria-label': 'Labore durchsuchen', oninput: () => { const q = such.value.toLowerCase().trim(); for (const t of teile) { t.l.forEach(x => { x.el.hidden = !x.t.includes(q); }); t.el.hidden = t.l.every(x => x.el.hidden); } leer.hidden = teile.some(t => !t.el.hidden); } });
  return h('div', {}, h('h1', {}, 'Labore'), h('p', { class: 'vorspann' }, 'Regler ziehen, vermuten, nachprüfen. Zu jedem Labor gibt es Forscheraufträge und Übungen in drei Stufen.'), h('div', { class: 'laborsuche' }, such), leer, ...teile.map(t => t.el));
}
/** #/labor/<name>: Labor, Forscheraufträge und Übungsrunde mit eigenen und passenden Aufgaben. */
export async function laborSeite(name: string, liste: Eintrag[]) {
  const l = LABORE.find(x => x[0] === name); if (!l) throw new Error('Dieses Labor gibt es nicht.');
  const H = HEFTE[name], quellen = (H?.aus ?? []).map(liesQuelle), dazu = (await Promise.all(quellen.map(async q => (await heft(q.fach, q.klasse))[q.nr] ?? []))).flat(), alle = [...(H?.aufgaben ?? []), ...dazu], fach = LABORE.filter(x => x[2] === l[2]), i = fach.indexOf(l), themen = quellen.flatMap(q => liste.filter(x => x.fach === q.fach && x.klasse === q.klasse && x.nr === q.nr));
  const k = 'labor:' + name, erledigt = new Set(speicher.lies<number[]>(k, []));
  const auftraege = H?.probiere.map(([t, e], n) => { const c = h('input', { type: 'checkbox', checked: erledigt.has(n), 'aria-label': `Auftrag ${n + 1} erledigt`, onchange: () => { if (c.checked) erledigt.add(n); else erledigt.delete(n); speicher.setze(k, [...erledigt]); } }); return h('li', {}, c, h('div', {}, mdEl(t), h('details', {}, h('summary', {}, 'Was steckt dahinter?'), mdEl(e)))); }) ?? [];
  const nb = (x: (typeof LABORE)[number] | undefined, pfeil: (t: string) => string) => x ? h('a', { class: 'knopf', href: '#/labor/' + x[0] }, pfeil(x[1])) : null;
  return h('div', { class: 'f-' + l[2] }, h('div', { class: 'lektionskopf' }, h('a', { class: 'zurueck', href: '#/labore' }, '← Labore'), h('h1', {}, l[1]), h('p', { class: 'vorspann' }, l[3])),
    h('div', { class: 'laborseite' }, h('section', { class: 'uebung' }, labor(name, { seite: true })), auftraege.length ? h('aside', { class: 'forscher' }, h('h2', {}, 'Forscheraufträge'), h('p', {}, 'Vermute zuerst, dann probiere aus.'), h('ol', {}, ...auftraege)) : null),
    alle.length ? h('section', {}, h('h2', {}, 'Übungen dazu'), runde(alle, 'labor-' + name)) : null,
    themen.length ? h('section', {}, h('h2', {}, 'Passt zu diesen Themen'), h('div', { class: 'reihe-regler' }, ...themen.map(x => h('a', { class: 'knopf', href: '#/' + nummer(x) }, `${nummer(x)} ${x.kopf.titel}`)))) : null,
    h('nav', { class: 'leiste blaettern', 'aria-label': 'Weitere Labore' }, nb(fach[i - 1], t => '← ' + t), h('span', { class: 'luft' }), nb(fach[i + 1], t => t + ' →')));
}
