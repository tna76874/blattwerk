/** Erklärvideos von Blattwerk. Quellen in werkzeuge/erklaervideos, die fertigen Dateien liegen in public/erklaervideos: kein fremder Server, keine Einwilligung nötig. */
import { h } from '../dom'; import { fach, liesNummer } from '../faecher';
/** n: Lektion, d: Dateiname, t: Titel, k: was man danach kann, c: Mediencode, s: Sekunden, h: Fassung */
export interface Erklaervideo { n: string; d: string; t: string; k: string; c: string; s: number; h: string }
let lager: Promise<Erklaervideo[]> | undefined;
/** Fehlt die Liste, sind die Videos nicht gebaut: Dann zeigt die Seite keine, statt leere Kästen. */
export const erklaervideos = (): Promise<Erklaervideo[]> => lager ??= fetch('erklaervideos/liste.json').then(a => a.ok ? a.json() as Promise<Erklaervideo[]> : []).catch(() => []);
export const erklaerZu = async (n: string) => (await erklaervideos()).filter(v => v.n === n);
export const dauer = (s: number) => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')} min`;
/** Das Video lädt erst beim Abspielen. Untertitel sind immer dabei, damit es auch ohne Ton geht. */
export const videoKarte = (v: Erklaervideo): HTMLElement => { const d = (e: string) => `erklaervideos/${v.d}.${e}?${v.h}`; return h('figure', { class: 'erklaervideo' },
  h('video', { controls: true, preload: 'none', playsinline: true, poster: d('jpg'), 'aria-label': 'Erklärvideo: ' + v.t }, h('source', { src: d('mp4'), type: 'video/mp4' }), h('track', { kind: 'captions', srclang: 'de', label: 'Deutsch', src: d('vtt') })),
  h('figcaption', {}, h('b', {}, v.t), h('span', { class: 'mcode' }, h('span', { class: 'nurleser' }, 'Mediencode '), v.c), h('span', {}, `${v.k} · ${dauer(v.s)}`))); };
const mitWegen = (v: Erklaervideo) => h('div', {}, videoKarte(v), h('div', { class: 'leiste' }, h('a', { class: 'knopf', href: '#/' + v.n }, 'Lektion ' + v.n), h('a', { class: 'knopf', href: '#/ueben/' + v.n }, 'Dazu üben')));
export const videoListe = (l: Erklaervideo[]) => h('div', { class: 'erklaerliste' }, ...l.map(mitWegen));
/** #/erklaervideos und #/erklaervideos/M7-2.1, auch das Ziel der Mediencodes */
export async function erklaerSeite(n = ''): Promise<HTMLElement> {
  const l = n ? await erklaerZu(n) : await erklaervideos(), o = n ? liesNummer(n) : null, kopf = (t: string, ...k: (Node | null)[]) => h('div', { class: 'medien' + (o ? ' f-' + o.fach : '') }, h('a', { class: 'zurueck', href: n ? '#/erklaervideos' : '#/medien' }, n ? '← Alle Erklärvideos' : '← Medien'), h('h1', {}, t), ...k);
  if (!l.length) return kopf('Erklärvideos', h('p', { class: 'meldung info' }, n ? `Das Erklärvideo zu ${n} ist auf dieser Seite gerade nicht da. Versuch es später noch einmal.` : 'Die Erklärvideos sind auf dieser Seite gerade nicht da. Versuch es später noch einmal.'), o ? h('div', { class: 'leiste' }, h('a', { class: 'knopf haupt', href: '#/' + n }, 'Zur Lektion')) : null);
  const fuss = h('p', { class: 'ziele' }, 'Die Videos sind für Blattwerk gemacht und liegen auf dieser Seite. Animiert mit Manim, die Stimme spricht ein Computer (Piper, Stimme „Thorsten“).');
  if (n) return kopf(l[0].t, ...l.map(mitWegen), fuss);
  const gruppen = [...new Set(l.map(v => v.n.split('-')[0]))].map(g => { const x = liesNummer(l.find(v => v.n.startsWith(g + '-'))!.n)!; return h('section', { class: 'f-' + x.fach }, h('h2', {}, `${fach(x.fach)!.name}, Klasse ${x.klasse}`), videoListe(l.filter(v => v.n.startsWith(g + '-')))); });
  return kopf('Erklärvideos', h('p', {}, 'Kurz erklärt, Schritt für Schritt. Halte an, wenn du mitschreiben willst. Ohne Ton geht es auch: Schalte im Video die Untertitel ein.'), ...gruppen, fuss);
}
