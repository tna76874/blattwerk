/** Erklärvideos von Blattwerk. Quellen in werkzeuge/erklaervideos, die fertigen Dateien liegen offen im Repo blattwerk-material, damit Website und Image klein bleiben.
 *  Im Docker-Image holt sie der eigene Server von dort (werkzeuge/docker/nginx.conf). Kann er das nicht, etwa auf GitHub Pages, holt sie der Browser selbst,
 *  aber erst, wenn jemand ein Video abspielt: Vorher geht keine Anfrage an GitHub. */
import { h } from '../dom'; import { codes } from './daten'; import { fach, liesNummer } from '../faecher'; import { symbol } from '../bilder';
/** n: Lektion, d: Dateiname, t: Titel, k: was man danach kann, c: Mediencode, s: Sekunden, h: Fassung */
export interface Erklaervideo { n: string; d: string; t: string; k: string; c: string; s: number; h: string }
const hier = 'erklaervideos/', dort = 'https://raw.githubusercontent.com/tna76874/blattwerk-material/main/erklaervideos/';
let lager: Promise<Erklaervideo[]> | undefined, ort = hier;
const liste = async (o: string): Promise<Erklaervideo[]> => { const a = await fetch(o + 'liste.json', { credentials: 'omit', referrerPolicy: 'no-referrer' }); if (!a.ok) throw new Error(String(a.status)); return a.json() as Promise<Erklaervideo[]>; };
/** Ohne eigenen Server kommen Titel und Lektion aus dem Verzeichnis der Mediencodes, das liegt bei Blattwerk. Der Rest (h ist leer) folgt beim Abspielen. */
const ausCodes = async (): Promise<Erklaervideo[]> => { const l = Object.entries(await codes()).flatMap(([c, x]) => x.a === 'e' ? [{ n: x.z, d: '', t: x.t ?? x.z, k: '', c, s: 0, h: '' }] : []); ort = dort; return l.sort((a, b) => a.n.localeCompare(b.n, 'de', { numeric: true })); };
export const erklaervideos = (): Promise<Erklaervideo[]> => lager ??= liste(hier).catch(ausCodes).catch(() => { lager = undefined; return []; });
/** Gefragt wird nur, wenn es zu der Lektion überhaupt einen Mediencode für ein Erklärvideo gibt. */
export const erklaerZu = async (n: string) => Object.values(await codes().catch(() => ({}))).some(c => c.a === 'e' && c.z === n) ? (await erklaervideos()).filter(v => v.n === n) : [];
export const dauer = (s: number) => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')} min`;
/** GitHub nennt Videos und Untertitel nicht beim richtigen Typ, manche Browser spielen sie dann nicht ab. Deshalb ganz laden und den Typ selbst setzen. */
const geholt = async (u: string, typ: string) => { const a = await fetch(u, { credentials: 'omit', referrerPolicy: 'no-referrer' }); if (!a.ok) throw new Error(String(a.status)); return URL.createObjectURL(new Blob([await a.arrayBuffer()], { type: typ })); };
/** Eine schmale Zeile mit kleinem Bild, Titel und Dauer. Der Player klappt erst beim Antippen auf, erst dann lädt das Video. Untertitel sind immer dabei, damit es auch ohne Ton geht. */
export const videoKarte = (v: Erklaervideo): HTMLElement => {
  const d = (e: string, x = v) => `${ort}${x.d}-${x.h}.${e}`, platz = h('div', { class: 'vplatz', hidden: true }), spur = (src: string) => h('track', { kind: 'captions', srclang: 'de', label: 'Deutsch', src }); let film: HTMLVideoElement | null = null;
  const zeige = (mp4: string, vtt: string) => { film = h('video', { controls: true, preload: 'none', playsinline: true, 'aria-label': 'Erklärvideo: ' + v.t }, h('source', { src: mp4, type: 'video/mp4' }), spur(vtt)); platz.replaceChildren(film); film.focus(); void film.play()?.catch(() => undefined); };
  const fragen = () => { const k = h('button', { type: 'button', class: 'knopf haupt' }, 'Video abspielen'); platz.replaceChildren(h('div', { class: 'leiste' }, k), h('p', { class: 'klein' }, 'Das Video kommt dann von GitHub. GitHub sieht dabei deine IP-Adresse und deinen Browser, wie bei jedem Seitenaufruf.'));
    k.onclick = async () => { k.disabled = true; k.textContent = 'Video lädt …'; try { const x = (await liste(dort)).find(y => y.c === v.c); if (!x) throw new Error('fehlt'); const [m, t] = await Promise.all([geholt(d('mp4', x), 'video/mp4'), geholt(d('vtt', x), 'text/vtt')]); zeige(m, t); } catch { k.disabled = false; k.textContent = 'Hat nicht geklappt. Noch einmal versuchen'; } }; };
  const zeichnung = () => symbol(liesNummer(v.n)?.fach ?? ''), bild = h('span', { class: 'filmbild', 'aria-hidden': 'true' }, v.h ? h('img', { src: d('jpg'), alt: '', loading: 'lazy', width: 480, height: 270, onerror: (e: Event) => (e.target as HTMLElement).replaceWith(zeichnung()) }) : zeichnung());
  const auf = h('button', { type: 'button', class: 'vzeile', 'aria-expanded': 'false' }, bild, h('span', {}, h('b', {}, v.t), h('small', {}, v.h ? `Erklärvideo, ${dauer(v.s)} ` : 'Erklärvideo ', h('span', { class: 'mcode' }, h('span', { class: 'nurleser' }, 'Mediencode '), v.c)), v.k ? h('small', {}, v.k) : null));
  auf.onclick = () => { const offen = platz.hidden; platz.hidden = !offen; auf.setAttribute('aria-expanded', String(offen)); if (!offen) film?.pause(); else if (film) void film.play()?.catch(() => undefined); else if (ort === hier) zeige(d('mp4'), d('vtt')); else if (!platz.firstChild) fragen(); };
  return h('figure', { class: 'erklaervideo' }, auf, platz); };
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
