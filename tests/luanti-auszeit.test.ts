import { readFileSync } from 'node:fs'; import { describe, expect, it } from 'vitest'; import { liesHeft } from '../src/ueben/ziehen'; import { musterantwort, validiere } from '../src/ueben/pruefer'; import { aufgabe, auszeitAus, type Bericht, berichtAus, HOECHST, rechne, THEMEN, type Auszeit, type Thema } from '../src/luanti/auszeit';
const H = liesHeft(readFileSync('training/zusammenleben.yaml', 'utf8')), z = (x: Partial<Auszeit> = {}) => auszeitAus({ nr: 'abcd1234', grund: 'Haus zerstört', themen: Object.keys(THEMEN), stufe: 2, zahl: 8, selbst: true, seit: 1, ...x })!;
describe('Übungen zum Zusammenleben', () => {
  it('haben für jedes Thema und jede Stufe genug', () => { expect(Object.keys(H).sort()).toEqual(Object.keys(THEMEN).sort()); for (const [t, l] of Object.entries(H)) for (const s of [1, 2, 3]) expect(l.filter(v => v.s === s || v.s === s - 1).length, t + s).toBeGreaterThanOrEqual(2); });
  it.each(Object.entries(H).flatMap(([t, l]) => l.map(v => [`${t}: ${v.t}`, v] as const)))('%s', (_n, v) => { expect(validiere(v, Math.random, 200).fehler).toEqual([]); });
});
it('zerteilen keine Antwort am Komma', () => { for (const l of Object.values(H)) for (const v of l) { for (const f of v.fragen ?? []) expect(f, String(f[0])).toHaveLength(5); for (const f of v.paare ?? []) expect(f, String(f[0])).toHaveLength(2); for (const x of [...(v.fragen ?? []).flatMap(f => f.slice(1, 4)), ...(v.reihen ?? []).flatMap(r => r.slice(1))]) expect(String(x), 'beginnt klein').toMatch(/^[„A-ZÄÖÜ]/); } });
describe('Auszeit', () => {
  it('zieht überall dieselben Aufgaben, für jede Auszeit andere', () => { const a = [...Array(24).keys()].map(i => JSON.stringify(aufgabe(H, z(), i).u)), b = [...Array(24).keys()].map(i => JSON.stringify(aufgabe(H, z(), i).u)), c = [...Array(24).keys()].map(i => JSON.stringify(aufgabe(H, z({ nr: 'wxyz9876' }), i).u)); expect(a).toEqual(b); expect(a).not.toEqual(c); expect(new Set(a).size).toBeGreaterThan(20); });
  it('rechnet die Antworten selbst nach', () => {
    const gut = (n: number) => [...Array(n).keys()].map(i => musterantwort(aufgabe(H, z(), i).u)), b = (antworten: Bericht['antworten']): Bericht => ({ nr: 'abcd1234', antworten, passiert: '', gut: '', fertig: true });
    expect(rechne(H, z(), b(gut(7))).geschafft).toBe(false); expect(rechne(H, z(), b(gut(8))).geschafft).toBe(true); expect(rechne(H, z(), b(Array(HOECHST).fill(null))).geschafft).toBe(false);
    const schlecht = gut(12); schlecht[0] = schlecht[1] = schlecht[2] = null; expect(rechne(H, z(), b(schlecht)).geschafft).toBe(true); schlecht[10] = schlecht[11] = null; expect(rechne(H, z(), b(schlecht)).geschafft).toBe(false);
  });
  it('macht aus Unsinn etwas Gültiges', () => { expect(auszeitAus(null)).toBeNull(); expect(auszeitAus({ nr: '../x' })).toBeNull(); const x = auszeitAus({ nr: 'abcd', themen: ['toString', 'netz'], stufe: 9, zahl: 1e9 })!; expect(x.themen).toEqual(['netz' as Thema]); expect(x.stufe).toBe(1); expect(x.zahl).toBe(20); expect(berichtAus({ nr: 'alt', antworten: [1], fertig: true }, 'neu').fertig).toBe(false); });
});
