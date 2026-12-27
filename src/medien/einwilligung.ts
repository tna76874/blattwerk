/** Einmal fragen, bevor der Browser fremde Anbieter anspricht. Ohne Ja geht keine Anfrage hinaus: frag() und die Feeds prüfen das selbst, nicht nur die Seite. */
import { h, speicher } from '../dom';
const K = 'medien-ok';
export const erlaubt = () => speicher.lies<string>(K, '') !== '';
export const nimmZurueck = () => { speicher.weg(K); };
export class NichtErlaubt extends Error { constructor() { super('Ohne deine Zustimmung wird nichts abgerufen.'); } }
export const pruefeErlaubnis = () => { if (!erlaubt()) throw new NichtErlaubt(); };
const nachAussen = (href: string, t: string) => h('a', { href, target: '_blank', rel: 'noopener noreferrer' }, t);
/** Die Frage selbst. ja() läuft nach der Zustimmung. */
export function frage(ja: () => void): HTMLElement {
  const el = h('section', { class: 'uebung einwilligung', 'aria-labelledby': 'einw' }, h('h2', { id: 'einw' }, 'Frisches von außen laden?'),
    h('p', {}, 'Aktuelle Videos und Artikel liegen nicht bei Blattwerk. Wenn du zustimmst, passiert Folgendes:'),
    h('ul', {}, h('li', {}, 'Dein Browser schickt die Suchwörter zum Thema an ', h('b', {}, 'mediathekviewweb.de'), '. Das ist eine freie Suche in den Mediatheken von ARD, ZDF und anderen.'), h('li', {}, 'Er holt Listen mit Schlagzeilen bei ', h('b', {}, 'tagesschau.de, swr.de und planet-schule.de'), '.')),
    h('p', {}, 'Diese Anbieter sehen dabei wie bei jedem Seitenaufruf deine IP-Adresse. Blattwerk schickt ihnen keinen Namen, keine Klasse und keinen Lernstand.'),
    h('p', {}, 'Mehr dazu: ', nachAussen('https://mediathekview.de/datenschutz/', 'Datenschutz bei MediathekView'), ', ', nachAussen('https://www.tagesschau.de/datenschutzerklaerung-ts-102.html', 'bei der tagesschau'), ', ', nachAussen('https://www.swr.de/datenschutz/index.html', 'beim SWR'), '.'),
    h('div', { class: 'leiste' }, h('button', { type: 'button', class: 'haupt', onclick: () => { speicher.setze(K, new Date().toISOString().slice(0, 10)); ja(); } }, 'Ja, einverstanden'), h('button', { type: 'button', onclick: () => { el.replaceChildren(h('p', { role: 'status' }, 'In Ordnung, es wird nichts geladen. Die ausgesuchten Beiträge kannst du trotzdem öffnen.'), h('button', { type: 'button', onclick: () => el.replaceWith(frage(ja)) }, 'Noch einmal ansehen')); } }, 'Nein')),
    h('p', { class: 'klein' }, 'Du wirst nur einmal gefragt und kannst die Erlaubnis unten auf jeder Medienseite zurücknehmen.')); return el;
}
