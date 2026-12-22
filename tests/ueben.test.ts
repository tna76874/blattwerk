import { describe, expect, it } from 'vitest'; import { readdirSync, readFileSync } from 'node:fs'; import { liesHeft, ziehe } from '../src/ueben/ziehen'; import { wuerfel } from '../src/uebungen/siegel'; import { erwarteteAusgabe, pruefe } from '../src/uebungen/pruefen'; import { fassungen } from '../src/uebungen/rechnen'; import type { Antwort, Uebung } from '../src/uebungen/typen';
const richtig = (u: Uebung): Antwort => { switch (u.typ) { case 'rechnen': return ['0', ...fassungen(u)[0].l.map(x => String(Math.round(x * 1e6) / 1e6).replace('.', ','))]; case 'auswahl': return [u.richtig as number]; case 'wahrfalsch': return u.aussagen.map(a => a.w!); case 'zuordnen': return u.paare.map(p => p[1]); case 'reihenfolge': return u.zeilen; case 'eingabe': return String([u.loesung].flat()[0]); case 'ausgabe': return erwarteteAusgabe(u.code); case 'programm': return u.loesung!; default: throw new Error('Typ ' + u.typ); } };
const hefte = readdirSync('training', { recursive: true }).map(String).filter(f => f.endsWith('.yaml'));
describe.each(hefte)('Mehr üben %s', f => {
  const heft = liesHeft(readFileSync('training/' + f, 'utf8')), [fach, k] = f.replace('.yaml', '').split('/'), da = readdirSync(`katalog/${fach}/${k}`).map(x => x.replace('.md', ''));
  it('gibt es zu jeder Lektion', () => { expect(Object.keys(heft).sort()).toEqual(da.sort()); });
  it.each(Object.entries(heft))('%s', (_nr, V) => {
    for (const s of [1, 2, 3]) expect(V.filter(v => v.s === s).length, `Stufe ${s}`).toBeGreaterThanOrEqual(2);
    for (const v of V) { const z = wuerfel(v.t); for (let i = 0; i < 30; i++) {
      const { u, weg } = ziehe(v, z), wo = `${v.t}: ${JSON.stringify(u).slice(0, 700)}`, sicht = JSON.stringify([u.typ === 'rechnen' ? fassungen(u)[0].t : u.text, u.hilfe, weg, (u as { optionen?: string[] }).optionen]);
      expect(sicht, wo).not.toMatch(/NaN|undefined|Infinity|\{=|\{\w+:[+kbzx]\}/); expect(sicht.replace(/\$[^$]*\$/g, ''), wo).not.toMatch(/\{\w*\}/);
      const e = pruefe(u, richtig(u)); expect(e.ok, wo + e.meldung).toBe(true);
      if (u.typ === 'auswahl') expect(u.optionen.length, wo).toBeGreaterThanOrEqual(2);
      if (u.typ === 'rechnen' && !v.toleranz) for (const x of fassungen(u)[0].l) expect(Math.abs(x * 1000 - Math.round(x * 1000)) < 1e-6 || /[Rr]unde/.test(JSON.stringify([u.text, u.felder])), `${wo} → ${x} braucht „Runde“`).toBe(true);
    } }
  });
});
