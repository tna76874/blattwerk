import { heft } from '../seiten/ueben'; import { zieheSicher } from '../ueben/pruefer'; import { wuerfel } from '../uebungen/siegel'; import { summe, type Naechste } from '../lernmodell/kern'; import type { Gezogen, Heft } from '../ueben/ziehen'; import type { Antwort } from '../uebungen/typen';
export interface Karte { n: Naechste; g: Gezogen; /** Vorlage ist noch dieselbe wie beim Bauen des Lernmodells */ passt: boolean }
const hefte = new Map<string, Promise<Heft>>(), hole = (f: string, k: string) => { const s = f + ' ' + k; if (!hefte.has(s)) hefte.set(s, heft(f, k)); return hefte.get(s)!; };
/** Kennung „10:1.2:3“ (Mehr üben) oder „d7:3.2:0“ (kurze Aufgabe) */
export async function vorlage(v: string, fach = 'mathe') { const [k, nr, i] = v.split(':'), H = await hole(k[0] === 'd' ? (fach === 'mathe' ? 'diagnose' : 'diagnose-' + fach) : fach, k.replace('d', '')), x = H[nr]?.[Number(i)]; if (!x) throw new Error(`Die Aufgabe ${v} gibt es nicht.`); return x; }
export async function karte(n: Naechste, fach = 'mathe'): Promise<Karte> { const v = await vorlage(n.v, fach); return { n, g: zieheSicher(v, wuerfel('los' + n.saat)), passt: !n.summe || summe(v) === n.summe }; }
/** Antwort in der Schreibweise des Lernmodells. einzeln: richtig je Teil. */
export function eingaben(g: Gezogen, a: Antwort, ok: boolean, einzeln: boolean[] = []): string[] {
  const { u, v } = g; if (u.typ === 'rechnen') return (a as string[]).slice(1);
  if (u.typ === 'auswahl' && v.fragen) { const f = g.folge?.[(a as number[])[0]] ?? 0; return [f ? `q${g.fall}.${f - 1}` : 'r' + g.fall]; }
  if (u.typ === 'auswahl' && v.fehler) return [(ok ? 'r' : 'f') + g.fall];
  if (u.typ === 'wahrfalsch' && g.folge) return g.folge.map((n, i) => (einzeln[i] ? 'r' : 'a') + n);
  return ok ? [] : ['x'];
}
