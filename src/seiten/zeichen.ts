import { h } from '../dom';
/** Zeichen neben den Aufgaben der Blätter. Jedes steht für eine Tätigkeit. Maßgeblich ist zeichen.py im Repo der Lehrkraft. */
export const ZEICHEN: [wort: string, bild: string, bedeutung: string][] = [
  ['rechnen', 'sym_rechnen', 'Du rechnest etwas aus oder formst um.'],
  ['zeichnen', 'sym_zeichnen', 'Du zeichnest, skizzierst oder konstruierst.'],
  ['ausfüllen', 'sym_ausfuellen', 'Du ergänzt eine Tabelle, eine Lücke oder ein Schema.'],
  ['zuordnen', 'sym_zuordnen', 'Du findest, was zusammengehört, oder sortierst.'],
  ['erklären', 'sym_erklaeren', 'Du begründest, beschreibst oder erklärst in Worten.'],
  ['prüfen', 'sym_pruefen', 'Du untersuchst, vergleichst oder findest Fehler.'],
  ['überlegen', 'sym_ueberlegen', 'Du findest eine Lösung ohne lange Rechnung.'],
  ['programmieren', 'sym_programmieren', 'Du liest, änderst oder schreibst ein Programm.'],
  ['trainieren', 'sym_trainieren', 'Viele kurze Aufgaben zum Üben. Such dir welche aus.'],
];
const BILD = import.meta.glob<string>('../logo/zeichen/*.svg', { query: '?raw', import: 'default', eager: true });
export const bild = (n: string) => BILD[`../logo/zeichen/${n}.svg`];
const marke = (n: string) => { const e = h('span', { class: 'blattzeichen', 'aria-hidden': 'true' }); e.innerHTML = bild(n); return e; };
export const zeichenSeite = () => h('div', {}, h('h1', {}, 'Was bedeuten die Zeichen?'), h('p', {}, 'Neben jeder Aufgabe auf deinem Blatt steht ein Zeichen. Es sagt dir, was du dort vor allem tust. Es bedeutet auf jedem Blatt dasselbe.'),
  h('dl', { class: 'zeichenliste' }, ...ZEICHEN.map(([w, b, t]) => h('div', {}, marke(b), h('dt', {}, w), h('dd', {}, t)))),
  h('h2', {}, 'Und die Sterne?'), h('p', {}, '★ Einstieg, ★★ Training, ★★★ Knobelei. Fang dort an, wo du dich sicher fühlst.'));
