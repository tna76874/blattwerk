/** Der Spielstand einer gemeinsamen Welt unter Ausfällen aller Art. Zeit, Netz und Speicher sind nachgestellt, jeder Ablauf hängt nur an einer Zahl.
 *  Geprüft wird nach jedem Schritt: Es gibt genau einen gültigen Stand, er ist nie gemischt, und nichts Gültiges verschwindet wieder. */
import { createHash } from 'node:crypto'; import { describe, expect, it } from 'vitest';
import { type Bote, type Dateien, duenne, type Kopf, type Marke, type Nachricht, pruefeDateien, type Register, type Siegel, type Teilelager, TEIL, type Uhr, Welt } from '../src/luanti/welt';

const hash = (b: Uint8Array | string) => createHash('sha256').update(b).digest('base64url');
const wuerfel = (saat: number) => () => { saat = saat + 0x6D2B79F5 | 0; let t = Math.imul(saat ^ saat >>> 15, 1 | saat); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
/** Zeit, die nur vergeht, wenn gerade niemand rechnet. */
class Zeit {
  z = 1000; private nr = 0; private l: { z: number; nr: number; f: () => void }[] = [];
  nach(ms: number, f: () => void) { const x = { z: this.z + Math.max(0, ms), nr: this.nr++, f }; this.l.push(x); return () => { const i = this.l.indexOf(x); if (i >= 0) this.l.splice(i, 1); }; }
  private ruhe = async () => { for (let i = 0; i < 3; i++) await new Promise<void>(r => setImmediate(r)); };
  async bis(z: number, danach: () => void = () => 0) { for (;;) { await this.ruhe(); danach(); this.l.sort((a, b) => a.z - b.z || a.nr - b.nr); if (!this.l.length || this.l[0].z > z) break; const x = this.l.shift()!; this.z = x.z; x.f(); } this.z = z; }
  async fertig<T>(p: Promise<T>, hoechstens = 120_000): Promise<T> { let da = false, w!: T, e: unknown; p.then(x => { w = x; da = true; }, x => { e = x ?? new Error(); da = true; }); const ende = this.z + hoechstens; while (!da && this.z < ende) await this.bis(this.z + 50); if (!da) throw new Error('dauert zu lange'); if (e) throw e; return w; }
}
/** Der Server: dieselben Regeln wie blattwerk-treffpunkt/gruppen/marke.go. */
class Server {
  m: Marke | null = null; halter = ''; bis = 0; verlauf: { nr: number; d: string }[] = []; hoerer = new Map<string, (m: Marke) => void>(); constructor(private zeit: Zeit) {}
  setze(wer: string, nr: number, d: string, o: { frei?: boolean; chef?: boolean }) {
    const nein = (grund: string) => ({ ok: false, m: this.m && { ...this.m }, grund }); if (o.chef && !d) { this.m = null; this.halter = ''; return { ok: true, m: null, grund: '' }; } if (!this.m && !o.chef) return nein('fehlt'); if (this.m && this.m.nr !== nr) return nein('alt'); if (this.m && !o.chef && this.halter && this.halter !== wer && this.zeit.z < this.bis) return nein('gehalten');
    this.m = { nr: nr + 1, d }; this.halter = o.frei ? '' : wer; this.bis = this.zeit.z + 20_000; this.verlauf.push({ nr: nr + 1, d }); for (const [n, f] of this.hoerer) if (n !== wer) f({ ...this.m }); return { ok: true, m: { ...this.m }, grund: '' };
  }
  halte(wer: string, nr: number) { if (this.m?.nr !== nr || this.halter !== wer) return false; this.bis = this.zeit.z + 20_000; return true; }
}
class Platte implements Teilelager {
  t = new Map<string, Uint8Array>(); n = new Map<string, unknown>(); voll = false; constructor(private zeit: Zeit, private w: () => number) {}
  private lahm = () => new Promise<void>(r => { this.zeit.nach(this.w() * 5, r); });
  async hat(a: string) { return this.t.has(a); } async hole(a: string) { return this.t.get(a) ?? null; } async liste() { return [...this.t.keys()]; } async loesche(l: string[]) { l.forEach(a => this.t.delete(a)); }
  async setze(l: [string, Uint8Array][]) { await this.lahm(); if (this.voll) throw new Error('Speicher voll'); for (const [a, b] of l) this.t.set(a, b); } async notiz<T>(k: string) { return structuredClone(this.n.get(k) ?? null) as T | null; } async setzeNotiz(k: string, w: unknown) { await this.lahm(); this.n.set(k, structuredClone(w)); }
}
/** Verschlossen wird hier nicht wirklich: Es zählt nur, wer unterschrieben hat. */
const siegel = (ich: string): Siegel => ({ kopfZu: async k => JSON.stringify({ von: ich, k }), kopfAuf: async d => { try { const x = JSON.parse(d) as { von: string; k: Kopf }; return { kopf: x.k, von: x.von, chef: x.von === 'lehrkraft' }; } catch { return null; } }, teilZu: async b => new Uint8Array(b), teilAuf: async (b, h) => { if (b.length > h) throw new Error('zu groß'); return b; }, hash: async b => hash(b) });
class Umwelt {
  zeit = new Zeit(); server = new Server(this.zeit); leute = new Map<string, Person>(); /** Wer in welcher Hälfte sitzt. */ haelfte = new Map<string, number>(); verlust = 0; w: () => number; constructor(saat = 1) { this.w = wuerfel(saat); }
  sieht(a: string, b: string) { return (this.haelfte.get(a) ?? 0) === (this.haelfte.get(b) ?? 0); } erreicht(a: string) { return (this.haelfte.get(a) ?? 0) === 0; }
}
class Person {
  platte: Platte; w: Welt | null = null; hoert: ((von: string, m: unknown) => void) | null = null; ohr: ((m: Marke) => void) | null = null; lauf = 0; geraet = ''; ende: string[] = []; inhalt: Dateien = new Map(); luegt = false;
  constructor(readonly name: string, readonly u: Umwelt) { this.platte = new Platte(u.zeit, u.w); u.leute.set(name, this); }
  an(aufgehoben: () => string[] = () => []) {
    const { u } = this, lauf = ++this.lauf, lebt = () => this.lauf === lauf, netz = <T>(f: () => T) => new Promise<T>((ja, nein) => { u.zeit.nach(u.w() * 40, () => { if (!u.erreicht(this.name)) { u.zeit.nach(3000, () => { if (lebt()) nein(new Error('keine Antwort')); }); return; } const x = f(); if (u.w() < u.verlust) { u.zeit.nach(3000, () => { if (lebt()) nein(new Error('Antwort verloren')); }); return; } u.zeit.nach(u.w() * 40, () => { if (lebt() && u.erreicht(this.name)) ja(x); else if (lebt()) nein(new Error('getrennt')); }); }); });
    const r: Register = { lies: () => netz(() => u.server.m && { ...u.server.m }), setze: (nr, d, o) => netz(() => u.server.setze(this.name, nr, d, o)), halte: nr => netz(() => u.server.halte(this.name, nr)), hoere: f => { this.ohr = f; return () => { this.ohr = null; }; } };
    const b: Bote = { ich: this.name, istLeitung: n => n === 'lehrkraft', anwesend: () => [...u.leute.values()].filter(p => p !== this && p.w && u.sieht(this.name, p.name)).map(p => p.name), hoere: f => { this.hoert = f; return () => { this.hoert = null; }; }, an: (wem, m: Nachricht) => { const p = u.leute.get(wem), l = p?.lauf; u.zeit.nach(u.w() * 60, () => { if (p?.w && p.lauf === l && u.sieht(this.name, wem) && u.w() >= u.verlust) p.hoert?.(this.name, structuredClone(m)); }); } };
    const uhr: Uhr = { jetzt: () => u.zeit.z, nach: (ms, f) => u.zeit.nach(ms, () => { if (lebt()) f(); }) }; this.geraet = `${this.name}#${lauf}`; const platte = this.platte, lager = new Proxy(platte, { get: (o, k) => { const f = o[k as 'setze']; return typeof f === 'function' ? async (...x: never[]) => { if (!lebt()) await new Promise(() => 0); const e = await (f as (...x: never[]) => Promise<unknown>).apply(o, x); if (!lebt()) await new Promise(() => 0); return e; } : f; } });
    this.w = new Welt('w1', this.geraet, r, siegel(this.name), lager, b, uhr, aufgehoben); this.w.weg = g => { this.ende.push(g); }; u.server.hoerer.set(this.name, m => { u.zeit.nach(u.w() * 60, () => { if (lebt() && u.erreicht(this.name)) this.ohr?.(m); }); }); return this.w;
  }
  /** Laptop zu, Browser weg, Strom aus: Nichts läuft weiter, nur die Platte bleibt. */
  stuerzAb() { this.lauf++; this.w?.zu(); this.w = null; this.hoert = null; this.u.server.hoerer.delete(this.name); }
}
const kopfVon = (m: Marke | null) => m && (JSON.parse(m.d) as { k: Kopf }).k;
/** Ein Spielstand, an dem man Mischungen erkennt: In jedem Teil jeder Datei steht dieselbe Nummer, dazu Teile, die sich selten ändern. */
const stand = (n: number): Dateien => { const f = (l: number, sql: boolean) => { const b = new Uint8Array(l); for (let i = 0; i < l; i += TEIL) new DataView(b.buffer).setUint32(Math.min(i + 100, l - 8), n); if (sql) b.set(new TextEncoder().encode('SQLite format 3\0')); return b; }; return new Map([['map.sqlite', f(TEIL * 3 + 500, true)], ['players.sqlite', f(4096, true)], ['env_meta.txt', f(300, false)]]); };
const nummer = (d: Dateien) => { const l: number[] = []; for (const b of d.values()) for (let i = 0; i < b.length; i += TEIL) l.push(new DataView(b.buffer, b.byteOffset).getUint32(Math.min(i + 100, b.length - 8))); expect(new Set(l).size, 'gemischter Stand').toBeLessThanOrEqual(1); return l[0] ?? 0; };
async function welt(saat: number, ...namen: string[]) { const u = new Umwelt(saat), chef = new Person('lehrkraft', u); chef.an(); await u.zeit.fertig(chef.w!.bestimme('')); const l = namen.map(n => { const p = new Person(n, u); p.an(); return p; }); return { u, chef, l }; }
/** Was der Server gerade für gültig erklärt, aus den Platten aller zusammengesetzt. */
const gueltig = (u: Umwelt): number => { const k = kopfVon(u.server.m); if (!k?.stand) return 0; const hol = (a: string) => { for (const p of u.leute.values()) { const t = p.platte.t.get(a); if (t) { expect(hash(t)).toBe(a); return t; } } throw new Error(`Teil ${a.slice(0, 6)} von Nummer ${k.nr} fehlt überall`); }; const v = JSON.parse(new TextDecoder().decode(hol(k.stand))) as { dateien: [string, number, string[]][] }; return nummer(new Map(v.dateien.map(([n, l, t]) => { const b = new Uint8Array(l); t.forEach((a, i) => b.set(hol(a), i * TEIL)); return [n, b]; }))); };

describe('Welt im Normalfall', () => {
  it('sichern, abgeben, bei anderen weiterspielen', async () => {
    const { u, l: [ada, ben, cem] } = await welt(1, 'ada', 'ben', 'cem'); expect((await u.zeit.fertig(ada.w!.uebernimm())).size).toBe(0); await expect(u.zeit.fertig(ben.w!.uebernimm())).rejects.toThrow('führt noch jemand anderes');
    expect(await u.zeit.fertig(ada.w!.sichere(stand(1)))).toBe('gilt'); expect(await u.zeit.fertig(ada.w!.sichere(stand(1)))).toBe('gleich'); expect(gueltig(u)).toBe(1); expect(await u.zeit.fertig(ada.w!.sichere(stand(2), true))).toBe('gilt'); expect(ada.w!.fuehre).toBe(false); ada.stuerzAb(); expect(nummer(await u.zeit.fertig(ben.w!.uebernimm()))).toBe(2); await u.zeit.fertig(cem.w!.hole(kopfVon(u.server.m)!.stand)); expect(kopfVon(u.server.m)).toMatchObject({ fuehrt: 'ben', amt: 3 });
  });
  it('nur Geändertes wandert', async () => {
    const { u, l: [ada, ben] } = await welt(2, 'ada', 'ben'); await u.zeit.fertig(ada.w!.uebernimm()); const d = stand(1), b = new Uint8Array(TEIL * 40); b.set(d.get('map.sqlite')!); for (let i = 0; i < 40; i++) b[i * TEIL + 50] = i + 1; d.set('map.sqlite', b); expect(await u.zeit.fertig(ada.w!.sichere(d))).toBe('gilt'); await u.zeit.bis(u.zeit.z + 3000); const vorher = new Set(ben.platte.t.keys()); expect(vorher.size).toBeGreaterThan(40); const c = b.slice(); c[TEIL * 7 + 9] = 99; d.set('map.sqlite', c); await u.zeit.fertig(ada.w!.sichere(d)); expect([...ben.platte.t.keys()].filter(a => !vorher.has(a)).length).toBe(2);
  });
  it('allein bleibt es ein Entwurf, und der gilt nur, wenn inzwischen niemand weitergespielt hat', async () => {
    const { u, chef, l: [ada, ben] } = await welt(3, 'ada', 'ben'); chef.stuerzAb(); await u.zeit.fertig(ada.w!.uebernimm()); await u.zeit.fertig(ada.w!.sichere(stand(1))); ben.stuerzAb(); expect(await u.zeit.fertig(ada.w!.sichere(stand(2)))).toBe('entwurf'); expect(gueltig(u)).toBe(1); ada.stuerzAb(); await u.zeit.bis(u.zeit.z + 25_000);
    ada.an(); expect(nummer(await u.zeit.fertig(ada.w!.uebernimm()))).toBe(2); expect(ada.w!.ungesichert).toBe(true); expect(await u.zeit.fertig(ada.w!.sichere(stand(3), true))).toBe('entwurf'); ada.stuerzAb(); ben.an(); expect(nummer(await u.zeit.fertig(ben.w!.uebernimm()))).toBe(1); ben.stuerzAb(); await u.zeit.bis(u.zeit.z + 25_000); ada.an(); expect(nummer(await u.zeit.fertig(ada.w!.uebernimm()))).toBe(1);
  });
  it('die Leitung darf allein sichern', async () => { const { u, chef } = await welt(4); await u.zeit.fertig(chef.w!.uebernimm()); expect(await u.zeit.fertig(chef.w!.sichere(stand(5), true))).toBe('gilt'); expect(gueltig(u)).toBe(5); });
});
describe('Ausfälle', () => {
  it('Teilung: Wer den Server nicht mehr erreicht, hört auf, bevor jemand anderes beginnen kann', async () => {
    const { u, l: [ada, ben, cem] } = await welt(5, 'ada', 'ben', 'cem'); await u.zeit.fertig(ada.w!.uebernimm()); await u.zeit.fertig(ada.w!.sichere(stand(1))); u.haelfte.set('ada', 1).set('cem', 1); const los = u.zeit.z, s = ada.w!.sichere(stand(2)).catch(e => e as Error); let aufgehoert = 0, begonnen = 0;
    while (!begonnen) { await u.zeit.bis(u.zeit.z + 200); if (!ada.w!.fuehre && !aufgehoert) aufgehoert = u.zeit.z; const x = await u.zeit.fertig(ben.w!.uebernimm()).catch(() => null); if (x) { begonnen = u.zeit.z; expect(nummer(x)).toBe(1); } } expect(aufgehoert).toBeGreaterThan(los); expect(aufgehoert).toBeLessThanOrEqual(begonnen); expect(await u.zeit.fertig(s)).toBeInstanceOf(Error); await u.zeit.fertig(ben.w!.sichere(stand(9)));
    u.haelfte.clear(); await expect(u.zeit.fertig(ada.w!.sichere(stand(2)))).rejects.toThrow(); expect(gueltig(u)).toBe(9); const nichts = await u.zeit.fertig(cem.w!.frisches()); expect(nichts!.fuehrt).toBe('ben');
  });
  it('fehlt ein Teil überall, geht es nicht los, statt mit einem alten Stand', async () => {
    const { u, chef, l: [ada, ben, cem] } = await welt(6, 'ada', 'ben', 'cem'); chef.stuerzAb(); cem.stuerzAb(); await u.zeit.fertig(ada.w!.uebernimm()); await u.zeit.fertig(ada.w!.sichere(stand(1), true)); ada.stuerzAb(); ben.stuerzAb(); cem.an(); await expect(u.zeit.fertig(cem.w!.uebernimm())).rejects.toThrow('gerade nicht da'); expect(kopfVon(u.server.m)!.fuehrt).toBe(''); ben.an(); expect(nummer(await u.zeit.fertig(cem.w!.uebernimm()))).toBe(1);
  });
  it('Speicher voll beim Aufheben zählt nicht als aufgehoben', async () => { const { u, chef, l: [ada, ben] } = await welt(7, 'ada', 'ben'); chef.stuerzAb(); await u.zeit.fertig(ada.w!.uebernimm()); ben.platte.voll = true; expect(await u.zeit.fertig(ada.w!.sichere(stand(1)))).toBe('entwurf'); expect(kopfVon(u.server.m)!.stand).toBe(''); });
  it('Absturz an jeder Stelle: Es gilt der alte oder der neue Stand, nie ein halber', async () => {
    const gesehen = new Set<number>(); for (let i = 0; i < 90; i++) { const { u, l: [ada, ben] } = await welt(100 + i, 'ada', 'ben'); await u.zeit.fertig(ada.w!.uebernimm()); await u.zeit.fertig(ada.w!.sichere(stand(1))); ada.w!.sichere(stand(2)).catch(() => 0); await u.zeit.bis(u.zeit.z + i * 8); ada.stuerzAb(); await u.zeit.bis(u.zeit.z + 21_000); const n = nummer(await u.zeit.fertig(ben.w!.uebernimm())); expect([1, 2]).toContain(n); expect(gueltig(u)).toBe(n); gesehen.add(n); } expect(gesehen).toEqual(new Set([1, 2]));
  }, 120_000);
  it('die Leitung setzt zurück: Wer gerade führt, kann danach nichts mehr sichern', async () => {
    const { u, chef, l: [ada] } = await welt(8, 'ada', 'ben'); await u.zeit.fertig(ada.w!.uebernimm()); await u.zeit.fertig(ada.w!.sichere(stand(1))); const alt = kopfVon(u.server.m)!.stand; await u.zeit.fertig(ada.w!.sichere(stand(2))); const fr = await u.zeit.fertig(chef.w!.frueher()); expect(fr.map(f => f.stand)).toContain(alt); const spaet = ada.w!.sichere(stand(3)).catch(() => 'abgewiesen'); await u.zeit.fertig(chef.w!.bestimme(alt)); await u.zeit.fertig(spaet); await u.zeit.bis(u.zeit.z + 500); expect(ada.w!.fuehre).toBe(false); expect(gueltig(u)).toBe(1); expect(nummer(await u.zeit.fertig(ada.w!.uebernimm()))).toBe(1);
  });
});
describe('Bösartiges', () => {
  it('ein Server, der einen alten Stand nennt oder ihn vergisst, wird bemerkt; die Leitung bringt es in Ordnung', async () => {
    const { u, chef, l: [ada, ben] } = await welt(9, 'ada', 'ben'); await u.zeit.fertig(ada.w!.uebernimm()); await u.zeit.fertig(ada.w!.sichere(stand(1))); const alt = { ...u.server.m! }; await u.zeit.fertig(ada.w!.sichere(stand(2), true)); await u.zeit.bis(u.zeit.z + 2000); u.server.m = alt; u.server.halter = ''; await expect(u.zeit.fertig(ben.w!.uebernimm())).rejects.toThrow('älteren Spielstand'); ben.stuerzAb(); ben.an(); await expect(u.zeit.fertig(ben.w!.uebernimm())).rejects.toThrow('älteren Spielstand');
    u.server.m = null; await expect(u.zeit.fertig(ada.w!.uebernimm())).rejects.toThrow('verloren'); const s = (await u.zeit.fertig(chef.w!.frueher()))[0]; await u.zeit.fertig(chef.w!.bestimme(s.stand)); expect(nummer(await u.zeit.fertig(ben.w!.uebernimm()))).toBe(2);
  });
  it('zwei verschiedene Fortsetzungen derselben Nummer fallen auf', async () => { const { u, l: [ada, ben] } = await welt(10, 'ada', 'ben'); await u.zeit.fertig(ada.w!.uebernimm()); await u.zeit.bis(u.zeit.z + 500); const k = kopfVon(u.server.m)!; await ben.w!.nimm({ nr: k.nr + 1, d: await siegel('ada').kopfZu({ ...k, nr: k.nr + 1, vor: 'gelogen' }) }); expect(ben.w!.bruch).toContain('widersprüchlich'); });
  it('ein Server, der die Gruppe spaltet, fällt auf, sobald sich beide Hälften wieder begegnen, auch nach einer Lücke', async () => {
    for (const allein of [false, true]) {
      const { u, chef, l: [ada, ben, cem] } = await welt(20, 'ada', 'ben', 'cem'); await u.zeit.fertig(ada.w!.uebernimm()); await u.zeit.fertig(ada.w!.sichere(stand(1), true)); await u.zeit.bis(u.zeit.z + 3000); const alt = { ...u.server.m! };
      // Ben ist weg, Ada spielt weiter. Danach zeigt der Server Ben die alte Marke, und Ben spielt von dort weiter, weiter als Ada.
      ben.stuerzAb(); cem.stuerzAb(); await u.zeit.fertig(ada.w!.uebernimm()); await u.zeit.fertig(ada.w!.sichere(stand(2), true)); await u.zeit.bis(u.zeit.z + 3000); ada.stuerzAb(); chef.stuerzAb(); u.server.m = alt; u.server.halter = '';
      ben.an(); cem.an(); for (const n of [3, 4, 5]) { await u.zeit.fertig(ben.w!.uebernimm()); await u.zeit.fertig(ben.w!.sichere(stand(n), true)); } await u.zeit.bis(u.zeit.z + 3000); expect(ben.w!.bruch).toBe('');
      // Ada kommt zurück und bekommt gleich die neueste Marke: Allein kann sie nicht wissen, dass sie nicht auf ihrer beruht.
      if (allein) { ben.stuerzAb(); cem.stuerzAb(); ada.an(); await u.zeit.fertig(ada.w!.frisches()); expect(ada.w!.bruch).toBe(''); ada.stuerzAb(); ben.an(); await u.zeit.fertig(ben.w!.frisches()); }
      ada.an(); await expect(u.zeit.fertig(ada.w!.uebernimm())).rejects.toThrow('zwei verschiedene Einträge'); expect(ben.w!.bruch).toContain('zwei verschiedene Einträge'); await u.zeit.bis(u.zeit.z + 1000); ben.stuerzAb(); ben.an(); await expect(u.zeit.fertig(ben.w!.uebernimm())).rejects.toThrow('zwei verschiedene');
      // Nach der Entscheidung der Leitung zählt der andere Zweig nicht mehr, auch wenn ihn jemand noch nennt.
      chef.an(); await u.zeit.bis(u.zeit.z + 1000); await u.zeit.fertig(chef.w!.bestimme(kopfVon(u.server.m)!.stand)); await u.zeit.bis(u.zeit.z + 1000); expect([ada, ben].map(p => p.w!.bruch)).toEqual(['', '']); expect(nummer(await u.zeit.fertig(ada.w!.uebernimm()))).toBe(5); expect(await u.zeit.fertig(ada.w!.sichere(stand(6), true))).toBe('gilt'); await u.zeit.bis(u.zeit.z + 3000); expect([ada, ben].map(p => p.w!.bruch)).toEqual(['', '']);
    }
  });
  it('wer nach langer Pause zurückkommt, spielt ohne Hänger weiter, ob jemand da ist oder nicht', async () => {
    for (const da of [false, true]) { const { u, chef, l: [ada, ben] } = await welt(21, 'ada', 'ben'); await u.zeit.fertig(ada.w!.uebernimm()); await u.zeit.fertig(ada.w!.sichere(stand(1), true)); await u.zeit.bis(u.zeit.z + 3000); ada.stuerzAb(); await u.zeit.fertig(chef.w!.verschliesse(true)); await u.zeit.fertig(chef.w!.verschliesse(false)); for (let n = 2; n < 6; n++) { await u.zeit.fertig(ben.w!.uebernimm()); await u.zeit.fertig(ben.w!.sichere(stand(n), true)); } await u.zeit.bis(u.zeit.z + 3000);
      const s = kopfVon(u.server.m)!.stand; ada.an(); if (!da) { await u.zeit.fertig(ada.w!.hole(s)); ben.stuerzAb(); chef.stuerzAb(); } const los = u.zeit.z; expect(nummer(await u.zeit.fertig(ada.w!.uebernimm()))).toBe(5); expect(u.zeit.z - los).toBeLessThan(2500); }
  });
  it('hat der Server alles verloren, gilt die Entscheidung der Leitung auch für die, die schon weiter waren', async () => {
    const { u, chef, l: [ada, ben] } = await welt(22, 'ada', 'ben'); await u.zeit.bis(u.zeit.z + 1000); chef.stuerzAb(); for (let n = 1; n < 5; n++) { await u.zeit.fertig(ada.w!.uebernimm()); await u.zeit.fertig(ada.w!.sichere(stand(n), true)); } await u.zeit.bis(u.zeit.z + 3000); ada.stuerzAb(); ben.stuerzAb(); u.server.m = null; chef.an(); await u.zeit.fertig(chef.w!.bestimme('')); ben.an(); await u.zeit.fertig(ben.w!.uebernimm()); await u.zeit.fertig(ben.w!.sichere(stand(9), true)); ada.an(); expect(nummer(await u.zeit.fertig(ada.w!.uebernimm()))).toBe(9); await u.zeit.bis(u.zeit.z + 3000); expect([ada, ben].map(p => p.w!.bruch)).toEqual(['', '']);
  });
  it('niemand ändert den Stand, ohne zu führen, oder setzt andere ein', async () => {
    const { u, l: [ada, ben] } = await welt(11, 'ada', 'ben', 'mia'); await u.zeit.fertig(ada.w!.uebernimm()); await u.zeit.fertig(ada.w!.sichere(stand(1), true)); await u.zeit.bis(u.zeit.z + 500); const k = kopfVon(u.server.m)!, vor = hash(u.server.m!.d); await ben.w!.nimm({ nr: k.nr + 1, d: await siegel('mia').kopfZu({ ...k, nr: k.nr + 1, amt: k.amt + 1, fuehrt: 'mia', geraet: 'x', stand: 'A'.repeat(43), vor }) }); expect(ben.w!.bruch).toContain('ohne die Welt zu führen'); await ada.w!.nimm({ nr: k.nr + 1, d: await siegel('mia').kopfZu({ ...k, nr: k.nr + 1, amt: k.amt + 1, fuehrt: 'ben', geraet: 'x', vor }) }); expect(ada.w!.bruch).toContain('andere Person');
  });
  it('was geschrieben wird, während die Welt zu ist, gilt nicht', async () => {
    const { u, chef, l: [ada, ben] } = await welt(13, 'ada', 'ben'); await u.zeit.fertig(ada.w!.uebernimm()); await u.zeit.fertig(ada.w!.sichere(stand(1), true)); await u.zeit.fertig(chef.w!.verschliesse(true)); await u.zeit.bis(u.zeit.z + 500); await expect(u.zeit.fertig(ada.w!.uebernimm())).rejects.toThrow('geschlossen'); const k = kopfVon(u.server.m)!, d = await siegel('ada').kopfZu({ welt: 'w1', nr: k.nr + 1, amt: k.amt + 1, fuehrt: 'ada', geraet: 'x', stand: k.stand, wahl: k.wahl, vor: hash(u.server.m!.d) }); expect(u.server.setze('ada', k.nr, d, {}).ok).toBe(true); await u.zeit.bis(u.zeit.z + 500); expect(ben.w!.bruch).toContain('ausgeschaltet');
    const gut = chef.w!.kopf!.stand; await u.zeit.fertig(chef.w!.bestimme(gut)); await u.zeit.fertig(chef.w!.verschliesse(false)); await u.zeit.bis(u.zeit.z + 500); expect(ben.w!.bruch).toBe(''); expect(nummer(await u.zeit.fertig(ben.w!.uebernimm()))).toBe(1);
  });
  it('falsche, ungefragte und zu große Teile bleiben draußen, fremde Dateien auch', async () => {
    const { u, l: [ada, ben] } = await welt(12, 'ada', 'ben'); await u.zeit.bis(u.zeit.z + 500); const n = ben.platte.t.size, d = new Uint8Array(50); for (const m of [{ t: 'teil', a: hash(d), d }, { t: 'teil', a: 'x', d }, { t: 'teil', a: hash(d), d: 'x' }, { t: 'will', l: Array(500).fill(hash(d)) }, { t: 'halte', s: hash(d) }, { t: 'stand', l: [null, 5] }, null, 7]) ben.hoert!('ada', m); await u.zeit.bis(u.zeit.z + 500); expect(ben.platte.t.size).toBe(n); void ada;
    for (const [name, inhalt] of [['../init.lua', d], ['worldmods/x/init.lua', d], ['world.mt', d], ['map.sqlite', d]] as const) expect(() => pruefeDateien(new Map([[name, inhalt]]))).toThrow(); expect(() => pruefeDateien(new Map([['map_meta.txt', new Uint8Array(2_000_000)]]))).toThrow();
  });
});
describe('Zufällige Abläufe', () => {
  // Zustand der ganzen Welt nach jedem Ereignis prüfen: Nummern steigen einzeln, jede gibt es einmal, der gültige Stand ist vollständig und stammt von einer Führung.
  const laeufe = Number(process.env.LAEUFE ?? 60); it(`${laeufe} Abläufe mit Teilungen, Abstürzen, Verlusten und mehreren, die führen wollen`, async () => {
    let gesichert = 0, wechsel = 0;
    for (let saat = 1; saat <= laeufe; saat++) {
      const { u, chef, l } = await welt(saat * 7919, 'ada', 'ben', 'cem', 'dia'), alle = [chef, ...l], w = u.w; let n = 0, letzte = 0; const erzeugt = new Map<number, { basis: number; wer: string }>(), basis = new Map<Person, number>(), fehler: string[] = []; u.verlust = w() * .15; let vorher = u.server.m!.nr;
      const pruefe = () => { const nr = u.server.m!.nr; if (nr === vorher) return; vorher = nr; u.server.verlauf.forEach((x, i) => { if (x.nr !== i + 1) fehler.push(`Nummer ${x.nr} an Stelle ${i + 1}`); }); const g = gueltig(u); if (g !== letzte) { const e = erzeugt.get(g); if (!e) fehler.push(`Stand ${g} hat niemand erzeugt`); /* Jeder neue Stand baut auf dem vorigen gültigen auf: Nichts Gültiges geht verloren. */ let b = e?.basis ?? -1; while (b !== letzte && erzeugt.has(b)) b = erzeugt.get(b)!.basis; if (b !== letzte) fehler.push(`Stand ${g} übergeht den gültigen Stand ${letzte}`); letzte = g; gesichert++; } };
      const schritt = async (p: Person) => { while (u.zeit.z < 200_000) { await new Promise<void>(r => { u.zeit.nach(w() * 4000, r); }); if (!p.w || !u.erreicht(p.name) && w() < .7) continue; const lauf = p.lauf; try { if (!p.w.fuehre) { if (w() < .5) continue; const d = await Promise.race([p.w.uebernimm(), new Promise<null>(r => { u.zeit.nach(40_000, () => r(null)); })]); if (d && p.lauf === lauf) { basis.set(p, nummer(d)); wechsel++; } } else { const x = ++n; erzeugt.set(x, { basis: basis.get(p)!, wer: p.name }); basis.set(p, x); await Promise.race([p.w.sichere(stand(x), w() < .15), new Promise<null>(r => { u.zeit.nach(40_000, () => r(null)); })]); } } catch { /* abgewiesen */ } } };
      const stoere = async () => { while (u.zeit.z < 200_000) { await new Promise<void>(r => { u.zeit.nach(w() * 12_000, r); }); const p = alle[Math.floor(w() * alle.length)], x = w(); if (x < .3) { if (p.w) p.stuerzAb(); else p.an(); } else if (x < .55) for (const q of alle) u.haelfte.set(q.name, w() < .5 ? 1 : 0); else if (x < .85) { u.haelfte.clear(); for (const q of alle) if (!q.w) q.an(); } } };
      for (const p of alle) void schritt(p); void stoere(); await u.zeit.bis(220_000, pruefe); expect(fehler, `Ablauf ${saat}`).toEqual([]);
      // Danach kommen alle wieder: Alle sehen denselben Stand, und es geht genau dort weiter.
      u.haelfte.clear(); u.verlust = 0; for (const q of alle) { if (q.w) q.stuerzAb(); q.an(); } await u.zeit.bis(250_000, pruefe); const koepfe = await Promise.all(alle.map(q => u.zeit.fertig(q.w!.frisches()))); expect(new Set(koepfe.map(k => k!.stand)).size, `Ablauf ${saat}`).toBe(1); const p = alle[saat % alle.length], entwurf = p.platte.n.get('entwurf') as { nr: number } | null, d = await u.zeit.fertig(p.w!.uebernimm()), g = nummer(d); if (entwurf?.nr !== u.server.m!.nr - 1) expect(g, `Ablauf ${saat}`).toBe(letzte);
    }
    expect(gesichert).toBeGreaterThan(laeufe * 2); expect(wechsel).toBeGreaterThan(laeufe * 2);
  }, 600_000);
  it('frühere Stände dünnen aus, die neuesten bleiben', () => { const M = 60_000, jetzt = 40 * 1440 * M, l = Array.from({ length: 2000 }, (_, i) => ({ nr: i, d: '', zeit: jetzt - (2000 - i) * 10 * M })), d = duenne(l, jetzt); expect(d.length).toBeLessThanOrEqual(16); expect(d.slice(-3).map(x => x.nr)).toEqual([1997, 1998, 1999]); });
});
