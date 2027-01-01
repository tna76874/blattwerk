import { describe, expect, it } from 'vitest'; import { existsSync, readdirSync, readFileSync } from 'node:fs'; import { join } from 'node:path';
import { AUFBAUTEN, OPTIK, SCHALTUNGEN } from '../src/labor/simulatoren';
const O = 'public/simulatoren', lies = (f: string) => readFileSync(join(O, f), 'utf8');
describe('Vorlagen', () => {
  it('jeder Aufbau hat genau ein Kürzel', () => { expect(Object.values(AUFBAUTEN.schaltung).sort()).toEqual(Object.keys(SCHALTUNGEN).sort()); expect(Object.values(AUFBAUTEN.optik).sort()).toEqual(Object.keys(OPTIK).sort()); });
  it('jeder Mediencode zu einem Labor findet seinen Aufbau', () => { const c = JSON.parse(readFileSync('public/medien/codes.json', 'utf8')) as Record<string, { a: string; z: string; t: string }>; for (const [k, x] of Object.entries(c)) if (x.a === 'l') { const [l, a] = x.z.split('/'); expect(AUFBAUTEN[l]?.[a], k).toBe(x.t); } });
  it.each(Object.entries(SCHALTUNGEN))('Schaltung %s liegt auf dem Raster, kein Ende hängt frei', (n, t) => {
    const e = new Map<string, number>(), setze = (x: number, y: number) => { expect([x % 16, y % 16]).toEqual([0, 0]); e.set(`${x}|${y}`, (e.get(`${x}|${y}`) ?? 0) + 1); };
    for (const z of t.trim().split('\n')) { if (/^[$o]/.test(z)) continue; const [a, x, y, x2, y2] = z.split(' '), p = [x, y, x2, y2].map(Number); setze(p[0], p[1]); if (a !== 'S') setze(p[2], p[3]); else { setze(p[2], p[3] - 16); setze(p[2], p[3] + 16); } }
    for (const [k, m] of e) expect(m, `${n}: ${k}`).toBeGreaterThan(1);
  });
  it.each(Object.entries(OPTIK))('Aufbau %s liegt in seiner Fläche', (_n, a) => { const geh = (x: unknown): void => { if (!x || typeof x !== 'object') return; const p = x as { x?: number; y?: number }; if (p.x !== undefined) { expect(p.x).toBeLessThanOrEqual(a.b); expect(p.y).toBeLessThanOrEqual(a.h); expect(Math.min(p.x, p.y!)).toBeGreaterThanOrEqual(0); } Object.values(x).forEach(geh); }; geh(a.objs); });
});
describe.skipIf(!existsSync(O))('Gebaute Simulatoren', () => {
  it.each(['schaltung/circuitjs.html', 'optik/simulator/index.html'])('%s lädt nichts von fremden Servern', f => { const t = lies(f); expect(t).toContain("default-src 'self'"); expect(t).not.toMatch(/<(script|link|img|iframe)[^>]*(src|href)="https?:/); expect(t).not.toMatch(/google-analytics|dropins\.js/); });
  it.each(['schaltung', 'optik'])('%s nennt Urheber, Lizenz und Quelltext', o => { const v = JSON.parse(lies(o + '/fassung.json')); for (const k of ['name', 'von', 'lizenz', 'quelle']) expect(v[k]).toBeTruthy(); expect(lies(o + '/LIZENZ.txt')).toMatch(/GENERAL PUBLIC LICENSE|Apache License/); });
  it('alle deutschen Texte der Optik sind da', () => { const welt: Record<string, Record<string, unknown>> = {}; for (const f of ['locales/en.js', 'de.js']) new Function('locales', lies('optik/simulator/' + f).replace(/^\uFEFF/, '').replace(/^if \(typeof locales.*$/m, ''))(welt); const eigene = lies('optik/simulator/de.js'); for (const k of Object.keys(welt.en)) expect(eigene, k).toContain(JSON.stringify(k) + ':'); });
  it('die Lampe ist ein Kreis mit Kreuz', () => { const d = readdirSync(join(O, 'schaltung/circuitjs')).filter(f => /\.js$/.test(f)).map(f => lies('schaltung/circuitjs/' + f)).join(''); expect(d).toMatch(/rgb\(255,\$\{Math\.round\(255-55\*/); });
});
