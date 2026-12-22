import type { Ausdruck } from '../python/baum';
/** Ein Eintrag je Befehl: daraus entstehen Block, Palette, Rückübersetzung und Struktogrammtext. */
export interface BefehlInfo { fn: string; text: string; args: (number | string | Ausdruck)[]; kat: string; wert?: 'Number' | 'String' | 'Boolean'; auswahl?: [string, string][] }
export const KATEGORIEN: Record<string, { name: string; farbe: string }> = {
  bewegung: { name: 'Bewegung', farbe: '#4C97FF' }, stift: { name: 'Stift', farbe: '#0FBD8C' }, roboter: { name: 'Roboter', farbe: '#4C97FF' }, fuehler: { name: 'Fühler', farbe: '#2E8EB8' },
  steuerung: { name: 'Steuerung', farbe: '#CF7E0A' }, rechnen: { name: 'Rechnen', farbe: '#3C9A3C' }, text: { name: 'Ein- und Ausgabe', farbe: '#9966FF' }, variablen: { name: 'Variablen', farbe: '#DB6E00' }, funktionen: { name: 'Funktionen', farbe: '#D6456B' }, frei: { name: 'Python-Zeile', farbe: '#5B6B7B' },
};
const FARBEN: [string, string][] = [['schwarz', 'black'], ['rot', 'red'], ['blau', 'blue'], ['grün', 'green'], ['orange', 'orange'], ['lila', 'purple']];
export const BEFEHLE: BefehlInfo[] = [
  { fn: 'turtle.forward', text: 'gehe %1 Schritte vor', args: [50], kat: 'bewegung' }, { fn: 'turtle.backward', text: 'gehe %1 Schritte zurück', args: [50], kat: 'bewegung' },
  { fn: 'turtle.left', text: 'drehe ↺ um %1 Grad', args: [90], kat: 'bewegung' }, { fn: 'turtle.right', text: 'drehe ↻ um %1 Grad', args: [90], kat: 'bewegung' },
  { fn: 'turtle.goto', text: 'gehe zu x: %1 y: %2', args: [0, 0], kat: 'bewegung' }, { fn: 'turtle.setheading', text: 'setze Richtung auf %1 Grad', args: [0], kat: 'bewegung' },
  { fn: 'turtle.xcor', text: 'x-Position', args: [], kat: 'fuehler', wert: 'Number' }, { fn: 'turtle.ycor', text: 'y-Position', args: [], kat: 'fuehler', wert: 'Number' }, { fn: 'turtle.heading', text: 'Richtung', args: [], kat: 'fuehler', wert: 'Number' },
  { fn: 'turtle.penup', text: 'Stift hoch', args: [], kat: 'stift' }, { fn: 'turtle.pendown', text: 'Stift runter', args: [], kat: 'stift' },
  { fn: 'turtle.pencolor', text: 'Stiftfarbe %1', args: ['blue'], kat: 'stift', auswahl: FARBEN }, { fn: 'turtle.pensize', text: 'Stiftdicke %1', args: [3], kat: 'stift' }, { fn: 'turtle.dot', text: 'male Punkt der Größe %1', args: [10], kat: 'stift' },
  { fn: 'vor', text: 'gehe ein Feld vor', args: [], kat: 'roboter' }, { fn: 'links', text: 'drehe dich nach links ↺', args: [], kat: 'roboter' }, { fn: 'rechts', text: 'drehe dich nach rechts ↻', args: [], kat: 'roboter' },
  { fn: 'nimm', text: 'nimm den Stern', args: [], kat: 'roboter' }, { fn: 'male', text: 'male das Feld an', args: [], kat: 'roboter' },
  { fn: 'vorne_frei', text: 'Feld vor mir ist frei', args: [], kat: 'fuehler', wert: 'Boolean' }, { fn: 'auf_stern', text: 'hier liegt ein Stern', args: [], kat: 'fuehler', wert: 'Boolean' }, { fn: 'am_ziel', text: 'ich bin am Ziel', args: [], kat: 'fuehler', wert: 'Boolean' },
  { fn: 'print', text: 'Ausgabe: %1', args: ['Hallo'], kat: 'text' }, { fn: 'input', text: 'Eingabe mit Frage %1', args: ['Wie heißt du?'], kat: 'text', wert: 'String' },
  { fn: 'int', text: 'ganze Zahl aus %1', args: ['7'], kat: 'rechnen', wert: 'Number' }, { fn: 'str', text: 'Text aus %1', args: [7], kat: 'rechnen', wert: 'String' }, { fn: 'len', text: 'Länge von %1', args: ['Hallo'], kat: 'rechnen', wert: 'Number' },
  { fn: 'random.randint', text: 'Zufallszahl von %1 bis %2', args: [1, 6], kat: 'rechnen', wert: 'Number' }, { fn: 'ord', text: 'Codenummer von %1', args: ['A'], kat: 'rechnen', wert: 'Number' }, { fn: 'chr', text: 'Zeichen mit Nummer %1', args: [65], kat: 'rechnen', wert: 'String' },
];
export const BEFEHL = new Map(BEFEHLE.map(b => [b.fn, b]));
export const WELT_KATS: Record<string, string[]> = { turtle: ['bewegung', 'stift', 'fuehler'], gitter: ['roboter', 'fuehler'], konsole: [] };
/** Befehle einer Welt; bausteine (aus der Aufgabe) schränkt weiter ein. */
export function verfuegbar(welt: string, bausteine?: string[]): BefehlInfo[] {
  const in_ = (b: BefehlInfo) => b.fn.startsWith('turtle.') ? welt === 'turtle' : ['roboter', 'fuehler'].includes(b.kat) ? welt === 'gitter' : true;
  return BEFEHLE.filter(b => in_(b) && (!bausteine || bausteine.includes(b.fn) || bausteine.includes(b.kat)));
}
export const STRUKTUR = ['mal', 'zaehle', 'solange', 'wenn', 'wennsonst', 'rechne', 'vergleich', 'logik', 'variablen', 'funktionen', 'frei'];
export const baustein = (n: string, b?: string[]) => !b || b.includes(n);
