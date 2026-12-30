// @vitest-environment jsdom
import { afterEach, describe, expect, it, vi } from 'vitest'; import { brauchtErlaubnis, netzweg, zustand } from '../src/notizbuch/bruecke'; import { hostStand } from '../src/treff/verwaltung';
const sagt = (status: number, t: string) => vi.stubGlobal('fetch', async () => new Response(t, { status }));
describe('Webseite im Programm erlauben', () => {
  afterEach(() => { vi.unstubAllGlobals(); netzweg.erlaubnis = ''; });
  it('unterscheidet „läuft nicht“ von „kennt diese Webseite noch nicht“', async () => {
    vi.stubGlobal('fetch', async () => { throw new TypeError('nichts da'); }); expect(await zustand()).toBeNull(); expect(netzweg.erlaubnis).toBe('');
    sagt(428, 'Bestätige sie im Fenster'); expect(await hostStand()).toBeNull(); expect(netzweg.erlaubnis).toBe('Bestätige sie im Fenster'); const t = brauchtErlaubnis().textContent!; expect(t).toContain('Bestätige sie im Fenster'); expect(t).toContain(location.origin);
    sagt(200, '{"name":"blattwerk-treffpunkt"}'); expect((await hostStand())?.name).toBe('blattwerk-treffpunkt'); expect(netzweg.erlaubnis).toBe('');
  });
});
