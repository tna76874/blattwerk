import { beforeEach, describe, expect, it, vi } from 'vitest'; import { crc, packe, Vorrat, vorratGroesse } from '../src/treff/vorrat';
const b = (s: string) => new TextEncoder().encode(s), t = (d: Uint8Array) => new TextDecoder().decode(d), schluessel = (n: number) => new Uint8Array(32).fill(n);
let lager: Map<string, Response>;
beforeEach(() => {
  lager = new Map(); const c = { match: async (k: string | Request) => lager.get(typeof k === 'string' ? k : k.url)?.clone(), put: async (k: string, r: Response) => void lager.set(k, r), delete: async (k: string | Request) => lager.delete(typeof k === 'string' ? k : k.url), keys: async () => [...lager.keys()].map(url => ({ url })) };
  vi.stubGlobal('caches', { open: async () => c, has: async () => lager.size > 0, delete: async () => { lager.clear(); return true; } }); vi.stubGlobal('location', { href: 'https://blattwerk.example/#/fach/mathe' });
});
describe('Vorrat im Browser', () => {
  it('lädt jede Datei nur einmal, auch nach dem nächsten Anmelden', async () => {
    const lade = vi.fn(async () => b('%PDF-Lösung')), v = new Vorrat(schluessel(1)); expect((await Promise.all([v.nimm('a', lade), v.nimm('a', lade)])).map(t)).toEqual(['%PDF-Lösung', '%PDF-Lösung']); await v.nimm('a', lade);
    expect(t(await new Vorrat(schluessel(1)).nimm('a', lade))).toBe('%PDF-Lösung'); expect(lade).toHaveBeenCalledTimes(1); expect(await vorratGroesse()).toBeGreaterThan(12);
  });
  it('liegt verschlüsselt da und öffnet sich mit keinem anderen Schlüssel', async () => {
    await new Vorrat(schluessel(1)).nimm('a', async () => b('Lösung')); expect(t(new Uint8Array(await [...lager.values()][0].clone().arrayBuffer()))).not.toContain('Lösung');
    const neu = vi.fn(async () => b('neu geholt')); expect(t(await new Vorrat(schluessel(2)).nimm('a', neu))).toBe('neu geholt'); expect(neu).toHaveBeenCalledOnce();
  });
  it('räumt weg, was es nicht mehr gibt, und merkt sich keine Fehler', async () => {
    const v = new Vorrat(schluessel(1)); await v.nimm('a', async () => b('1')); await v.nimm('b', async () => b('2')); await v.raeume(new Set(['b'])); expect([...lager.keys()]).toEqual(['https://blattwerk.example/vorrat/b']);
    await expect(v.nimm('c', async () => { throw new Error('weg'); })).rejects.toThrow('weg'); expect(t(await v.nimm('c', async () => b('da')))).toBe('da');
  });
  it('geht auch ohne Speicher', async () => { vi.stubGlobal('caches', { open: async () => { throw new Error('privat'); } }); expect(t(await new Vorrat(schluessel(1)).nimm('a', async () => b('x')))).toBe('x'); });
  it('packt ein gültiges ZIP', () => { expect(crc(b('123456789'))).toBe(0xcbf43926); const z = packe([{ name: 'Ü/a.pdf', daten: b('AAA') }, { name: 'b.pdf', daten: b('') }]), v = new DataView(z.buffer); expect(v.getUint32(z.length - 22, true)).toBe(0x06054b50); expect(v.getUint32(v.getUint32(z.length - 6, true), true)).toBe(0x02014b50); });
});
