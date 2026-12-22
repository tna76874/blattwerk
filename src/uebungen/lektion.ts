import { load, dump } from 'js-yaml';
import type { Kopf, Lektion, Teil, Uebung, Programm } from './typen';
import { zielbild, punkteVon, LUECKE, glatt, norm, punkteWort, starte } from './pruefen'; import { fassungen, felderVon } from './rechnen'; import { mischeFest, schliesse, siegel, streu, zahlWorte } from './siegel'; import { LeereWelt } from '../umgebung/welten';

export const TYPEN = ['programm', 'ausgabe', 'auswahl', 'wahrfalsch', 'luecken', 'eingabe', 'zuordnen', 'reihenfolge', 'offen', 'rechnen', 'punkte', 'labor'];
/** Datei = Kopf (--- YAML ---), dann Markdown mit ```uebung-Blöcken (YAML). */
export function liesLektion(roh: string): Lektion {
  const s = roh.replace(/\r\n/g, '\n').replace(/^\uFEFF/, ''), m = s.match(/^---\n([\s\S]*?)\n---\n?/);
  if (!m) throw new Error('Am Anfang der Datei fehlt der Kopf zwischen zwei Zeilen „---“.');
  const kopf = load(m[1]) as Kopf; if (!kopf?.titel) throw new Error('Im Kopf fehlt „titel:“.');
  const teile: Teil[] = []; let nr = 0;
  s.slice(m[0].length).split(/^```uebung[ \t]*\n([\s\S]*?)\n```[ \t]*$/m).forEach((t, i) => {
    if (i % 2 === 0) { if (t.trim()) teile.push({ art: 'md', text: t }); return; }
    let u: Uebung; try { u = load(t) as Uebung; } catch (e) { throw new Error(`Übung ${nr + 1}: Die Schreibweise stimmt nicht. ${(e as Error).message.split('\n')[0]}`); }
    if (!u || !TYPEN.includes(u.typ)) throw new Error(`Übung ${nr + 1}: „typ: ${u?.typ}“ kenne ich nicht. Möglich: ${TYPEN.join(', ')}.`);
    const pflicht: Record<string, string[]> = { programm: ['welt'], ausgabe: ['code'], auswahl: ['optionen'], wahrfalsch: ['aussagen'], luecken: ['inhalt'], zuordnen: ['paare'], reihenfolge: ['zeilen'], labor: ['name'], rechnen: ['text'], punkte: ['x', 'y'] };
    for (const p of pflicht[u.typ] ?? []) if (!(p in u)) throw new Error(`Übung ${nr + 1} (${u.typ}): „${p}:“ fehlt.`);
    teile.push({ art: 'uebung', nr: nr++, u });
  });
  return { kopf, teile };
}
export const uebungen = (l: Lektion) => l.teile.flatMap(t => t.art === 'uebung' ? [t.u] : []);
export function schreibeLektion(l: Lektion): string {
  return `---\n${dump(l.kopf)}---\n` + l.teile.map(t => t.art === 'md' ? t.text.replace(/^\n*|\n*$/g, '\n') : '\n```uebung\n' + dump(t.u, { lineWidth: -1 }).trimEnd() + '\n```\n').join('');
}
const r2 = (x: number) => Math.round(x * 100) / 100;

/**
 * Fassung ohne Lösungen. pruefbar: mit versiegelten Prüfwerten, damit sich Übungen selbst prüfen (Katalog, Übungsmaterial).
 * Sonst (Tests) auch ohne Prüfwerte, Erklärungen und Hilfen.
 */
export function ohneLoesung(l: Lektion, pruefbar = false): Lektion {
  const basis = streu(JSON.stringify(l)).toString(36);
  return {
    kopf: l.kopf, teile: l.teile.map(t => {
      if (t.art === 'md' || t.u.pruef) return t; const o = t.u, u = structuredClone(o) as Uebung, salz = `${basis}.${t.nr}.`, P: string[][] = [], G: string[] = [];
      const mische = <T>(a: T[]) => mischeFest(a, salz), zu = (i: number, w: string[]) => { P[i] = [...new Set(w)].map(x => siegel(`${salz}f${i}`, x)); }, grund = (i: number, w: string, g?: string) => { G[i] = g ? schliesse(`${salz}g${i}${w}`, g) : ''; };
      if (!pruefbar) { u.punkte = punkteVon(o); delete u.hilfe; }
      switch (u.typ) {
        case 'programm': { const p = u as Programm; if (p.welt === 'turtle' && p.loesung && !p.frei) p.zielbild = zielbild(p).map(s => ({ ...s, x1: r2(s.x1), y1: r2(s.y1), x2: r2(s.x2), y2: r2(s.y2) })); if (p.welt === 'konsole' && p.loesung && !p.frei) (p.eingaben ?? [[]]).forEach((e, i) => { P[i] = [siegel(salz + 'e' + i, glatt(starte(p.loesung!, new LeereWelt(), e)))]; }); delete p.loesung; break; }
        case 'ausgabe': delete u.loesung; break;
        case 'auswahl': { const r = [u.richtig ?? []].flat().sort((a, b) => a - b).join(','); zu(0, [r]); grund(0, r, u.erklaerung); (u as { mehrere?: boolean }).mehrere = Array.isArray(u.richtig); delete u.richtig; delete u.erklaerung; break; }
        case 'wahrfalsch': u.aussagen = u.aussagen.map((a, i) => { zu(i, [String(a.w)]); grund(i, String(a.w), a.b); return { a: a.a }; }); break;
        case 'luecken': { const L = [...u.inhalt.matchAll(LUECKE)].map(m => m[1].split('/')); L.forEach((x, i) => zu(i, x.map(y => norm(y)))); u.woerter = u.woerter && mische([...u.woerter, ...L.map(x => x[0])]); u.inhalt = u.inhalt.replace(LUECKE, '[[]]'); break; }
        case 'eingabe': { const tol = u.toleranz, gr = u.gross; zu(0, [u.loesung ?? []].flat().flatMap(x => typeof x === 'number' ? zahlWorte(x, tol) : [norm(x, gr)])); delete u.loesung; if (!pruefbar) delete u.toleranz; break; }
        case 'zuordnen': u.paare.forEach((p, i) => zu(i, [p[1]])); u.rechts = mische([...new Set([...u.paare.map(p => p[1]), ...(u.rechts ?? [])])]); u.paare = u.paare.map(p => [p[0], '']); break;
        case 'reihenfolge': zu(0, [u.zeilen.join('\n')]); { const z = u.zeilen, m = mische(z); u.zeilen = m.every((x, i) => x === z[i]) ? [...m].reverse() : m; } u.gemischt = true; break;
        case 'rechnen': u.varianten = fassungen(u).slice(0, pruefbar ? undefined : 1).map((f, n) => ({ t: f.t, ...(pruefbar ? { p: f.l.map((x, i) => zahlWorte(x, felderVon(u)[i].toleranz ?? .005).map(y => siegel(`${salz}v${n}f${i}`, y))) } : {}) })); u.text = ''; delete u.zahlen; delete u.dazu; delete u.wenn; delete u.loesung; u.felder = felderVon(u).map(({ loesung: _, ...f }) => f); delete u.einheit; delete u.toleranz; break;
        case 'punkte': u.art = u.gerade ? 'gerade' : 'punkte'; u.anzahl = u.gerade ? 2 : u.loesung?.length; zu(0, [punkteWort(u, u.gerade ? [`0|${u.gerade[1]}`, `1|${u.gerade[0] + u.gerade[1]}`] : (u.loesung ?? []).map(p => p.join('|')))]); delete u.gerade; delete u.loesung; break;
        case 'offen': delete u.muster; break;
      }
      if (pruefbar && (P.length || u.typ === 'rechnen')) { u.salz = salz; if (P.length) u.pruef = P; if (G.some(Boolean)) u.geheim = G; }
      return { ...t, u };
    })
  };
}
