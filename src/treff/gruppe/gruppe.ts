/** Eine Gruppe, die bei ihren Mitgliedern lebt. Jeder Browser hält alle Stücke (versiegelt, lesbar nur für die Gemeinten) und gleicht sie
 *  mit jedem ab, der gerade da ist. Server vermitteln nur; es dürfen mehrere sein, im Schulnetz und im
 *  Internet zugleich, denn alle halten denselben Stand. Darauf bauen Chat, Runden, Arbeitsstand und jede weitere Anwendung (datenbank.ts) auf. */
import { kurz, liesServer, schreibeServer, serverName, vereine } from '../adresse'; import { b64, sha, bytes, RUFZEICHEN, text, verbinde, vonB64 } from '../krypto'; import type { Post, Punkte, Raum, Runde } from '../treff';
import { echteQuittung, aes, type B, type Einladung, echt, Fluechtig, Ich, kennung, type Karte, type Klartext, oeffne, pruefeKarte, pruefeZeichen, satz, schreibeEinladung, type Stueck, versiegle, Wurzel } from './schluessel';
import { type Funk, type Funker, funke, type LuantiFrage, type LuantiPost, type Zettel } from './funk'; import { type Lager, lager } from './lager'; import { type An, type Sammlung, Verzeichnis } from './datenbank'; import { neuePin, Pforte } from './einwahl'; import { menschenAus } from './liste'; import { wuerfle } from '../krypto';
import { geht } from './regeln'; import { kantenVon, LEITSTELLE, wegVon } from './netzplan';

export interface Regeln { dienste: Record<string, boolean>; /** Wer nichts in den Chat schreiben darf, außer an die Leitung: Name → seit wann. */ stumm?: Record<string, number> }
export interface Raumblatt { name: string; /** So heißt die Leitung für alle. Ihre Kennung bleibt „lehrkraft“, daran hängen Unterschriften und Rechte. */ leitname?: string; /** Kennung -> Name, wie ihn alle sehen. Setzt nur die Leitung. */ namen?: Record<string, string>; server: string[]; topologie: string; pause: boolean; aus: string[]; regeln: Regeln; karten: Karte[]; gesperrt: Record<string, number>; e: number }
/** da: wann zum ersten Mal da. pin: kam mit PIN statt mit eigenem Link. geprueft: wann ausgewiesen. */
export interface Mensch { id: string; name: string; echt: string; person: string; gesperrt?: number; da?: number; pin?: boolean; geprueft?: number }
/** Verbindung zu einem Server. ich: eigene Nummer dort. */
interface Weg { server: string; funk: Funk | null; laeuft: boolean; an: boolean; ich: number; sitzung: Fluechtig; uhr?: ReturnType<typeof setTimeout>; fehl: number; tuer: string }
interface Gegenueber { v: Weg; nr: number; id: string; karte?: Karte; schl?: CryptoKey; reihe: Promise<unknown>; raus: number; rein: number; teile: B[]; summe: number; holt: string[]; wo: string; eph: string; /** Wie viele Pakete im flüchtigen Kanal noch erlaubt sind. */ eimer?: Record<string, { n: number; b: number; z: number }> }
/** wem: Name oder „alle“. */
export interface Kanal { an(wem: string, d: unknown): number; hoere(f: (von: string, d: unknown) => void): () => void }
type Fassung = [p: string, z: number, s: string];
/** Ein Duell, bei dem alle mitmachen können. */
const ALLE = 'alle';
const LEER: Raumblatt = { name: '', server: [], topologie: 'stern', pause: false, aus: [], regeln: { dienste: { chat: true, mail: true, spiel: true, web: true, text: true, duell: true } }, karten: [], gesperrt: {}, e: 0 };
/** Grenzen, damit niemand den anderen den Speicher füllt. */
export const JE_MITGLIED = 15_000_000, JE_STUECK = 4_500_000, STUECKE = 4000; const POST = 200, SCHUB = 700_000, HOECHST = 9_000_000, VORAUS = 10 * 60_000, KLEIN = 4000; /** Je Person im flüchtigen Kanal: Zeichen je Paket, Pakete auf einmal und je Sekunde. */ const KANALPAKET = 8000, KANALSTOSS = 600, KANALRATE = 200;
/** Luanti schickt gebündelt: wenige, große Pakete. Es hat eigene Grenzen, damit weder das Spiel andere Anwendungen ausbremst noch umgekehrt. zeichen: je Sekunde, das Vierfache auf einmal.
 *  sparsam: je Person nur über einen Server. luanti-welt trägt Teile des Spielstands und hängt am selben Schalter wie luanti. */
const GRENZEN: Record<string, { paket: number; stoss: number; rate: number; zeichen: number; sparsam?: true }> = { luanti: { paket: 120_000, stoss: 300, rate: 80, zeichen: 2_000_000, sparsam: true }, 'luanti-welt': { paket: 280_000, stoss: 200, rate: 60, zeichen: 2_000_000, sparsam: true } }, ANDERE = { paket: KANALPAKET, stoss: KANALSTOSS, rate: KANALRATE, zeichen: Infinity };
const neuer = (a: Pick<Stueck, 'z' | 's'>, b: Pick<Stueck, 'z' | 's'>) => a.z !== b.z ? a.z > b.z : a.s.slice(0, 12) > b.s.slice(0, 12), PLATZ = /^[\w:~=-]{1,90}$/, laenge = (x: Stueck) => (x.c?.length ?? 0) + x.w.length * 80 + 300;
class Nein extends Error {}

export class Gruppe {
  id = ''; blatt: Raumblatt = LEER; get verbunden() { return [...this.wege.values()].some(v => v.an); } offen = true; wurzel: Wurzel | null = null; pforte: Pforte | null = null; /** Warum die letzte Tür zuging. */ pfortenende = ''; readonly verzeichnis = new Verzeichnis(this); menschen: Mensch[] = [];
  /** Wie beim Treffpunkt: Meldungen an die Oberfläche. */
  private hoert: ((t: string, d: never) => void) | null = null; private wartend: [string, never][] = [];
  get melde() { return this.hoert ?? ((t: string, d: never) => { this.wartend.push([t, d]); }); } set melde(f: (t: string, d: never) => void) { this.hoert = f; this.wartend.splice(0).forEach(([t, d]) => f(t, d)); } ende: () => void = () => 0; geregt: () => void = () => 0;
  private ichs: Ich[] = []; private pub!: B; private tor!: CryptoKey; private raeume = new Map<number, CryptoKey>(); private karten = new Map<string, Karte>(); private stuecke = new Map<string, Map<string, Stueck & { l: number }>>(); private zu_ = new Set<string>();
  private post = new Map<string, Post>(); private nr = 0; private runden = new Map<string, Runde>(); private punkte = new Map<string, Punkte & { id: string; a: string }>();
  private wege = new Map<string, Weg>(); private da = new Map<string, Gegenueber>(); private versatz = 0; private takt: ReturnType<typeof setInterval> | undefined; private unterwegs = new Map<string, string>(); private letzte = 0; private annahme: Promise<unknown> = Promise.resolve(); private drin = false; private wach = () => { for (const v of this.wege.values()) { v.fehl = 0; void this.verbinde(v); } };
  private constructor(readonly e: Einladung, private l: Lager, private funker: Funker) {}
  get ich() { return this.ichs[0]; } get name() { return this.e.karte.n; } get leitung() { return !!this.e.karte.l; }
  jetzt() { return this.letzte = Math.max(Date.now() + this.versatz, this.letzte + 1); }

  static async oeffne(e: Einladung, w: { lager?: Lager; funker?: Funker; wurzel?: B; merken?: boolean } = {}): Promise<Gruppe> {
    const g = new Gruppe(e, w.lager ?? lager(), w.funker ?? funke); g.id = await kennung(e.pub); g.pub = e.pub; g.tor = await aes(e.tor); g.raeume.set(e.e, await aes(e.raum)); g.ichs = [await Ich.aus(e.id, e.e2e)]; g.karten.set(e.id, e.karte); g.blatt = { ...LEER, name: e.name, server: e.server, e: e.e };
    if (w.wurzel) { g.wurzel = await Wurzel.aus(w.wurzel); if (g.wurzel.gruppe !== g.id) throw new Error('Dieser Leitungsschlüssel gehört zu einer anderen Gruppe.'); }
    const alt = (await g.l.gruppen()).find(x => x.id === g.id), merken = w.merken ?? !!alt?.einladung; await g.l.merke(merken ? { id: g.id, server: e.server, name: e.name, einladung: schreibeEinladung(e), ...(w.wurzel ? { wurzel: b64(w.wurzel) } : alt?.wurzel ? { wurzel: alt.wurzel } : {}) } : { id: g.id, server: e.server });
    for (const z of await g.l.karten(g.id)) try { await g.lerne(JSON.parse(text(await entschluessle(g.tor, vonB64(z), 'karte'))) as Karte, false); } catch { /* unlesbar */ }
    for (const x of await g.l.stuecke(g.id)) g.halte(x); await g.lies([...g.alle()]); await g.lies([...g.zu_].map(k => g.finde(k)!).filter(Boolean)); return g;
  }
  private *alle() { for (const m of this.stuecke.values()) yield* m.values(); }
  private finde(k: string) { const [a, p] = k.split(' '); return this.stuecke.get(a)?.get(p); }
  /** Im Speicher bleibt von großen Stücken nur der Kopf, der Inhalt liegt in der Datenbank. */
  private halte(x: Stueck) { const m = this.stuecke.get(x.a) ?? new Map<string, Stueck & { l: number }>(); this.stuecke.set(x.a, m); m.set(x.p, { ...x, c: x.c.length > KLEIN ? '' : x.c, l: laenge(x) }); }
  private async ganz(x: Stueck) { return x.c ? x : await this.l.hole(this.id, x.a, x.p); }
  private async lerne(k: Karte, sichern = true) { if (this.karten.has(k.i)) return true; if (!pruefeKarte(this.id, this.pub, k)) return false; const { i, n, s, d, l, z } = k; this.karten.set(i, { i, n, s, d, ...(l ? { l } : {}), z }); if (sichern) await this.l.setzeKarte(this.id, i, b64(await verschliesse(this.tor, bytes(JSON.stringify(this.karten.get(i))), 'karte'))); return true; }

  // ---- Stücke annehmen und lesen
  private darfNicht(a: string, z: number) { const g = this.blatt.gesperrt[a]; return g !== undefined && z > g; }
  /** Nimmt ein Stück an, wenn es echt und neuer ist. Alles wird geprüft, denn es kann von jedem kommen. */
  async nimm(x: Stueck): Promise<boolean> { const r = this.annahme.then(() => this.pruefeUndNimm(x)); this.annahme = r.catch(() => 0); return r; }
  private async pruefeUndNimm(x: Stueck): Promise<boolean> {
    if (!x || typeof x.a !== 'string' || typeof x.p !== 'string' || !PLATZ.test(x.p) || !Number.isSafeInteger(x.z) || x.z <= 0 || !Number.isSafeInteger(x.e) || !Array.isArray(x.an) || !Array.isArray(x.w) || x.an.length > 400 || [...x.an, ...x.w, x.c, x.s].some(t => typeof t !== 'string') || x.c.length > JE_STUECK) return false;
    const von = this.karten.get(x.a), m = this.stuecke.get(x.a), alt = m?.get(x.p); if (!von || this.darfNicht(x.a, x.z) || x.z > Date.now() + this.versatz + VORAUS || alt && !neuer(x, alt)) return false;
    let summe = laenge(x) - (alt?.l ?? 0); if (m) for (const y of m.values()) summe += y.l; if (summe > JE_MITGLIED * (von.l ? 3 : 1) || !alt && (m?.size ?? 0) >= STUECKE) return false;
    const y: Stueck = { a: x.a, p: x.p, z: x.z, e: x.e, an: x.an, w: x.w, c: x.c, s: x.s }; if (!echt(this.id, y, von)) return false;
    if (!this.offen) return false; await this.l.setze(this.id, y); this.halte(y); await this.lies([y], true); return true;
  }
  private async klar(x: Stueck) {
    const von = this.karten.get(x.a); if (!von) return null; if (!x.an.length && !this.raeume.has(x.e)) { this.zu_.add(`${x.a} ${x.p}`); return null; }
    try { let y: Stueck | undefined; for (const i of x.an.length ? this.ichs : [this.ich]) { if (x.an.length && !x.an.includes(await i.marke(von.d, `${this.id} ${x.a} ${x.p} ${x.z}`))) continue; y ??= await this.ganz(x); return y ? await oeffne(this.id, i, y, von, this.raeume.get(x.e)) : null; } } catch { /* unlesbar */ } return null;
  }
  private async lies(l: Stueck[], neu = false) {
    const raumblatt = (x: Stueck) => x.p === 'raum' || x.p === 'schluessel' || x.p.startsWith('erbe:'); let blatt = false;
    for (const x of [...l].sort((a, b) => Number(raumblatt(b)) - Number(raumblatt(a)) || a.z - b.z)) {
      if (x.p.startsWith('s:')) { if (neu && this.ichs.some(i => i.id === x.a) && !this.schreibt) { this.standNeu = true; clearTimeout(this.standUhr); this.standUhr = setTimeout(() => this.melde('raum', this.raum() as never), 300); } continue; } /* Arbeitsstand: nur auf Nachfrage */ const k = `${x.a} ${x.p}`, von = this.karten.get(x.a), r = await this.klar(x); if (!r || !von) { if (x.p.startsWith('a:')) this.verzeichnis.vergiss(k); continue; } this.zu_.delete(k); const d = r.klar as never as Record<string, never> & { t: string }, chef = !!von.l; if (d.t === 'db') { this.verzeichnis.nimm(k, d.app, { k: d.k, w: d.w as unknown, von: von.n, zeit: x.z, an: x.an.length ? Array.isArray(d.an) ? d.an : [von.n] : 'alle' }, chef); continue; }
      if (chef && d.t === 'raum' && x.p === 'raum') { const b = d as never as Raumblatt; this.blatt = { ...LEER, ...b, regeln: { ...LEER.regeln, ...b.regeln } }; for (const c of b.karten) await this.lerne(c); blatt = true; }
      else if (chef && d.t === 'schluessel' && x.p === 'schluessel') { for (const [e, s] of Object.entries(d.k as Record<string, string>)) if (!this.raeume.has(+e)) this.raeume.set(+e, await aes(vonB64(s))); const w = [...this.zu_].map(q => this.finde(q)).filter(y => y && this.raeume.has(y.e)) as Stueck[]; if (neu && w.length) await this.lies(w, true); }
      else if (chef && d.t === 'erbe') { const alt = await Ich.aus(d.alt, vonB64(d.e2e)); if (!this.ichs.some(i => i.id === alt.id)) { this.ichs.push(alt); this.standNeu = true; if (neu) await this.lies([...this.alle()].filter(y => y.an.length && y.p !== 'schluessel' && !y.p.startsWith('erbe:')), true); } }
      else if (chef && d.t === 'menschen' && this.wurzel) { this.menschen = d.l; blatt = true; }
      else if (d.t === 'post') this.postet(k, von, x, d); else if (d.t === 'runde') this.rundeNeu(von, x, d.r as Runde, neu); else if (d.t === 'punkte') { this.punkte.set(k, { ...(d as never as Punkte & { id: string }), a: von.n }); if (neu) this.sagRunde(d.id); }
      else if (d.t === 'weg') { this.post.delete(k); if (x.p.startsWith('r:') && this.runden.get(x.p.slice(2))?.von === (chef ? undefined : von.n)) { this.runden.delete(x.p.slice(2)); if (neu) this.melde('runde.weg', x.p.slice(2) as never); } }
    }
    if (blatt) this.lerneWege(); if (blatt && neu) { for (const g of [...this.da.values()]) if (this.blatt.gesperrt[g.id] !== undefined) this.weg(g); this.verteile(); }
  }
  private postet(k: string, von: Karte, x: Stueck, d: Record<string, never>) {
    const an = String(d.an), alle = an === 'alle'; if (alle !== !x.an.length || !['chat', 'mail', 'spiel'].includes(d.dienst) || typeof d.inhalt !== 'string') return; const still = this.blatt.regeln.stumm?.[von.n]; if (d.dienst === 'chat' && !von.l && still !== undefined && x.z >= still && !this.karteVon(an)?.l) return;
    if (this.post.get(k)?.zeit === x.z) return; const p: Post = { nr: ++this.nr, zeit: x.z, von: von.n, an, dienst: d.dienst, inhalt: d.inhalt, geheim: { [this.name]: x.c.slice(0, 400) }, ...(Array.isArray(d.weg) ? { weg: d.weg } : {}), ...(Array.isArray(d.verpasst) ? { verpasst: d.verpasst } : {}) }; this.post.set(k, p); this.melde('post', p as never); for (const f of [...this.posthoerer]) f(p);
  }
  private posthoerer = new Set<(p: Post) => void>();
  /** Für Anwendungen, die Nachrichten auch zeigen, zum Beispiel der Chat im Spiel. */
  hoerePost(f: (p: Post) => void) { this.posthoerer.add(f); return () => { this.posthoerer.delete(f); }; }
  chatverlauf(): Post[] { return [...this.post.values()].filter(p => p.dienst === 'chat').sort((a, b) => a.zeit - b.zeit); }

  // ---- Runden: Jeder zählt für sich und unterschreibt, zusammengesetzt wird überall gleich.
  private rundeNeu(von: Karte, x: Stueck, r: Runde, neu: boolean) {
    if (!r || typeof r.id !== 'string' || x.p !== 'r:' + r.id || !Array.isArray(r.themen) || !(r.anzahl >= 3 && r.anzahl <= 60) || !(r.art === 'duell' ? r.von === von.n && (r.an === ALLE) === !x.an.length : von.l && (r.art === 'battle' || r.art === 'live'))) return; const da = this.runden.get(r.id); if (da && da.von !== r.von) return;
    this.runden.set(r.id, { ...r, stand: {} }); if (neu) this.sagRunde(r.id);
  }
  private runde(id: string): Runde | null {
    const r = this.runden.get(id); if (!r) return null; const stand: Record<string, Punkte> = {}; for (const p of this.punkte.values()) if (p.id === id && Array.isArray(p.nr) && p.nr.length === r.anzahl && (r.art !== 'duell' || r.an === ALLE || p.a === r.von || p.a === r.an)) stand[p.a] = { team: r.teams ? Math.min(Math.max(1, p.team | 0), r.teams) : 0, nr: p.nr, zuletzt: p.zuletzt, punkte: p.nr.reduce((s, y, i) => s + (y === 1 ? r.stufe || Math.floor(i * 3 / r.anzahl) + 1 : 0), 0) }; return { ...r, stand };
  }
  private meine(r: Runde) { return r.art !== 'duell' || r.an === ALLE || r.von === this.name || r.an === this.name; }
  private sagRunde(id: string) { const r = this.runde(id); if (r && this.meine(r)) this.melde('runde', r as never); }
  private async mitmachen(id: string): Promise<{ r: Runde; p: Punkte }> {
    const r = this.runde(id); if (!r || !this.meine(r)) throw new Nein('Diese Runde gibt es nicht mehr'); if (this.jetzt() > r.ende) throw new Nein('Die Runde ist zu Ende'); let p = r.stand[this.name];
    if (!p) { let team = 0; if (r.teams) { const z = Array.from({ length: r.teams }, () => 0); Object.values(r.stand).forEach(q => z[q.team - 1]++); team = z.indexOf(Math.min(...z)) + 1; } p = { team, nr: Array.from({ length: r.anzahl }, () => 0), punkte: 0, zuletzt: 0 }; await this.zaehle(r, p); } return { r: this.runde(id)!, p };
  }
  /** Bei Duellen verrät der Platz nicht, wer zusammengehört. */
  private async zaehle(r: Runde, p: Punkte) { return this.schreibe('q:' + (r.art === 'duell' ? (await sha(r.id + this.ich.s)).slice(0, 20) : r.id), { t: 'punkte', id: r.id, team: p.team, nr: p.nr, zuletzt: p.zuletzt }, r.art === 'duell' && r.an !== ALLE ? [r.von!, r.an!] : []); }
  async neueRunde(x: { art: Runde['art']; titel: string; themen: string[]; stufe: number; anzahl: number; teams?: number; an?: string }, minuten: number): Promise<Runde> {
    if (!x.themen?.length || x.themen.length > 20) throw new Nein('Wähle 1 bis 20 Themen'); if (!(x.anzahl >= 3 && x.anzahl <= 60)) throw new Nein('Eine Runde hat 3 bis 60 Aufgaben'); const z = RUFZEICHEN, w = (n: number) => [...wuerfle(n)].map(y => z[y % 25]).join(''), start = this.jetzt();
    const r: Runde = { id: w(10), saat: w(16), art: x.art, titel: String(x.titel).slice(0, 60), themen: x.themen, stufe: x.stufe, anzahl: x.anzahl, teams: x.teams ?? 0, start, ende: start + minuten * 60_000, stand: {}, ...(x.art === 'duell' ? { von: this.name, an: x.an } : {}) }; await this.schreibe('r:' + r.id, { t: 'runde', r }, x.art === 'duell' && x.an !== ALLE ? [this.name, x.an!] : []); return this.runde(r.id)!;
  }

  // ---- Eigene Stücke schreiben
  private kartenVon(namen: string[]): Karte[] { const l = [...new Set(namen)].map(n => n === this.name ? this.e.karte : this.karteVon(n)); if (l.some(k => !k)) throw new Nein('Diese Person gibt es hier nicht'); return l as Karte[]; }
  private karteVon(n: string) { let k: Karte | undefined; for (const x of this.karten.values()) if (x.n === n && this.blatt.gesperrt[x.i] === undefined) k = x; return k; }
  private async schreibe(p: string, klar: Klartext, an: string[] | Karte[] = [], dazu?: Uint8Array, z = this.jetzt()): Promise<Stueck> {
    const e = Math.max(...this.raeume.keys()), k = typeof an[0] === 'string' ? this.kartenVon(an as string[]) : an as Karte[], alt = this.stuecke.get(this.ich.id)?.get(p), x = await versiegle(this.id, this.ich, { p, z: Math.max(z, (alt?.z ?? 0) + 1), e, an: k }, this.raeume.get(e)!, klar, dazu);
    this.schreibt = true; const ging = await this.nimm(x).finally(() => { this.schreibt = false; }); if (!ging) throw new Nein('Dein Speicher in der Gruppe ist voll. Lösche Dateien, die du nicht mehr brauchst'); this.verkuende(x); return x;
  }
  private verkuende(x: Stueck) { const klein = laenge(x) < 60_000; for (const g of this.da.values()) if (g.schl) void this.schicke(g, klein ? { m: 'stuecke', l: [x], k: [this.e.karte] } : { m: 'hat', l: { [x.a]: [[x.p, x.z, x.s.slice(0, 12)]] }, k: [this.e.karte] }); }
  private standNeu = false; private schreibt = false; private standUhr: ReturnType<typeof setTimeout> | undefined;
  /** Ist seit dem letzten Fragen eigener Arbeitsstand von anderen eingetroffen? */
  neuerStand() { const n = this.standNeu; this.standNeu = false; return n; }
  /** Sofort noch einmal verbinden, statt auf den nächsten Versuch zu warten. */
  wecke() { this.wach(); }
  // ---- Datenbank für Anwendungen
  db<T>(app: string): Sammlung<T> { return this.verzeichnis.fach<T>(app); }
  async schreibeDb(app: string, k: string, w: unknown, an: An) {
    if (!k || k.length > 200) throw new Nein('Der Schlüssel braucht 1 bis 200 Zeichen'); const i = k.indexOf('/'); if (i > 0 && k.slice(0, i) !== this.name && !this.leitung) throw new Nein('Das darf nur ändern, wem es gehört'); if (!this.leitung && !geht(this.blatt.regeln.dienste, app)) throw new Nein('Das ist in dieser Gruppe ausgeschaltet'); if (!this.leitung && this.blatt.pause) throw new Nein('Die Leitung hat eine Pause eingelegt');
    if (JSON.stringify(w).length > 900_000) throw new Nein('Das ist zu groß. Ein Eintrag darf höchstens 900 000 Zeichen haben'); const l = an === 'alle' ? [] : [...new Set([this.name, ...(an === 'ich' ? [] : an)])]; await this.schreibe('a:' + await this.ich.platz(`${app} ${k}`), { t: 'db', app, k, w, ...(l.length ? { an: l } : {}) }, l);
  }
  private freierPlatz() { const m = this.stuecke.get(this.ich.id); let best = 'n0', z = Infinity; for (let i = 0; i < POST; i++) { const x = m?.get('n' + i); if (!x) return 'n' + i; if (x.z < z) { z = x.z; best = 'n' + i; } } return best; }

  async sende(an: string, dienst: string, inhalt: string) {
    const b = this.blatt, knoten = this.knoten(); if (b.pause && !this.leitung) throw new Nein('Die Leitung hat eine Pause eingelegt'); if (!b.regeln.dienste[dienst] || dienst === 'duell') throw new Nein('Das ist in diesem Raum ausgeschaltet'); if (dienst === 'chat' && !this.leitung && b.regeln.stumm?.[this.name] !== undefined && !this.karteVon(an)?.l) throw new Nein('Deine Lehrkraft hat dich im Chat stumm geschaltet. An sie kannst du weiter schreiben'); if (inhalt.length > 900_000) throw new Nein('Die Nachricht ist zu groß'); if (an !== 'alle' && (an === this.name || !this.karteVon(an))) throw new Nein('Diese Person gibt es hier nicht');
    const bleibt = ['chat', 'mail', 'spiel'].includes(dienst), weg = (n: string) => wegVon(b.topologie, knoten, b.aus, this.name, n), dort = an === 'alle' || knoten.includes(an); if (!dort && dienst !== 'mail') throw new Nein(`${an} ist gerade nicht da`);
    const w = an === 'alle' ? null : weg(dort ? an : LEITSTELLE); if (an !== 'alle' && !w) throw new Nein(`Es gibt gerade keinen Weg zu ${an}`); const verpasst = an === 'alle' ? knoten.slice(1).filter(n => n !== this.name && !weg(n)) : [], klar = { t: 'post', an, dienst, inhalt, ...(w ? { weg: w } : {}), ...(verpasst.length ? { verpasst } : {}) };
    if (bleibt) { await this.schreibe(this.freierPlatz(), klar, an === 'alle' ? [] : [this.name, an]); return; }
    const i = b64(wuerfle(9)); let n = 0; for (const g of this.da.values()) if (g.schl && (an === 'alle' ? !verpasst.includes(g.karte!.n) : g.karte!.n === an)) { n++; await this.schicke(g, { m: 'ruf', i, d: klar }); } if (!n) throw new Nein('Es ist noch niemand sonst da'); if (dienst !== 'web') this.rufe(this.e.karte, klar as never);
  }
  /** Webseiten und Text aus Programmen gelten nur im Augenblick und werden nirgends abgelegt. */
  private rufe(von: Karte, d: Record<string, never>) { if (!['web', 'text'].includes(d.dienst) || typeof d.inhalt !== 'string' || !this.blatt.regeln.dienste[d.dienst] || this.blatt.pause && !von.l || d.an !== 'alle' && d.an !== this.name && von.i !== this.ich.id) return; this.melde('post', { nr: ++this.nr, zeit: this.jetzt(), von: von.n, an: d.an, dienst: d.dienst, inhalt: d.inhalt, geheim: {}, ...(Array.isArray(d.weg) ? { weg: d.weg } : {}) } as never); }

  /** Flüchtiger Kanal einer Anwendung, zum Beispiel für die Pakete im virtuellen Netzwerk. Ende zu Ende verschlüsselt wie alles, aber nirgends abgelegt,
   *  nicht wiederholt und bei Stau verworfen. Wer zu viel schickt, wird gedrosselt. an() sagt, an wie viele es ging. */
  kanal(app: string): Kanal {
    return { an: (wem, d) => { const w = GRENZEN[app] ?? ANDERE; if (JSON.stringify(d).length > w.paket) return 0; const i = b64(wuerfle(9)), ueber = new Map<string, Weg>(); let n = 0; for (const g of this.da.values()) if (g.schl && g.karte!.n !== this.name && (wem === 'alle' || g.karte!.n === wem) && this.darfKanal(app, this.e.karte, g.karte!) && (!w.sparsam || (ueber.get(g.id) ?? (ueber.set(g.id, g.v), g.v)) === g.v) && (g.v.funk?.stau() ?? 0) < 1_000_000) { n++; void this.schicke(g, { m: 'kanal', i, a: app, d }); } return n; }, hoere: f => { const s = this.kanaele.get(app) ?? new Set(); this.kanaele.set(app, s); s.add(f); return () => { s.delete(f); }; } };
  }
  /** Gilt der Kanal zwischen diesen beiden gerade? Beide Seiten prüfen das, auch wer empfängt. Teile des Spielstands gehen auch nach dem Ausschalten noch zur Leitung und zurück, sonst wäre der letzte Stand verloren. */
  private darfKanal(app: string, von: Karte, an: Karte) { return !!von.l || geht(this.blatt.regeln.dienste, app) && !this.blatt.pause || app === 'luanti-welt' && !!an.l; }
  private kanaele = new Map<string, Set<(von: string, d: unknown) => void>>(); private gesehen = new Set<string>();
  private nimmKanal(g: Gegenueber, x: Record<string, never>) {
    const f = this.kanaele.get(String(x.a)), von = g.karte!, i = String(x.i).slice(0, 20), j = Date.now(), app = String(x.a), w = Object.hasOwn(GRENZEN, app) ? GRENZEN[app] : ANDERE, l = JSON.stringify(x.d ?? null).length, e = (g.eimer ??= {})[w === ANDERE ? '' : app] ??= { n: w.stoss, b: w.zeichen * 4, z: j }, s = Math.max(0, j - e.z) / 1000; e.n = Math.min(w.stoss, e.n + s * w.rate); e.b = Math.min(w.zeichen * 4, e.b + s * w.zeichen); e.z = j; if (e.n < 1 || e.b < l) return; e.n--; e.b -= l;
    if (!f?.size || von.n === this.name || !this.darfKanal(app, von, this.e.karte) || l > w.paket || this.gesehen.has(i)) return; this.gesehen.add(i); if (this.gesehen.size > 3000) this.gesehen.delete(this.gesehen.values().next().value!); for (const h of [...f]) try { h(von.n, x.d); } catch (e) { console.error(e); }
  }

  // ---- Für die gemeinsame Welt von Luanti (src/luanti)
  /** Ein Zettel beim Server mit dieser Adresse. Es muss immer derselbe Server sein, sonst gäbe es zwei. */
  zettel(server: string, name: string) {
    const funk = () => { const v = this.wege.get(serverName(server)); if (!v?.an || !v.funk) throw new Error('Dieser Server ist gerade nicht erreichbar'); return v.funk; };
    return { lies: async () => funk().marke({ name, nr: -1 }), halte: async (nr: number) => funk().marke({ name, nr, halt: true }), setze: async (nr: number, marke: string, o: { frei?: boolean; chef?: boolean }) => { if (o.chef) this.chef(); return funk().marke({ name, nr, marke, ...(o.frei ? { frei: true } : {}) }, o.chef ? this.zeichner() : undefined); },
      hoere: (f: (m: Zettel) => void) => { const h = (s: string, m: Zettel) => { if (s === serverName(server) && m.name === name) f(m); }; this.zettelhoerer.add(h); return () => { this.zettelhoerer.delete(h); }; } };
  }
  private zettelhoerer = new Set<(server: string, m: Zettel) => void>();
  /** Der Weg zu gewöhnlichen Luanti-Servern über diesen Treffpunkt. chef: mit der Unterschrift der Gruppe. */
  luanti(server: string) { const funk = () => { const v = this.wege.get(serverName(server)); if (!v?.an || !v.funk) throw new Error('Der Treffpunkt ist gerade nicht erreichbar'); return v.funk; }; return { frag: async (x: LuantiFrage, chef = false) => { if (chef) this.chef(); return funk().luanti(x, chef ? this.zeichner() : undefined); }, spiel: (nr: number, p: string[] | null) => { try { const f = funk(); if (!p || f.stau() < 1_500_000) f.spiel(nr, p); } catch { /* dann eben nicht */ } } }; }
  /** was 'da' und 'weg': Der Treffpunkt selbst ist wieder da oder nicht mehr da. */
  hoereLuanti(f: (server: string, m: LuantiPost) => void) { this.luantihoerer.add(f); return () => { this.luantihoerer.delete(f); }; } private luantihoerer = new Set<(server: string, m: LuantiPost) => void>(); private sagLuanti(s: string, m: LuantiPost) { for (const f of [...this.luantihoerer]) f(serverName(s), m); }
  /** Wer dazugehört, mit der Kennung, unter der ihn der Treffpunkt kennt. Nur bei der Leitung. */
  kennungen(): { id: string; name: string; echt: string }[] { return [{ id: this.e.karte.i, name: this.name, echt: '' }, ...this.menschen.filter(m => !m.gesperrt).map(m => ({ id: m.id, name: m.name, echt: m.echt }))]; }
  /** Unterschreibt und verschließt etwas für die ganze Gruppe, ohne es abzulegen. */
  async siegle(zweck: string, nr: number, w: unknown): Promise<string> { const e = Math.max(...this.raeume.keys()); return b64(bytes(JSON.stringify(await versiegle(this.id, this.ich, { p: 'zettel:' + zweck, z: nr, e, an: [] }, this.raeume.get(e)!, { t: 'zettel', w })))); }
  async entsiegle(zweck: string, d: string): Promise<{ nr: number; w: unknown; von: string; chef: boolean } | null> {
    try { const x = JSON.parse(text(vonB64(d))) as Stueck, von = this.karten.get(x.a), r = this.raeume.get(x.e); if (!von || !r || x.p !== 'zettel:' + zweck || x.an.length || !Number.isSafeInteger(x.z) || !echt(this.id, x, von)) return null; const k = await oeffne(this.id, this.ich, x, von, r); return k?.klar.t === 'zettel' ? { nr: x.z, w: k.klar.w, von: von.n, chef: !!von.l } : null; } catch { return null; }
  }
  /** Verschließt Daten mit dem Gruppenschlüssel. Vorn steht, mit welchem. */
  async verschliesseRaum(b: B, zweck: string): Promise<B> { const e = Math.max(...this.raeume.keys()), k = new Uint8Array(4); new DataView(k.buffer).setUint32(0, e); return verbinde(k, await verschliesse(this.raeume.get(e)!, b, zweck)) as B; }
  async oeffneRaum(b: B, zweck: string): Promise<B> { const k = this.raeume.get(new DataView(b.buffer, b.byteOffset).getUint32(0)); if (!k) throw new Nein('Dafür fehlt der Schlüssel'); return entschluessle(k, b.subarray(4) as B, zweck); }
  /** Wer gerade da ist, je Name einmal. */
  /** Wer leitet, steht unterschrieben auf der Karte. Der Name sagt darüber nichts. */
  leitet(n: string): boolean { return n === this.name ? this.leitung : !!this.karteVon(n)?.l; }
  leitende(): string[] { return [...new Set([...this.karten.values()].filter(k => k.l && this.blatt.gesperrt[k.i] === undefined).map(k => k.n))].sort(); }
  namenDa(): string[] { const s = new Set<string>(); for (const g of this.da.values()) if (g.schl && g.karte!.n !== this.name) s.add(g.karte!.n); return [...s]; }

  /** So steht ein Name auf dem Bildschirm. Nur die Leitung wählt ihn frei, deshalb steht dahinter immer, dass sie es ist. */
  nenne(n: string, kurz = false) { const b = this.blatt, l = b.leitname; return n !== 'lehrkraft' ? b.namen && Object.hasOwn(b.namen, n) ? b.namen[n] : n : !l ? n : kurz ? l : l + ' (Leitung)'; }
  /** Ein Name, den es noch nicht gibt. wer: für wen er ist. So kann niemand mit einer anderen Person oder der Leitung verwechselt werden. */
  private freierName(x: string, wer: string) {
    const n = x.replace(/[\p{Cc}\p{Cf}]/gu, '').replace(/\s+/g, ' ').trim().slice(0, 40), k = n.toLowerCase(), b = this.blatt, belegt = new Set(['alle', 'treffpunkt']); if (wer !== 'lehrkraft') { belegt.add('lehrkraft'); if (b.leitname) belegt.add(b.leitname.toLowerCase()); if (/\(leitung\)/i.test(n)) throw new Nein('„(Leitung)“ steht nur hinter deinem Namen'); }
    for (const m of this.menschen) if (!m.gesperrt && m.name !== wer) { belegt.add(m.name.toLowerCase()); belegt.add(this.nenne(m.name).toLowerCase()); if (wer === 'lehrkraft') belegt.add(m.echt.toLowerCase()); } if (k && belegt.has(k)) throw new Nein('Diesen Namen gibt es in der Gruppe schon'); return n;
  }
  async setzeLeitname(x: string) { this.chef(); await this.setzeBlatt({ leitname: this.freierName(x, 'lehrkraft') }); }
  /** Wie eine Person bei allen heißt. Leer: wieder ihr Kurzname. Die Kennung bleibt, daran hängen Schlüssel, Dateien und Bauplätze. */
  async setzeName(wer: string, x: string) { this.chef(); if (wer === 'lehrkraft') return this.setzeLeitname(x); if (!this.menschen.some(m => m.name === wer)) throw new Nein('Diese Person gibt es nicht'); const n = this.freierName(x, wer), alt = { ...this.blatt.namen }; delete alt[wer]; await this.setzeBlatt({ namen: { ...alt, ...(n && n !== wer ? { [wer]: n } : {}) } }); }

  // ---- Anwesende
  private knoten() { const l = [LEITSTELLE, this.name]; for (const g of this.da.values()) if (g.schl && !l.includes(g.karte!.n)) l.push(g.karte!.n); return [l[0], ...l.slice(1).sort()]; }
  raum(): Raum {
    const b = this.blatt, l = this.knoten(), k = (n: string) => n === this.name ? this.e.karte : this.karteVon(n), m = (n: string, i: number) => ({ name: n, adresse: `10.20.${Math.floor(i / 250)}.${i % 250 + 1}`, ...(b.aus.includes(n) ? { aus: true } : {}), ...(i ? { pub: k(n)?.d, leitung: !!k(n)?.l } : {}) }), alle = new Map<string, Karte>(); for (const x of this.karten.values()) if (b.gesperrt[x.i] === undefined) alle.set(x.n, x);
    return { raum: b.name, leitung: LEITSTELLE, leitname: b.leitname, namen: b.namen, topologie: b.topologie, pause: b.pause, regeln: b.regeln, mitglieder: l.map(m), kanten: kantenVon(b.topologie, l.length).map(([x, y]) => [l[x], l[y]]), alle: [...alle.values()].sort((x, y) => x.n.localeCompare(y.n)).map(x => ({ name: x.n, adresse: '', pub: x.d, leitung: !!x.l })) };
  }
  private verteile() { this.melde('raum', this.raum() as never); this.geregt(); }
  anwesend(): Map<string, string> { const m = new Map<string, string>(); for (const g of this.da.values()) if (g.schl) m.set(g.id, g.wo); return m; }

  // ---- Fragen der Oberfläche, wie an einen Treffpunkt
  async frage<T>(t: string, d?: unknown, _geduld?: number): Promise<T> { return await this.antworte(t, d as never) as T; }
  private async antworte(t: string, d: never): Promise<unknown> {
    if (t === 'weiter') { this.drin = true; this.lerneWege(); globalThis.addEventListener?.('online', this.wach); this.takt ??= setInterval(() => this.pflege(), 20_000); return { name: this.name, buendel: '', wieder: '', echt: this.e.echt, leitung: this.leitung, zeit: this.jetzt(), raum: this.raum(), post: [...this.post.values()].sort((a, b) => a.zeit - b.zeit), runden: [...this.runden.keys()].map(i => this.runde(i)!).filter(r => this.meine(r)).sort((a, b) => a.start - b.start) }; }
    if (t === 'abmelden') { this.zu(); return null; } if (t === 'wo') { for (const g of this.da.values()) if (g.karte?.l) void this.schicke(g, { m: 'wo', t: String(d).slice(0, 60) }); return null; }
    if (t === 'ping') { const w = wegVon(this.blatt.topologie, this.knoten(), this.blatt.aus, this.name, d); if (!this.knoten().includes(d)) throw new Nein('Dieses Gerät gibt es im Raum nicht'); if (!w) throw new Nein('Keine Antwort, es gibt gerade keinen Weg dorthin'); return { weg: w }; }
    if (t === 'code') return this.weiseAus(String(d)); if (t === 'netz') return this.holeUeberLeitung(d);
    if (t === 'runde.mit') return (await this.mitmachen(d)).r;
    if (t === 'runde.antwort') { const x = d as { id: string; nr: number; ok: boolean }, { r, p } = await this.mitmachen(x.id); if (!(x.nr >= 0 && x.nr < r.anzahl)) throw new Nein('Diese Aufgabe gibt es nicht'); if (!p.nr[x.nr]) await this.zaehle(r, { ...p, nr: p.nr.map((y, i) => i === x.nr ? x.ok ? 1 : 2 : y), zuletzt: this.jetzt() }); return this.runde(x.id); }
    if (t === 'duell') { const x = d as Runde; if (!this.blatt.regeln.dienste.duell || this.blatt.pause) throw new Nein('Duelle sind gerade ausgeschaltet'); if (x.an === ALLE) { if (this.knoten().length < 3) throw new Nein('Es ist noch niemand sonst da'); } else if (x.an === this.name || !this.knoten().slice(1).includes(x.an!)) throw new Nein('Diese Person ist gerade nicht da'); return this.neueRunde({ ...x, art: 'duell', anzahl: Math.min(x.anzahl, 12), teams: 0 }, 60); }
    if (t === 'stand.liste') return this.staende().map(([k, x]) => ({ k, z: x.z }));
    if (t === 'stand.lies') { const x = this.staende().find(([k]) => k === d)?.[1], r = x && await this.klar(x); return r ? { k: d, z: x.z, w: b64(r.dazu) } : null; }
    if (t === 'stand.setze') { const x = d as { k: string; z: number; w: string }, alt = this.staende().find(([k]) => k === x.k)?.[1]; if (alt && alt.z > x.z) return this.antworte('stand.lies', x.k as never); await this.schreibe('s:' + x.k, { t: 'stand' }, [this.e.karte], vonB64(x.w), x.z); return null; }
    throw new Nein('Das kennt diese Gruppe nicht');
  }
  /** Eigene Arbeitsstände, auch die von einem früheren Link derselben Person. */
  private staende(): [string, Stueck][] { const m = new Map<string, Stueck>(); for (const i of this.ichs) for (const x of this.stuecke.get(i.id)?.values() ?? []) if (x.p.startsWith('s:')) { const k = x.p.slice(2), a = m.get(k); if (!a || x.z > a.z) m.set(k, x); } return [...m]; }
  async pruefzeichen(n: string) { const k = this.karteVon(n); if (!k) return ''; const h = new Uint8Array(await crypto.subtle.digest('SHA-256', bytes([this.ich.s, k.s].sort().join('|')))), z = RUFZEICHEN; return [...h.slice(0, 8)].map(x => z[x % 25]).join('').replace(/^(.{4})/, '$1-'); }

  // ---- Verbindungen: zu jedem Server der Gruppe eine
  /** Alle Server, von denen man weiß: aus der eigenen Einladung und von der Leitung. */
  get server() { return vereine(this.e.server, this.blatt.server); }
  wegstand() { return this.server.map(s => ({ server: s, an: !!this.wege.get(serverName(s))?.an, tuer: this.wege.get(serverName(s))?.tuer ?? '' })); }
  private lerneWege() { if (!this.drin || !this.offen) return; for (const s of this.server) { const n = serverName(s), v = this.wege.get(n); if (!v) { const w: Weg = { server: s, funk: null, laeuft: false, an: false, ich: 0, sitzung: new Fluechtig(), fehl: 0, tuer: '' }; this.wege.set(n, w); void this.verbinde(w); } else if (v.server !== s) { v.server = s; v.fehl = 0; if (!v.funk) void this.verbinde(v); } } }
  /** Der Rechner mit dem Server hat eine neue Adresse im Schulnetz. Der Fingerabdruck stellt sicher, dass es derselbe ist. */
  async neueAdresse(getippt: string) { const neu = liesServer(getippt), l = this.server.map(s => liesServer(s)!).filter(o => o.art === 'netz'); if (neu?.art !== 'netz') throw new Nein('Eine Adresse im Schulnetz sieht aus wie 10.1.12.34.'); if (!l.length) throw new Nein('Diese Gruppe hat keinen Server im Schulnetz.'); this.e.server = vereine(l.map(o => schreibeServer([...neu.adressen, ...o.adressen], o.finger)), this.e.server); if (await this.gemerkt()) await this.merken(true); this.lerneWege(); }
  private async verbinde(v: Weg) {
    if (v.laeuft || v.funk || !this.offen || !this.drin) return; clearTimeout(v.uhr); v.laeuft = true; v.sitzung = new Fluechtig(); let mein: Funk | null = null; const s = v.server, gilt = () => this.offen && v.funk === mein, k = (nr: number) => `${serverName(s)} ${nr}`;
    const spaeter = () => { v.funk = null; v.laeuft = false; this.trenneAlle(v); if (this.offen) { clearTimeout(v.uhr); v.uhr = setTimeout(() => void this.verbinde(v), Math.min(60, 3 * 1.5 ** v.fehl++) * 1000 * (1 + Math.random())); } };
    try { const f = await this.funker(this.e, s, {
      da: (ich, wer, zeit) => { if (!gilt()) return; v.ich = ich; v.fehl = 0; if (zeit) this.versatz = zeit - Date.now(); v.an = true; for (const w of wer) this.gruesse(v, w.nr, w.id); if (this.wurzel) { this.sperrliste(v); if (this.pforte) v.funk!.tuer(this.zeichner(), v.tuer); } this.verteile(); this.sagLuanti(s, { was: 'da', nr: 0 }); },
      kommt: (nr, id) => { if (gilt()) this.gruesse(v, nr, id); }, geht: nr => { const g = this.da.get(k(nr)); if (gilt() && g) this.weg(g); },
      von: (nr, d) => { const g = this.da.get(k(nr)); if (gilt() && g) g.reihe = g.reihe.then(() => this.hoere(g, d)).catch(e => { console.warn('Paket verworfen', (e as Error).message); this.weg(g); }); },
      tuer: nr => { if (gilt()) { v.tuer = nr; this.geregt(); } }, klopf: (nr, d) => { if (gilt() && this.pforte) void this.pforte.klopf(serverName(s), v.tuer, nr, d).then(a => { if (a) v.funk?.an(nr, JSON.stringify(a)); }); },
      luanti: m => { if (gilt()) this.sagLuanti(s, m); },
      marke: m => { if (gilt()) for (const f of [...this.zettelhoerer]) f(serverName(s), m); }, getrennt: () => { if (gilt()) spaeter(); }, nein: f => { if (!gilt()) return; if (/kennt der Server nicht|zu viele/.test(f)) return spaeter(); this.zu(); this.melde('ende', f as never); setTimeout(() => this.ende(), 0); }, geloescht: q => { if (gilt()) void echteQuittung(this.id, q).then(echt => { if (!gilt()) return; if (echt) return void this.vernichte(); if (this.wurzel || this.wege.size > 1) { spaeter(); this.geregt(); return; } this.zu(); this.melde('ende', 'Der Server führt diese Gruppe nicht mehr. Was dazu in diesem Browser liegt, bleibt erhalten. Frag deine Lehrkraft nach einem neuen Link.' as never); setTimeout(() => this.ende(), 0); }); },
    }); mein = v.funk = f; v.laeuft = false; if (!this.offen) f.zu(); } catch { spaeter(); }
  }
  private trenneAlle(v: Weg) { let war = v.an; v.an = false; if (war) this.sagLuanti(v.server, { was: 'weg', nr: 0 }); for (const [k, g] of this.da) if (g.v === v) { this.da.delete(k); g.holt.forEach(x => this.unterwegs.delete(x)); war = true; } if (war) this.verteile(); }
  private weg(g: Gegenueber) { if (!this.da.delete(`${serverName(g.v.server)} ${g.nr}`)) return; g.holt.forEach(k => this.unterwegs.delete(k)); if (g.schl) this.verteile(); }
  private gruesse(v: Weg, nr: number, id: string) {
    const g: Gegenueber = { v, nr, id, reihe: Promise.resolve(), raus: 0, rein: 0, teile: [], summe: 0, holt: [], wo: '', eph: '' }; this.da.set(`${serverName(v.server)} ${nr}`, g); const eph = v.sitzung.pub;
    void verschliesse(this.tor, bytes(JSON.stringify({ karte: this.e.karte, eph, z: this.ich.zeichne(...grusstext(this.id, eph, this.ich.id, id)) })), 'gruss').then(b => v.funk?.an(nr, 'g' + b64(b)));
  }
  private async hoere(g: Gegenueber, d: string) {
    if (d[0] === 'g') {
      if (g.schl) throw new Error('zweiter Gruß'); const x = JSON.parse(text(await entschluessle(this.tor, vonB64(d.slice(1)), 'gruss'))) as { karte: Karte; eph: string; z: string }; if (x.karte.i !== g.id || !pruefeKarte(this.id, this.pub, x.karte) || !pruefeZeichen(x.karte, x.z, ...grusstext(this.id, x.eph, g.id, this.ich.id)) || this.blatt.gesperrt[g.id] !== undefined) throw new Error('falscher Ausweis');
      await this.lerne(x.karte); g.karte = x.karte; g.eph = x.eph; g.schl = await g.v.sitzung.mit(x.eph, this.ich.id, g.id); this.begruesst(g.id); this.verteile(); if (g.v.ich < g.nr) await this.schicke(g, { m: 'stand', h: await this.fingerabdruck() }); return;
    }
    if (!g.schl) throw new Error('kein Gruß'); const b = await entschluessle(g.schl, vonB64(d.slice(1)), `${g.eph} ${++g.rein}`); g.summe += b.length; if (g.summe > HOECHST) throw new Error('zu groß'); g.teile.push(b.subarray(1) as B); if (b[0] !== 1) return; const t = text(verbinde(...g.teile)); g.teile = []; g.summe = 0; await this.verstehe(g, JSON.parse(t) as Record<string, never>);
  }
  private schicke(g: Gegenueber, x: object): Promise<void> { const von = g.v.sitzung.pub, b = bytes(JSON.stringify(x)), schl = g.schl!, teile: B[] = []; for (let i = 0; i === 0 || i < b.length; i += SCHUB) teile.push(verbinde(new Uint8Array([i + SCHUB >= b.length ? 1 : 0]), b.subarray(i, i + SCHUB)) as B); const nr = teile.map(() => ++g.raus), r = (g as { sendet?: Promise<void> }).sendet ?? Promise.resolve(), f = g.v.funk, lebt = () => this.da.has(`${serverName(g.v.server)} ${g.nr}`); return (g as { sendet?: Promise<void> }).sendet = r.then(async () => { for (const [i, y] of teile.entries()) { const c = await verschliesse(schl, y, `${von} ${nr[i]}`); while (f && f.stau() > 2_000_000 && lebt()) await new Promise(w => setTimeout(w, 40)); f?.an(g.nr, 'd' + b64(c)); } }).catch(() => 0) as Promise<void>; }

  // ---- Abgleich: Fingerabdruck je Mitglied, dann Listen, dann nur das Fehlende
  private async fingerabdruck() { const h: Record<string, string> = {}; for (const [a, m] of this.stuecke) if (m.size) h[a] = b64(new Uint8Array(await crypto.subtle.digest('SHA-256', bytes([...m.values()].map(x => `${x.p} ${x.z} ${x.s.slice(0, 12)}`).sort().join('\n')))).slice(0, 12)); return h; }
  private liste(a: string): Fassung[] { return [...this.stuecke.get(a)?.values() ?? []].map(x => [x.p, x.z, x.s.slice(0, 12)]); }
  private kartenZu(a: Iterable<string>) { return [...new Set(a)].map(i => this.karten.get(i)).filter(Boolean); }
  private async verstehe(g: Gegenueber, x: Record<string, never>) {
    const m = x.m as string; if (Array.isArray(x.k)) for (const k of x.k as Karte[]) await this.lerne(k);
    if (m === 'stand') { const h = x.h as Record<string, string>, mein = await this.fingerabdruck(), l: Record<string, Fassung[]> = {}; for (const a of new Set([...Object.keys(h), ...Object.keys(mein)])) if (h[a] !== mein[a]) l[a] = this.liste(a); if (Object.keys(l).length) await this.schicke(g, { m: 'liste', l, k: this.kartenZu(Object.keys(l)) }); }
    else if (m === 'liste' || m === 'hat') {
      const l = x.l as Record<string, Fassung[]>, will: string[] = [], hat: Record<string, Fassung[]> = {}; for (const [a, f] of Object.entries(l)) { const mein = this.stuecke.get(a), dort = new Map(f.map(y => [y[0], y])); for (const [p, z, s] of f) { const y = mein?.get(p), k = `${a} ${p}`; if ((!y || neuer({ z, s }, y)) && !this.unterwegs.has(k) && !this.darfNicht(a, z)) will.push(k); } if (m === 'liste') { const q = this.liste(a).filter(([p, z, s]) => { const y = dort.get(p); return !y || neuer({ z, s }, { z: y[1], s: y[2] }); }); if (q.length) hat[a] = q; } }
      if (Object.keys(hat).length) await this.schicke(g, { m: 'hat', l: hat, k: this.kartenZu(Object.keys(hat)) }); this.wolle(g, will);
    }
    else if (m === 'will') { let l: Stueck[] = [], n = 0; for (const k of (x.l as string[]).slice(0, 200)) { const y = this.finde(k), v = y && await this.ganz(y); if (!v) continue; const { a, p, z, e, an, w, c, s } = v; if (n && n + c.length > SCHUB) { await this.schicke(g, { m: 'stuecke', l, k: this.kartenZu(l.map(q => q.a)) }); l = []; n = 0; } l.push({ a, p, z, e, an, w, c, s }); n += c.length; } await this.schicke(g, { m: 'stuecke', l, k: this.kartenZu(l.map(q => q.a)), fertig: 1 }); }
    else if (m === 'stuecke') { for (const y of x.l as Stueck[]) await this.nimm(y); if (x.fertig) { const n = g.holt.splice(0, 40); n.forEach(k => this.unterwegs.delete(k)); this.fordere(g); } }
    else if (m === 'ruf') { const i = String(x.i); if (this.gerufen.has(i)) return; this.gerufen.add(i); if (this.gerufen.size > 500) this.gerufen.delete(this.gerufen.values().next().value!); this.rufe(g.karte!, x.d); }
    else if (m === 'kanal') this.nimmKanal(g, x);
    else if (m === 'pruef' && g.karte!.l) this.melde('pruef', null as never); else if (m === 'code' && this.wurzel) await this.pruefeCode(g, String(x.c)); else if (m === 'codeda' && g.karte!.l) { this.codeWartet?.(x.f ? new Nein(String(x.f)) : String(x.echt)); this.codeWartet = null; }
    else if (m === 'netz' && this.wurzel) void this.holeFuer(g, x); else if (m === 'netzda' && g.karte!.l) { const w = this.holt.get(String(x.i)); if (w) { if (x.f) w.nein(new Nein(String(x.f))); else { w.teile.push(vonB64(x.d)); if (x.fertig) w.ja({ art: String(x.art), inhalt: b64(verbinde(...w.teile)) }); } } }
    else if (m === 'wo' && this.leitung) { g.wo = String(x.t).slice(0, 60); this.geregt(); }
  }
  private wolle(g: Gegenueber, k: string[]) { if (!k.length) return; const frei = !g.holt.length; k.forEach(x => this.unterwegs.set(x, g.id)); g.holt.push(...k); if (frei) this.fordere(g); }
  private fordere(g: Gegenueber) { if (g.holt.length) void this.schicke(g, { m: 'will', l: g.holt.slice(0, 40) }); }
  /** Ab und zu mit jemandem vergleichen: holt nach, was ein Abbruch verschluckt hat. */
  private pflege() { const l = [...this.da.values()].filter(g => g.schl); const g = l[Math.floor(Math.random() * l.length)]; if (g) void this.fingerabdruck().then(h => this.schicke(g, { m: 'stand', h })); }

  private gerufen = new Set<string>();

  // ---- Ausweisen: Die Leitung zeigt einen Code, die Person tippt ihn an ihrem Gerät ein.
  readonly abfragen = new Map<string, { code: string; falsch: number }>(); private codeWartet: ((e: Error | string) => void) | null = null;
  pruefe(id: string) { this.chef(); const l = [...this.da.values()].filter(g => g.schl && g.id === id); if (!l.length) throw new Nein('Diese Person ist gerade nicht da'); this.abfragen.set(id, { code: [...wuerfle(4)].map(x => RUFZEICHEN[x % 25]).join(''), falsch: 0 }); l.forEach(g => void this.schicke(g, { m: 'pruef' })); this.geregt(); }
  private weiseAus(c: string) { const g = [...this.da.values()].find(x => x.schl && x.karte!.l); if (!g) throw new Nein('Deine Lehrkraft ist gerade nicht da'); return new Promise((ja, nein) => { const u = setTimeout(() => this.codeWartet?.(new Nein('Deine Lehrkraft antwortet nicht')), 15_000); this.codeWartet = e => { clearTimeout(u); if (e instanceof Error) nein(e); else ja({ echt: e }); }; void this.schicke(g, { m: 'code', c }); }); }
  private async pruefeCode(g: Gegenueber, c: string) {
    const a = this.abfragen.get(g.id), m = this.menschen.find(x => x.id === g.id); if (!a || !m) return this.schicke(g, { m: 'codeda', f: 'Gerade wird kein Code abgefragt' }); if (c.toUpperCase().replace(/[^A-Z0-9]/g, '') !== a.code) { if (++a.falsch >= 5) this.abfragen.delete(g.id); this.geregt(); return this.schicke(g, { m: 'codeda', f: a.falsch >= 5 ? 'Zu oft falsch. Bitte deine Lehrkraft um einen neuen Code' : 'Der Code stimmt nicht' }); }
    this.abfragen.delete(g.id); await this.aendere(g.id, { geprueft: this.jetzt() }); await this.schicke(g, { m: 'codeda', echt: m.echt });
  }

  // ---- Weg ins Internet: Der Computer der Leitung holt etwas, wenn sie es erlaubt. Auch das läuft Ende zu Ende verschlüsselt durch die Gruppe.
  private holt = new Map<string, { teile: Uint8Array[]; ja: (x: { art: string; inhalt: string }) => void; nein: (e: Error) => void }>(); private holend = 0;
  hole: (methode: string, pfad: string, frage: string, inhalt: Uint8Array) => Promise<{ art: string; inhalt: Uint8Array }> = async (...x) => (await import('../../notizbuch/bruecke')).holeHier(...x);
  private get helfer() { return [...this.da.values()].find(x => x.schl && x.karte!.l); } get internet() { return !this.leitung && !!this.blatt.regeln.dienste.internet && !!this.helfer; }
  private holeUeberLeitung(d: { methode: string; pfad: string; frage: string; inhalt: string }) { const g = this.helfer; if (!this.blatt.regeln.dienste.internet) throw new Nein('Der Weg ins Internet ist in dieser Gruppe ausgeschaltet'); if (!g) throw new Nein('Dafür muss deine Lehrkraft gerade da sein'); const i = b64(wuerfle(9)); return new Promise((ja, nein) => { const u = setTimeout(() => nein(new Nein('Das hat zu lange gedauert')), 120_000); this.holt.set(i, { teile: [], ja: x => { clearTimeout(u); ja(x); }, nein: e => { clearTimeout(u); nein(e); } }); void this.schicke(g, { m: 'netz', i, ...d }); }).finally(() => this.holt.delete(i)); }
  private async holeFuer(g: Gegenueber, x: Record<string, never>) {
    const i = x.i, sag = (f: string) => this.schicke(g, { m: 'netzda', i, f }); if (!/^(GET|POST)$/.test(String(x.methode)) || !nurGit(String(x.pfad))) return sag('Das holt der Treffpunkt nicht'); if (!this.blatt.regeln.dienste.internet) return sag('Der Weg ins Internet ist in dieser Gruppe ausgeschaltet'); if (this.holend >= 8) return sag('Gerade holen viele etwas aus dem Internet, versuch es gleich noch einmal'); this.holend++;
    try { const a = await this.hole(String(x.methode), String(x.pfad), String(x.frage), vonB64(x.inhalt)); if (a.inhalt.length > 15_000_000) return await sag('Das ist zu groß für den Weg über die Gruppe'); for (let n = 0; n === 0 || n < a.inhalt.length; n += 3_000_000) await this.schicke(g, { m: 'netzda', i, art: a.art, d: b64(a.inhalt.subarray(n, n + 3_000_000)), ...(n + 3_000_000 >= a.inhalt.length ? { fertig: 1 } : {}) }); } catch (e) { await sag((e as Error).message); } finally { this.holend--; }
  }

  // ---- Leitung
  private zeichner() { return (z: string, ...t: string[]) => this.chef().server(z, ...t); }
  /** Änderungen an der Liste laufen nacheinander, sonst überschreiben sie sich. */
  private liste_: Promise<unknown> = Promise.resolve(); private nacheinander<T>(f: () => Promise<T>): Promise<T> { const r = this.liste_.then(f); this.liste_ = r.catch(() => 0); return r; }
  aendere(id: string, x: Partial<Mensch>) { return this.nacheinander(async () => { this.menschen = this.menschen.map(m => m.id === id ? { ...m, ...x } : m); await this.schreibe('menschen', { t: 'menschen', l: this.menschen }, [this.e.karte]); this.geregt(); }); }
  private begruesst(id: string) { const m = this.wurzel && this.bereit && this.menschen.find(x => x.id === id); if (m && !m.da) void this.aendere(id, { da: this.jetzt() }).catch(() => 0); }
  /** Einwahl mit PIN. Sie gilt nur, solange dieses Blattwerk offen ist. */
  oeffnePforte(minuten: number) { this.chef(); this.schliessePforte(); this.pforte = new Pforte(neuePin(), Date.now() + minuten * 60_000, n => this.gibEinladung(n), () => { this.schliessePforte('Zu viele falsche PINs. Nimm eine neue.'); }); for (const v of this.wege.values()) if (v.an) v.funk!.tuer(this.zeichner(), v.tuer); this.pfortenuhr = setTimeout(() => this.schliessePforte('Die PIN ist abgelaufen.'), minuten * 60_000); this.geregt(); }
  private pfortenuhr: ReturnType<typeof setTimeout> | undefined;
  schliessePforte(warum = '') { clearTimeout(this.pfortenuhr); this.pfortenende = warum; if (!this.pforte) return; this.pforte = null; for (const v of this.wege.values()) { v.tuer = ''; if (v.an) v.funk!.tuer(this.zeichner(), 'zu'); } this.geregt(); }
  /** Wer in der Klassenliste steht und noch nie da war, bekommt seinen Platz, alle anderen einen neuen. */
  private gibEinladung(name: string) {
    return this.nacheinander(async () => { if (name.length < 2) throw new Nein('Gib deinen Namen ein.'); const gleich = (m: Mensch) => !m.gesperrt && m.echt.toLowerCase() === name.toLowerCase(); let m = this.menschen.find(gleich); if (m && (m.da || m.pin)) throw new Nein('Mit diesem Namen ist schon jemand in der Gruppe. Bist du das, nimm deinen Link oder QR-Code. Sonst sag deiner Lehrkraft Bescheid.');
      if (this.menschen.filter(x => !x.gesperrt).length >= 300) throw new Nein('Die Gruppe ist voll.'); if (m) { this.menschen = this.menschen.map(x => x === m ? { ...x, pin: true } : x); await this.schreibe('menschen', { t: 'menschen', l: this.menschen }, [this.e.karte]); } else { m = { ...menschenAus([name], this.menschen.map(x => x.name))[0], pin: true }; await this.schreibeMenschen([...this.menschen, m]); } this.geregt(); return this.link(m.id); });
  }
  private chef() { if (!this.wurzel) throw new Nein('Das darf nur die Leitung'); return this.wurzel; }
  /** Ohne das letzte Blatt der Gruppe würde eine wiederhergestellte Leitung alles überschreiben. */
  get bereit() { const m = this.stuecke.get(this.ich.id); return !this.wurzel || !!m?.has('raum') && m.has('menschen'); }
  async setzeBlatt(neu: Partial<Raumblatt>) { this.chef(); const b = { ...this.blatt, ...neu }; await this.schreibe('raum', { t: 'raum', ...b }); }
  private einladungVon(m: Mensch) { return this.chef().einladung(this.server, this.blatt.name, m, this.blatt.e); }
  async link(id: string) { const m = this.menschen.find(x => x.id === id); if (!m) throw new Nein('Diese Person gibt es hier nicht'); return schreibeEinladung(await this.einladungVon(m)); }
  private aktive(l = this.menschen) { return l.filter(m => !m.gesperrt); }
  /** Schreibt Liste, Ausweise und, falls es schon mehrere gab, die Gruppenschlüssel für alle, die dabei sein dürfen. */
  private async schreibeMenschen(l: Mensch[], e = this.blatt.e, dazu: Record<string, number> = {}) {
    const w = this.chef(), karten: Karte[] = []; for (const m of this.aktive(l)) { const k = (await w.einladung(this.server, this.blatt.name, m, 0)).karte; karten.push(k); await this.lerne(k); }
    if (e) { const k: Record<string, string> = {}; for (let i = 0; i <= e; i++) k[i] = b64(await w.raum(i)); await this.schreibe('schluessel', { t: 'schluessel', k }, [this.e.karte, ...karten]); }
    await this.schreibe('menschen', { t: 'menschen', l }, [this.e.karte]); this.menschen = l; await this.setzeBlatt({ karten: [this.e.karte, ...karten], gesperrt: { ...this.blatt.gesperrt, ...dazu }, e });
  }
  nimmAuf(neu: Mensch[]) { return this.nacheinander(() => this.schreibeMenschen([...this.menschen, ...neu])); }
  /** Sperrt einen Link. Alles Neue bekommt einen neuen Gruppenschlüssel; was die Person schon hat, bleibt ihr. ersatz: gleiche Person, neuer Link. */
  sperre(id: string, ersatz?: Mensch) { return this.nacheinander(() => this.sperre_(id, ersatz)); }
  private async sperre_(id: string, ersatz?: Mensch) {
    const w = this.chef(), z = this.jetzt(), l = this.menschen.map(m => m.id === id ? { ...m, gesperrt: z } : m), alt = this.karten.get(id); await this.schreibeMenschen(ersatz ? [...l, ersatz] : l, this.blatt.e + 1, { [id]: z });
    if (ersatz && alt) await this.schreibe('erbe:' + ersatz.id, { t: 'erbe', alt: id, e2e: b64(await w.e2e(id)) }, [this.e.karte, (await this.einladungVon(ersatz)).karte]); for (const v of this.wege.values()) this.sperrliste(v);
  }
  private sperrliste(v: Weg) { const ids = Object.keys(this.blatt.gesperrt).sort(); if (ids.length && v.an) v.funk!.leitung('sperre', this.zeichner(), ids); }
  async beendeRunde(id: string, weg: boolean) { this.chef(); const r = this.runden.get(id); if (!r || r.von) return; if (weg) { this.runden.delete(id); await this.schreibe('r:' + id, { t: 'weg' }); this.melde('runde.weg', id as never); this.geregt(); } else { await this.schreibe('r:' + id, { t: 'runde', r: { ...r, ende: this.jetzt(), stand: {} } }); } }
  alleRunden() { return [...this.runden.keys()].map(i => this.runde(i)!); }
  /** Löscht die Gruppe an allen ihren Servern, mit Quittung. Die sagen es allen: Verbundenen sofort, den anderen, sobald sie wieder online sind. */
  loescheUeberall() { this.chef(); const l = [...this.wege.values()], aus = l.filter(v => !v.an).map(v => kurz(v.server)); if (!l.length || aus.length) throw new Nein(`Keine Verbindung zu ${aus.join(' und ')}. Erst wenn alle Server der Gruppe erreichbar sind, erfahren auch alle vom Löschen. Gibt es einen nicht mehr, nimm ihn vorher aus der Gruppe`); for (const v of l) v.funk!.leitung('loesche', this.zeichner(), [], this.wurzel!.quittung()); }
  /** Die Gruppe trifft sich auch an diesem Server. Geöffnet sein muss sie dort schon. */
  async nimmServer(s: string) { this.chef(); this.e.server = vereine(this.e.server, [s]); await this.setzeBlatt({ server: this.server }); await this.merken(true); this.lerneWege(); }
  /** Die Adressen eines Servers im Schulnetz haben sich geändert: Die jetzigen kommen nach vorn. */
  async erneuere(s: string) { const o = this.server.find(x => serverName(x) === serverName(s)), a = liesServer(s)!, b = o && liesServer(o)!; if (!b || a.art !== 'netz' || a.adressen.every((x, i) => b.adressen[i] === x)) return false; const l = this.server.map(x => x === o ? s : x); this.e.server = l; await this.setzeBlatt({ server: l }); await this.merken(true); this.lerneWege(); return true; }
  async ohneServer(s: string) { this.chef(); const l = this.server.filter(x => serverName(x) !== serverName(s)); if (!l.length) throw new Nein('Einen Server braucht die Gruppe'); this.e.server = l; await this.setzeBlatt({ server: l }); await this.merken(true); const v = this.wege.get(serverName(s)); if (v) { this.wege.delete(serverName(s)); clearTimeout(v.uhr); const f = v.funk; v.funk = null; f?.zu(); this.trenneAlle(v); } this.geregt(); }
  private async vernichte() { this.zu(); await this.annahme.catch(() => 0); await this.l.loesche(this.id); this.stuecke.clear(); this.post.clear(); this.runden.clear(); this.punkte.clear(); this.karten.clear(); this.menschen = []; this.verzeichnis.leere(); this.melde('ende', 'Die Gruppe wurde gelöscht. Alles, was dazu in diesem Browser lag, ist entfernt.' as never); setTimeout(() => this.ende(), 0); }
  /** Merkt oder vergisst die Schlüssel auf diesem Gerät. Der Geheimtext bleibt, bis er vergessen oder die Gruppe gelöscht wird. */
  async merken(an: boolean) { await this.l.merke({ id: this.id, server: this.e.server, ...(an || this.wurzel ? { name: this.blatt.name, einladung: schreibeEinladung(this.e), ...(this.wurzel ? { wurzel: b64(this.wurzel.saat) } : {}) } : {}) }); }
  async gemerkt() { return !!(await this.l.gruppen()).find(x => x.id === this.id)?.einladung; }
  async vergiss() { this.zu(); await this.annahme.catch(() => 0); await this.l.loesche(this.id); }
  belegt() { let n = 0; for (const y of this.stuecke.get(this.ich.id)?.values() ?? []) n += y.l; return n; }
  zu() { this.offen = false; clearTimeout(this.pfortenuhr); this.pforte = null; clearInterval(this.takt); globalThis.removeEventListener?.('online', this.wach); for (const v of this.wege.values()) { clearTimeout(v.uhr); v.an = false; const f = v.funk; v.funk = null; f?.zu(); } this.da.clear(); }
}
/** Was die Leitung für andere holt. „..“ und Ähnliches löst erst der Browser auf, deshalb zählt, was er daraus macht. */
export const nurGit = (pfad: string) => { try { return new URL('http://localhost' + pfad).pathname === pfad && /^\/git\/[^/]/.test(pfad); } catch { return false; } };
const grusstext = (g: string, eph: string, von: string, an: string) => ['blattwerk gruss', g, eph, von, an] as const;
const verschliesse = async (k: CryptoKey, b: B, dazu: string): Promise<B> => { const iv = wuerfle(12); return verbinde(iv, new Uint8Array(await crypto.subtle.encrypt({ name: 'AES-GCM', iv, additionalData: bytes(dazu) }, k, b))) as B; };
const entschluessle = async (k: CryptoKey, b: B, dazu: string): Promise<B> => new Uint8Array(await crypto.subtle.decrypt({ name: 'AES-GCM', iv: b.subarray(0, 12), additionalData: bytes(dazu) }, k, b.subarray(12)));
export { satz };

/** Legt eine Gruppe an. Danach muss sie noch am Server geöffnet werden. */
export async function gruende(server: string[], name: string, w: { lager?: Lager; funker?: Funker } = {}): Promise<{ g: Gruppe; wurzel: Wurzel }> {
  const wurzel = await Wurzel.neu(), g = await oeffneAlsLeitung(server, name, wurzel.saat, w); await g.nimmAuf([]); return { g, wurzel };
}
export async function oeffneAlsLeitung(server: string[], name: string, saat: B, w: { lager?: Lager; funker?: Funker } = {}): Promise<Gruppe> { const z = await Wurzel.aus(saat), e = await z.einladung(server, name, { id: z.leitung, name: 'lehrkraft', echt: '', person: 'leitung' }, 0); return Gruppe.oeffne(e, { ...w, wurzel: saat, merken: true }); }
