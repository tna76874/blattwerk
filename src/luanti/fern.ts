/** Statt der eigenen Welt ein gewöhnlicher Luanti-Server. Der Treffpunkt leitet die Spielpakete weiter und filtert sie (blattwerk-treffpunkt/docs/LUANTI.md).
 *  Hier: welcher Server gilt, wer welches Konto bekommt, und das Mitspielen. Konten liegen verschlüsselt in der Gruppe, jedes nur für die Person, der es gehört. */
import { b64, vonB64 } from '../treff/krypto'; import type { Gruppe } from '../treff/gruppe/gruppe'; import type { LuantiPost } from '../treff/gruppe/funk'; import { serverName } from '../treff/adresse'; import type { Fenster } from './dienst'; import { hoereGeuebt, sagStand, type Versuch } from '../ueben/geuebt'; import { type Auskunft, auskunftAus, type Beleg, belegeAus, fuerTreffpunkt, HOECHSTENS, nochZeit, passt as zaehltDazu, pauseBis, type Regel, regelAus, satz, warum, werte, zahl } from './fleiss';
/** Nur die Leitung schreibt das, unter lehrkraft/fern. server: der Treffpunkt, der weiterleitet. id: so heißt der Luanti-Server dort. offen: Neue dürfen sich dort selbst ein Konto anlegen. */
export interface Fernziel { server: string; id: string; name: string; an: boolean; offen: boolean; /** Treffpunkte, an denen es früher eingeschaltet war. */ frueher: string[] }
export interface Konto { name: string; pw: string }
export interface Listenkonto extends Konto { /** Steht in der Liste, wem es gehört, hilft das beim Vorschlagen. */ wer?: string }
/** neu: Der Browser der Leitung hat es erfunden, beim ersten Mal wird es angelegt. */
type Zugeteilt = Konto & { neu: boolean };
export interface Lage { server: string; id: string; name: string; offen: boolean; voll: boolean }
export const kontoname = (n: unknown): n is string => typeof n === 'string' && /^[A-Za-z0-9_-]{1,20}$/.test(n);
const kontoOk = (x: unknown): x is Konto => { const k = x as Konto; return !!k && typeof k === 'object' && kontoname(k.name) && typeof k.pw === 'string' && k.pw.length > 0 && k.pw.length <= 200 && !/[\r\n\0]/.test(k.pw); };
const zielOk = (x: unknown): x is Fernziel => { const z = x as Fernziel; return !!z && typeof z === 'object' && typeof z.server === 'string' && typeof z.id === 'string' && /^[a-z0-9-]{1,30}$/.test(z.id) && typeof z.name === 'string'; };
const texte = (x: unknown): string[] => Array.isArray(x) ? x.filter((s): s is string => typeof s === 'string') : [];

// ---- Erfundene Konten: ohne echte Namen, denn der fremde Server soll sie nicht erfahren
const TIERE = ['Otter', 'Falke', 'Igel', 'Luchs', 'Dachs', 'Biber', 'Fuchs', 'Reiher', 'Specht', 'Marder', 'Adler', 'Delfin', 'Panda', 'Tiger', 'Koala', 'Robbe', 'Eule', 'Rabe', 'Hase', 'Wolf'];
/** Gleichmäßig verteilt: Werte, die das verzerren würden, fallen weg. */
const wuerfle = (zeichen: string | string[], n: number) => { const l: string[] = [], grenze = 256 - 256 % zeichen.length; while (l.length < n) for (const x of crypto.getRandomValues(new Uint8Array(n * 2))) if (x < grenze && l.length < n) l.push(zeichen[x % zeichen.length]); return l.join(''); };
/** Den Anfang „Leitung-“ lässt der Treffpunkt nur für die Leitung zu. Ein eigener Luanti-Server mit der Mod aus docs/compose gibt solchen Konten Rechte. */
export const neuesKonto = (leitung = false): Konto => ({ name: `${leitung ? 'Leitung' : wuerfle(TIERE, 1)}-${wuerfle('abcdefghjkmnpqrstuvwxyz23456789', 7)}`, pw: wuerfle('ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz23456789', 28) });

// ---- Listen lesen
function zellen(z: string, t: string): string[] {
  if (t === ' ') return z.trim().split(/\s+/); const l: string[] = []; let w = '', drin = false; for (let i = 0; i < z.length; i++) { const c = z[i]; if (drin) { if (c !== '"') w += c; else if (z[i + 1] === '"') { w += '"'; i++; } else drin = false; } else if (c === '"' && !w.trim()) { drin = true; w = ''; } else if (c === t) { l.push(w); w = ''; } else w += c; } l.push(w); return l.map(x => x.trim());
}
const KOPF = { name: /^(benutzer|benutzername|user|username|login|konto|account|player|spieler|spielername|nutzer|nutzername|name)$/i, pw: /^(passwort|password|kennwort|pass|pw|pwd)$/i, wer: /^(schüler|schülerin|schüler\/in|schueler|person|kind|vorname|nachname|echter name|voller name|klarname|name)$/i };
/** Liest, was aus einer Tabelle kopiert oder als CSV gespeichert wurde. Trennzeichen und Kopfzeile findet es selbst. */
export function liesKonten(text: string): { konten: Listenkonto[]; fehler: string[] } {
  const zeilen = text.replace(/^\uFEFF/, '').split(/\r\n|\r|\n/).map((t, i) => ({ t, nr: i + 1 })).filter(z => z.t.trim() && !/^sep=.$/i.test(z.t.trim())), konten: Listenkonto[] = [], fehler: string[] = []; if (!zeilen.length) return { konten, fehler };
  const trenner = ['\t', ';', ',', '|', ':', ' '].map(t => ({ t, n: zeilen.filter(z => zellen(z.t, t).filter(Boolean).length >= 2).length })).reduce((a, b) => b.n > a.n ? b : a).t; let s = { name: 0, pw: 1, wer: [2] };
  const k = zellen(zeilen[0].t, trenner), p = k.findIndex(x => KOPF.pw.test(x)); if (p >= 0) { let n = k.findIndex((x, i) => i !== p && KOPF.name.test(x) && !/^name$/i.test(x)); if (n < 0) n = k.findIndex((x, i) => i !== p && KOPF.name.test(x)); if (n < 0) n = p ? 0 : 1; s = { name: n, pw: p, wer: k.flatMap((x, i) => i !== n && i !== p && KOPF.wer.test(x) ? [i] : []) }; zeilen.shift(); }
  const schon = new Set<string>(); for (const z of zeilen) { const f = zellen(z.t, trenner), x: Listenkonto = { name: f[s.name] ?? '', pw: f[s.pw] ?? '' }, wer = s.wer.map(i => f[i]).filter(Boolean).join(' ').slice(0, 80); if (wer) x.wer = wer; const klein = x.name.toLowerCase();
    if (!x.name || !x.pw) fehler.push(`Zeile ${z.nr}: Es fehlt ${x.name ? 'das Passwort' : 'der Benutzername'}.`); else if (!kontoname(x.name)) fehler.push(`Zeile ${z.nr}: „${String(x.name).slice(0, 30)}“ geht nicht. Luanti erlaubt höchstens 20 Zeichen: a bis z, Ziffern, - und _.`); else if (!kontoOk(x)) fehler.push(`Zeile ${z.nr}: Das Passwort ist zu lang.`); else if (schon.has(klein)) fehler.push(`Zeile ${z.nr}: „${x.name}“ steht zweimal in der Liste.`); else if (konten.length >= 400) { fehler.push('Mehr als 400 Konten gehen nicht.'); break; } else { schon.add(klein); konten.push(x); } }
  return { konten, fehler };
}
const glatt = (t: string) => t.toLowerCase().replace(/ä/g, 'ae').replace(/ö/g, 'oe').replace(/ü/g, 'ue').replace(/ß/g, 'ss').normalize('NFD').replace(/[^a-z0-9]/g, ''), worte = (t: string) => t.split(/[\s,.]+/).map(glatt).filter(x => x.length > 1);
/** Wie gut passt ein Konto zu einer Person? 0: gar nicht. */
function passt(k: Listenkonto, namen: string[]): number {
  let best = 0; const kn = glatt(k.name), ziffernlos = kn.replace(/\d+$/, ''), ww = k.wer ? worte(k.wer) : [], anders = ww.length > 0 && !namen.some(n => worte(n).some(x => ww.includes(x))); for (const n of namen) { const g = glatt(n), w = worte(n); if (!g) continue; if (kn === g || k.wer && glatt(k.wer) === g || ww.length > 1 && ww.length === w.length && [...ww].sort().join() === [...w].sort().join()) return 4; if (anders) continue; /* In der Liste steht jemand anderes dabei. */ if (ziffernlos === g || w.length > 1 && [w[0] + w.at(-1)!, w.at(-1)! + w[0], w[0][0] + w.at(-1)!, w[0] + w.at(-1)![0]].includes(ziffernlos)) best = Math.max(best, 3); if (w.some(x => x.length > 2 && (x === ziffernlos || ww.includes(x)))) best = Math.max(best, 2); } return best;
}
/** Nur eindeutige Vorschläge: Passt ein Konto zu zwei Personen gleich gut, bleibt es frei. */
export function schlageVor(konten: Listenkonto[], leute: { n: string; namen: string[] }[]): Map<string, Listenkonto> {
  const e = new Map<string, Listenkonto>(), weg = new Set<Listenkonto>(); for (const stufe of [4, 3, 2]) { const paare = leute.filter(p => !e.has(p.n)).flatMap(p => konten.filter(k => !weg.has(k) && passt(k, p.namen) === stufe).map(k => [p.n, k] as const)); for (const [n, k] of paare) if (paare.filter(x => x[0] === n).length === 1 && paare.filter(x => x[1] === k).length === 1) { e.set(n, k); weg.add(k); } } return e;
}

/** Gründe, die Luanti nennt: falsches Passwort (dazu 100 vom Treffpunkt: kein Konto), voll, schon da, Server hört auf. */
const FALSCH = [0, 100], VOLL = 6, SCHON = 8, AUS = [9, 11, 12], WARTEN = 5000, IP = '10.77.0.1', PORT = 30000;
export interface Haus { fenster(): Fenster | null; sag(t: string, schlimm?: boolean): void; schlaf(ms: number): Promise<void>; weck(): void; /** Warum gerade niemand hineindarf, '' : alles gut. */ zu(): string; gesperrt(): string[]; an(): boolean; geregt(): void; vonVorn(): void; schliesse(grund: string): void; chat(): string[] }
export class Fern {
  /** Wer gerade dort spielt, soweit der Treffpunkt es der Leitung gesagt hat. */ spielende: string[] = []; stoerung = ''; private sitzung: { nr: number; server: string; konto: Konto; port: number; fenster: Fenster; seit: number } | null = null; private nein = ''; private ab: () => void; private gesendet = new Map<string, string>(); private laeuft = false; private nochmal = false; private zu_ = false; private verlangt = 0; private pause = 0;
  constructor(private g: Gruppe, private h: Haus) { const a = g.hoereLuanti((s, m) => this.hoere(s, m)), b = g.leitung ? () => undefined : hoereGeuebt(v => this.geuebt(v)); this.ab = () => { a(); b(); }; }
  zu() { this.zu_ = true; this.beende(); this.ab(); if (this.sichert) { clearTimeout(this.sichert); void this.sichere(); } sagStand(''); }
  private db() { return this.g.db<unknown>('luanti'); }
  private vonLeitung(k: string) { return this.db().lies('lehrkraft/' + k, 'lehrkraft'); }
  /** Der gewählte Server, auch wenn gerade wieder die eigene Welt gilt. */
  get gewaehlt(): Fernziel | null { const x = this.vonLeitung('fern')?.w; return zielOk(x) ? { server: x.server, id: x.id, name: x.name.slice(0, 60), an: x.an === true, offen: x.offen === true, frueher: texte(x.frueher) } : null; }
  get ziel(): Fernziel | null { const z = this.gewaehlt; return z?.an ? z : null; }
  /** Konten gelten je Luanti-Server: Wechselt die Klasse zurück, sind sie noch da. */
  private fach(z: Fernziel) { return `${serverName(z.server)}|${z.id}`; }
  private zugeteilt(n: string, z = this.gewaehlt) { const e = z && this.vonLeitung(`konto-${this.fach(z)}/${n}`); return e && kontoOk(e.w) ? { k: e.w as Zugeteilt, zeit: e.zeit } : null; }
  /** Bei der Leitung: das Konto einer Person. Sonst nur das eigene. */
  konto(n: string): Zugeteilt | null { const x = this.zugeteilt(n)?.k; return x ? { name: x.name, pw: x.pw, neu: x.neu === true } : null; }
  /** Womit ich mich anmelde: Es gilt das Neuere von dem, was die Lehrkraft zugeteilt und was ich selbst eingetippt habe. */
  meins(): Konto | null { const z = this.gewaehlt; if (!z) return null; const a = this.zugeteilt(this.g.name), e = this.db().lies(`${this.g.name}/konto-${this.fach(z)}`, this.g.name); return e && kontoOk(e.w) && (!a || e.zeit > a.zeit) ? e.w : a?.k ?? null; }

  // ---- Leitung: Server wählen, Konten zuteilen
  /** Welche Luanti-Server jetzt antworten, über alle Treffpunkte der Gruppe. */
  async suche(): Promise<{ da: Lage[]; fehler: string }> {
    const da: Lage[] = [], fehler: string[] = []; await Promise.all(this.g.wegstand().filter(w => w.an).map(async w => { try { const a = await this.g.luanti(w.server).frag({ was: 'liste' }, true), d = a.d as { server?: unknown } | undefined; if (!a.ok) { fehler.push(a.f); return; } for (const x of Array.isArray(d?.server) ? d.server as Record<string, unknown>[] : []) if (typeof x.id === 'string' && typeof x.name === 'string') da.push({ server: w.server, id: x.id, name: x.name.slice(0, 60), offen: x.offen === true, voll: x.voll === true }); } catch { fehler.push('Dieser Treffpunkt ist zu alt für Luanti-Server oder antwortet nicht'); } }));
    const z = this.gewaehlt, x = z && da.find(y => y.id === z.id && serverName(y.server) === serverName(z.server)); if (z && x && x.offen !== z.offen) await this.db().setze('lehrkraft/fern', { ...z, offen: x.offen }); return { da, fehler: da.length ? '' : fehler[0] ?? '' };
  }
  /** null: wieder die Welt der Gruppe. */
  async waehle(x: Lage | null) { const alt = this.gewaehlt; if (!x) { if (alt) await this.db().setze('lehrkraft/fern', { ...alt, an: false }); } else await this.db().setze('lehrkraft/fern', { server: x.server, id: x.id, name: x.name, an: true, offen: x.offen, frueher: [...new Set([...alt?.frueher ?? [], ...(alt ? [alt.server] : [])])].filter(s => serverName(s) !== serverName(x.server)).slice(-5) } satisfies Fernziel); this.spielende = []; await this.gleicheAb(); }
  get liste(): Listenkonto[] { const z = this.gewaehlt, l = z && this.vonLeitung(`konten-${this.fach(z)}`)?.w; return Array.isArray(l) ? l.filter(kontoOk) as Listenkonto[] : []; }
  /** Nimmt eine Liste dazu. Gleiche Namen bekommen das neue Passwort, auch bei wem sie schon zugeteilt sind. */
  async nimmListe(neu: Listenkonto[]) { const z = this.gewaehlt; if (!z || !neu.length) return; const m = new Map([...this.liste, ...neu].map(k => [k.name.toLowerCase(), k])); await this.db().setze(`lehrkraft/konten-${this.fach(z)}`, [...m.values()].slice(0, 400), 'ich'); for (const { name } of this.g.kennungen()) { const k = this.konto(name), x = k && neu.find(y => y.name === k.name); if (x && x.pw !== k.pw) await this.lege(z, name, { ...x, neu: false }); } await this.gleicheAb(); }
  async leereListe() { const z = this.gewaehlt; if (z) await this.db().setze(`lehrkraft/konten-${this.fach(z)}`, [], 'ich'); }
  private lege(z: Fernziel, n: string, k: Zugeteilt) { return this.db().setze(`lehrkraft/konto-${this.fach(z)}/${n}`, { name: k.name, pw: k.pw, neu: k.neu }, [n]); }
  /** null: kein Konto von der Lehrkraft. Ein Konto gehört immer nur einer Person, wer es vorher hatte, verliert es. */
  async teile(zu: Map<string, Listenkonto | null>) { const z = this.gewaehlt; if (!z) return; for (const [n, k] of zu) { if (k) for (const { name } of this.g.kennungen()) if (name !== n && this.konto(name)?.name.toLowerCase() === k.name.toLowerCase()) await this.db().loesche(`lehrkraft/konto-${this.fach(z)}/${name}`); if (k) await this.lege(z, n, { ...k, neu: false }); else await this.db().loesche(`lehrkraft/konto-${this.fach(z)}/${n}`); } await this.gleicheAb(); }
  /** Freie Konten aus der Liste, in ihrer Reihenfolge. */
  frei(): Listenkonto[] { const weg = new Set(this.g.kennungen().map(x => this.konto(x.name)?.name.toLowerCase())); return this.liste.filter(k => !weg.has(k.name.toLowerCase())); }
  /** Wer noch keines hat. Erfundene zählen nicht, solange eine Liste da ist. */
  ohne(): string[] { return this.g.kennungen().filter(x => { const k = this.konto(x.name); return x.name !== this.g.name && (!k || k.neu); }).map(x => x.name).sort(); }
  vorschlag() { const o = new Set(this.ohne()); return schlageVor(this.frei(), this.g.kennungen().filter(x => o.has(x.name)).map(x => ({ n: x.name, namen: [x.name, this.g.nenne(x.name), x.echt].filter(Boolean) }))); }
  derReihe() { const f = this.frei(); return new Map(this.ohne().slice(0, f.length).map((n, i) => [n, f[i]])); }

  /** Sagt dem Treffpunkt, was gilt, und sorgt bei offener Registrierung dafür, dass alle ein Konto haben. Läuft im Browser der Leitung, sooft sich etwas ändert. */
  async gleicheAb(): Promise<void> {
    if (!this.g.wurzel || !this.g.bereit) return; if (this.laeuft) { this.nochmal = true; return; } this.laeuft = true;
    try { do { this.nochmal = false; await this.gleicheAb_(); } while (this.nochmal && !this.zu_); } catch (e) { console.warn('Luanti:', e); this.stoerung = (e as Error).message; } finally { this.laeuft = false; } this.h.geregt();
  }
  private async gleicheAb_() {
    const z = this.gewaehlt; if (!z) return; const leute = this.g.kennungen(); if (!z.an || !this.h.an()) this.spielende = []; if (z.an && z.offen && this.h.an()) for (const { name } of leute) if (!this.konto(name)) { await this.lege(z, name, { ...neuesKonto(name === this.g.name), neu: true }); if (this.zu_) return; }
    const gesperrt = this.h.gesperrt(), auf = JSON.stringify({ server: z.id, an: z.an && this.h.an(), ...(this.regel.an ? { zeiten: fuerTreffpunkt(this.regel, Object.fromEntries(leute.flatMap(x => { const m = this.personen[x.name]; return m === undefined ? [] : [[x.id, m]]; }))) } : {}), weg: Object.fromEntries(leute.filter(x => gesperrt.includes(x.name)).map(x => [x.id, 0])), konten: Object.fromEntries(leute.flatMap(x => { const k = this.konto(x.name); return k ? [[x.id, { name: k.name, neu: k.neu }]] : []; })) });
    this.stoerung = ''; for (const w of this.g.wegstand()) { const n = serverName(w.server), hier = n === serverName(z.server), inhalt = hier ? auf : JSON.stringify({ server: '', an: false }); if (!hier && !z.frueher.some(s => serverName(s) === n) || !w.an || this.gesendet.get(n) === inhalt) continue; try { const a = await this.g.luanti(w.server).frag({ was: 'setze', inhalt }, true); if (a.ok) { this.gesendet.set(n, inhalt); if (hier) this.kannZeiten = (a.d as { zeiten?: unknown } | undefined)?.zeiten === true; } else if (hier) this.stoerung = a.f; } catch (e) { if (hier) this.stoerung = (e as Error).message; } }
    if (!this.stoerung && this.regel.an && !this.kannZeiten) this.stoerung = 'Dieser Treffpunkt ist zu alt für Spielzeiten. Sie gelten erst, wenn er aktualisiert ist';
    if (z.an && !this.g.wegstand().some(w => w.an && serverName(w.server) === serverName(z.server))) this.stoerung = 'Der Treffpunkt, der weiterleitet, ist gerade nicht erreichbar';
  }
  async holeSpielende() { const z = this.ziel; if (!z || !this.g.wurzel) return this.spielende = []; try { const a = await this.g.luanti(z.server).frag({ was: 'spielt' }, true), ids = (a.d as { spielt?: unknown } | undefined)?.spielt; if (a.ok && Array.isArray(ids)) this.spielende = [...new Set(this.g.kennungen().filter(x => ids.includes(x.id)).map(x => x.name))].sort(); } catch { this.spielende = []; } return this.spielende; }
  /** Trennt sofort, niemand genannt: alle. Hineingehen kann man danach wieder, außer mit einer Sperre. */
  async trenne(namen: string[] = []) { const z = this.ziel; if (!z) return; const ids = this.g.kennungen().filter(x => namen.includes(x.name)).map(x => x.id); if (namen.length && !ids.length) return; const a = await this.g.luanti(z.server).frag({ was: 'raus', ids }, true); if (!a.ok) throw new Error(a.f); await this.holeSpielende(); this.h.geregt(); }

  // ---- Spielzeiten (fleiss.ts)
  /** Wie es bei mir steht, soweit der Treffpunkt es gesagt hat. */ auskunft: Auskunft | null = null; private kannZeiten = true; private heute: { tag: string; l: Beleg[] } = { tag: '', l: [] }; private sichert: ReturnType<typeof setTimeout> | 0 = 0; private gefragt = '';
  get regel(): Regel { return regelAus(this.vonLeitung('zeiten')?.w); }
  /** Eigene Minuten am Tag je Person, 0: ohne Grenze. Steht nur bei der Leitung, damit niemand die Grenzen der anderen sieht. */
  get personen(): Record<string, number> { const x = this.vonLeitung('zeiten-person')?.w; return x && typeof x === 'object' ? Object.fromEntries(Object.entries(x).filter(([, m]) => typeof m === 'number' && m >= 0 && m <= 1440)) : {}; }
  async setzeRegel(r: Regel) { await this.db().setze('lehrkraft/zeiten', r); await this.gleicheAb(); }
  async setzePerson(n: string, m: number | null) { const p = { ...this.personen }; if (m === null) delete p[n]; else p[n] = m; await this.db().setze('lehrkraft/zeiten-person', p, 'ich'); await this.gleicheAb(); }
  private get tag() { return new Date(this.g.jetzt()).toLocaleDateString('sv-SE'); }
  belege(n: string): Beleg[] { return belegeAus(this.db().lies(`${n}/fleiss-${this.tag}`, n)?.w); }
  /** Bei der Leitung: wie es bei allen steht, die heute gespielt oder geübt haben. */
  async holeZeiten(): Promise<Map<string, Auskunft>> { const z = this.ziel, m = new Map<string, Auskunft>(); if (!z) return m; const a = await this.g.luanti(z.server).frag({ was: 'zeiten' }, true); for (const { id, name } of this.g.kennungen()) { const x = a.ok ? auskunftAus((a.d as Record<string, unknown> | undefined)?.[id]) : null; if (x) m.set(name, x); } return m; }
  private merkeAuskunft(a: Auskunft) { this.auskunft = a; this.h.geregt(); }
  /** Meine Versuche von heute, auch die von einem anderen Gerät. */
  private meine(): Beleg[] { if (this.heute.tag !== this.tag) this.heute = { tag: this.tag, l: [] }; const k = (b: Beleg) => `${b.z} ${b.n} ${b.v}`, da = new Set(this.heute.l.map(k)); for (const b of this.belege(this.g.name)) if (!da.has(k(b))) this.heute.l.push(b); this.heute.l.sort((a, b) => a.z - b.z); return this.heute.l; }
  /** Fragt nach meiner Spielzeit und meldet dabei, wie viele Übungen heute zählen. Ruhig oft aufrufen: Gefragt wird nur, wenn sich etwas geändert hat. */
  async frageZeit(neu = true) { const z = this.ziel, r = this.regel; if (this.g.leitung || !z || !r.an) { if (this.auskunft) { this.auskunft = null; this.h.geregt(); } this.gefragt = ''; sagStand(''); return; } const n = r.aufgaben ? zahl(this.meine(), r) : 0, k = JSON.stringify([z.server, z.id, r, n, this.tag]); if (!neu && k === this.gefragt) return; this.gefragt = k; try { const a = await this.g.luanti(z.server).frag({ was: 'zeit', nr: n }), x = a.ok ? auskunftAus(a.d) : null; if (x) { this.merkeAuskunft(x); if (r.aufgaben) sagStand(nochZeit(x)); } } catch { this.gefragt = ''; } }
  private geuebt(v: Versuch) {
    const r = this.regel; if (!this.ziel || !r.an || !r.aufgaben || !zaehltDazu(r, v.n)) return; const l = this.meine(); if (l.length >= HOECHSTENS) return; const roh = JSON.stringify(v.a) ?? ''; l.push({ ...v, a: roh.length > 2000 ? null : v.a, z: this.g.jetzt() }); const u = werte(l, r).at(-1)!, pause = pauseBis(l, r); clearTimeout(this.sichert); this.sichert = setTimeout(() => void this.sichere(), 1000);
    sagStand(satz(pause > this.g.jetzt() ? 'pause' : u)); void this.frageZeit().then(() => { const a = this.auskunft; if (a) sagStand(`${satz(pause > this.g.jetzt() ? 'pause' : u)} ${a.rest === 0 ? warum(a) : nochZeit(a)}`); });
  }
  private async sichere() { this.sichert = 0; const h = this.heute, ich = this.g.name; try { if (h.l.length) await this.db().setze(`${ich}/fleiss-${h.tag}`, h.l, ['lehrkraft']); const alt = new Date(this.g.jetzt() - 7 * 86400_000).toLocaleDateString('sv-SE'); for (const e of this.db().alle()) if (e.k.startsWith(`${ich}/fleiss-`) && e.k.slice(-10) < alt) await this.db().loesche(e.k); } catch (e) { console.warn('Luanti:', e); } }

  // ---- Mitspielen
  get spielt() { return !!this.sitzung; }
  /** Jemand öffnet das Spiel neu: Alte Fehler zählen nicht mehr. */
  frisch() { this.nein = ''; this.pause = 0; }
  /** Name und Passwort, die jemand selbst eingetippt hat. */
  async tippe(x: unknown) { const z = this.ziel; if (!z) return; if (x && kontoOk(x)) { this.nein = ''; await this.db().setze(`${this.g.name}/konto-${this.fach(z)}`, { name: x.name, pw: x.pw }, 'ich').catch(e => { this.nein = (e as Error).message + '.'; }); } else if (x) this.nein = 'Der Benutzername hat höchstens 20 Zeichen: a bis z, Ziffern, - und _. Auch das Passwort darf nicht fehlen.'; else this.nein = ''; this.verlangt++; this.h.weck(); }
  async beginne(gilt: () => boolean, f: Fenster) {
    let gezeigt = ''; if (this.pause) { await this.h.schlaf(this.pause); this.pause = 0; } while (gilt()) {
      const z = this.ziel, zu = this.h.zu(); if (!z) return; if (zu) { this.h.schliesse(zu); return; }
      if (!this.g.wegstand().some(w => w.an && serverName(w.server) === serverName(z.server))) { this.h.sag('Der Treffpunkt ist gerade nicht erreichbar. Einen Moment …'); await this.h.schlaf(2000); continue; }
      const k = this.meins(), form = !k || this.nein; if (form) { const t = this.nein || (z.offen ? 'Dein Konto wird gerade angelegt. Das geht, sobald deine Lehrkraft in Blattwerk ist.' : 'Du hast noch kein Konto für diesen Luanti-Server. Sag deiner Lehrkraft Bescheid. Hast du schon eines, gib es hier ein.'), jetzt = `${t} ${k?.name} ${this.verlangt}`; if (jetzt !== gezeigt) { gezeigt = jetzt; this.h.sag(t); f.an({ a: 'anmelden', t, name: k?.name ?? '', warte: !k && !this.nein && z.offen }); } const war = JSON.stringify(k), v = this.verlangt; await this.h.schlaf(2000); if (this.verlangt === v && JSON.stringify(this.meins()) !== war) this.nein = ''; continue; }
      this.h.sag('Verbinde mit dem Luanti-Server …'); let a; try { a = await this.g.luanti(z.server).frag({ was: 'auf' }, this.g.leitung); } catch (e) { a = { ok: false, nr: 0, f: (e as Error).message }; } if (!gilt()) { if (a.ok) this.g.luanti(z.server).spiel(a.nr, null); return; }
      const keine = !a.ok && 'd' in a ? auskunftAus(a.d) : null; if (keine?.rest === 0) { this.merkeAuskunft(keine); this.h.schliesse(warum(keine)); return; }
      if (!a.ok) { this.h.sag(`${a.f}. Es geht von selbst weiter.`); await this.h.schlaf(/Minute/.test(a.f) ? 20_000 : WARTEN); continue; }
      this.sitzung = { nr: a.nr, server: serverName(z.server), konto: k, port: 0, fenster: f, seit: Date.now() }; this.h.sag(`Du spielst auf dem Luanti-Server „${z.name}“.`); f.an({ a: 'start', rolle: 'fern', name: this.g.name, leitet: this.g.leitung, konto: { name: k.name, pw: k.pw }, befehle: this.g.leitung, ablage: this.fach(z), titel: z.name, ip: IP, port: PORT, chat: this.h.chat() }); this.h.geregt(); return;
    }
  }
  beende() { const s = this.sitzung; if (!s) return; this.sitzung = null; this.g.luanti(s.server).spiel(s.nr, null); }
  /** Pakete aus dem Spiel. Wohin sie gehen, bestimmt nur der Treffpunkt. */
  verschicke(l: unknown) { const s = this.sitzung; if (!s || !Array.isArray(l)) return; let p: string[] = []; for (const [ip, , von, d] of l as [string, number, number, Uint8Array][]) { if (ip !== IP || !(d instanceof Uint8Array) || d.length > 1500 || !Number.isInteger(von)) continue; s.port = von; p.push(b64(d)); if (p.length >= 200) { this.g.luanti(s.server).spiel(s.nr, p); p = []; } } if (p.length) this.g.luanti(s.server).spiel(s.nr, p); }
  private hoere(server: string, m: LuantiPost) {
    if (m.was === 'da') { this.gesendet.delete(server); void this.gleicheAb(); void this.frageZeit(); return; } if (m.was === 'zeit') { const z = this.ziel, a = auskunftAus(m.d); if (z && a && serverName(z.server) === server) { this.merkeAuskunft(a); if (this.sitzung && a.rest > 0) this.h.sag(nochZeit(a)); } return; } const s = this.sitzung; if (!s || s.server !== server) return; if (m.was === 'weg') { this.sitzung = null; this.h.sag('Die Verbindung zum Treffpunkt ist weg. Es geht gleich weiter.'); this.h.vonVorn(); return; } if (m.nr !== s.nr) return;
    if (m.was === 'p') { if (!s.port) return; const l: [string, number, number, Uint8Array][] = []; for (const x of m.p ?? []) try { l.push([IP, s.port, PORT, vonB64(x)]); } catch { /* unlesbar */ } s.fenster.an({ a: 'rein', l }); return; }
    if (m.was === 'zu') { this.sitzung = null; void this.vorbei(m.f ?? '', m.d as { code?: number; text?: string } | undefined, s); }
  }
  /** Der Treffpunkt hat die Sitzung beendet. Je nach Grund geht es von selbst weiter, oder jemand muss etwas tun. */
  private async vorbei(grund: string, d: { code?: number; text?: string } | undefined, s: { konto: Konto; fenster: Fenster; seit: number }) {
    const text = typeof d?.text === 'string' ? d.text.replace(/\p{Cc}/gu, ' ').slice(0, 300) : '', code = d?.code ?? -1, vonVorn = (t: string) => { this.h.sag(t); this.h.vonVorn(); };
    if (grund === 'getrennt' && this.auskunft?.rest === 0) { this.h.schliesse(warum(this.auskunft)); return; }
    if (grund === 'getrennt') { this.h.sag('Einen Moment …'); await this.h.schlaf(1500); /* Der Grund kommt über die Gruppe und kann etwas später da sein. */ if (this.sitzung || this.zu_ || this.h.fenster() !== s.fenster) return; const zu = this.h.zu(), k = this.meins(); if (zu) this.h.schliesse(zu); else if (!this.ziel) this.h.schliesse('Die Lehrkraft hat gewechselt, wo ihr spielt. Geh noch einmal hinein.'); else if (JSON.stringify(k) !== JSON.stringify(s.konto)) vonVorn('Du hast ein anderes Konto bekommen. Gleich geht es weiter.'); else this.h.schliesse('Die Verbindung wurde getrennt: von deiner Lehrkraft, oder weil du an einem anderen Gerät spielst.'); return; }
    if (grund === 'abgelehnt' && !AUS.includes(code) || grund === 'fremd') { if (grund === 'fremd') this.nein = `Der Benutzername „${s.konto.name}“ gehört hier jemand anderem.`; else if (FALSCH.includes(code)) this.nein = `Name oder Passwort stimmen nicht${code ? ', oder es gibt das Konto noch nicht' : ''}. Sag deiner Lehrkraft Bescheid oder gib beides selbst ein.`; else if (code === VOLL || code === SCHON) { this.pause = code === VOLL ? 10_000 : 4000; vonVorn(code === VOLL ? 'Der Luanti-Server ist gerade voll. Es geht von selbst weiter, sobald Platz ist.' : 'Du bist dort noch angemeldet. Gleich geht es weiter.'); return; } else if (Date.now() - s.seit > 30_000) { this.h.schliesse(`Der Luanti-Server hat dich hinausgeschickt.${text ? ` Er schreibt: „${text}“` : ''}`); return; } else this.nein = `Der Luanti-Server lässt dich gerade nicht hinein.${text ? ` Er schreibt: „${text}“` : ''} Stimmt der Benutzername?`; vonVorn(this.nein); return; }
    vonVorn(grund === 'zeit' ? 'Du spielst schon sehr lange am Stück. Gleich geht es weiter.' : 'Der Luanti-Server antwortet gerade nicht. Es geht von selbst weiter, sobald er wieder da ist.');
  }
}
