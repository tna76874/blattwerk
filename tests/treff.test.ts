import { describe, expect, it } from 'vitest'; import { ausPasswort, ausRettung, b64, neuerBund, neuerRettungscode, packe, packeAus, PinSeite, Schluessel } from '../src/treff/krypto'; import { liesAdresse, liesEinladung, schreibeEinladung } from '../src/treff/leitung';
const hex = (b: Uint8Array) => Buffer.from(b).toString('hex'), voll = (x: number, n: number) => new Uint8Array(n).fill(x);
describe('Einwahl mit PIN', () => {
  // Dieselben Werte rechnet blattwerk-treffpunkt/kern/kern_test.go (TestPinPruefwerte).
  it('rechnet wie der Treffpunkt', async () => {
    const g = voll(1, 16), h = voll(2, 16), a = await PinSeite.neu('123456', 'RAUM', g, h, voll(3, 64)), b = await PinSeite.neu('123456', 'RAUM', g, h, voll(4, 64)), k = await a.geheimnis(b.y, a.y, b.y), l = await b.geheimnis(a.y, a.y, b.y);
    expect([hex(a.y), hex(b.y), hex(k.gast)]).toEqual(['74e383dd649a3d3c19bfa1d31be49898df34d6b6fa6fb8040d620ab335111641', 'bae1c8dd7528d96577165124429f0e46c829a1ff94f52a9a600adff197ccb511', '290f6cf71c8cb63db29cc0ad732c18de0ff93d4b5f6797df8af3afc4da75ca90']); expect(hex(l.umschlag)).toBe(hex(k.umschlag));
  });
  it('scheitert mit falscher PIN und mit dem Nullpunkt', async () => { const g = voll(1, 16), h = voll(2, 16), a = await PinSeite.neu('123456', 'R', g, h), b = await PinSeite.neu('123457', 'R', g, h); expect(hex((await a.geheimnis(b.y, a.y, b.y)).gast)).not.toBe(hex((await b.geheimnis(a.y, a.y, b.y)).gast)); await expect(a.geheimnis(voll(0, 32), a.y, b.y)).rejects.toThrow(); });
});
describe('Konto', () => {
  it('öffnet das Bündel nur mit Passwort oder Rettungscode', async () => {
    const b = await neuerBund(), p = await ausPasswort('richtig', 'R', 'ada', 1000), f = await ausPasswort('falsch', 'R', 'ada', 1000), z = await packe(b, p.riegel); expect(await packeAus(z, p.riegel)).toEqual(b); await expect(packeAus(z, f.riegel)).rejects.toThrow(); expect(p.nachweis).not.toBe(f.nachweis); expect((await ausPasswort('richtig', 'R', 'ben', 1000)).nachweis).not.toBe(p.nachweis);
    const c = neuerRettungscode(); expect(c).toMatch(/^([A-Z3-9]{4}-){4}[A-Z3-9]{4}$/); const r = await ausRettung(c, 'R', 'ada'), y = await packe(b, r.riegel); expect(await packeAus(y, (await ausRettung(c.toLowerCase().replace(/-/g, ' '), 'R', 'ada')).riegel)).toEqual(b);
  });
  it('Nachrichten liest nur, wer gemeint ist', async () => {
    const [ba, bb, bc] = await Promise.all([neuerBund(), neuerBund(), neuerBund()]), [a, b, c] = await Promise.all([ba, bb, bc].map(x => Schluessel.aus(x))), t = await a.schreibe(b.pub, 'ada>ben>chat', 'Hallo ß'); expect(await b.lies(a.pub, 'ada>ben>chat', t)).toBe('Hallo ß'); await expect(c.lies(a.pub, 'ada>ben>chat', t)).rejects.toThrow(); await expect(b.lies(a.pub, 'cem>ben>chat', t)).rejects.toThrow(); expect(await a.pruefzeichen(b.pub)).toBe(await b.pruefzeichen(a.pub));
  });
  it('verschlüsselt auch die Namen der Einträge', async () => { const s = await Schluessel.aus(await neuerBund()), w = await s.packe('d:tagebuch.txt', 'b', new Uint8Array([0, 1, 0])), n = await s.name('d:tagebuch.txt'); expect(n).not.toContain('tagebuch'); expect(w).not.toContain('tagebuch'); expect(await s.packeAus(n, w)).toEqual({ k: 'd:tagebuch.txt', art: 'b', inhalt: new Uint8Array([0, 1, 0]) }); await expect(s.packeAus(await s.name('d:anderes'), w)).rejects.toThrow(); expect(b64(new Uint8Array(3))).toBe('AAAA'); });
});
describe('Einladungen', () => {
  const f = 'A'.repeat(43), g = 'b'.repeat(24);
  it('hin und zurück', () => { for (const z of [{ art: 'host' as const, adressen: ['10.1.2.3:8766', '192.168.0.4:8766'], finger: f }, { art: 'server' as const, adressen: ['treff.schule.de'], finger: '' }]) expect(liesEinladung(schreibeEinladung(z, g))).toEqual({ ziel: z, link: g }); });
  it('lehnt Verdorbenes ab', () => { for (const t of ['', 'h', `h~10.1.2.3~${f}`, `h~boese.example~${f}~${g}`, `h~10.1.2.3\r\na=x~${f}~${g}`, `s~boese.example/x~${g}`, `s~a b.de~${g}`, `x~a.de~${g}`]) expect(liesEinladung(t), t).toBeNull(); });
  it('versteht Getipptes', () => { expect(liesAdresse(' 10.1.2.3 ')?.ziel.adressen).toEqual(['10.1.2.3:8766']); expect(liesAdresse('https://Treff.Schule.de/7b')).toMatchObject({ raum: '7b', ziel: { art: 'server', adressen: ['treff.schule.de'] } }); expect(liesAdresse(`https://s.hilberg.eu/#/t/s~treff.schule.de~${g}`)).toMatchObject({ link: g }); expect(liesAdresse('quatsch')).toBeNull(); expect(liesAdresse('treff.schule.de/%')?.raum).toBe('%'); });
});
