import { readdirSync, readFileSync } from 'node:fs'; import { liesHeft, type Gezogen, type Heft } from '../src/ueben/ziehen'; import { musterantwort, zieheSicher } from '../src/ueben/pruefer'; import { wuerfel } from '../src/uebungen/siegel'; import { pruefe } from '../src/uebungen/pruefen'; import { felderVon } from '../src/uebungen/rechnen'; import type { Antwort } from '../src/uebungen/typen'; import type { Kern, Naechste } from '../src/lernmodell/kern'; import { eingaben } from '../src/los/stapel'; import { anteilVon, kurz } from '../src/los/antworten'; import { merke } from '../src/los/verlauf';
/** Spielt für Tests einen Durchgang so durch, wie es die Seite #/los tut. */
export const TAG = 20812; const hefte = new Map<string, Heft>(), heft = (o: string, k: string) => { const p = `training/${o}/${+k > 11 ? "J" + (+k - 11) : k}.yaml`; if (!hefte.has(p)) hefte.set(p, liesHeft(readFileSync(p, 'utf8'))); return hefte.get(p)!; };
export const alleVorlagen = (o: string) => readdirSync('training/' + o).flatMap(f => Object.entries(heft(o, f.replace('.yaml', ''))).flatMap(([nr, V]) => V.map((v, i) => [`${o} ${f.replace('.yaml', '')}:${nr}:${i}`, v] as const)));
export const vorlageZu = (v: string, fach: string) => { const [k, nr, i] = v.split(':'); return heft(k[0] === 'd' ? (fach === 'mathe' ? 'diagnose' : 'diagnose-' + fach) : fach, k.replace('d', ''))[nr][Number(i)]; };
/** Eine Antwort, die nicht stimmt, aber vollständig ist. null: bei dieser Aufgabe nicht möglich */
export function falsch(g: Gezogen, z: () => number): Antwort {
  const { u } = g, r = musterantwort(u); switch (u.typ) { case 'auswahl': { const i = u.optionen.map((_, i) => i).filter(i => i !== u.richtig); return [i[Math.floor(z() * i.length)]]; } case 'wahrfalsch': return (r as boolean[]).map((x, i) => i === 0 || z() < .3 ? !x : x);
    case 'rechnen': return ['0', ...felderVon(u).map((_, i) => String(Math.round((Number((r as string[])[i + 1].replace(',', '.')) + 3 + i) * 100) / 100).replace('.', ','))]; case 'zuordnen': { const Z = [...new Set([...u.paare.map(p => p[1]), ...(u.rechts ?? [])])]; return u.paare.map((p, i) => i % 2 ? p[1] : Z.find(x => x !== p[1]) ?? p[1]); }
    case 'reihenfolge': return [...u.zeilen].reverse(); default: return String(r) + 'e'; }
}
export interface Gespielt { n: Naechste; g: Gezogen; a: Antwort; anteil: number }
/** wie: r richtig, f falsch, w „Weiß ich nicht“, s sehr schnell und falsch */
export function spiele(kern: Kern, fach: string, anzahl: number, wie: (i: number) => 'r' | 'f' | 'w' | 's', saat = 'x'): Gespielt[] {
  const z = wuerfel(saat), aus: Gespielt[] = []; for (let i = 0; i < anzahl; i++) { const n = kern.naechste(TAG), v = vorlageZu(n.v, fach), g = zieheSicher(v, wuerfel('los' + n.saat)), art = wie(i), a = art === 'w' ? null : art === 'r' ? musterantwort(g.u) : falsch(g, z), e = pruefe(g.u, a), anteil = art === 'w' ? 0 : anteilVon(g.u, e), ms = art === 's' ? 300 : 24000 + 700 * (i % 5), signale = { ms, erste: ms / 2, tasten: 2, geloescht: 0, wechsel: 0, weg: 0, optionen: [] };
    merke(TAG, n, v, anteil, kurz(g.u, a, g.folge), signale, kern.fassung); kern.antwort(TAG, { v: n.v, anteil, angesehen: art === 'w', werte: g.werte ?? {}, eingaben: art === 'w' ? [] : eingaben(g, a, e.ok, e.einzeln), signale }); aus.push({ n, g, a, anteil }); } return aus;
}
