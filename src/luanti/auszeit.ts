/** Auszeit: Wer in der Welt anderen geschadet hat, löst erst Übungen zum Zusammenleben und schreibt auf, wie es wieder gut wird.
 *  Gesperrt ist man wie sonst auch über die Ordnung (ordnung.ts). Grund und Übungen stehen in einem eigenen Eintrag, den nur die Lehrkraft und die Person lesen können.
 *  Welche Aufgaben kommen, ist aus der Nummer der Auszeit berechnet. So rechnet der Browser der Lehrkraft alle Antworten selbst nach und muss keinem Ergebnis glauben. */
import { liesHeft, type Gezogen, type Heft, type Vorlage, type Zufall } from '../ueben/ziehen'; import { zieheSicher } from '../ueben/pruefer'; import { pruefe } from '../uebungen/pruefen'; import type { Antwort } from '../uebungen/typen';
export const THEMEN = { regeln: 'Regeln', eigentum: 'Was anderen gehört', streit: 'Streit lösen', demokratie: 'Demokratie und Wahlen', rechte: 'Grundrechte', netz: 'Fair im Netz' } as const;
export type Thema = keyof typeof THEMEN;
export const STUFEN = [[1, 'Klasse 5 und 6'], [2, 'Klasse 7 und 8'], [3, 'ab Klasse 9']] as const;
/** Was die Lehrkraft festlegt. zahl: so viele Aufgaben hintereinander zählen. selbst: Geschafft heißt, die Sperre endet ohne weiteren Klick. */
export interface Auszeit { nr: string; grund: string; themen: Thema[]; stufe: 1 | 2 | 3; zahl: number; selbst: boolean; seit: number }
/** Was die Person abgibt. */
export interface Bericht { nr: string; antworten: Antwort[]; passiert: string; gut: string; fertig: boolean }
export const HOECHST = 150, ANTEIL = 0.8;
const text = (x: unknown, n: number) => typeof x === 'string' ? x.slice(0, n) : '';
export function auszeitAus(x: unknown): Auszeit | null {
  const o = x as Partial<Auszeit> | null; if (!o || typeof o !== 'object' || typeof o.nr !== 'string' || !/^[\w-]{4,40}$/.test(o.nr)) return null; const t = (Array.isArray(o.themen) ? o.themen : []).filter((k): k is Thema => typeof k === 'string' && Object.hasOwn(THEMEN, k));
  return { nr: o.nr, grund: text(o.grund, 300), themen: t.length ? [...new Set(t)] : ['regeln', 'eigentum', 'demokratie'], stufe: o.stufe === 2 || o.stufe === 3 ? o.stufe : 1, zahl: Math.max(3, Math.min(20, Math.round(Number(o.zahl)) || 8)), selbst: o.selbst === true, seit: Number(o.seit) || 0 };
}
export function berichtAus(x: unknown, nr: string): Bericht { const o = x as Partial<Bericht> | null; return !o || typeof o !== 'object' || o.nr !== nr ? { nr, antworten: [], passiert: '', gut: '', fertig: false } : { nr, antworten: Array.isArray(o.antworten) ? o.antworten.slice(0, HOECHST) : [], passiert: text(o.passiert, 1500), gut: text(o.gut, 1500), fertig: o.fertig === true }; }
/** Zufall aus einem Text: überall dieselbe Folge. */
function zufall(t: string): Zufall { let a = 2166136261; for (const c of t) { a ^= c.codePointAt(0)!; a = Math.imul(a, 16777619); } return () => { a = a + 0x6d2b79f5 | 0; let x = Math.imul(a ^ a >>> 15, 1 | a); x = x + Math.imul(x ^ x >>> 7, 61 | x) ^ x; return ((x ^ x >>> 14) >>> 0) / 4294967296; }; }
const passend = (l: Vorlage[], s: number) => { const p = l.filter(v => v.s === s || v.s === s - 1); return p.length ? p : l; };
/** Die i-te Aufgabe. Reihum aus den Themen, und jede Vorlage kommt einmal, bevor sich eine wiederholt. */
export function aufgabe(h: Heft, z: Auszeit, i: number): Gezogen {
  const t = z.themen[i % z.themen.length], l = passend(h[t], z.stufe), n = Math.floor(i / z.themen.length), r = zufall(`${z.nr}/${t}/${Math.floor(n / l.length)}`), f = l.map((v, k) => ({ v, k, x: r() })).sort((a, b) => a.x - b.x || a.k - b.k); return zieheSicher(f[n % l.length].v, zufall(`${z.nr}/${i}`));
}
export interface Stand { richtig: boolean[]; /** richtige unter den letzten zahl */ zuletzt: number; noetig: number; geschafft: boolean }
/** Zufriedenstellend heißt: Von den letzten zahl Aufgaben sind mindestens vier von fünf richtig. Raten hilft also nicht, ein schlechter Anfang schadet aber auch nicht. */
export function rechne(h: Heft, z: Auszeit, b: Bericht): Stand {
  const richtig = b.antworten.map((a, i) => { try { return pruefe(aufgabe(h, z, i).u, a).ok; } catch { return false; } }), l = richtig.slice(-z.zahl), noetig = Math.ceil(z.zahl * ANTEIL), zuletzt = l.filter(Boolean).length; return { richtig, zuletzt, noetig, geschafft: richtig.length >= z.zahl && zuletzt >= noetig };
}
export const texteDa = (b: Bericht) => b.passiert.trim().length >= 20 && b.gut.trim().length >= 20;
let heft_: Promise<Heft> | null = null;
export const heft = () => heft_ ??= import('../../training/zusammenleben.yaml?raw').then(m => liesHeft(m.default));
