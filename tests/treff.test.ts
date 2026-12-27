import { describe, expect, it } from 'vitest'; import { b64, PinSeite, Schluessel } from '../src/treff/krypto'; import { amServer, getippt, istServer, kurz, liesServer, serverName, vereine } from '../src/treff/adresse';
const hex = (b: Uint8Array) => Buffer.from(b).toString('hex'), voll = (x: number, n: number) => new Uint8Array(n).fill(x);
describe('Einwahl mit PIN', () => {
  // Feste Werte: Ändert sich hier etwas, verstehen sich alte und neue Seiten nicht mehr.
  it('rechnet immer gleich', async () => {
    const g = voll(1, 16), h = voll(2, 16), a = await PinSeite.neu('123456', 'RAUM', g, h, voll(3, 64)), b = await PinSeite.neu('123456', 'RAUM', g, h, voll(4, 64)), k = await a.geheimnis(b.y, a.y, b.y), l = await b.geheimnis(a.y, a.y, b.y);
    expect([hex(a.y), hex(b.y), hex(k.gast)]).toEqual(['74e383dd649a3d3c19bfa1d31be49898df34d6b6fa6fb8040d620ab335111641', 'bae1c8dd7528d96577165124429f0e46c829a1ff94f52a9a600adff197ccb511', '290f6cf71c8cb63db29cc0ad732c18de0ff93d4b5f6797df8af3afc4da75ca90']); expect(hex(l.umschlag)).toBe(hex(k.umschlag));
  });
  it('scheitert mit falscher PIN und mit dem Nullpunkt', async () => { const g = voll(1, 16), h = voll(2, 16), a = await PinSeite.neu('123456', 'R', g, h), b = await PinSeite.neu('123457', 'R', g, h); expect(hex((await a.geheimnis(b.y, a.y, b.y)).gast)).not.toBe(hex((await b.geheimnis(a.y, a.y, b.y)).gast)); await expect(a.geheimnis(voll(0, 32), a.y, b.y)).rejects.toThrow(); });
});
describe('Arbeitsstand', () => {
  it('verschlüsselt auch die Namen der Einträge', async () => { const s = await Schluessel.aus(voll(9, 32)), w = await s.packe('d:tagebuch.txt', 'b', new Uint8Array([0, 1, 0])), n = await s.name('d:tagebuch.txt'); expect(n).not.toContain('tagebuch'); expect(w).not.toContain('tagebuch'); expect(await s.packeAus(n, w)).toEqual({ k: 'd:tagebuch.txt', art: 'b', inhalt: new Uint8Array([0, 1, 0]) }); await expect(s.packeAus(await s.name('d:anderes'), w)).rejects.toThrow(); expect(b64(new Uint8Array(3))).toBe('AAAA'); });
});
describe('Adressen', () => {
  const f = 'A'.repeat(43), g = 'B'.repeat(43);
  it('liest beide Arten und lehnt Verdorbenes ab', () => { expect(liesServer(`h~10.1.2.3:8766,192.168.0.4:8766~${f}`)).toEqual({ art: 'netz', adressen: ['10.1.2.3:8766', '192.168.0.4:8766'], finger: f }); expect(liesServer('treff.schule.de')).toMatchObject({ art: 'internet', finger: '' }); expect(serverName('treff.schule.de')).toBe('treff.schule.de'); expect(serverName(`h~10.1.2.3~${f}`)).toBe(f); expect(istServer('h~10.1.2.3~')).toBe(false);
    for (const t of ['', 'h', `h~boese.example~${f}`, `h~10.1.2.3\r\na=x~${f}`, `h~10.1.2.3~${f}~x`, 'boese.example/x', 'a b.de', 'x~a.de', 'a.de#x', 'nutzer@a.de']) expect(liesServer(t), t).toBeNull(); });
  it('versteht Getipptes', () => { expect(getippt(' 10.1.2.3 ')).toBe('h~10.1.2.3:8766~'); expect(getippt('https://Treff.Schule.de/7b')).toBe('treff.schule.de'); expect(getippt('localhost:8099')).toBe('localhost:8099'); for (const t of ['', 'hallo', 'a@b.de', 'javascript:alert(1)']) expect(getippt(t), t).toBeNull(); expect(kurz(`h~10.1.2.3:8766~${f}`)).toBe('10.1.2.3'); });
  it('sagt, ob eine Gruppe sich am ausgewählten Server trifft', () => { const w = [{ server: 'a.de', an: true }, { server: `h~10.1.2.3:8766~${f}`, an: false }]; expect(amServer(w, 'a.de')).toBe('da'); expect(amServer(w, `h~10.9.9.9:8766~${f}`)).toBe('zu'); expect(amServer(w, `h~10.1.2.3:8766~${g}`)).toBe('fehlt'); expect(amServer(w, undefined)).toBe(''); });
  it('führt Adressen desselben Servers zusammen', () => { expect(vereine([`h~10.1.2.3:8766~${f}`, 'a.de'], [`h~10.1.2.4:8766~${f}`, `h~10.1.2.3:8766~${g}`, 'a.de', 'boese/x'])).toEqual([`h~10.1.2.3:8766,10.1.2.4:8766~${f}`, 'a.de', `h~10.1.2.3:8766~${g}`]); });
});
