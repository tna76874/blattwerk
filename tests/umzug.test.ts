// @vitest-environment jsdom
import { beforeEach, describe, expect, it, vi } from 'vitest'; import { Blob as EchterBlob } from 'node:buffer'; import type { Kanal } from '../src/treff/leitung'; import { ablage, alsBytes, alsText } from '../src/notizbuch/ablage';
import { adresse, alsLink, ausLink, biete, drueck, gehtMit, hole, inhalt, liesAdresse, liesCode, liesPaket, neuesGeheimnis, packeStand, type Paket, raeumeHier, seiteOk, uebernimm, vereineWert } from '../src/treff/umzug';
/** Server mit denselben Regeln wie blattwerk-treffpunkt/gruppen/umzug.go. Er merkt sich alles, was er sieht. */
class Server {
  gesehen: string[] = []; private tuer: { alt: Kanal; neu: Kanal | null } | null = null; veraendere: ((d: string) => string) | null = null;
  oeffne = async (): Promise<Kanal> => {
    const frueh: string[] = []; let hoert: ((t: string) => void) | null = null, ende = () => {}, aus = false; const gib = (k: Kanal, x: object) => queueMicrotask(() => (k as unknown as { gib(t: string): void }).gib(JSON.stringify(x)));
    const k = { gib: (t: string) => { if (hoert) hoert(t); else frueh.push(t); }, stau: () => 0, get nimm() { return hoert!; }, set nimm(f) { hoert = f; frueh.splice(0).forEach(f); }, get ende() { return ende; }, set ende(f) { ende = f; if (aus) f(); },
      zu: () => { if (aus) return; aus = true; const t = this.tuer; if (t?.alt === k) { this.tuer = null; if (t.neu) gib(t.neu, { t: 'umzug', was: 'weg' }); } else if (t?.neu === k) { t.neu = null; gib(t.alt, { t: 'umzug', was: 'weg' }); } queueMicrotask(() => ende()); },
      schreib: async (roh: string) => { this.gesehen.push(roh); const m = JSON.parse(roh) as { was: string; id: string; d: string }, t = this.tuer;
        if (m.was === 'auf') { this.tuer = { alt: k, neu: null }; gib(k, { t: 'umzug', was: 'tuer', id: 'ACDE' }); } else if (m.was === 'an') { if (!t || t.neu || m.id !== 'ACDE') { gib(k, { t: 'nein', f: 'Diesen Code gibt es nicht mehr' }); return; } t.neu = k; gib(t.alt, { t: 'umzug', was: 'da' }); gib(k, { t: 'umzug', was: 'da' }); }
        else if (m.was === 'raus') { const n = t!.neu; t!.neu = null; if (n) gib(n, { t: 'nein', f: 'abgelehnt' }); } else if (m.was === 'p') { const x = t?.alt === k ? t.neu : t?.alt; if (x) gib(x, { t: 'umzug', was: 'p', d: this.veraendere ? this.veraendere(m.d) : m.d }); } } } as Kanal & { gib(t: string): void };
    k.gib(JSON.stringify({ t: 'frage', nonce: 'x' })); return k;
  };
}
const P = (x: Partial<Paket> = {}): Paket => ({ v: 1, seite: '#/M7-2.3', werte: [['l:mathe:7:2.3:0', '{"a":"GEHEIMNIS","ok":true}']], dateien: [], ...x });
beforeEach(async () => { vi.stubGlobal('Blob', EchterBlob); /* jsdom kennt Blob.stream nicht */ localStorage.clear(); await ablage().wechsle(false); });
describe('Umzug über den Treffpunkt', () => {
  it('bringt alles an, zeigt überall dieselbe Zahl, und der Server liest nichts mit', async () => {
    const s = new Server(), a = await biete('x', s.oeffne), c = liesCode(a.code.toLowerCase().replace('-', ' '))!; expect(c.tuer).toBe('ACDE'); const [g, h] = await Promise.all([a.gast(), hole('x', c.tuer, c.geheim, s.oeffne)]); expect(g.zahl).toBe(h.zahl); expect(g.zahl).toMatch(/^\d\d$/);
    const gross = btoa(String.fromCharCode(...crypto.getRandomValues(new Uint8Array(60_000)))), viel = P({ dateien: Array.from({ length: 12 }, (_, i) => [`d${i}.bin`, gross]) }), [, p] = await Promise.all([g.schicke(viel), h.hole()]); expect(p).toEqual(viel); const f = g.fertig(); await h.fertig(); await f;
    const alles = s.gesehen.join('\n'); expect(alles).not.toContain('GEHEIMNIS'); expect(alles).not.toContain(a.lang); expect(alles).not.toContain(c.geheim); a.zu(); h.zu();
  });
  it('geht genauso mit dem langen Geheimnis aus dem QR-Code', async () => { const s = new Server(), a = await biete('x', s.oeffne), x = liesAdresse(adresse('treff.example.org', a.tuer, a.lang).slice('#/umzug/'.length))!; expect(x.server).toBe('treff.example.org'); const [g, h] = await Promise.all([a.gast(), hole('x', x.tuer, x.geheim, s.oeffne)]); expect(g.zahl).toBe(h.zahl); });
  it('weist falsche Codes ab, nach dreien ist Schluss', async () => { const s = new Server(), a = await biete('x', s.oeffne), g = a.gast(); g.catch(() => 0); for (let i = 0; i < 3; i++) await expect(hole('x', a.tuer, a.code.endsWith('AAAA') ? 'CCCC' : 'AAAA', s.oeffne)).rejects.toThrow(/stimmt nicht|weg|Verbindung|abgelehnt/); await expect(g).rejects.toThrow(/Dreimal/); });
  it('nach einem falschen Versuch gilt der richtige Code noch', async () => { const s = new Server(), a = await biete('x', s.oeffne), g = a.gast(), c = liesCode(a.code)!; await expect(hole('x', c.tuer, c.geheim === 'AAAA' ? 'CCCC' : 'AAAA', s.oeffne)).rejects.toThrow('Der Code stimmt nicht'); const h = await hole('x', c.tuer, c.geheim, s.oeffne); expect((await g).zahl).toBe(h.zahl); });
  it('Ablehnen verschickt nichts', async () => { const s = new Server(), a = await biete('x', s.oeffne), c = liesCode(a.code)!, [g, h] = await Promise.all([a.gast(), hole('x', c.tuer, c.geheim, s.oeffne)]), p = h.hole(); p.catch(() => 0); await g.ablehnen(); await expect(p).rejects.toThrow('abgelehnt'); });
  it('ein Server, der etwas verändert, fällt auf', async () => { const s = new Server(), a = await biete('x', s.oeffne), c = liesCode(a.code)!, [g, h] = await Promise.all([a.gast(), hole('x', c.tuer, c.geheim, s.oeffne)]); s.veraendere = d => { const x = JSON.parse(d) as { z?: string }; if (x.z) x.z = (x.z[20] === 'A' ? x.z.slice(0, 20) + 'B' : x.z.slice(0, 20) + 'A') + x.z.slice(21); return JSON.stringify(x); }; g.schicke(P()).catch(() => 0); await expect(h.hole()).rejects.toThrow(); });
});
describe('Codes', () => {
  it('liest nur gültige', () => { for (let i = 0; i < 50; i++) expect(liesCode('ACDE' + neuesGeheimnis())).toBeTruthy(); for (const t of ['', 'ACDE', 'ACDE-FGH0', 'ACDE-FGHJK', 'BBBB-BBBB']) expect(liesCode(t), t).toBeNull(); for (const t of ['', 'boese.example/x/ACDE.' + 'a'.repeat(22), 'a.de/ACDE.kurz', 'javascript:1/ACDE.' + 'a'.repeat(22)]) expect(liesAdresse(t), t).toBeNull(); expect(liesAdresse(`h~10.1.2.3:8766~${'A'.repeat(43)}/ACDE.${'a'.repeat(22)}`)).toBeTruthy(); });
});
describe('Was mitgeht', () => {
  it('nur der eigene Lernstand', async () => {
    for (const k of ['l:mathe:7:2.3:0', 'ueb:x', 'los', 'los-physik-test-0', 'los-verlauf', 'notizbuch', 'frei:turtle', 'zuletzt', 'vorwissen']) expect(gehtMit(k), k).toBe(true); for (const k of ['klassenbild', 'klassenbild-mathe', 'fachbericht-mathe', 'material', 'offen', 'test:abc', 'test:abc:1', 'treffserver', 'treffleiten', 'treff:z', 'medien-ok', 'nb:terminal']) expect(gehtMit(k), k).toBe(false);
    localStorage.setItem('iw:l:a:1', '{"ok":true}'); localStorage.setItem('iw:klassenbild', '["x"]'); localStorage.setItem('fremd', '1'); expect((await packeStand('#/M7-2.3')).werte).toEqual([['l:a:1', '{"ok":true}']]);
  });
  it('lässt sich nichts unterschieben', () => {
    const p = liesPaket(JSON.stringify({ v: 1, seite: 'javascript:alert(1)', werte: [['klassenbild', '[]'], ['l:x', 'kein json'], ['l:y', '1'], ['l:z', 5]], dateien: [['../weg', 'AA=='], ['/etc/x', 'AA=='], ['gut.py', 'AA==']] })); expect(p.seite).toBe('#/'); expect(p.werte).toEqual([['l:y', '1']]); expect(p.dateien).toEqual([['gut.py', 'AA==']]); expect(() => liesPaket('{"v":2}')).toThrow(); for (const s of ['#/t/g~x', '#/m/abc', '#/umzug/x', 'https://x', '#/x y']) expect(seiteOk(s), s).toBe('#/'); expect(seiteOk('#/ueben/M7-2.3')).toBe('#/ueben/M7-2.3');
  });
  it('führt zusammen, ohne etwas zu verlieren', async () => {
    expect(vereineWert('l:a', '{"ok":true}', '{"ok":false}')).toBe('{"ok":true}'); expect(vereineWert('l:a', '{"ok":false}', '{"ok":true}')).toBe('{"ok":true}'); expect(JSON.parse(vereineWert('ueb:a', '{"1":5}', '{"1":2,"2":3}'))).toEqual({ 1: 5, 2: 3 }); expect(vereineWert('los-physik', '{"n":9}', '{"n":4}')).toBe('{"n":9}'); expect(vereineWert('tempo', '1', '2')).toBe('2');
    ablage().schreibe('a.py', 'hier'); await uebernimm(P({ dateien: [['a.py', btoa('neu')], ['b.py', btoa('b')]] })); const t = (n: string) => alsText(ablage().dateien.get(n)!); expect(t('a.py')).toBe('neu'); expect(t('a (vorher).py')).toBe('hier'); expect(t('b.py')).toBe('b'); expect(localStorage.getItem('iw:l:mathe:7:2.3:0')).toContain('GEHEIMNIS');
    await raeumeHier(); expect(Object.keys(localStorage)).toEqual([]); expect(ablage().dateien.size).toBe(0);
  });
  it('sagt in Worten, was kommt', () => expect(inhalt(P({ werte: [['l:a', '{"ok":true}'], ['l:b', '{"ok":false}'], ['ueb:x', '{"1":2,"2":1}'], ['los-verlauf', '{"n":7}'], ['los-physik', '{"n":7}']], dateien: [['o/', ''], ['o/a.py', 'AA==']] }))).toEqual(['1 gelöste Aufgabe', '3 richtige Antworten unter „Mehr üben“', '7 Antworten aus „Wo stehe ich?“', '1 Datei']));
  it('ohne Server passt Kleines in den Code, Großes nicht', async () => { const t = await alsLink(P()); expect(t.length).toBeGreaterThan(10); expect(await ausLink(t)).toEqual(P()); const r = btoa(String.fromCharCode(...crypto.getRandomValues(new Uint8Array(5000)))); expect(await alsLink(P({ dateien: [['x', r]] }))).toBe(''); expect((await drueck(P())).length).toBeLessThan(200); void alsBytes; });
});
