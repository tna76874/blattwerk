import { kurz } from './stufe'; import { heft } from '../seiten/ueben'; import { zieheSicher } from '../ueben/pruefer'; import { wuerfel } from '../uebungen/siegel'; import { summe, type Naechste } from '../lernmodell/kern'; import { inSprache } from '../lernmodell/sprachen'; import type { Gezogen, Heft, Vorlage } from '../ueben/ziehen'; import type { Antwort } from '../uebungen/typen';
export interface Karte { n: Naechste; g: Gezogen; /** Vorlage ist noch dieselbe wie beim Bauen des Lernmodells */ passt: boolean; /** gezeigte Sprache, 0 Deutsch */ sprache: number; /** Titel der Vorlage, wenn die Frage ohne ihn nicht zu verstehen ist */ thema?: string }
/** Kurze Karten wie „`17`“ oder „Buch“ nennen ihre Frage nur im Titel („Datentyp“, „Guter Schlüssel?“). */
export const brauchtTitel = (v: Vorlage, text = '') => !!v.fragen && !!text && !/[?.:!…](\s|$)/.test(text.replace(/`[^`]*`|\$[^$]*\$/g, 'x'));
const hefte = new Map<string, Promise<Heft>>(), hole = (f: string, k: string) => { const s = f + ' ' + k; if (!hefte.has(s)) hefte.set(s, heft(f, k)); return hefte.get(s)!; };
/** Kennung „10:1.2:3“ (Mehr üben) oder „d7:3.2:0“ (kurze Aufgabe) */
export async function vorlage(v: string, fach = 'mathe') { const [k, nr, i] = v.split(':'), H = await hole(k[0] === 'd' ? (fach === 'mathe' ? 'diagnose' : 'diagnose-' + fach) : fach, kurz(k.replace('d', ''))), x = H[nr]?.[Number(i)]; if (!x) throw new Error(`Die Aufgabe ${v} gibt es nicht.`); return x; }
export async function karte(n: Naechste, fach = 'mathe'): Promise<Karte> { const v = await vorlage(n.v, fach); const g = zieheSicher(v, wuerfel('los' + n.saat)), u = n.sprache ? await uebersetzt(v, g, n, fach) : null; return { n, g: u ?? g, passt: !n.summe || summe(v) === n.summe, sprache: u ? n.sprache! : 0, ...(!u && brauchtTitel(v, (g.u as { text?: string }).text) ? { thema: v.t } : {}) }; }
/** Dieselbe Aufgabe in einer anderen Sprache. Zahlen, Frage und Reihenfolge der Antworten müssen genau übereinstimmen, sonst bleibt es bei Deutsch: Im Bericht entsteht die Aufgabe auf Deutsch neu. */
export async function uebersetzt(v: Vorlage, g: Gezogen, n: Naechste, fach: string): Promise<Gezogen | null> { const w = await inSprache(v, fach, n.sprache!); if (!w) return null; let u: Gezogen; try { u = zieheSicher(w, wuerfel('los' + n.saat)); } catch { return null; } const j = (x: Gezogen) => JSON.stringify([x.werte, x.fall, x.folge]); return j(u) === j(g) ? u : null; }
/** Antwort in der Schreibweise des Lernmodells. einzeln: richtig je Teil. */
export function eingaben(g: Gezogen, a: Antwort, ok: boolean, einzeln: boolean[] = []): string[] {
  const { u, v } = g; if (u.typ === 'rechnen') return (a as string[]).slice(1);
  if (u.typ === 'auswahl' && v.fragen) { const f = g.folge?.[(a as number[])[0]] ?? 0; return [f ? `q${g.fall}.${f - 1}` : 'r' + g.fall]; }
  if (u.typ === 'auswahl' && v.fehler) return [(ok ? 'r' : 'f') + g.fall];
  if (u.typ === 'wahrfalsch' && g.folge) return g.folge.map((n, i) => (einzeln[i] ? 'r' : 'a') + n);
  return ok ? [] : ['x'];
}
