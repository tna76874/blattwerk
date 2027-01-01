import { describe, expect, it } from 'vitest'; import { existsSync, readdirSync, readFileSync } from 'node:fs'; import { liesNummer } from '../src/faecher'; import { dauer } from '../src/medien/erklaervideos';
const O = 'werkzeuge/erklaervideos', quellen = readdirSync(O).filter(f => /^[a-z]+\d*_\d+_\d+\w*\.py$/.test(f)), codes = JSON.parse(readFileSync('public/medien/codes.json', 'utf8')) as Record<string, { a: string; z: string; t: string }>;
describe('Erklärvideos', () => {
  it.each(quellen)('%s: Nummer, Titel und Mediencode passen zum Verzeichnis', f => { const s = readFileSync(`${O}/${f}`, 'utf8'), [, n, t] = s.match(/nummer, titel = "(.*?)", "(.*?)"/)!, [, k, c] = s.match(/kurz, code = "(.*?)", "(.*?)"/)!;
    expect(liesNummer(n)).toBeTruthy(); expect(k).toBeTruthy(); expect(codes[c]).toEqual({ a: 'e', z: n, t }); expect(s).toContain(`class ${f.replace('.py', '').toUpperCase()}(`); });
  it('jeder Code eines Erklärvideos hat ein Video', () => { const da = quellen.map(f => readFileSync(`${O}/${f}`, 'utf8')).join(); for (const [c, x] of Object.entries(codes)) if (x.a === 'e') expect(da, x.z).toContain(`"${c}"`); });
  it('jedes Video liegt fertig im Repo, mit Untertiteln und Titelbild', () => { const l = JSON.parse(readFileSync('public/erklaervideos/liste.json', 'utf8')) as { n: string; d: string; t: string; c: string; s: number }[]; expect(l.map(v => v.d.toLowerCase() + '.py').sort()).toEqual([...quellen].sort());
    for (const v of l) { expect(codes[v.c]).toEqual({ a: 'e', z: v.n, t: v.t }); expect(v.s).toBeGreaterThan(20); for (const e of ['mp4', 'vtt', 'jpg']) expect(existsSync(`public/erklaervideos/${v.d}.${e}`), `${v.d}.${e}`).toBe(true); expect(readFileSync(`public/erklaervideos/${v.d}.vtt`, 'utf8')).toMatch(/^WEBVTT/); } });
  it('Dauer', () => { expect(dauer(113)).toBe('1:53 min'); expect(dauer(60)).toBe('1:00 min'); });
});
