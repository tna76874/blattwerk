/** Liest eine Klassenliste: ein Name je Zeile, „Vorname Nachname“ oder „Nachname, Vorname“, auch als Tabelle (CSV) aus der Schulverwaltung. */
import type { Mensch } from './gruppe'; import { neueKennung } from './schluessel';
const KOPF = { nach: /^(nach|familien)name$/i, vor: /^(vor|ruf)name(n)?$/i, ganz: /^(name|sch[üu]ler(in)?|person)$/i }, sauber = (t: string) => t.replace(/^\uFEFF/, '').trim().replace(/^"(.*)"$/, '$1').replace(/\s+/g, ' ').trim();
export function liesListe(t: string): string[] {
  const z = t.replace(/^\uFEFF/, '').split(/\r?\n/).filter(x => x.trim()); if (!z.length) return []; const trenner = [';', '\t', ','].find(c => z[0].includes(c)) ?? '', k = trenner ? z[0].split(trenner).map(sauber) : [sauber(z[0])], nach = k.findIndex(x => KOPF.nach.test(x)), vor = k.findIndex(x => KOPF.vor.test(x)), ganz = k.findIndex(x => KOPF.ganz.test(x));
  const dreh = (x: string) => { const m = x.match(/^([^,]+), *([^,]+)$/); return sauber(m ? `${m[2]} ${m[1]}` : x); }; let l: string[]; if (vor >= 0 && nach >= 0) l = z.slice(1).map(x => { const s = x.split(trenner).map(sauber); return sauber(`${s[vor] ?? ''} ${s[nach] ?? ''}`); }); else if (ganz >= 0) l = z.slice(1).map(x => dreh(trenner && trenner !== ',' ? sauber(x.split(trenner)[ganz] ?? '') : sauber(x)));
  else l = z.map(x => { const s = trenner && trenner !== ',' ? x.split(trenner).map(sauber).filter(Boolean) : [x]; return s.length > 1 ? sauber(`${s[1]} ${s[0]}`) : dreh(sauber(x)); }); return l.map(x => x.slice(0, 60)).filter(Boolean).slice(0, 200);
}
const klein = (t: string) => t.toLowerCase().replace(/ä/g, 'ae').replace(/ö/g, 'oe').replace(/ü/g, 'ue').replace(/ß/g, 'ss').normalize('NFD').replace(/[^a-z0-9]/g, '');
/** Kurze Namen, wie sie auch Geräte haben: anna, bei zweien anna-m und anna-s. */
export function kurznamen(echt: string[], vergeben: string[] = []): string[] {
  const da = new Set(['lehrkraft', 'treffpunkt', 'alle', 'leitung', ...vergeben]), teile = echt.map(n => { const w = n.split(' '); return { v: klein(w[0]).slice(0, 10) || 'gast', n: klein(w.length > 1 ? w[w.length - 1] : '') }; }), zahl = new Map<string, number>(); teile.forEach(t => zahl.set(t.v, (zahl.get(t.v) ?? 0) + 1));
  return teile.map(({ v, n }) => { if (/^\d/.test(v)) v = 'g' + v; const l = [...(zahl.get(v) === 1 ? [v] : []), ...(n ? [1, 2, 3].map(i => `${v}-${n.slice(0, i)}`) : [])]; for (let i = 2; i < 500; i++) l.push(`${v}${i}`); const x = l.find(y => !da.has(y))!; da.add(x); return x; });
}
export function menschenAus(echt: string[], vergeben: string[] = []): Mensch[] { const k = kurznamen(echt, vergeben); return echt.map((e, i) => { const id = neueKennung(); return { id, name: k[i], echt: e, person: id }; }); }
