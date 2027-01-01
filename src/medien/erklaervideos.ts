/** Erklärvideos von Blattwerk. Quellen in werkzeuge/erklaervideos, die fertigen Dateien liegen offen im Repo blattwerk-material, damit Website und Image klein bleiben.
 *  Im Docker-Image holt sie der eigene Server von dort (werkzeuge/docker/nginx.conf). Kann er das nicht, etwa auf GitHub Pages, holt sie der Browser selbst. */
import { h } from '../dom'; import { codes } from './daten'; import { fach, liesNummer } from '../faecher';
/** n: Lektion, d: Dateiname, t: Titel, k: was man danach kann, c: Mediencode, s: Sekunden, h: Fassung */
export interface Erklaervideo { n: string; d: string; t: string; k: string; c: string; s: number; h: string }
const hier = 'erklaervideos/', dort = 'https://raw.githubusercontent.com/tna76874/blattwerk-material/main/erklaervideos/';
let lager: Promise<Erklaervideo[]> | undefined, ort = hier;
const liste = async (o: string): Promise<Erklaervideo[]> => { const a = await fetch(o + 'liste.json', { credentials: 'omit', referrerPolicy: 'no-referrer' }); if (!a.ok) throw new Error(String(a.status)); return a.json() as Promise<Erklaervideo[]>; };
/** Fehlt die Liste, sind die Videos nicht gebaut: Dann zeigt die Seite keine, statt leere Kästen. */
export const erklaervideos = (): Promise<Erklaervideo[]> => lager ??= liste(hier).catch(() => liste(dort).then(l => { ort = dort; return l; })).catch(() => { lager = undefined; return []; });
/** Gefragt wird nur, wenn es zu der Lektion überhaupt einen Mediencode für ein Erklärvideo gibt. */
export const erklaerZu = async (n: string) => Object.values(await codes().catch(() => ({}))).some(c => c.a === 'e' && c.z === n) ? (await erklaervideos()).filter(v => v.n === n) : [];
export const dauer = (s: number) => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')} min`;
/** GitHub nennt Videos und Untertitel nicht beim richtigen Typ, manche Browser spielen sie dann nicht ab. Deshalb ganz laden und den Typ selbst setzen. */
const geholt = async (u: string, typ: string) => { const a = await fetch(u, { credentials: 'omit', referrerPolicy: 'no-referrer' }); if (!a.ok) throw new Error(String(a.status)); return URL.createObjectURL(new Blob([await a.arrayBuffer()], { type: typ })); };
/** Das Video lädt erst beim Abspielen. Untertitel sind immer dabei, damit es auch ohne Ton geht. */
export const videoKarte = (v: Erklaervideo): HTMLElement => { const d = (e: string) => `${ort}${v.d}-${v.h}.${e}`, film = h('video', { controls: true, preload: 'none', playsinline: true, poster: d('jpg'), 'aria-label': 'Erklärvideo: ' + v.t }), spur = (src: string) => h('track', { kind: 'captions', srclang: 'de', label: 'Deutsch', src });
  let start: HTMLElement | null = null;
  if (ort === hier) film.append(h('source', { src: d('mp4'), type: 'video/mp4' }), spur(d('vtt')));
  else { film.removeAttribute('controls'); const k = h('button', { type: 'button', class: 'knopf haupt' }, 'Video abspielen'); start = h('div', { class: 'leiste' }, k);
    k.onclick = async () => { k.disabled = true; k.textContent = 'Video lädt …'; try { const [m, t] = await Promise.all([geholt(d('mp4'), 'video/mp4'), geholt(d('vtt'), 'text/vtt')]); film.append(h('source', { src: m, type: 'video/mp4' }), spur(t)); film.controls = true; start?.remove(); film.load(); film.focus(); await film.play().catch(() => undefined); } catch { k.disabled = false; k.textContent = 'Hat nicht geklappt. Noch einmal versuchen'; } }; }
  return h('figure', { class: 'erklaervideo' }, film, start,
    h('figcaption', {}, h('b', {}, v.t), h('span', { class: 'mcode' }, h('span', { class: 'nurleser' }, 'Mediencode '), v.c), h('span', {}, `${v.k} · ${dauer(v.s)}`))); };
const mitWegen = (v: Erklaervideo) => h('div', {}, videoKarte(v), h('div', { class: 'leiste' }, h('a', { class: 'knopf', href: '#/' + v.n }, 'Lektion ' + v.n), h('a', { class: 'knopf', href: '#/ueben/' + v.n }, 'Dazu üben')));
export const videoListe = (l: Erklaervideo[]) => h('div', { class: 'erklaerliste' }, ...l.map(mitWegen));
/** #/erklaervideos und #/erklaervideos/M7-2.1, auch das Ziel der Mediencodes */
export async function erklaerSeite(n = ''): Promise<HTMLElement> {
  const l = n ? await erklaerZu(n) : await erklaervideos(), o = n ? liesNummer(n) : null, kopf = (t: string, ...k: (Node | null)[]) => h('div', { class: 'medien' + (o ? ' f-' + o.fach : '') }, h('a', { class: 'zurueck', href: n ? '#/erklaervideos' : '#/medien' }, n ? '← Alle Erklärvideos' : '← Medien'), h('h1', {}, t), ...k);
  if (!l.length) return kopf('Erklärvideos', h('p', { class: 'meldung info' }, n ? `Das Erklärvideo zu ${n} ist auf dieser Seite gerade nicht da. Versuch es später noch einmal.` : 'Die Erklärvideos sind auf dieser Seite gerade nicht da. Versuch es später noch einmal.'), o ? h('div', { class: 'leiste' }, h('a', { class: 'knopf haupt', href: '#/' + n }, 'Zur Lektion')) : null);
  const fuss = h('p', { class: 'ziele' }, 'Die Videos sind für Blattwerk gemacht. Animiert mit Manim, die Stimme spricht ein Computer (Qwen3-TTS). Nach welcher Vorlage, steht am Anfang jedes Videos.');
  if (n) return kopf(l[0].t, ...l.map(mitWegen), fuss);
  const gruppen = [...new Set(l.map(v => v.n.split('-')[0]))].map(g => { const x = liesNummer(l.find(v => v.n.startsWith(g + '-'))!.n)!; return h('section', { class: 'f-' + x.fach }, h('h2', {}, `${fach(x.fach)!.name}, Klasse ${x.klasse}`), videoListe(l.filter(v => v.n.startsWith(g + '-')))); });
  return kopf('Erklärvideos', h('p', {}, 'Kurz erklärt, Schritt für Schritt. Halte an, wenn du mitschreiben willst. Ohne Ton geht es auch: Schalte im Video die Untertitel ein.'), ...gruppen, fuss);
}
