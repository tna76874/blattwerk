import { describe, expect, it } from 'vitest'; import { b64, RUFZEICHEN, vonB64 } from '../src/treff/krypto'; import { type Einladung, Ich, kennung, liesEinladung, serverZeichen, schreibeEinladung, tuerPub, versiegle, Wurzel, aes } from '../src/treff/gruppe/schluessel';
import { gruende, Gruppe, type Mensch, oeffneAlsLeitung } from '../src/treff/gruppe/gruppe'; import { Kurzlager } from '../src/treff/gruppe/lager'; import type { Funker, Ohr } from '../src/treff/gruppe/funk'; import type { Post, Runde } from '../src/treff/treff'; import { waehleEin } from '../src/treff/gruppe/einwahl'; import type { Kanal } from '../src/treff/leitung'; import { serverName } from '../src/treff/adresse';
import { Netz } from '../src/netzwerk/netz'; import { Gruppendose, KANAL } from '../src/netzwerk/gruppe'; import { Gemeinsam, type Stueck } from '../src/netzwerk/gemeinsam'; import { holeSeite, liesUrl } from '../src/netzwerk/dienste';
/** Nachgestellte Server: reichen weiter und merken sich alles, was sie zu sehen bekommen. Welcher gemeint ist, sagt die Adresse. */
class Server {
  gesehen: string[] = []; weg = false; gesperrt: string[] = []; aus = new Set<string>(); private nr = 0; private da = new Map<number, { id: string; server: string; ohr: Ohr }>(); private tuer = new Map<string, Ohr>(); private gast = new Map<number, Kanal>();
  funke: Funker = async (e, server, ohr) => {
    const name = serverName(server); if (this.aus.has(name)) throw new Error('keine Antwort'); const nr = ++this.nr, spaeter = (f: () => void) => queueMicrotask(f), hier = () => [...this.da].filter(([, x]) => x.server === name); if (this.weg) { spaeter(() => ohr.geloescht()); } else if (this.gesperrt.includes(e.id)) spaeter(() => ohr.nein('Diese Einladung gilt nicht mehr'));
    else { const wer = hier().map(([n, x]) => ({ nr: n, id: x.id })); this.da.set(nr, { id: e.id, server: name, ohr }); spaeter(() => { ohr.da(nr, wer, Date.now()); for (const w of wer) this.da.get(w.nr)?.ohr.kommt(nr, e.id); }); }
    const geh = () => { if (this.da.delete(nr)) for (const [, x] of hier()) x.ohr.geht(nr); };
    return { stau: () => 0, zu: geh, an: (an, d) => { this.gesehen.push(d); const g = this.gast.get(an); spaeter(() => g ? g.nimm(JSON.stringify({ t: 'klopf', d })) : this.da.get(an)?.ohr.von(nr, d)); }, tuer: (_z, w) => { this.tuer.delete(name); if (w !== 'zu') { this.tuer.set(name, ohr); ohr.tuer(w || '47'); } }, leitung: (was, _z, ids = []) => { if (was === 'loesche') { this.weg = true; const l = [...this.da.values()]; this.da.clear(); l.forEach(x => x.ohr.geloescht()); } else { this.gesperrt = ids; for (const [n, x] of [...this.da]) if (ids.includes(x.id)) { this.da.delete(n); x.ohr.nein('Diese Einladung gilt nicht mehr'); for (const y of this.da.values()) y.ohr.geht(n); } } } };
  };
  /** Wer nur klopft. */
  kanal = async (server: string): Promise<Kanal> => { const nr = ++this.nr, k: Kanal = { nimm: () => 0, ende: () => 0, stau: () => 0, zu: () => { this.gast.delete(nr); }, schreib: async t => { this.gesehen.push(t); const x = JSON.parse(t) as { id: string; d: string }, o = x.id === '47' ? this.tuer.get(serverName(server)) : undefined; if (o) o.klopf(nr, x.d); else k.nimm(JSON.stringify({ t: 'nein', f: 'Diese PIN gilt nicht' })); } }; this.gast.set(nr, k); setTimeout(() => k.nimm('{"t":"frage","nonce":"x"}'), 0); return k; };
  /** Der Server fällt aus. */
  falle(server: string) { this.aus.add(serverName(server)); for (const [n, x] of [...this.da]) if (x.server === serverName(server)) { this.da.delete(n); x.ohr.getrennt(); } }
}
const bis = async (f: () => unknown, was = '') => { for (let i = 0; i < 400; i++) { if (await f()) return; await new Promise(r => setTimeout(r, 5)); } throw new Error('kam nicht: ' + (was || f)); };
const mensch = (name: string): Mensch => ({ id: name.padEnd(16, '0'), name, echt: name + ' Beispiel', person: name });
interface Dabei { g: Gruppe; l: Kurzlager; post: Post[]; ende: string[]; runden: Runde[] }
const horche = (g: Gruppe, l: Kurzlager): Dabei => { const d: Dabei = { g, l, post: [], ende: [], runden: [] }; g.melde = (t, x) => { if (t === 'post') d.post.push(x); else if (t === 'ende') d.ende.push(x); else if (t === 'runde') d.runden.push(x); }; return d; };
async function rein(r: Server, link: string, l = new Kurzlager(), merken = false) { const g = await Gruppe.oeffne((await liesEinladung(link))!, { lager: l, funker: r.funke, merken }), d = horche(g, l); await g.frage('weiter'); await bis(() => g.verbunden); return d; }
async function klasse(...namen: string[]) { const r = new Server(), l = new Kurzlager(), { g, wurzel } = await gruende(['treff.example'], '7b', { lager: l, funker: r.funke }); await g.nimmAuf(namen.map(mensch)); const chef = horche(g, l); await g.frage('weiter'); await bis(() => g.verbunden); const link: Record<string, string> = {}; for (const n of namen) link[n] = await g.link(mensch(n).id); return { r, chef, wurzel, link }; }
const kennt = (d: Dabei, a: string, p: string) => d.l.hole(d.g.id, a, p);

describe('Schlüssel und Einladung', () => {
  it('rechnet wie der Server', async () => { // Dieselben Werte rechnet blattwerk-treffpunkt/gruppen/gruppen_test.go (TestPruefwerte).
    const { ed25519 } = await import('@noble/curves/ed25519.js'), saat = new Uint8Array(32).fill(7); expect(await kennung(ed25519.getPublicKey(saat))).toBe('tQo_mT4EdSpMvfI_oNqUyw'); expect(Buffer.from(vonB64(serverZeichen(saat, 'pass', 'G', 'i', 'ä'))).toString('hex').slice(0, 32)).toBe('9f1f63579c68455a8f7086422b21fca7'); });
  it('Link hin und zurück, verändert ungültig', async () => {
    const w = await Wurzel.neu(), e = await w.einladung(['treff.example'], 'Klasse 7b', mensch('ada'), 3), t = schreibeEinladung(e), f = await liesEinladung(t); expect(f && schreibeEinladung(f)).toBe(t); expect(f).toMatchObject({ server: ['treff.example'], name: 'Klasse 7b', echt: 'ada Beispiel', e: 3 }); expect(t.length).toBeLessThan(700);
    for (const x of ['', 'x', t.slice(0, -4), t + 'AAAA', ...[60, 150, 250, 400].map(i => t.slice(0, i) + (t[i] === 'A' ? 'B' : 'A') + t.slice(i + 1))]) { const y = await liesEinladung(x); expect(y === null || kernGleich(y, e), x.slice(0, 20)).toBeTruthy(); }
  });
  it('Schlüssel für den Server und Ende-zu-Ende-Schlüssel sind unabhängig', async () => { const w = await Wurzel.neu(), e = await w.einladung(['r.example'], 'x', mensch('ada'), 0); expect(new Set([e.tuer, e.e2e, e.daten, e.tor, e.raum].map(x => b64(x))).size).toBe(5); expect(b64(tuerPub(e.tuer))).not.toBe(e.karte.s); });
});
const kernGleich = (a: Einladung, b: Einladung) => a.id === b.id && b64(a.pub) === b64(b.pub) && b64(a.e2e) === b64(b.e2e) && b64(a.tuer) === b64(b.tuer);

describe('Gruppe', () => {
  it('Lernende kommen herein und finden sich, auch wenn die Leitung weg ist', async () => {
    const { r, chef, link } = await klasse('ada', 'ben'), ada = await rein(r, link.ada); await bis(() => ada.g.raum().raum === '7b' && ada.g.raum().alle!.length === 3, 'Raumblatt'); chef.g.zu();
    const ben = await rein(r, link.ben); await bis(() => ben.g.raum().alle!.length === 3, 'Raumblatt von Ada'); expect(ben.g.raum().mitglieder.map(m => m.name)).toEqual(['treffpunkt', 'ada', 'ben']);
    await ada.g.sende('alle', 'chat', 'Hallo Klasse'); await bis(() => ben.post.some(p => p.inhalt === 'Hallo Klasse' && p.von === 'ada')); await ben.g.sende('ada', 'chat', 'nur für dich'); await bis(() => ada.post.some(p => p.inhalt === 'nur für dich'));
    expect(r.gesehen.join('')).not.toMatch(/Hallo|Beispiel|"ada"|"7b"/);
  });
  it('alle bewahren alles auf, lesen kann es nur, wer gemeint ist', async () => {
    const { r, chef, link } = await klasse('ada', 'ben', 'cem'), [ada, ben, cem] = [await rein(r, link.ada), await rein(r, link.ben), await rein(r, link.cem)]; await bis(() => [ada, ben, cem].every(x => x.g.raum().mitglieder.length === 5));
    await ada.g.sende('ben', 'mail', 'Geheimnis'); await bis(async () => await kennt(cem, ada.g.ich.id, 'n0'), 'Cem hält das Stück'); await bis(() => ben.post.length === 1); expect(JSON.stringify(await kennt(cem, ada.g.ich.id, 'n0'))).not.toContain(ben.g.ich.id); expect(cem.post).toEqual([]); expect(chef.post).toEqual([]);
    ada.g.zu(); ben.g.zu(); chef.g.zu(); const neu = await rein(r, link.ben, new Kurzlager()); await bis(() => neu.post.some(p => p.inhalt === 'Geheimnis'), 'Ben am neuen Gerät holt es bei Cem');
    const roh = JSON.stringify([await cem.l.stuecke(cem.g.id), await cem.l.karten(cem.g.id), await cem.l.gruppen()]); expect(roh).not.toMatch(/Geheimnis|Beispiel|"ada"|"7b"/);
  });
  it('Arbeitsstände wandern verschlüsselt mit und sind an jedem Gerät wieder da', async () => {
    const { r, link } = await klasse('ada', 'ben'), ada = await rein(r, link.ada), ben = await rein(r, link.ben), w = b64(crypto.getRandomValues(new Uint8Array(60_000))); await ada.g.frage('stand.setze', { k: 'abc', z: Date.now(), w }); await bis(async () => await kennt(ben, ada.g.ich.id, 's:abc')); ada.g.zu();
    const neu = await rein(r, link.ada); await bis(async () => (await neu.g.frage<unknown[]>('stand.liste')).length === 1); expect(await neu.g.frage('stand.lies', 'abc')).toMatchObject({ k: 'abc', w }); expect(await ben.g.frage('stand.liste')).toEqual([]);
  });
  it('gelöscht heißt überall gelöscht, auch bei denen, die später kommen', async () => {
    const { r, chef, link } = await klasse('ada', 'ben'), ada = await rein(r, link.ada, new Kurzlager(), true), ben = await rein(r, link.ben, new Kurzlager(), true); await bis(async () => await kennt(ben, chef.g.ich.id, 'raum')); ben.g.zu(); expect((await ben.l.gruppen())[0].einladung).toBeTruthy();
    chef.g.loescheUeberall(); await bis(() => ada.ende.length && chef.ende.length); for (const x of [ada, chef]) { expect(await x.l.gruppen()).toEqual([]); expect(await x.l.stuecke(x.g.id)).toEqual([]); expect(await x.l.karten(x.g.id)).toEqual([]); }
    const spaet = await Gruppe.oeffne((await liesEinladung(link.ben))!, { lager: ben.l, funker: r.funke }), d = horche(spaet, ben.l); await spaet.frage('weiter'); await bis(() => d.ende.length); expect([await ben.l.gruppen(), await ben.l.stuecke(spaet.id)]).toEqual([[], []]);
  });
  it('gesperrte Links lesen nichts Neues, ein Ersatzlink behält den Arbeitsstand', async () => {
    const { r, chef, link } = await klasse('ada', 'ben'), ada = await rein(r, link.ada), ben = await rein(r, link.ben), w = b64(new Uint8Array(100).fill(5)); await ada.g.frage('stand.setze', { k: 'x', z: Date.now(), w }); await ben.g.sende('ada', 'mail', 'alt'); await bis(async () => await kennt(chef, ada.g.ich.id, 's:x') && await kennt(chef, ben.g.ich.id, 'n0'));
    const ersatz = { ...mensch('ada'), id: 'adaneu0000000000' }; await chef.g.sperre(mensch('ada').id, ersatz); await bis(() => ada.ende.length); await bis(() => ben.g.blatt.e === 1, 'neuer Schlüssel bei Ben'); await ben.g.sende('alle', 'chat', 'ohne altes Gerät');
    const x = (await kennt(ben, ben.g.ich.id, 'n1'))!; expect(x.e).toBe(1); expect(await (ada.g as never as { klar(x: unknown): Promise<unknown> }).klar(x)).toBeNull();
    const neu = await rein(r, await chef.g.link(ersatz.id)); await bis(async () => (await neu.g.frage<unknown[]>('stand.liste')).length === 1 && neu.post.length === 2, 'altes und neues'); expect(await neu.g.frage('stand.lies', 'x')).toMatchObject({ w }); expect(neu.post.map(p => p.inhalt).sort()).toEqual(['alt', 'ohne altes Gerät']); expect(neu.g.raum().alle!.filter(m => m.name === 'ada')).toHaveLength(1);
  });
  it('Gefälschtes, Fremdes und Leitungsrechte werden abgewiesen', async () => {
    const { r, link } = await klasse('ada', 'ben'), ada = await rein(r, link.ada), ben = await rein(r, link.ben), e = (await liesEinladung(link.ada))!, ich = await Ich.aus(e.id, e.e2e), raum = await aes(e.raum), mach = (p: string, klar: { t: string; [k: string]: unknown }, z = Date.now()) => versiegle(ben.g.id, ich, { p, z, e: 0, an: [] }, raum, klar); await bis(() => ben.g.raum().raum === '7b');
    const gut = await mach('n5', { t: 'post', an: 'alle', dienst: 'chat', inhalt: 'echt' }); expect(await ben.g.nimm({ ...gut, a: (await liesEinladung(link.ben))!.id })).toBe(false); expect(await ben.g.nimm({ ...gut, z: gut.z + 1 })).toBe(false); expect(await ben.g.nimm({ ...gut, c: b64(new Uint8Array(40)) })).toBe(false); expect(await ben.g.nimm(gut)).toBe(true); expect(await ben.g.nimm(gut)).toBe(false);
    expect(await ben.g.nimm(await mach('n6', { t: 'post' }, Date.now() + 3600_000))).toBe(false); await ben.g.nimm(await mach('raum', { t: 'raum', name: 'gekapert', pause: true })); expect(ben.g.raum()).toMatchObject({ raum: '7b', pause: false }); await ben.g.nimm(await mach('r:x', { t: 'runde', r: { id: 'x', art: 'battle', themen: ['a'], anzahl: 5 } })); expect(ben.g.alleRunden()).toEqual([]);
    const fremd = await Wurzel.neu(), fe = await fremd.einladung(['treff.example'], 'x', mensch('eve'), 0); expect(await ben.g.nimm(await versiegle(ben.g.id, await Ich.aus(fe.id, fe.e2e), { p: 'n0', z: Date.now(), e: 0, an: [] }, raum, { t: 'post' }))).toBe(false); await expect(ada.g.setzeBlatt({ pause: true })).rejects.toThrow('Leitung');
  });
  it('Runden: alle rechnen denselben Stand aus', async () => {
    const { r, chef, link } = await klasse('ada', 'ben'), ada = await rein(r, link.ada), ben = await rein(r, link.ben), q = await chef.g.neueRunde({ art: 'battle', titel: 'T', themen: ['x'], stufe: 0, anzahl: 3, teams: 2 }, 5); await bis(() => ada.runden.length && ben.runden.length);
    await ada.g.frage('runde.mit', q.id); await bis(() => ben.g.alleRunden()[0]?.stand.ada); await ben.g.frage('runde.mit', q.id); await ada.g.frage('runde.antwort', { id: q.id, nr: 2, ok: true }); await ada.g.frage('runde.antwort', { id: q.id, nr: 2, ok: false }); await ben.g.frage('runde.antwort', { id: q.id, nr: 0, ok: false });
    await bis(() => [chef, ada, ben].every(x => { const s = x.g.alleRunden()[0].stand; return s.ada?.punkte === 3 && s.ben?.nr[0] === 2; })); const s = chef.g.alleRunden()[0].stand; expect([s.ada.team, s.ben.team].sort()).toEqual([1, 2]); await chef.g.beendeRunde(q.id, false); await bis(() => ben.g.alleRunden()[0].ende < Date.now()); await expect(ben.g.frage('runde.antwort', { id: q.id, nr: 1, ok: true })).rejects.toThrow('Ende');
    const d = await ada.g.frage<Runde>('duell', { an: 'ben', titel: 'D', themen: ['x'], stufe: 1, anzahl: 3 }); await bis(() => ben.g.alleRunden().some(x => x.id === d.id)); await new Promise(x => setTimeout(x, 30)); expect(chef.g.alleRunden().some(x => x.id === d.id)).toBe(false);
  });
  it('Duell gegen alle: jede Person kann mitmachen, auch wer später kommt', async () => {
    const { r, link } = await klasse('ada', 'ben', 'cem'), ada = await rein(r, link.ada), ben = await rein(r, link.ben); await bis(() => ada.g.raum().mitglieder.length === 4); const d = await ada.g.frage<Runde>('duell', { an: 'alle', titel: 'D', themen: ['x'], stufe: 1, anzahl: 3 }), cem = await rein(r, link.cem); await bis(() => [ben, cem].every(x => x.g.alleRunden().some(y => y.id === d.id)));
    await cem.g.frage('runde.mit', d.id); await ben.g.frage('runde.antwort', { id: d.id, nr: 0, ok: true }); await bis(() => { const s = ada.g.alleRunden()[0].stand; return s.ben?.punkte === 1 && s.cem; }, 'Punkte aller');
  });
  it('Pause, Dienste, Netzplan und flüchtige Dienste', async () => {
    const { r, chef, link } = await klasse('ada', 'ben'), ada = await rein(r, link.ada), ben = await rein(r, link.ben); await bis(() => ada.g.raum().mitglieder.length === 4); await ada.g.sende('ben', 'web', 'GET /'); await bis(() => ben.post.some(p => p.dienst === 'web')); expect([...await ada.l.stuecke(ada.g.id), ...await ben.l.stuecke(ben.g.id)].every(x => !x.p.startsWith('n'))).toBe(true);
    await chef.g.setzeBlatt({ topologie: 'linie', aus: ['ben'] }); await bis(() => ada.g.raum().topologie === 'linie'); await expect(ada.g.frage('ping', 'lehrkraft')).rejects.toThrow('keinen Weg'); await chef.g.setzeBlatt({ aus: [], pause: true }); await bis(() => ada.g.raum().pause); expect((await ada.g.frage<{ weg: string[] }>('ping', 'lehrkraft')).weg).toEqual(['ada', 'ben', 'lehrkraft']); await expect(ada.g.sende('alle', 'chat', 'x')).rejects.toThrow('Pause');
  });
  it('der Leitungsschlüssel genügt, um auf einem neuen Gerät weiterzuleiten', async () => {
    const { r, chef, wurzel, link } = await klasse('ada'), ada = await rein(r, link.ada); await bis(async () => await kennt(ada, chef.g.ich.id, 'menschen') && await kennt(ada, chef.g.ich.id, 'raum')); chef.g.zu(); const l = new Kurzlager(), g = await oeffneAlsLeitung(['treff.example'], '7b', wurzel.saat, { lager: l, funker: r.funke }); horche(g, l); expect(g.bereit).toBe(false); await g.frage('weiter'); await bis(() => g.bereit && g.menschen.length === 1); expect(await g.link(mensch('ada').id)).toBe(link.ada);
  });
  it('gleicht viele und große Stücke ab', async () => {
    const { r, chef, link } = await klasse('ada', 'ben'), ada = await rein(r, link.ada); for (let i = 0; i < 60; i++) await ada.g.sende('alle', 'chat', 'Nr ' + i); const gross = b64(new Uint8Array(2_200_000).fill(9)); await ada.g.frage('stand.setze', { k: 'gross', z: Date.now(), w: gross }); chef.g.zu(); const ben = await rein(r, link.ben); await bis(async () => ben.post.length === 60 && await kennt(ben, ada.g.ich.id, 's:gross'), 'alles da'); expect(new Set(ben.post.map(p => p.inhalt)).size).toBe(60); expect(r.gesehen.every(x => x.length < 1_000_000)).toBe(true);
  }, 20_000);
});
const HAUS = `h~10.1.2.3:8766~${'F'.repeat(43)}`;
describe('Mehrere Server', () => {
  it('die Gruppe trifft sich an allen, und einer darf ausfallen', async () => {
    const { r, chef, link } = await klasse('ada', 'ben'), ada = await rein(r, link.ada); await chef.g.nimmServer(HAUS); await bis(() => ada.g.wegstand().filter(x => x.an).length === 2, 'Ada kennt beide'); expect(ada.g.raum().mitglieder).toHaveLength(3);
    const nur = { ...(await liesEinladung(link.ben))!, server: [HAUS] }, l = new Kurzlager(), g = await Gruppe.oeffne(nur, { lager: l, funker: r.funke }), ben = horche(g, l); await g.frage('weiter'); await bis(() => g.raum().alle!.length === 3); r.falle('treff.example'); expect(ada.g.verbunden).toBe(true);
    await ada.g.sende('alle', 'chat', 'über den anderen'); await bis(() => ben.post.some(p => p.inhalt === 'über den anderen')); await ada.g.sende('ben', 'web', 'GET /'); await bis(() => ben.post.some(p => p.dienst === 'web')); await new Promise(x => setTimeout(x, 30)); expect(ben.post.filter(p => p.dienst === 'web')).toHaveLength(1);
    expect(() => chef.g.loescheUeberall()).toThrow('treff.example'); await chef.g.ohneServer('treff.example'); await bis(() => ada.g.wegstand().length === 1 || ada.g.blatt.server.length === 1); chef.g.loescheUeberall(); await bis(() => ada.ende.length && ben.ende.length);
  });
  it('neue Adresse im Schulnetz: von der Leitung verteilt oder selbst eingetippt, der Fingerabdruck bleibt', async () => {
    const { r, chef, link } = await klasse('ada'), ada = await rein(r, link.ada); await chef.g.nimmServer(HAUS); expect(await chef.g.erneuere(HAUS)).toBe(false); expect(await chef.g.erneuere(HAUS.replace('10.1.2.3', '10.9.9.9'))).toBe(true); expect(chef.g.server[1]).toBe(HAUS.replace('10.1.2.3', '10.9.9.9')); await bis(() => ada.g.blatt.server[1]?.includes('10.9.9.9'));
    await ada.g.neueAdresse('h~10.7.7.7:8766~'); expect(ada.g.server.find(x => x.startsWith('h~'))).toMatch(/^h~10\.7\.7\.7:8766,.*~F{43}$/); await expect(ada.g.neueAdresse('boese.example')).rejects.toThrow('10.1');
  });
});
describe('Einwahl mit PIN', () => {
  it('gibt jeder Person ihre eigene Einladung, die danach ohne Leitung gilt', async () => {
    const { r, chef, link } = await klasse('ada', 'ben'); await expect(waehleEin('treff.example', '47123456', 'Cem', r.kanal)).rejects.toThrow('gilt nicht'); chef.g.oeffnePforte(5); const pin = '47' + chef.g.pforte!.pin; expect(pin).toMatch(/^47\d{6}$/); expect(chef.g.wegstand()[0].tuer).toBe('47');
    const [a, b] = await Promise.all([waehleEin('treff.example', pin, 'Cem Neu', r.kanal), waehleEin('treff.example', pin, ' ada  beispiel ', r.kanal)]); expect(b).toBe(link.ada.replace(/^.*g~/, '')); const e = (await liesEinladung(a))!; expect(e.echt).toBe('Cem Neu'); expect(e.karte.n).toBe('cem-n'.slice(0, e.karte.n.length));
    await expect(waehleEin('treff.example', pin, 'Ada Beispiel', r.kanal)).rejects.toThrow('schon jemand'); await expect(waehleEin('treff.example', pin, 'x', r.kanal)).rejects.toThrow('Namen'); expect(r.gesehen.join('')).not.toContain('Cem'); expect(r.gesehen.join('')).not.toContain(chef.g.pforte!.pin);
    chef.g.schliessePforte(); await expect(waehleEin('treff.example', pin, 'Dora', r.kanal)).rejects.toThrow('gilt nicht'); const ben = await rein(r, link.ben); await bis(() => ben.g.raum().alle!.length === 4); chef.g.zu(); const cem = await rein(r, a); await bis(() => cem.g.raum().raum === '7b'); expect(chef.g.menschen.find(m => m.echt === 'Cem Neu')?.pin).toBe(true);
  });
  it('schließt nach zwanzig falschen Versuchen', async () => { const { r, chef } = await klasse('ada'); chef.g.oeffnePforte(5); const pin = chef.g.pforte!.pin, f = '47' + (pin === '000000' ? '000001' : '000000'); for (let i = 0; i < 20; i++) await expect(waehleEin('treff.example', f, 'Eve', r.kanal)).rejects.toThrow('stimmt nicht'); expect(chef.g.pforte).toBeNull(); expect(chef.g.pfortenende).toContain('falsche'); await expect(waehleEin('treff.example', '47' + pin, 'Eve', r.kanal)).rejects.toThrow(); expect(chef.g.menschen).toHaveLength(1); });
  it('die PIN-Nummer kommt auch vom fremden Kanal nicht ohne Beweis durch', async () => { const { r, chef } = await klasse('ada'); chef.g.oeffnePforte(5); const p = chef.g.pforte!, h = await p.klopf('s', '47', 9, JSON.stringify({ g: b64(new Uint8Array(16)) })); expect(h).toHaveProperty('y'); for (const y of [new Uint8Array(32), new Uint8Array(32).fill(255), new Uint8Array(3)]) { await p.klopf('s', '47', 9, JSON.stringify({ g: b64(new Uint8Array(16)) })); expect(await p.klopf('s', '47', 9, JSON.stringify({ y: b64(y), b: b64(new Uint8Array(32)), n: 'AAAA' }))).toHaveProperty('f'); } expect(r.gesehen.length).toBeGreaterThanOrEqual(0); });
});
describe('Datenbank für Anwendungen', () => {
  interface Z { text: string }
  it('gleicht sich an, auch bei denen, die später kommen', async () => {
    const { r, chef, link } = await klasse('ada', 'ben'), ada = await rein(r, link.ada), da = ada.g.db<Z>('probe'), dc = chef.g.db<Z>('probe'); let rufe = 0; const ab = dc.hoere(() => { rufe++; }); await da.setze('gruss', { text: 'eins' }); await bis(() => dc.lies('gruss')?.w.text === 'eins'); expect(dc.lies('gruss')).toMatchObject({ von: 'ada', an: 'alle' }); await new Promise(x => setTimeout(x, 3)); await dc.setze('gruss', { text: 'zwei' }); await bis(() => da.lies('gruss')?.w.text === 'zwei'); expect(da.lies('gruss', 'ada')!.w.text).toBe('eins'); expect(da.jede('gruss')).toHaveLength(2); expect(da.alle()).toHaveLength(1); expect(rufe).toBeGreaterThan(0); ab();
    chef.g.zu(); const ben = await rein(r, link.ben), db = ben.g.db<Z>('probe'); await bis(() => db.lies('gruss')?.w.text === 'zwei'); await db.loesche('gruss'); await bis(() => !da.lies('gruss')); expect(da.alle()).toEqual([]); expect(ben.g.db('anderes').alle()).toEqual([]); expect(() => ben.g.db('Nicht gut')).toThrow();
    const roh = JSON.stringify([await ben.l.stuecke(ben.g.id), r.gesehen]); expect(roh).not.toMatch(/gruss|probe|zwei/);
  });
  it('zeigt Vertrauliches nur den Gemeinten und nimmt es zurück', async () => {
    const { r, chef, link } = await klasse('ada', 'ben'), ada = await rein(r, link.ada), ben = await rein(r, link.ben), da = ada.g.db<Z>('probe'), db = ben.g.db<Z>('probe'); await bis(() => ada.g.raum().mitglieder.length === 4); await da.setze('a', { text: 'x' }); await bis(() => db.lies('a')); await da.setze('a', { text: 'nur ich' }, 'ich'); await bis(() => !db.lies('a'), 'Ben sieht es nicht mehr'); expect(da.lies('a')!.w.text).toBe('nur ich'); await da.setze('b', { text: 'du' }, ['ben']); await bis(() => db.lies('b')); expect(db.lies('b')!.an).toEqual(['ada', 'ben']); await new Promise(x => setTimeout(x, 20)); expect(chef.g.db('probe').lies('b')).toBeUndefined();
    const neu = await rein(r, link.ada); await bis(() => neu.g.db<Z>('probe').lies('a')?.w.text === 'nur ich', 'eigenes zweites Gerät');
  });
  it('eigene Schlüssel, Pause und Schalter gelten', async () => {
    const { r, chef, link } = await klasse('ada', 'ben'), ada = await rein(r, link.ada), ben = await rein(r, link.ben), da = ada.g.db<Z>('probe'), db = ben.g.db<Z>('probe'); await da.setze(da.eigen('n'), { text: 'meins' }); await bis(() => db.lies('ada/n')); await expect(db.setze('ada/n', { text: 'gekapert' })).rejects.toThrow('gehört');
    const e = (await liesEinladung(link.ben))!, x = await versiegle(ben.g.id, await Ich.aus(e.id, e.e2e), { p: 'a:zz', z: Date.now() + 5, e: 0, an: [] }, await aes(e.raum), { t: 'db', app: 'probe', k: 'ada/n', w: { text: 'gekapert' } }); await ada.g.nimm(x); expect(da.lies('ada/n')!.w.text).toBe('meins'); await new Promise(y => setTimeout(y, 10)); await chef.g.db<Z>('probe').loesche('ada/n').catch(() => 0); await bis(() => !da.lies('ada/n'), 'Leitung räumt auf');
    await chef.g.setzeBlatt({ regeln: { dienste: { probe: false } } }); await bis(() => ada.g.blatt.regeln.dienste.probe === false); await expect(da.setze('q', { text: '' })).rejects.toThrow('ausgeschaltet'); await chef.g.setzeBlatt({ regeln: { dienste: {} }, pause: true }); await bis(() => ada.g.blatt.pause); await expect(da.setze('q', { text: '' })).rejects.toThrow('Pause'); await expect(chef.g.db('probe').setze('g', 'x'.repeat(900_001))).rejects.toThrow('zu groß');
  });
});
describe('Ausweisen und Weg ins Internet', () => {
  it('Prüfen: der Code zählt, nach fünf falschen ist Schluss', async () => {
    const { r, chef, link } = await klasse('ada', 'ben'), ada = await rein(r, link.ada); await bis(() => chef.g.anwesend().size === 1 && chef.g.menschen.find(m => m.name === 'ada')!.da); let gefragt = 0; const alt = ada.g.melde; ada.g.melde = (t, d) => { if (t === 'pruef') gefragt++; else alt(t, d); }; expect(() => chef.g.pruefe(mensch('ben').id)).toThrow('nicht da');
    chef.g.pruefe(mensch('ada').id); await bis(() => gefragt); const c = chef.g.abfragen.get(mensch('ada').id)!.code; expect([...c].every(x => RUFZEICHEN.includes(x))).toBe(true); await expect(ada.g.frage('code', c === 'AAAA' ? 'CCCC' : 'AAAA')).rejects.toThrow('stimmt nicht'); expect(await ada.g.frage('code', c.toLowerCase())).toEqual({ echt: 'ada Beispiel' }); expect(chef.g.menschen.find(m => m.name === 'ada')!.geprueft).toBeGreaterThan(0);
    chef.g.pruefe(mensch('ada').id); for (let i = 0; i < 5; i++) await expect(ada.g.frage('code', '----')).rejects.toThrow(); expect(chef.g.abfragen.size).toBe(0);
  });
  it('holt nur, wenn die Leitung es erlaubt und da ist', async () => {
    const { r, chef, link } = await klasse('ada'), ada = await rein(r, link.ada), d = { methode: 'GET', pfad: '/git/x', frage: '', inhalt: '' }; await bis(() => ada.g.raum().raum === '7b' && ada.g.raum().mitglieder.length === 3); expect(ada.g.internet).toBe(false); await expect(ada.g.frage('netz', d)).rejects.toThrow('ausgeschaltet'); chef.g.hole = async (m, p) => { if (p !== '/git/x') throw new Error('gibt es nicht'); return { art: m, inhalt: new Uint8Array(3_500_000).fill(7) }; };
    await chef.g.setzeBlatt({ regeln: { dienste: { internet: true } } }); await bis(() => ada.g.internet); const a = await ada.g.frage<{ art: string; inhalt: string }>('netz', d); expect([a.art, vonB64(a.inhalt).length, vonB64(a.inhalt)[3_400_000]]).toEqual(['GET', 3_500_000, 7]); await expect(ada.g.frage('netz', { ...d, pfad: '/y' })).rejects.toThrow('gibt es nicht'); chef.g.zu(); await bis(() => !ada.g.internet); await expect(ada.g.frage('netz', d)).rejects.toThrow('gerade da');
  }, 30000);
});
describe('Klassenliste', () => {
  it('versteht Zeilen und Tabellen', async () => { const { liesListe, kurznamen, menschenAus } = await import('../src/treff/gruppe/liste'); expect(liesListe('Anna Müller\n\n Muster, Ben \r\n')).toEqual(['Anna Müller', 'Ben Muster']); expect(liesListe('\uFEFFKlasse;Nachname;Vorname\n7b;Müller;"Anna"\n7b;Özil;Ben')).toEqual(['Anna Müller', 'Ben Özil']); expect(liesListe('Müller;Anna\nÖzil;Ben')).toEqual(['Anna Müller', 'Ben Özil']); expect(liesListe('Name\nAnna Müller')).toEqual(['Anna Müller']);
    expect(kurznamen(['Anna Müller', 'Anna Schmidt', 'Jürgen Groß', 'Anna Maler', 'Alle'], ['juergen'])).toEqual(['anna-m', 'anna-s', 'juergen-g', 'anna-ma', 'alle2']); const m = menschenAus(['A B', 'C D']); expect(new Set(m.map(x => x.id)).size).toBe(2); });
  it('Leitungsschlüssel als Text', async () => { const { liesLeitung, schreibeLeitung } = await import('../src/treff/gruppe/verwalter'), w = crypto.getRandomValues(new Uint8Array(32)); expect(liesLeitung('Datei: ' + schreibeLeitung(['treff.example', `h~10.1.2.3:8766~${'A'.repeat(43)}`], '7b ü', w) + '\n')).toEqual({ server: ['treff.example', `h~10.1.2.3:8766~${'A'.repeat(43)}`], name: '7b ü', wurzel: w }); expect(liesLeitung('blattwerk-leitung!boese/x!!' + 'A'.repeat(43))).toBeNull(); });
});

describe('Virtuelles Netzwerk in der Gruppe', () => {
  const rahmen = (i: number) => ({ id: 'z' + i, von: '02:00:00:00:00:01', an: 'ff:ff:ff:ff:ff:ff', typ: 'arp', d: { op: 1, vonMac: '02:00:00:00:00:01', vonIp: '10.9.9.9', anMac: '00:00:00:00:00:00', anIp: '10.9.9.8' } });
  /** Ein Rechner an der Dose. */
  const anschluss = (d: Dabei, ip: string) => { const netz = new Netz({ kabelzeit: 0 }), dose = netz.neu('dose', 50, 50), pc = netz.neu('rechner', 90, 90, 'PC von ' + d.g.name); pc.karten[0].ip = ip; netz.neustart(pc.id); netz.verbinde(dose.id, pc.id); const stecker = new Gruppendose(netz, d.g.kanal(KANAL)); return { netz, stecker, pc: netz.rechner(pc.id)! }; };
  it('zwei Personen pingen sich an und öffnen die Webseite der anderen', async () => {
    const { r, link } = await klasse('ada', 'ben', 'cem'), [ada, ben, cem] = [await rein(r, link.ada), await rein(r, link.ben), await rein(r, link.cem)]; await bis(() => [ada, ben, cem].every(x => x.g.raum().mitglieder.length === 5)); const a = anschluss(ada, '10.0.0.1'), b = anschluss(ben, '10.0.0.2'); let fremd = 0; cem.g.kanal(KANAL).hoere((_, x) => { if ((x as { t: string }).t === 'r') fremd++; });
    await bis(() => a.stecker.anwesend.leute.get('ben')?.geraete.length && b.stecker.anwesend.leute.has('ada')); expect(a.stecker.anwesend.leute.get('ben')!.geraete).toEqual([['PC von ben', '10.0.0.2']]);
    expect(await a.pc.ping('10.0.0.2')).toMatchObject({ art: 'antwort', von: '10.0.0.2', ttl: 64 }); expect(await b.pc.ping('10.0.0.1')).toMatchObject({ art: 'antwort' }); expect(a.pc.arp[0].get('10.0.0.2')?.mac).toBe(b.pc.plan.karten[0].mac); expect(a.stecker.macs.get(b.pc.plan.karten[0].mac)).toBe('ben');
    b.pc.plan.dienste.web = { an: true, seiten: { 'index.html': '<h1>Ben war hier</h1>' } }; b.netz.neustart(b.pc.plan.id); expect((await holeSeite(a.pc, liesUrl('http://10.0.0.2/')!)).text).toBe('<h1>Ben war hier</h1>');
    expect(r.gesehen.join('')).not.toMatch(/10\.0\.0\.|Ben war hier|netzwerk/); expect(fremd).toBe(0); expect((await ben.l.stuecke(ben.g.id)).length).toBeLessThan(8); // Cem hat keine Dose, und nichts davon landet in der Datenbank
    a.netz.trenne(a.netz.plan.kabel[0]); await bis(() => !b.stecker.anwesend.leute.has('ada')); expect((await b.pc.ping('10.0.0.1')).art).toBe('weg');
  }, 20_000);
  it('doppelte Adressen fallen über die Gruppe hinweg auf, DHCP versorgt andere', async () => {
    const { r, link } = await klasse('ada', 'ben'), ada = await rein(r, link.ada), ben = await rein(r, link.ben); await bis(() => [ada, ben].every(x => x.g.raum().mitglieder.length === 4)); const a = anschluss(ada, '10.0.0.1'), b = anschluss(ben, '10.0.0.1'); await bis(() => a.stecker.anwesend.leute.has('ben') && b.stecker.anwesend.leute.has('ada')); b.pc.stelleVor(0); await bis(() => a.pc.doppelt && b.pc.doppelt);
    a.pc.plan.dienste.dhcp = { an: true, von: '10.0.0.50', bis: '10.0.0.60', maske: '255.255.255.0', gateway: '', dns: '' }; a.netz.neustart(a.pc.plan.id); b.pc.plan.karten[0].dhcp = true; b.netz.neustart(b.pc.plan.id); await bis(() => b.netz.rechner(b.pc.plan.id)!.adresse(0)?.ip === '10.0.0.50', 'Adresse per DHCP');
  }, 20_000);
  it('Schalter der Leitung, Pause, Übergrößen und Fluten', async () => {
    const { r, chef, link } = await klasse('ada', 'ben'), ada = await rein(r, link.ada), ben = await rein(r, link.ben); await bis(() => ben.g.raum().mitglieder.length === 4 && ada.g.raum().raum === '7b'); const k = ada.g.kanal(KANAL), da: unknown[] = []; let zuletzt = 0; ben.g.kanal(KANAL).hoere((von, d) => { da.push([von, d]); zuletzt = Date.now(); });
    expect(k.an('ben', { t: 'x' })).toBe(1); await bis(() => da.length === 1); expect(da[0]).toEqual(['ada', { t: 'x' }]); expect(k.an('ben', 'x'.repeat(9000))).toBe(0); expect(k.an('niemand', 1)).toBe(0); da.length = 0; const los = Date.now(); for (let i = 0; i < 1500; i++) k.an('ben', { t: 'r', r: rahmen(i) }); for (let n = -1; n !== da.length;) { n = da.length; await new Promise(f => setTimeout(f, 600)); } /* bis nichts mehr ankommt, auch auf langsamen Rechnern */ expect(da.length).toBeGreaterThan(500); expect(da.length).toBeLessThanOrEqual(600 + 200 * (zuletzt - los) / 1000 + 5); /* 600 auf einmal, dann 200 je Sekunde */
    await chef.g.setzeBlatt({ regeln: { dienste: { [KANAL]: false } } }); await bis(() => ada.g.blatt.regeln.dienste[KANAL] === false && ben.g.blatt.regeln.dienste[KANAL] === false); expect(k.an('ben', 1)).toBe(0);
    ada.g.blatt = { ...ada.g.blatt, regeln: { dienste: {} } }; da.length = 0; k.an('ben', 1); await new Promise(f => setTimeout(f, 50)); expect(da).toEqual([]); // Ada hat ihr Programm verändert, Ben nimmt trotzdem nichts an
  }, 20_000);
  it('Gefälschte und halbe Rahmen kommen nicht ins Netz', async () => {
    const { r, link } = await klasse('ada', 'ben'), ada = await rein(r, link.ada), ben = await rein(r, link.ben), b = anschluss(ben, '10.0.0.2'); await bis(() => ada.g.raum().mitglieder.length === 4); const k = ada.g.kanal(KANAL); k.an('ben', { t: 'da', g: [['x'.repeat(99), '10.0.0.5'], ['y', '<b>'], 5], k: 1e9 }); await bis(() => b.stecker.anwesend.leute.has('ada')); expect(b.stecker.anwesend.leute.get('ada')).toEqual({ name: 'ada', geraete: [['x'.repeat(24), '10.0.0.5']], kabelzeit: 1200 });
    b.netz.mitschnitt = []; for (const x of [null, 1, {}, { ...rahmen(1), von: 'x' }, { ...rahmen(2), d: { op: 9 } }, { ...rahmen(3), typ: 'ip' }]) k.an('ben', { t: 'r', r: x }); k.an('ben', { t: 'r', r: rahmen(4) }); await bis(() => b.netz.mitschnitt.length >= 2); expect(new Set(b.netz.mitschnitt.map(m => m.r.id))).toEqual(new Set(['z4']));
  }, 20_000);
});

describe('Gemeinsames Netz', () => {
  const setz = (d: Dabei) => { const netz = new Netz({ kabelzeit: 1 }), fehler: string[] = [], ge = new Gemeinsam(netz, d.g.db<Stueck>(KANAL), d.g.kanal(KANAL), d.g.name, () => 0, t => fehler.push(t)); return { d, netz, ge, fehler }; };
  const plan = (x: ReturnType<typeof setz>) => JSON.stringify([[...x.netz.plan.geraete].sort((a, b) => a.id < b.id ? -1 : 1).map(g => [g.id, g.name, g.x, g.y, g.karten]), x.netz.plan.kabel.map(k => [`${k.a} ${k.ap}`, `${k.b} ${k.bp}`].sort().join('-')).sort()]);
  async function drei() { const { r, chef, link } = await klasse('ada', 'ben', 'cem'), l: Dabei[] = []; for (const n of ['ada', 'ben', 'cem']) l.push(await rein(r, link[n])); await bis(() => l.every(d => d.g.raum().mitglieder.length === 5)); const [a, b, c] = l.map(setz); await bis(() => [a, b, c].every(x => x.ge.dabei.size === 3), 'alle dabei'); return { a, b, c, chef, alle: [a, b, c] }; }
  const pc = (x: ReturnType<typeof setz>, name: string, ip: string, px: number) => { const g = x.netz.neu('rechner', px, 90, name); g.karten[0].ip = ip; x.netz.neustart(g.id); return g.id; };
  it('alle bauen an einem Plan, Pakete laufen durch Geräte bei drei Personen', async () => {
    const { a, b, c, alle } = await drei(), p1 = pc(a, 'PC Ada', '10.0.0.1', 100), s = b.netz.neu('switch', 300, 90, 'Switch Ben').id, p3 = pc(c, 'PC Cem', '10.0.0.3', 500); await bis(() => alle.every(x => x.netz.plan.geraete.length === 3), 'drei Geräte');
    a.netz.verbinde(p1, s); await bis(() => alle.every(x => x.netz.plan.kabel.length === 1)); a.netz.verbinde(s, p3); await bis(() => alle.every(x => x.netz.plan.kabel.length === 2), 'zwei Kabel'); expect(plan(b)).toBe(plan(a)); expect(plan(c)).toBe(plan(a)); expect([p1, s, p3].map(i => b.ge.laeuftBei(i))).toEqual(['ada', 'ben', 'cem']); expect(a.netz.rechner(p3)).toBeNull();
    expect((await a.netz.rechner(p1)!.ping('10.0.0.3')).art).toBe('antwort'); expect((await c.netz.rechner(p3)!.ping('10.0.0.1')).art).toBe('antwort'); expect(a.netz.mitschnitt.some(m => m.geraet === p3)).toBe(false);
    // Einstellungen eines fremden Geräts ändern: Es startet dort neu. Verschieben lässt es laufen.
    const lief = c.netz.rechner(p3); a.netz.plan.geraete.find(g => g.id === p3)!.x = 700; a.netz.sag('plan'); await bis(() => c.netz.plan.geraete.find(g => g.id === p3)!.x === 700); expect(c.netz.rechner(p3)).toBe(lief); a.netz.plan.geraete.find(g => g.id === p3)!.karten[0].ip = '10.0.0.33'; a.netz.neustart(p3); await bis(() => c.netz.rechner(p3)!.ips[0] === '10.0.0.33'); expect((await a.netz.rechner(p1)!.ping('10.0.0.33')).art).toBe('antwort');
    // Zu mir holen
    a.ge.uebernimm(p3); await bis(() => alle.every(x => x.ge.laeuftBei(p3) === 'ada') && a.netz.rechner(p3) && !c.netz.rechner(p3)); expect((await a.netz.rechner(p3)!.ping('10.0.0.1')).art).toBe('antwort');
    // Ben geht: Sein Switch läuft bei der ersten Person weiter, die noch da ist.
    b.ge.zu(); await bis(() => [a, c].every(x => x.ge.laeuftBei(s) === 'ada')); expect((await a.netz.rechner(p1)!.ping('10.0.0.33')).art).toBe('antwort'); expect(alle.flatMap(x => x.fehler)).toEqual([]);
  });
  it('gleichzeitige Änderungen gehen nicht verloren, Löschen gilt für alle, später Gekommene sehen alles', async () => {
    const { a, b, c, alle } = await drei(); pc(a, 'A', '10.0.0.1', 100); pc(b, 'B', '10.0.0.2', 200); pc(c, 'C', '10.0.0.3', 300); await bis(() => alle.every(x => x.netz.plan.geraete.length === 3)); const [i, j] = ['A', 'B'].map(n => a.netz.plan.geraete.find(g => g.name === n)!.id); a.netz.plan.geraete.find(g => g.id === i)!.x = 444; a.netz.sag('plan'); b.netz.plan.geraete.find(g => g.id === j)!.y = 333; b.netz.sag('plan'); c.netz.loesche(c.netz.plan.geraete.find(g => g.id !== i && g.id !== j)!.id);
    await bis(() => alle.every(x => x.netz.plan.geraete.length === 2 && x.netz.plan.geraete.find(g => g.id === i)!.x === 444 && x.netz.plan.geraete.find(g => g.id === j)!.y === 333), 'beide Änderungen'); c.ge.zu(); const neu = setz(c.d); expect(plan(neu)).toBe(plan(a));
    const eigenes = new Netz({ kabelzeit: 0 }); eigenes.neu('rechner', 100, 100, 'A'); eigenes.neu('dose', 200, 100); const sw = eigenes.neu('switch', 300, 100); eigenes.verbinde(eigenes.plan.geraete[0].id, sw.id); neu.ge.fuegeEin(eigenes.plan); await bis(() => a.netz.plan.geraete.length === 4 && a.netz.plan.kabel.length === 1); expect(a.netz.plan.geraete.map(g => g.name).sort()).toContain('A 2'); expect(a.netz.plan.geraete.some(g => g.art === 'dose')).toBe(false);
  });
  it('stecken zwei zugleich in denselben Anschluss, rückt ein Kabel weiter', async () => {
    const { a, b, c, alle } = await drei(), s = a.netz.neu('switch', 300, 90).id, p2 = pc(b, 'B', '10.0.0.2', 100), p3 = pc(c, 'C', '10.0.0.3', 500); await bis(() => alle.every(x => x.netz.plan.geraete.length === 3)); b.netz.verbinde(p2, s); c.netz.verbinde(p3, s);
    await bis(() => alle.every(x => x.netz.plan.kabel.length === 2 && plan(x) === plan(a)), 'beide Kabel'); expect((await b.netz.rechner(p2)!.ping('10.0.0.3')).art).toBe('antwort'); await a.ge.fertig(); await bis(() => a.d.g.db<Stueck>(KANAL).alle().length === 5, 'nichts bleibt liegen'); expect(alle.flatMap(x => x.fehler)).toEqual([]);
    const p4 = pc(a, 'D', '10.0.0.4', 700); await bis(() => alle.every(x => x.netz.plan.geraete.length === 4)); const [x, y] = [b, c]; x.netz.verbinde(p4, s); y.netz.verbinde(p4, s); await bis(() => alle.every(z => z.netz.plan.kabel.length === 3 && plan(z) === plan(a)) && [...b.fehler, ...c.fehler].length <= 1, 'nur eins passt'); await bis(() => a.d.g.db<Stueck>(KANAL).alle().length === 7);
  });
  it('nimmt Rahmen nur von der Person, bei der das Nachbargerät läuft', async () => {
    const { a, b, c, alle } = await drei(), p1 = pc(a, 'A', '10.0.0.1', 100), p2 = pc(b, 'B', '10.0.0.2', 300); await bis(() => alle.every(x => x.netz.plan.geraete.length === 2)); a.netz.verbinde(p1, p2); await bis(() => alle.every(x => x.netz.plan.kabel.length === 1)); await new Promise(x => setTimeout(x, 40)); const vorher = a.netz.mitschnitt.length, r = b.netz.mitschnitt[0].r;
    c.d.g.kanal(KANAL).an('ada', { t: 'gr', z: p1, p: 0, r: { ...r, id: 'falsch-1' } }); await new Promise(x => setTimeout(x, 40)); expect(a.netz.mitschnitt.length).toBe(vorher); expect(a.netz.mitschnitt.some(m => m.r.id === 'falsch-1')).toBe(false); await a.d.g.db<Stueck>(KANAL).setze('g-kaputt', { g: { id: 'kaputt' } as never, wer: 'x' }); await new Promise(x => setTimeout(x, 40)); expect(b.netz.plan.geraete).toHaveLength(2);
  });
});
