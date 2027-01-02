import { describe, expect, it } from 'vitest'; import { existsSync, readdirSync, readFileSync } from 'node:fs'; import { join } from 'node:path';
import { FREI, LABORE, LABORWORTE } from '../src/labor/liste';
import { AUFBAUTEN, OPTIK, SCHALTUNGEN } from '../src/labor/simulatoren';
const O = 'public/simulatoren', lies = (f: string) => readFileSync(join(O, f), 'utf8');
describe('Ohne Code zu finden', () => {
  it('beide Simulatoren stehen vorn und haben Suchwörter', () => { expect(FREI.map(x => x[0])).toEqual(Object.keys(AUFBAUTEN)); for (const [n] of FREI) { expect(LABORE.some(l => l[0] === n), n).toBe(true); expect(LABORWORTE[n]).toBeTruthy(); } expect(LABORWORTE.schaltung).toContain('falstad'); expect(LABORWORTE.optik).toContain('ray optics'); });
});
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
  it('der KI-Assistent der Optik ist wirklich draußen', () => { const alle = readdirSync(join(O, 'optik'), { recursive: true }).map(String).filter(f => /\.(js|html)$/.test(f)); expect(alle.length).toBeGreaterThan(1); for (const f of alle) expect(/puter\.com/.test(lies('optik/' + f)), f).toBe(false); });
  it('alle deutschen Texte der Optik sind da, keiner ist veraltet', () => {
    const Q = 'werkzeuge/simulatoren/', json = (f: string) => JSON.parse(readFileSync(Q + f, 'utf8')), flach = (x: object, v = ''): [string, string][] => Object.entries(x).flatMap(([k, w]) => typeof w === 'object' && w ? flach(w, v + k + '.') : [[v + k, String(w)] as [string, string]]), eigene = json('optik/de.json') as Record<string, Record<string, string>>;
    const platz = (t: string) => [...new Set(t.match(/\{\{.*?\}\}/g) ?? [])].sort();
    const ohne = /^sidebar\.(ai\.|usingAI)|^simulationEngineModal\.configuration\.|BaseGrinGlass|epsInfo|TextLabel\.fonts/;      // gibt es hier nicht oder bleibt bewusst englisch
    for (const d of ['simulator', 'main']) { const en = new Map(flach(json(`ray-optics/locales/en/${d}.json`))), de = new Map([...flach(json(`ray-optics/locales/de/${d}.json`)), ...Object.entries(eigene[d])]); for (const [k, t] of Object.entries(eigene[d])) { expect(en.has(k), `veraltet: ${k}`).toBe(true); expect(platz(t), k).toEqual(platz(en.get(k)!)); } for (const k of en.keys()) if (!ohne.test(k) && (d === 'simulator' || k.startsWith('tools.'))) expect(de.has(k), `fehlt: ${k}`).toBe(true); }
  });
  it('die Lampe ist ein Kreis mit Kreuz', () => { const d = readdirSync(join(O, 'schaltung/circuitjs')).filter(f => /\.js$/.test(f)).map(f => lies('schaltung/circuitjs/' + f)).join(''); expect(d).toMatch(/rgb\(255,\$\{Math\.round\(255-55\*/); });
});
