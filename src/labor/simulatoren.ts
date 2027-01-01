import { h } from '../dom'; import { vollbildKnopf } from '../vollbild';
/** Zwei große freie Simulatoren als Labore: Schaltungen (CircuitJS1) und Optik (Ray Optics Simulation). Beide liegen fertig gebaut unter
 *  public/simulatoren/ und laufen in einem eigenen Rahmen. Herkunft, Lizenzen und neue Fassungen: werkzeuge/simulatoren/LIESMICH.md */
type Opt = Record<string, unknown>; interface Fassung { name: string; von: string; lizenz: string; quelle: string }
type Fenster = Window & { CircuitJS1?: { importCircuit(t: string, nurTeile: boolean): unknown }; blattwerk?: { lade(a: object): void } };
const QUELLTEXT = 'https://github.com/tna76874/blattwerk/tree/main/werkzeuge/simulatoren';
/** Wartet, bis der Simulator bereit ist, höchstens eine halbe Minute. */
const bereit = (f: HTMLIFrameElement, da: (w: Fenster) => boolean, dann: (w: Fenster) => void, n = 0) => { let w: Fenster | null = null; try { w = f.contentWindow as Fenster | null; if (w && da(w)) return dann(w); } catch { return; } if (n < 300) setTimeout(() => bereit(f, da, dann, n + 1), 100); };
function rahmen(o: Opt, ordner: string, seite: (start: string) => string, titel: string, vorlagen: Record<string, unknown>, da: (w: Fenster) => boolean, lade: (w: Fenster, v: never) => void) {
  const namen = Object.keys(vorlagen), wunsch = AUFBAUTEN[ordner][String(o.aufbau ?? '')], start = wunsch ?? namen[0], zeile = h('small', { class: 'simquelle' }), platz = h('div', { class: 'simplatz' }, h('p', { class: 'meldung info' }, 'Der Simulator wird geladen …'));
  let f: HTMLIFrameElement | null = null; const setze = () => { if (f) bereit(f, da, w => lade(w, vorlagen[wahl.value] as never)); };
  const wahl = h('select', { 'aria-label': 'Aufbau', onchange: setze }, ...namen.map(n => h('option', { value: n }, n))); wahl.value = start;
  const el: HTMLElement = h('div', { class: 'labor simulator' }, h('div', { class: 'reihe-regler' }, h('label', { class: 'regler' }, 'Aufbau ', wahl), h('button', { type: 'button', onclick: setze }, 'Neu aufbauen'), vollbildKnopf(() => el)), platz, zeile);
  void (async () => {
    let v: Fassung; try { const r = await fetch(`simulatoren/${ordner}/fassung.json`); if (!r.ok) throw 0; v = await r.json() as Fassung; } catch { platz.replaceChildren(h('p', { class: 'meldung schlecht' }, 'Dieser Simulator ist hier nicht eingebaut.')); return; }
    f = h('iframe', { src: `simulatoren/${ordner}/${seite(wahl.value)}`, title: titel, allow: 'fullscreen' }); platz.replaceChildren(f); setze();
    zeile.append(`${v.name} von ${v.von}, angepasst für Blattwerk. Lizenz: `, h('a', { href: `simulatoren/${ordner}/LIZENZ.txt`, target: '_blank', rel: 'noopener' }, v.lizenz), '. Quelltext: ', h('a', { href: v.quelle, target: '_blank', rel: 'noopener' }, 'Original'), ', ', h('a', { href: QUELLTEXT, target: '_blank', rel: 'noopener' }, 'Anpassungen'), '.');
  })();
  return el;
}
/** Schaltungen im Textformat von CircuitJS1. Batterie: erster Punkt Minus, zweiter Plus. */
const KOPF = '$ 1 0.0005 10.2 50 5 43 5e-11\n', LAMPE = '0 300 2.4 6 0.1 0.1';
export const SCHALTUNGEN: Record<string, string> = {
  'Einfacher Stromkreis': KOPF + `v 160 320 160 128 0 0 40 6 0 0 0.5\ns 160 128 288 128 0 1 false\nw 288 128 416 128 0\n181 416 128 416 320 ${LAMPE}\n370 416 320 160 320 3 0 0\n`,
  'Zwei Lampen in Reihe': KOPF + `v 160 320 160 128 0 0 40 6 0 0 0.5\ns 160 128 256 128 0 0 false\n181 256 128 416 128 ${LAMPE}\nw 416 128 448 128 0\n181 448 128 448 320 ${LAMPE}\n370 448 320 160 320 3 0 0\n`,
  'Zwei Lampen parallel': KOPF + `v 128 336 128 128 0 0 40 6 0 0 0.5\n370 128 128 272 128 3 0 0\nw 272 128 272 160 0\nw 272 128 432 128 0\nw 432 128 432 160 0\n181 272 160 272 272 ${LAMPE}\n181 432 160 432 272 ${LAMPE}\ns 272 272 272 336 0 0 false\ns 432 272 432 336 0 0 false\nw 272 336 432 336 0\nw 128 336 272 336 0\n`,
  'Wechselschaltung': KOPF + `v 128 336 128 144 0 0 40 6 0 0 0.5\nw 128 144 176 144 0\nS 176 144 256 144 0 0 false 0 2\nw 256 128 384 128 0\nw 256 160 384 160 0\nS 464 144 384 144 0 0 false 0 2\nw 464 144 512 144 0\n181 512 144 512 336 ${LAMPE}\nw 128 336 512 336 0\n`,
  'Strom und Spannung messen': KOPF + 'v 128 320 128 128 0 0 40 9 0 0 0.5\n370 128 128 272 128 3 0 0\nr 272 128 272 320 0 100\nw 272 128 400 128 0\np 400 128 400 320 3 0 0\nw 400 320 272 320 0\nw 272 320 128 320 0\n',
  'Zwei Widerstände teilen die Spannung': KOPF + 'v 128 336 128 112 0 0 40 12 0 0 0.5\nw 128 112 272 112 0\nr 272 112 272 224 0 100\nr 272 224 272 336 0 200\nw 272 112 400 112 0\np 400 112 400 224 3 0 0\nw 400 224 272 224 0\np 400 224 400 336 3 0 0\nw 400 336 272 336 0\nw 272 336 128 336 0\n',
  'Leuchtdiode mit Vorwiderstand': KOPF + 'v 160 320 160 128 0 0 40 9 0 0 0.5\ns 160 128 256 128 0 0 false\nr 256 128 416 128 0 350\n162 416 128 416 320 2 default-led 1 0 0 0.01\n370 416 320 160 320 3 0 0\n',
  'Kondensator laden und entladen': '$ 1 0.0005 10.2 50 5 43 5e-11\nv 128 320 128 128 0 0 40 9 0 0 0.5\nw 128 128 208 128 0\nS 272 144 208 144 0 0 false 0 2\nw 208 160 208 320 0\nr 272 144 416 144 0 10000\nc 416 144 416 320 0 0.0001 0.001\nw 128 320 208 320 0\nw 208 320 416 320 0\nw 416 144 512 144 0\np 512 144 512 320 3 0 0\nw 512 320 416 320 0\no 5 64 0 4099 10 0.001 0 1\n',
  'Schwingkreis': '$ 1 0.00002 10.2 50 5 43 5e-11\nv 128 320 128 128 0 0 40 9 0 0 0.5\nw 128 128 208 128 0\nS 272 144 208 144 0 0 false 0 2\nw 208 160 208 176 0\nl 208 176 208 320 0 1 0\nc 272 144 272 320 0 0.0001 0.001\nw 128 320 208 320 0\nw 208 320 272 320 0\no 5 64 0 4099 10 0.1 0 1\n',
  'Gleichrichter mit vier Dioden': '$ 1 0.00002 10.2 50 5 43 5e-11\nv 128 336 128 112 0 1 50 9 0 0 0.5\nw 128 112 288 112 0\nd 288 112 368 192 2 default\nd 288 272 368 192 2 default\nd 208 192 288 112 2 default\nd 208 192 288 272 2 default\nw 288 272 288 336 0\nw 288 336 128 336 0\nw 368 192 448 192 0\nr 448 192 448 368 0 100\nw 448 368 208 368 0\nw 208 368 208 192 0\no 9 64 0 4099 10 0.1 0 1\n',
  'Leere Fläche': KOPF,
};
const P = (x: number, y: number) => ({ type: 1, x, y, exist: true }), L = (type: string, x1: number, y1: number, x2: number, y2: number, mehr: object = {}) => ({ type, p1: P(x1, y1), p2: P(x2, y2), ...mehr });
const QUELLE = (x: number, y: number) => ({ type: 'radiant', x, y, p: .5 }), GLAS = (p: number, ...e: [number, number][]) => ({ type: 'refractor', path: e.map(([x, y]) => ({ x, y, arc: false })), notDone: false, p });
/** Aufbauten der optischen Bank auf einer Fläche b × h. */
export const OPTIK: Record<string, { b: number; h: number; objs: object[]; rayDensity_light?: number; mode?: string }> = {
  'Ebener Spiegel': { b: 900, h: 420, objs: [L('mirror', 150, 340, 750, 340), L('laser', 250, 120, 450, 340), L('protractor', 450, 340, 450, 140)] },
  'Von Luft in Glas': { b: 900, h: 460, objs: [L('halfplane', 100, 230, 800, 230, { p: 1.5 }), L('laser', 270, 50, 450, 230), L('protractor', 450, 230, 450, 60)] },
  'Von Glas in Luft': { b: 900, h: 460, objs: [L('halfplane', 100, 230, 800, 230, { p: 1.5 }), L('laser', 370, 410, 450, 230), L('protractor', 450, 230, 450, 400)] },
  'Lichtleiter': { b: 900, h: 320, objs: [GLAS(1.5, [150, 130], [150, 190], [850, 190], [850, 130]), L('laser', 60, 100, 150, 160)] },
  'Umlenkspiegel': { b: 800, h: 460, objs: [L('mirror', 250, 160, 350, 60), L('mirror', 250, 400, 350, 300), L('parallel', 700, 130, 700, 90, { p: .5 }), L('blackline', 420, 180, 420, 440)], rayDensity_light: .15 },
  'Sammellinse und Brennpunkt': { b: 900, h: 420, objs: [L('parallel', 100, 110, 100, 310, { p: .5 }), L('lens', 350, 60, 350, 360, { p: 200 })], rayDensity_light: .08 },
  'Zerstreuungslinse': { b: 900, h: 420, objs: [L('parallel', 100, 110, 100, 310, { p: .5 }), L('lens', 400, 60, 400, 360, { p: -200 })], rayDensity_light: .08, mode: 'extended_light' },
  'Bild einer Kerze': { b: 1000, h: 460, objs: [QUELLE(150, 190), QUELLE(150, 270), L('lens', 450, 90, 450, 370, { p: 130 }), L('blackline', 680, 90, 680, 370)], rayDensity_light: .12 },
  'Lochkamera': { b: 900, h: 420, objs: [QUELLE(150, 110), QUELLE(150, 310), L('blackline', 450, 10, 450, 200), L('blackline', 450, 220, 450, 410), L('blackline', 750, 10, 750, 410)], rayDensity_light: 1 },
  'Leere Fläche': { b: 900, h: 420, objs: [] },
};
/** Kürzel für Adressen und Mediencodes: #/labor/schaltung/reihe. Stehen auf gedruckten Blättern, deshalb nie ändern, nur ergänzen. */
export const AUFBAUTEN: Record<string, Record<string, string>> = {
  schaltung: { stromkreis: 'Einfacher Stromkreis', reihe: 'Zwei Lampen in Reihe', parallel: 'Zwei Lampen parallel', wechsel: 'Wechselschaltung', messen: 'Strom und Spannung messen', teiler: 'Zwei Widerstände teilen die Spannung', led: 'Leuchtdiode mit Vorwiderstand', kondensator: 'Kondensator laden und entladen', schwingkreis: 'Schwingkreis', gleichrichter: 'Gleichrichter mit vier Dioden', leer: 'Leere Fläche' },
  optik: { spiegel: 'Ebener Spiegel', brechung: 'Von Luft in Glas', totalreflexion: 'Von Glas in Luft', lichtleiter: 'Lichtleiter', umlenkspiegel: 'Umlenkspiegel', sammellinse: 'Sammellinse und Brennpunkt', zerstreuungslinse: 'Zerstreuungslinse', bild: 'Bild einer Kerze', lochkamera: 'Lochkamera', leer: 'Leere Fläche' },
};
/** Norm und Sprache: Widerstand als Rechteck, Gatter nach IEC, technische Stromrichtung, heller Grund. Farben passend zu Blattwerk. */
const START = new URLSearchParams({ lang: 'de', theme: 'light', euroResistors: 'true', showOhm: 'true', IECGates: 'true', whiteBackground: 'true', conventionalCurrent: 'true', toolbar: 'true', positiveColor: '#1c7a46', negativeColor: '#b3261e', neutralColor: '#52687c', selectColor: '#0a7fd0', currentColor: '#d9640a' });
export const SIMULATOREN: Record<string, (o: Opt) => HTMLElement> = {
  schaltung: o => rahmen(o, 'schaltung', /* Ohne cct lädt der Simulator nachträglich sein eigenes Beispiel und überschreibt den Aufbau. */ v => `circuitjs.html?${START}&cct=${encodeURIComponent(SCHALTUNGEN[v])}`, 'Schaltungssimulator', SCHALTUNGEN, w => !!w.CircuitJS1, (w, v: string) => { void w.CircuitJS1!.importCircuit(v, false); }),
  optik: o => rahmen(o, 'optik', () => 'simulator/index.html?de', 'Optische Bank', OPTIK, w => !!w.blattwerk && w.document.readyState === 'complete', (w, v: object) => w.blattwerk!.lade(v)),
};
