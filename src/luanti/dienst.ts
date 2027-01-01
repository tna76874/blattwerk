/** Luanti in der Gruppe: wer die Welt führt, wer mitspielt, wann gesichert wird, und dass sofort Schluss ist, wenn die Leitung ausschaltet.
 *  Das Spiel selbst läuft in einem eigenen Fenster (public/luanti). Es kennt weder Gruppe noch Schlüssel, nur Pakete und Dateien. Aufbau: docs/luanti/TECHNIK.md. */
import { b64, vonB64 } from '../treff/krypto'; import type { Gruppe } from '../treff/gruppe/gruppe'; import { geht } from '../treff/gruppe/regeln'; import { neueKennung } from '../treff/gruppe/schluessel'; import { bote, register, siegel } from './anschluss'; import { type Antwort, antwortAus, type Auftrag, auftragOk, nameOk, ordne, type Ordnung, type Robo, roboAus } from './ordnung'; import { modus, verteile } from './modi'; import { type Auszeit, auszeitAus, type Bericht, berichtAus, heft, rechne, type Stand, texteDa } from './auszeit'; import { Fern } from './fern'; import { DATEIEN, type Dateien, Gescheitert, pruefeDateien, type Teilelager, type Uhr, Welt } from './welt';
/** Nur die Leitung schreibt das, unter lehrkraft/welt. server: Dort liegt die Marke, immer nur an einem. */
export interface Einstellung { id: string; server: string; art: 'bauen' | 'abenteuer'; land: 'huegel' | 'flach'; fuehren: 'alle' | 'leitung'; saat: string; /** Themenwelt aus modi.ts, leer: freie Welt. */ modus?: string }
export interface Sicherung { stand: string; name: string; zeit: number }
export type Rolle = '' | 'fuehrt' | 'gast' | /** auf einem gewöhnlichen Luanti-Server */ 'fern';
/** Ein UDP-Paket: Port dort, Port hier, Inhalt. */
type Paket = [number, number, string];
/** Das Fenster mit dem Spiel. */
export interface Fenster { an(m: object): void; hoere(f: (m: Record<string, unknown>) => void): void; zu(): void }
export interface Umgebung { lager: (gruppe: string, welt: string) => Promise<Teilelager & { zu(): void }>; uhr: () => Uhr & { zu(): void } }
const GESPERRT = 'Deine Lehrkraft hat dich für diese Welt gesperrt. Im Reiter „Luanti“ steht, wie es weitergeht.';
export const PORT = 30000, FUEHRUNG = '10.77.0.1'; const SICHERN = 30_000, STILLE = 12_000, FRAGE = 3000, STUECK = 60_000, name = (n: string) => /^[a-z0-9-]{1,20}$/.test(n);
/** Eine Zeile, wie sie im Spiel steht. */
export const chatzeile = (p: { von: string; an: string; inhalt?: string }, g: Pick<Gruppe, 'name' | 'nenne'>) => `${g.nenne(p.von)}${p.an === 'alle' ? '' : ` (nur an ${p.an === g.name ? 'dich' : g.nenne(p.an)})`}: ${(p.inhalt ?? '').replace(/\p{Cc}/gu, ' ').slice(0, 300)}`;
const einstellungOk = (e: unknown): e is Einstellung => { const x = e as Einstellung; return !!x && typeof x.id === 'string' && /^[a-z0-9-]{4,30}$/.test(x.id) && typeof x.server === 'string' && typeof x.saat === 'string' && /^\d{1,15}$/.test(x.saat); };

export class Dienst {
  welt: Welt | null = null; einst: Einstellung | null = null; rolle: Rolle = ''; meldung = ''; schlimm = false; /** Zeit der letzten geltenden Sicherung in dieser Sitzung. */ gesichert = 0; allein = false; /** Wer gerade mitspielt, soweit bekannt. */ spieler: string[] = []; ladung = 0;
  geregt: () => void = () => 0; private lager: (Teilelager & { zu(): void }) | null = null; private uhr: Uhr & { zu(): void }; private ab: (() => void)[] = []; private zu_ = false; private fenster: Fenster | null = null; private lauf = 0; private geraet = neueKennung(); private spiel; private baut: Promise<unknown> = Promise.resolve();
  private bereit = false; private host: { name: string; amt: number; geraet: string } | null = null; private gehoert = 0; private antwort: ((m: { bereit: boolean; geraet: string }) => void) | null = null; private gaeste = new Map<string, { name: string; geraet: string; ip: string; zuletzt: number }>(); private endet: ((d: Dateien | null) => void) | null = null; private schnapp: ((d: Dateien | null) => void) | null = null; private war = false; private raus = new Map<string, { m: Paket[]; l: number }>(); private wach: (() => void) | null = null;
  /** Was die Lehrkraft festgelegt hat. */ ordnung: Ordnung = ordne(null, 'bauen');
  private nr = 0; private offen = new Map<number, (a: Antwort) => void>(); private chatzahl = 0;
  constructor(readonly g: Gruppe, private u: Umgebung) {
    this.uhr = u.uhr(); this.fern = new Fern(this.g, { fenster: () => this.fenster, sag: (t, s) => this.sag(t, s), schlaf: ms => this.schlaf(ms), weck: () => this.wach?.(), zu: () => !this.an ? this.warum : this.gesperrt ? GESPERRT : '', gesperrt: () => this.ordnung.gesperrt, an: () => this.an, geregt: () => this.geregt(), vonVorn: () => this.vonVorn(), schliesse: g => this.schliesse(g), chat: () => this.letzterChat() });
    const db = g.db<unknown>('luanti'); this.spiel = g.kanal('luanti'); this.ab.push(db.hoere(() => { void this.richte(); void this.pruefeAuszeiten(); }), this.spiel.hoere((von, d) => this.hoere(von, d as Record<string, unknown>)), g.hoerePost(p => { if (p.dienst === 'chat' && p.zeit > g.jetzt() - 60_000) this.fenster?.an({ a: 'chat', l: [chatzeile(p, g)] }); })); void this.richte(); void this.pruefeAuszeiten(); void this.takt();
  }
  /** Der gewöhnliche Luanti-Server, falls die Lehrkraft einen gewählt hat (fern.ts). */
  readonly fern: Fern; private fernwar = '';
  private get warum() { return this.g.blatt.pause ? 'Die Lehrkraft hat eine Pause eingelegt.' : 'Die Lehrkraft hat Luanti ausgeschaltet.'; }
  private genannt = '';
  /** Kennung -> Anzeigename, wie die Leitung sie festgelegt hat. */
  private get anzeige() { return { leitname: this.g.nenne('lehrkraft', true), namen: this.g.blatt.namen ?? {}, leitung: this.g.leitende() }; }
  get an() { return geht(this.g.blatt.regeln.dienste, 'luanti') && !this.g.blatt.pause; }
  get spielt() { return !!this.fenster; }
  zu() { this.zu_ = true; this.schliesse('Du hast dich abgemeldet.'); this.fern.zu(); this.ab.splice(0).forEach(f => f()); this.welt?.zu(); this.lager?.zu(); this.uhr.zu(); }
  private sag(t: string, schlimm = false) { if (t === this.meldung && schlimm === this.schlimm) return; this.meldung = t; this.schlimm = schlimm; this.fenster?.an({ a: 'meldung', t, schlimm }); this.geregt(); }
  private schlaf(ms: number) { return new Promise<void>(ja => { const f = () => { ab(); this.wach = null; ja(); }, ab = this.uhr.nach(ms, f); this.wach = f; }); }
  private lies<T>(k: string) { const e = this.g.db<T>('luanti').lies('lehrkraft/' + k, 'lehrkraft'); return e?.w; }

  // ---- Welt öffnen, sobald die Leitung eine angelegt hat
  richte(): Promise<void> { const r = this.baut.then(() => this.richte_()).catch(e => { console.warn('Luanti:', e); }); this.baut = r; return r; }
  private async richte_() {
    if (this.zu_) return; const e = this.lies<Einstellung>('welt'), neu = einstellungOk(e) ? e : null; this.ordnung = ordne(this.lies('ordnung'), neu?.art ?? 'bauen'); this.setzeUm(); this.richteFern(); const gleich = this.einst?.id === neu?.id && this.einst?.server === neu?.server; this.einst = neu; if (gleich) { this.geregt(); return; }
    if (this.welt) { this.welt.zu(); this.welt = null; this.lager?.zu(); this.lager = null; this.schliesse('Die Lehrkraft hat die Welt gewechselt.'); } if (!neu) { this.geregt(); return; }
    this.lager = await this.u.lager(this.g.id, neu.id); const w = this.welt = new Welt(neu.id, this.geraet, register(this.g, neu.server, neu.id), siegel(this.g, neu.id), this.lager, bote(this.g), this.uhr, () => this.sicherungen().map(x => x.stand));
    w.anders = () => { this.wach?.(); this.geregt(); }; w.weg = grund => { this.gaeste.clear(); this.rolle = ''; if (this.fenster && !this.endet) { this.sag(grund); this.vonVorn(); } this.geregt(); }; w.fortschritt = (da, von) => { if (!this.rolle && !this.fern.ziel) this.sag(`Hole die Welt von den anderen … ${Math.floor(100 * da / von)} %`); }; this.geregt();
  }
  /** Die Lehrkraft hat zwischen eigener Welt und Luanti-Server gewechselt: Wer spielt, hört am alten Ort auf. */
  private get fernziel() { const z = this.fern.ziel; return z ? `${z.server} ${z.id}` : ''; }
  private richteFern() { const k = this.fernziel; if (k !== this.fernwar) { this.fernwar = k; if (this.fenster && !this.endet) { const t = 'Die Lehrkraft hat gewechselt, wo ihr spielt. Geh noch einmal hinein.'; if (this.welt?.fuehre) void this.beende(t); else this.schliesse(t); } } void this.fern.gleicheAb(); void this.fern.frageZeit(false); }
  sicherungen(): Sicherung[] { return (this.lies<Sicherung[]>('sicherungen') ?? []).filter(x => typeof x?.stand === 'string' && typeof x.name === 'string'); }

  // ---- Verwalten. Dauerhaftes steht unterschrieben in der Gruppe, Einmaliges geht als Auftrag an den Browser, in dem die Welt läuft.
  get gesperrt() { return this.ordnung.gesperrt.includes(this.g.name); }
  /** Gibt die Ordnung ans laufende Spiel und setzt eine Sperre bei der gesperrten Person selbst durch. */
  private setzeUm() {
    if (this.gesperrt && this.fenster && !this.endet) { const t = GESPERRT; if (this.welt?.fuehre) void this.beende(t); else this.schliesse(t); return; }
    if (this.rolle !== 'fuehrt' || !this.bereit || !this.fenster) return; for (const [k, x] of this.gaeste) if (this.ordnung.gesperrt.includes(x.name)) this.gaeste.delete(k); this.genannt = JSON.stringify(this.anzeige); this.fenster.an({ a: 'auftrag', x: { tu: 'ordnung', nr: 0, o: { ...this.ordnung, ...this.anzeige } } }); this.namen();
  }
  /** Nur die Leitung. Gilt sofort, wenn die Welt läuft, sonst ab dem nächsten Start. */
  async setzeOrdnung(x: Partial<Ordnung> & { stumm?: string[] }) {
    if (!this.g.leitung) throw new Error('Das kann nur die Lehrkraft.'); if (Array.isArray(x.stumm)) { const alt = this.g.blatt.regeln.stumm ?? {}; await this.g.setzeBlatt({ regeln: { ...this.g.blatt.regeln, stumm: Object.fromEntries(x.stumm.filter(n => name(n) && !this.g.leitet(n)).map(n => [n, alt[n] ?? this.g.jetzt()])) } }); if (Object.keys(x).length === 1) return; }
    await this.db().setze('lehrkraft/ordnung', ordne({ ...this.ordnung, ...x }, this.einst?.art ?? 'bauen')); await this.richte(); }
  /** Nur die Leitung: ein Auftrag ans laufende Spiel, egal in welchem Browser es läuft und ob man selbst mitspielt. */
  async auftrag(x: Auftrag): Promise<Antwort> {
    if (!this.g.leitung) return { ok: false, t: 'Das kann nur die Lehrkraft.' }; if (!auftragOk(x)) return { ok: false, t: 'Diesen Auftrag gibt es nicht.' }; if (this.fern.ziel) return this.fernauftrag(x);
    if (this.rolle === 'fuehrt' && this.bereit) return this.insSpiel(x); const k = this.welt?.kopf; if (!this.an || !k?.fuehrt || k.fuehrt === this.g.name) return { ok: false, t: 'Die Welt läuft gerade nicht.' };
    if (x.tu === 'raus' && typeof x.n === 'string') this.spiel.an(x.n, { t: 'raus', g: this.geraet }); // Die Person hört selbst auf, auch wenn sie die Welt führt.
    if (x.tu === 'raus' && x.n === k.fuehrt) return { ok: true }; return this.warte(k.fuehrt, nr => this.spiel.an(k.fuehrt, { t: 'auftrag', g: this.geraet, amt: k.amt, nr, x }), 12_000);
  }
  /** Auf einem fremden Server geht nur, was der Treffpunkt durchsetzen kann. */
  private async fernauftrag(x: Auftrag): Promise<Antwort> { if (x.tu === 'lage') return { ok: true, spieler: (await this.fern.holeSpielende()).map(n => ({ n })) }; if (x.tu !== 'raus' || typeof x.n !== 'string') return { ok: false, t: 'Das geht nur in der Welt der Gruppe.' }; await this.fern.trenne(x.n === '*' ? [] : [x.n]); return { ok: true }; }
  private insSpiel(x: Auftrag, von = this.g.name) { if (this.g.leitung && x.tu === 'raus' && typeof x.n === 'string') this.spiel.an(x.n, { t: 'raus', g: this.geraet }); return this.warte('', nr => { this.fenster?.an({ a: 'auftrag', x: { ...x, von, nr } }); return true; }, 10_000); }
  private wartetAuf = new Map<number, string>();
  /** von: wer antworten darf, '': das eigene Spielfenster. */
  private warte(von: string, los: (nr: number) => unknown, ms: number) { return new Promise<Antwort>(ja => { const nr = ++this.nr, fertig = (a: Antwort) => { ab(); this.offen.delete(nr); this.wartetAuf.delete(nr); ja(a); }, ab = this.uhr.nach(ms, () => fertig({ ok: false, t: 'Das Spiel antwortet nicht.' })); this.offen.set(nr, fertig); this.wartetAuf.set(nr, von); if (los(nr) === false) fertig({ ok: false, t: 'Der Browser, in dem die Welt läuft, ist gerade nicht erreichbar.' }); }); }
  private antworte(von: string, w: unknown) { const nr = (w as { nr?: unknown } | null)?.nr; if (typeof nr === 'number' && this.wartetAuf.get(nr) === von) this.offen.get(nr)?.(antwortAus(w)); }
  /** Es gibt nur einen Chat, den des Treffpunkts. Was jemand im Spiel schreibt, unterschreibt und verschickt dieser Tab, nie der Browser, in dem die Welt läuft. */
  private async sprich(x: unknown) {
    const t = typeof x === 'string' ? x.replace(/\p{Cc}/gu, ' ').trim().slice(0, 200) : ''; if (!t) return; try { if (++this.chatzahl > 3) throw new Error('Nicht so schnell'); if (this.fern.ziel && t.startsWith('/')) throw new Error('Befehle an den Luanti-Server gehen nur mit Tastatur und nur für die Lehrkraft'); if (this.ordnung.halt && !this.g.leitung && !this.fern.ziel) throw new Error('Deine Lehrkraft hat das Spiel angehalten'); await this.g.sende('alle', 'chat', t); } catch (e) { this.fenster?.an({ a: 'chat', l: [`Nicht gesendet: ${(e as Error).message}.`] }); }
  }
  /** Wer hineinkommt, sieht das Letzte aus der vergangenen Viertelstunde. */
  private letzterChat() { return this.g.chatverlauf().filter(p => p.zeit > this.g.jetzt() - 900_000).slice(-5).map(p => chatzeile(p, this.g)); }
  async stelleChat(an: boolean) { if (!this.g.leitung) throw new Error('Das kann nur die Lehrkraft.'); const r = this.g.blatt.regeln; await this.g.setzeBlatt({ regeln: { ...r, dienste: { ...r.dienste, chat: an } } }); }
  /** Das Spielfenster der Leitung hat einen Knopf „Verwalten“. Es zeigt dasselbe wie der Reiter, die Aufträge gibt aber immer dieser Tab. */
  private async vomKnopf(m: Record<string, unknown>) { const nr = m.nr, f = this.fenster; if (!this.g.leitung || !f) return; let w: unknown; try { w = m.was === 'ordnung' ? (await this.setzeOrdnung(m.x as Partial<Ordnung>), { ok: true }) : m.was === 'auszeit' ? (await this.stelleAuszeit(m.x as { n: string; z: Partial<Auszeit> | null }), { ok: true }) : m.was === 'chat' ? (await this.stelleChat(m.x === true), { ok: true }) : m.was === 'stand' ? { ok: true } : await this.auftrag(m.x as Auftrag); } catch (e) { w = { ok: false, t: (e as Error).message }; } f.an({ a: 'antwort', nr, w, z: this.verwaltung() }); }
  // ---- Bauroboter: Der Editor sitzt im Spielfenster (editor.ts), jeder Wunsch geht unter dem Namen dieser Person an den Browser, in dem die Welt läuft.
  private async robo(m: Record<string, unknown>) {
    const nr = m.nr, f = this.fenster, x = roboAus(m.x), h = this.host; if (!f) return; const w: Antwort = !x ? { ok: false, t: 'Das kennt der Roboter nicht.' } : this.rolle === 'fuehrt' && this.bereit ? await this.insSpiel({ ...x, tu: 'robo', n: this.g.name }) : this.rolle === 'gast' && h ? await this.warte(h.name, n => this.spiel.an(h.name, { t: 'robo', g: this.geraet, amt: h.amt, nr: n, x }), 10_000) : { ok: false, t: 'Die Welt läuft gerade nicht.' };
    f.an({ a: 'antwort', nr, w });
  }
  /** Das Spiel öffnet oder schließt den Editor bei einer Person, etwa nach einem Klick auf den Roboter. */
  private ruf(w: unknown) { const r = w as { robo?: unknown; n?: unknown } | null; if (typeof r?.robo !== 'string' || typeof r.n !== 'string') return false; const auf = r.robo === 'auf'; if (r.n === this.g.name) this.fenster?.an({ a: 'robo', auf }); else if ([...this.gaeste.values()].some(x => x.name === r.n)) this.spiel.an(r.n, { t: 'ruf', g: this.geraet, amt: this.welt?.kopf?.amt, auf }); return true; }
  // ---- Auszeit (auszeit.ts): gesperrt wie sonst, dazu ein Eintrag, den nur die Lehrkraft und die Person lesen können
  auszeit(n = this.g.name): Auszeit | null { return auszeitAus(this.lies('auszeit-' + n)); }
  bericht(z: Auszeit, n = this.g.name): Bericht { return berichtAus(this.g.db('luanti').lies(n + '/auszeit', n)?.w, z.nr); }
  /** Die Person selbst gibt ihren Stand ab. */
  async gibAb(b: Bericht) { await this.db().setze(this.g.name + '/auszeit', b, ['lehrkraft']); }
  /** Nur die Leitung. Erst sperren, dann den Grund schreiben: Ein Grund ohne Sperre gilt als erledigt und wird aufgeräumt. */
  async gibAuszeit(n: string, x: Partial<Auszeit>) { if (!this.g.leitung) throw new Error('Das kann nur die Lehrkraft.'); const z = auszeitAus({ ...x, nr: neueKennung().slice(0, 16), seit: Date.now() }); if (!z || n === 'lehrkraft' || !nameOk(n)) throw new Error('Das hat nicht geklappt.'); if (!this.ordnung.gesperrt.includes(n)) await this.setzeOrdnung({ gesperrt: [...this.ordnung.gesperrt, n] }); await this.db().setze('lehrkraft/auszeit-' + n, z, [n]); this.geregt(); }
  async beendeAuszeit(n: string) { await this.setzeOrdnung({ gesperrt: this.ordnung.gesperrt.filter(x => x !== n) }); await this.db().loesche('lehrkraft/auszeit-' + n); this.geregt(); }
  /** Was die Lehrkraft sieht, von ihrem Browser nachgerechnet. */
  auszeiten: { n: string; grund: string; selbst: boolean; stand: Stand; passiert: string; gut: string; fertig: boolean; zahl: number }[] = []; private prueft = false; private nochmal = false;
  private async pruefeAuszeiten() {
    if (!this.g.leitung) return; if (this.prueft) { this.nochmal = true; return; } this.prueft = true;
    try { do { this.nochmal = false; await this.richte(); const l: Dienst['auszeiten'] = []; for (const e of this.db().alle()) { const n = e.k.match(/^lehrkraft\/auszeit-(.+)$/)?.[1], z = n && e.von === 'lehrkraft' ? auszeitAus(e.w) : null; if (!n || !z) continue; if (!this.ordnung.gesperrt.includes(n)) { if (Date.now() - z.seit > 5000) await this.db().loesche(e.k); continue; } const b = this.bericht(z, n), stand = rechne(await heft(), z, b); if (this.zu_) return; if (z.selbst && b.fertig && stand.geschafft && texteDa(b)) { await this.beendeAuszeit(n); continue; } l.push({ n, grund: z.grund, selbst: z.selbst, stand, passiert: b.passiert, gut: b.gut, fertig: b.fertig, zahl: z.zahl }); } this.auszeiten = l; } while (this.nochmal && !this.zu_); } catch (e) { console.warn('Luanti:', e); } finally { this.prueft = false; } this.geregt();
  }
  /** Alles, was die Verwaltung zeigt. */
  stelleAuszeit(x: { n: string; z: Partial<Auszeit> | null }) { return x.z ? this.gibAuszeit(x.n, x.z) : this.beendeAuszeit(x.n); }
  verwaltung() { return { leitung: this.g.leitende(), ordnung: { ...this.ordnung, stumm: Object.keys(this.g.blatt.regeln.stumm ?? {}) }, auszeiten: this.auszeiten, namen: { ...this.g.blatt.namen, lehrkraft: this.g.nenne('lehrkraft', true) }, chatAn: !!this.g.blatt.regeln.dienste.chat, art: this.einst?.art ?? 'bauen', chat: this.g.chatverlauf().filter(p => p.an === 'alle').slice(-100).map(p => ({ n: this.g.nenne(p.von), t: p.inhalt ?? '' })), leute: [...new Set(this.g.raum().alle.map(m => m.name))].filter(n => !this.g.leitet(n)).sort(), fern: !!this.fern.ziel, laeuft: !!this.fern.ziel && this.an || this.rolle === 'fuehrt' && this.bereit || this.an && !!this.welt?.kopf?.fuehrt && this.welt.kopf.fuehrt !== this.g.name, drin: this.spielt && !!this.rolle }; }

  // ---- Mitspielen
  /** f: das eben geöffnete Fenster. */
  spiele(f: Fenster) { this.schliesse(''); this.trotzdem = false; this.fernwar = this.fernziel; this.fern.frisch(); this.fenster = f; this.stumm = -1; const lauf = ++this.lauf; this.war = false; this.bereit = false; this.sag('Das Spiel lädt …'); f.hoere(m => { if (this.lauf === lauf) void this.vomSpiel(m); }); this.geregt(); }
  /** Schließt das Spiel sofort. Wer führt, sichert dabei noch. */
  schliesse(grund: string) { const f = this.fenster; if (!f) return; if (this.welt?.fuehre) { void this.beende(grund); return; } this.lauf++; this.fern.beende(); this.fenster = null; this.rolle = ''; this.host = null; this.gaeste.clear(); f.an({ a: 'ende', grund }); f.zu(); this.meldung = grund; this.schlimm = false; this.geregt(); }
  /** Führung abgeben: ein letzter Schnappschuss, sichern, dann ist jemand anderes dran. */
  async beende(grund: string) {
    const f = this.fenster, w = this.welt; if (!f) return; if (!w?.fuehre || this.endet) { if (!this.endet) this.schliesse(grund); return; } this.sag('Sichere die Welt …'); this.rolle = ''; this.gaeste.clear(); // ab jetzt nimmt das Spiel keine Pakete mehr an
    const d = await new Promise<Dateien | null>(ja => { const ab = this.uhr.nach(20_000, () => ja(null)); this.endet = x => { ab(); ja(x); }; f.an({ a: 'schluss' }); }); let t = grund;
    try { if (d && w.fuehre) { const e = await w.sichere(d, true); if (e === 'entwurf') t += ' Es war niemand sonst da: Dein letzter Stand liegt nur in diesem Browser und gilt, solange niemand anderes weiterspielt.'; else this.gesichert = Date.now(); } else t += ' Das letzte Sichern hat nicht geklappt. Es gilt der Stand davor.'; } catch (e) { t += ' ' + (e as Error).message; }
    this.endet = null; w.fuehre = false; this.schliesse(t.trim());
  }
  /** Das Fenster lädt sich neu und fängt in der neuen Rolle an. */
  private vonVorn() { this.fern.beende(); this.rolle = ''; this.host = null; this.bereit = false; this.gaeste.clear(); this.war = true; this.schnapp?.(null); this.fenster?.an({ a: 'neu' }); this.geregt(); }
  /** Wie oft das Fenster hintereinander nicht geantwortet hat. -1: noch nie gehört. Stürzt der Tab ab, meldet er sich nicht ab, und ohne das bliebe die Welt an ihm hängen. */
  private stumm = -1;
  /** Handys und Tablets führen die Welt nur, wenn jemand das ausdrücklich will: Geht der Bildschirm aus, stünden sonst alle. */
  private mobil = false; private trotzdem = false;
  private async vomSpiel(m: Record<string, unknown>) {
    if (m.a === 'puls') { this.stumm = 0; return; } if (this.stumm > 0) this.stumm = 0;
    if (m.a === 'raus') this.verschicke(m.l); else if (m.a === 'stand') { const d = this.liesDateien(m.d); if (m.ende && this.endet) this.endet(d); else this.schnapp?.(d); }
    else if (m.a === 'hier') this.trotzdem = true; else if (m.a === 'bereit') { this.bereit = false; this.mobil = m.mobil === true; if (this.fern.ziel) { const l = this.lauf; await this.fern.beginne(() => this.lauf === l && !this.zu_ && !!this.fern.ziel, this.fenster!); if (this.lauf === l && this.fern.spielt) { this.rolle = 'fern'; this.bereit = true; this.geregt(); } } else await this.beginne(this.lauf); } else if (m.a === 'laeuft') { this.bereit = true; this.setzeUm(); this.geregt(); } else if (m.a === 'verwalte') void this.vomKnopf(m);
    else if (m.a === 'konto') void this.fern.tippe(m.x); else if (m.a === 'robo') void this.robo(m); else if (m.a === 'gesagt' && this.rolle === 'fuehrt') { if (!this.ruf(m.w)) this.antworte('', m.w); } else if (m.a === 'sprich') void this.sprich(m.t);
    else if (m.a === 'beenden') void this.beende('Du hast das Spiel beendet.'); else if (m.a === 'weg') { if (this.endet) this.endet(null); else { const w = this.welt; if (w?.fuehre) { this.endet = () => 0; await w.gibAuf(); this.endet = null; } this.schliesse('Das Spielfenster ist zu.'); } }
    else if (m.a === 'getrennt' && this.rolle === 'gast') this.vonVorn();
  }
  private liesDateien(x: unknown): Dateien | null { try { const d: Dateien = new Map((x as [string, Uint8Array][]).filter(([n]) => (DATEIEN as readonly string[]).includes(n))); pruefeDateien(d); return d.has('map.sqlite') ? d : null; } catch (e) { console.warn('Luanti:', e); return null; } }
  /** Findet heraus, wer führt. Ist da jemand, spiele ich dort mit. Sonst übernehme ich. */
  private async beginne(lauf: number) {
    const gilt = () => this.lauf === lauf && !this.zu_, warten = async (t: string, ms: number) => { this.sag(t); await this.schlaf(ms); };
    if (this.war) await this.schlaf(this.rang() * 2500); // Nach einem Ausfall beginnen nicht alle zugleich.
    while (gilt()) {
      const w = this.welt, e = this.einst; if (!this.an) { this.schliesse(this.warum); return; } if (this.gesperrt) { this.schliesse(GESPERRT); return; } if (!w || !e) { await warten('Es gibt noch keine Welt. Deine Lehrkraft legt sie an.', 2000); continue; }
      try {
        const k = await w.frisches(); if (!gilt()) return; if (!k) { await warten('Es gibt noch keine Welt. Deine Lehrkraft legt sie an.', 3000); continue; }
        if (k.fuehrt && (e.fuehren !== 'leitung' || this.g.leitet(k.fuehrt))) { if (k.fuehrt === this.g.name && k.geraet !== this.geraet && await this.frage(k)) { this.schliesse('Du spielst schon in einem anderen Fenster oder an einem anderen Gerät.'); return; } const a = k.fuehrt === this.g.name ? null : await this.frage(k); if (!gilt()) return; if (a?.bereit) { this.trittBei(k, a.geraet); return; } if (a) { await warten(`${this.g.nenne(k.fuehrt, true)} startet gerade die Welt …`, 1500); continue; } }
        if (e.fuehren === 'leitung' && !this.g.leitung) { await warten('Warte auf deine Lehrkraft. In dieser Gruppe läuft die Welt nur bei ihr.', 2500); continue; }
        if (this.mobil && !this.trotzdem) { const t = 'Gerade läuft die Welt nirgends. Am besten geht zuerst jemand an einem Computer hinein, dann bist du von selbst dabei.'; this.sag(t); this.fenster?.an({ a: 'warte', t }); await this.schlaf(2500); continue; }
        this.sag('Hole die Welt …'); const d = await w.uebernimm(); if (!gilt()) { await w.gibAuf(); return; } this.rolle = 'fuehrt'; this.host = null; this.war = false; this.sag(w.ungesichert ? 'Dein letzter Stand war nur in diesem Browser. Er wird jetzt verteilt.' : 'Die Welt startet bei dir …'); this.fenster!.an({ a: 'start', rolle: 'fuehrt', name: this.g.name, leitet: this.g.leitung, leitung: this.g.leitende(), einst: e, modus: modus(e.modus), port: PORT, robo: modus(e.modus)?.hand === false, dateien: [...d], chat: this.letzterChat() }); this.namen(); void this.fuehre(lauf); this.geregt(); return;
      } catch (x) { if (!gilt()) return; const a = x instanceof Gescheitert ? x.art : ''; if (a === 'bruch') { this.sag((x as Error).message, true); await this.schlaf(4000); } else await warten(a === 'gehalten' ? 'Einen Moment, die Welt wird gerade frei …' : (x as Error).message, a === 'fehlt' ? 5000 : 2000); }
    }
  }
  private rang() { return [...this.g.namenDa(), this.g.name].sort((a, b) => Number(this.g.leitet(b)) - Number(this.g.leitet(a)) || (a < b ? -1 : 1)).indexOf(this.g.name) % 8; }
  private frage(k: { fuehrt: string; amt: number; geraet: string }) { return new Promise<{ bereit: boolean; geraet: string } | null>(ja => { let ab = () => 0 as unknown; const fertig = (x: { bereit: boolean; geraet: string } | null) => { ab(); this.antwort = null; ja(x); }; ab = this.uhr.nach(FRAGE, () => fertig(null)); this.antwort = x => { if (x.geraet === k.geraet) fertig(x); }; if (k.fuehrt === this.g.name || !this.spiel.an(k.fuehrt, { t: 'frag', amt: k.amt, g: this.geraet })) if (k.fuehrt !== this.g.name) fertig(null); }); }
  private trittBei(k: { fuehrt: string; amt: number }, geraet: string) { this.rolle = 'gast'; this.host = { name: k.fuehrt, amt: k.amt, geraet }; this.gehoert = this.uhr.jetzt(); this.war = false; this.sag(`Du spielst mit. Die Welt läuft bei ${this.g.nenne(k.fuehrt, true)}.`); this.fenster!.an({ a: 'start', rolle: 'gast', name: this.g.name, leitet: this.g.leitung, einst: this.einst, ip: FUEHRUNG, port: PORT, robo: modus(this.einst?.modus)?.hand === false, chat: this.letzterChat() }); this.geregt(); }

  // ---- Führen
  private async fuehre(lauf: number) {
    const w = this.welt!; let pause = SICHERN; while (this.lauf === lauf && w.fuehre && !this.endet) { await new Promise<void>(ja => { this.uhr.nach(this.bereit ? pause : 1000, ja); }); if (this.lauf !== lauf || !w.fuehre || this.endet || !this.bereit) continue; await this.sichere().catch(() => 0); pause = SICHERN; }
  }
  /** Schnappschuss aus dem laufenden Spiel holen und verteilen. */
  async sichere() {
    const w = this.welt, f = this.fenster; if (!w?.fuehre || !f || !this.bereit) return; const d = await new Promise<Dateien | null>(ja => { const ab = this.uhr.nach(15_000, () => ja(null)); this.schnapp = x => { ab(); ja(x); }; f.an({ a: 'sichern' }); }); this.schnapp = null; if (!d || !w.fuehre || this.endet) return;
    try { const e = await w.sichere(d); this.allein = e === 'entwurf'; if (e !== 'entwurf') { this.gesichert = Date.now(); this.sag('Die Welt läuft bei dir. Lass dieses Fenster und den Treffpunkt offen.'); } else this.sag('Es ist niemand sonst da. Der Stand liegt nur in diesem Browser.'); } catch (e) { if (e instanceof Gescheitert && e.art === 'voll') this.sag(e.message + ' Neues wird nicht mehr gesichert.', true); else console.warn('Luanti:', e); } this.geregt();
  }
  /** Das Spiel lässt nur diese Namen herein, jeden nur unter seiner Adresse. Beides kommt vom Treffpunkt, nicht vom Paket. */
  private namen() { this.fenster?.an({ a: 'namen', l: [['127.0.0.1', this.g.name], ...[...this.gaeste.values()].map(x => [x.ip, x.name])] }); this.spieler = [...new Set([...this.gaeste.values()].map(x => x.name))]; }
  private gast(von: string, geraet: string) {
    const k = von + ' ' + geraet; let x = this.gaeste.get(k); if (!x) { if (this.gaeste.size >= 60 || !name(von) || this.ordnung.gesperrt.includes(von)) return null; const belegt = new Set([...this.gaeste.values()].map(y => y.ip)); let ip = ''; for (let i = 2; i < 250; i++) if (!belegt.has(ip = `10.77.1.${i}`)) break; x = { name: von, geraet, ip, zuletzt: 0 }; this.gaeste.set(k, x); this.namen(); this.geregt(); } x.zuletzt = this.uhr.jetzt(); return x;
  }

  // ---- Pakete. Von wem etwas kommt, sagt die Verschlüsselung der Gruppe, nie der Inhalt.
  private hoere(von: string, m: Record<string, unknown>) {
    if (!m || typeof m !== 'object' || !this.an) return; const w = this.welt, geraet = typeof m.g === 'string' && /^[\w-]{8,30}$/.test(m.g) ? m.g : ''; if (!geraet || !w) return;
    if (m.t === 'frag') { if (this.rolle === 'fuehrt' && w.fuehre && m.amt === w.kopf!.amt) { this.spiel.an(von, { t: 'bin', amt: m.amt, g: this.geraet, z: geraet, b: this.bereit }); if (this.gaeste.has(von + ' ' + geraet)) this.gast(von, geraet); } return; }
    if (m.t === 'bin') { if (m.z !== this.geraet) return; if (this.host && von === this.host.name && geraet === this.host.geraet && m.amt === this.host.amt) this.gehoert = this.uhr.jetzt(); this.antwort?.({ bereit: m.b === true, geraet }); return; }
    if (m.t === 'raus') { if (this.g.leitet(von) && this.fenster && !this.g.leitung && !this.endet) { const t = 'Deine Lehrkraft hat dich aus der Welt geschickt. Sprich mit ihr, bevor du wieder hineingehst.'; if (w.fuehre) void this.beende(t); else this.schliesse(t); } return; }
    if (m.t === 'auftrag') { const nr = m.nr, x = m.x; if (!this.g.leitet(von) || this.rolle !== 'fuehrt' || !this.bereit || m.amt !== w.kopf?.amt || typeof nr !== 'number' || !auftragOk(x)) return; void this.insSpiel(x, von).then(a => this.spiel.an(von, { t: 'antwort', g: this.geraet, w: { ...a, nr } })); return; }
    if (m.t === 'robo') { const nr = m.nr, x: Robo | null = roboAus(m.x); if (this.rolle !== 'fuehrt' || !this.bereit || m.amt !== w.kopf?.amt || typeof nr !== 'number' || !x || !this.gaeste.has(von + ' ' + geraet)) return; void this.insSpiel({ ...x, tu: 'robo', n: von }, von).then(a => this.spiel.an(von, { t: 'antwort', g: this.geraet, w: { ...a, nr } })); return; }
    if (m.t === 'ruf') { if (this.rolle === 'gast' && this.host && von === this.host.name && geraet === this.host.geraet && m.amt === this.host.amt) this.fenster?.an({ a: 'robo', auf: m.auf === true }); return; }
    if (m.t === 'antwort') { this.antworte(von, m.w); return; }
    if (m.t !== 'p' || !this.bereit && this.rolle === 'fuehrt' || !Array.isArray(m.l) || m.l.length > 500) return; let ip: string;
    if (this.rolle === 'fuehrt' && w.fuehre) { if (m.amt !== w.kopf!.amt) return; const x = this.gast(von, geraet); if (!x) return; ip = x.ip; } else if (this.rolle === 'gast' && this.host && von === this.host.name && geraet === this.host.geraet && m.amt === this.host.amt && m.z === this.geraet) { ip = FUEHRUNG; this.gehoert = this.uhr.jetzt(); } else return;
    const port = (x: unknown): x is number => Number.isInteger(x) && (x as number) > 0 && (x as number) < 65536, l: [string, number, number, Uint8Array][] = []; for (const p of m.l as Paket[]) { if (!Array.isArray(p) || !port(p[0]) || !port(p[1]) || typeof p[2] !== 'string' || p[2].length > 4000 || this.rolle === 'fuehrt' && p[0] !== PORT) continue; try { l.push([ip, p[0], p[1], vonB64(p[2])]); } catch { /* unlesbar */ } } if (l.length) this.fenster?.an({ a: 'rein', l });
  }
  private verschicke(l: unknown) {
    if (!Array.isArray(l) || !this.rolle || !this.an) return; if (this.rolle === 'fern') { this.fern.verschicke(l); return; } const amt = this.rolle === 'gast' ? this.host?.amt : this.welt?.kopf?.amt, ziele = new Map<string, { wem: string; z: string }>(); if (this.rolle === 'gast' && this.host) ziele.set(FUEHRUNG, { wem: this.host.name, z: this.host.geraet }); else for (const x of this.gaeste.values()) ziele.set(x.ip, { wem: x.name, z: x.geraet });
    this.raus.clear(); const los = (ip: string) => { const r = this.raus.get(ip), z = ziele.get(ip); if (r?.m.length && z) this.spiel.an(z.wem, { t: 'p', amt, g: this.geraet, z: z.z, l: r.m }); this.raus.delete(ip); };
    for (const [ip, port, von, d] of l as [string, number, number, Uint8Array][]) { if (!ziele.has(ip) || !(d instanceof Uint8Array)) continue; let r = this.raus.get(ip) ?? { m: [], l: 0 }; if (r.l + d.length > STUECK || r.m.length >= 400) { los(ip); r = { m: [], l: 0 }; } this.raus.set(ip, r); r.m.push([port, von, b64(d)]); r.l += d.length; } for (const ip of [...this.raus.keys()]) los(ip);
  }

  // ---- Jede Sekunde nachsehen
  private async takt() {
    let n = 0, war = false; while (!this.zu_) {
      await new Promise<void>(ja => { this.uhr.nach(1000, ja); }); const w = this.welt; this.chatzahl = 0; if (this.zu_) return; if (this.fenster && !this.an && !this.endet) this.pruefeRegel(); if (this.fenster) { this.fenster.an({ a: 'puls' }); if (this.stumm >= 0 && ++this.stumm > 45) { this.stumm = -1; void this.vomSpiel({ a: 'weg' }); } } if (w?.fuehre) void w.takt(); else if (this.g.verbunden && (n++ % 60 === 0 || !war)) { void w?.pflege().then(() => this.riegle()).catch(() => 0); } war = this.g.verbunden;
      if (this.rolle === 'gast' && this.host) { if (w?.kopf && (w.kopf.amt !== this.host.amt || w.bruch)) this.vonVorn(); else if (this.uhr.jetzt() - this.gehoert > STILLE) { this.sag(`${this.g.nenne(this.host.name, true)} antwortet nicht mehr.`); this.vonVorn(); } else this.spiel.an(this.host.name, { t: 'frag', amt: this.host.amt, g: this.geraet }); }
      if (this.rolle === 'fuehrt') { const j = this.uhr.jetzt(); let weg = false; for (const [k, x] of this.gaeste) if (j - x.zuletzt > 30_000) { this.gaeste.delete(k); weg = true; } if (weg) { this.namen(); this.geregt(); } }
    }
  }
  /** Sofort aufrufen, wenn sich die Regeln der Gruppe geändert haben. */
  pruefeRegel() { void this.riegle(); void this.fern.gleicheAb(); if (this.genannt !== JSON.stringify(this.anzeige)) this.setzeUm(); if (this.an || !this.fenster) { if (this.an && !this.fenster && /^Die Lehrkraft hat (eine Pause|Luanti ausg)/.test(this.meldung)) this.meldung = ''; this.geregt(); return; } const grund = this.warum; if (this.welt?.fuehre) void this.beende(grund); else this.schliesse(grund); }

  // ---- Nur die Leitung
  private db() { return this.g.db<unknown>('luanti'); }
  async neueWelt(y: Pick<Einstellung, 'art' | 'land' | 'fuehren' | 'modus'>) {
    const t = modus(y.modus), x = { ...y, modus: t?.id ?? '', ...(t ? { art: 'bauen' as const, land: 'flach' as const } : {}) };
    const server = this.g.wegstand().find(s => s.an)?.server; if (!server) throw new Error('Dafür braucht es eine Verbindung zum Server.'); const alt = this.einst; await this.g.zettel(server, 'welt-probe').lies().catch(() => { throw new Error('Der Server des Treffpunkts antwortet nicht oder ist zu alt für Luanti. Nimm die neueste Fassung.'); }); const id = neueKennung().toLowerCase().replace(/[^a-z0-9]/g, '').padEnd(8, 'x'), saat = String(crypto.getRandomValues(new Uint32Array(1))[0]);
    const e: Einstellung = { id, server, saat, ...x }; this.schliesse(''); await this.db().setze('lehrkraft/sicherungen', []); await this.db().setze('lehrkraft/ordnung', ordne({ ...this.ordnung, halt: false, staat: { ...this.ordnung.staat, an: !!t?.staat }, fliegen: t ? t.fliegen : undefined, zeit: '', steht: [], orte: [], grenze: 0, start: t ? { x: 0, y: 9, z: t.id === 'schatzkarte' ? -24 : -38 } : null, gebiete: t ? [...(t.schutz ? [{ ...t.schutz, darf: [] }] : []), ...this.plaetze(t)] : [] }, e.art)); /* Orte gehören zur alten Welt, Absprachen mit Personen bleiben. */ await this.db().setze('lehrkraft/welt', e); await this.richte(); await this.welt!.bestimme(''); if (alt) await this.g.zettel(alt.server, 'welt-' + alt.id).setze(0, '', { chef: true }).catch(() => 0); this.geregt();
  }
  /** Die Plätze einer Themenwelt, reihum an alle verteilt, die gerade zur Gruppe gehören. Ohne Kinder bleibt alles offen. */
  private plaetze(t: NonNullable<ReturnType<typeof modus>>) { const l = [...new Set(this.g.raum().alle.map(m => m.name))].filter(n => !this.g.leitet(n)).sort(); return l.length && !t.staat ? verteile(t, l).filter(p => p.darf.length) : []; }
  async verteilePlaetze() { const t = modus(this.einst?.modus); if (t && !t.staat) await this.setzeOrdnung({ gebiete: [...this.ordnung.gebiete.filter(g => !/^Team /.test(g.name)), ...this.plaetze(t)] }); }
  async stelleEin(x: Partial<Pick<Einstellung, 'fuehren' | 'art'>>) { if (this.einst) await this.db().setze('lehrkraft/welt', { ...this.einst, ...x }); }
  async loescheWelt() { const e = this.einst; if (!e) return; this.schliesse(''); await this.db().setze('lehrkraft/sicherungen', []); await this.db().loesche('lehrkraft/welt'); await this.g.zettel(e.server, 'welt-' + e.id).setze(0, '', { chef: true }).catch(() => 0); await this.richte(); }
  /** Hebt den geltenden Stand auf, bei der Leitung und bei allen, die Stände aufbewahren. */
  async hebeAuf(name: string) { const w = this.welt; if (!w) return; if (w.fuehre) await this.sichere(); const k = await w.frisches(); if (!k?.stand) throw new Error('In dieser Welt war noch niemand.'); await w.hole(k.stand); const l = this.sicherungen(); if (l.length >= 6) throw new Error('Sechs Sicherungen sind das Höchste. Lösche zuerst eine.'); await this.db().setze('lehrkraft/sicherungen', [...l.filter(x => x.stand !== k.stand), { stand: k.stand, name: name.slice(0, 40), zeit: Date.now() }]); }
  async wirfWeg(stand: string) { await this.db().setze('lehrkraft/sicherungen', this.sicherungen().filter(x => x.stand !== stand)); }
  async setzeZurueck(stand: string) { if (!this.welt) return; await this.welt.bestimme(stand); }
  private riegelt = false; private async riegle() { const k = this.welt?.kopf; if (!this.g.leitung || this.riegelt || !k || !this.welt!.bruch && !!k.zu === !geht(this.g.blatt.regeln.dienste, 'luanti')) return; this.riegelt = true; try { if (this.welt!.bruch && k.zu) await this.welt!.bestimme(k.stand); /* Jemand hat trotz Sperre geschrieben: Es gilt wieder der letzte Stand davor. */ await this.riegel(); } catch (e) { console.warn('Luanti:', e); } finally { this.riegelt = false; this.geregt(); } }
  /** Ist Luanti aus, wird die Welt verschlossen: Was danach noch jemand schreibt, gilt nicht. Vorher bekommt, wer führt, Zeit zum Sichern. */
  async riegel() { const w = this.welt; if (!w || !this.g.leitung) return; const soll = !geht(this.g.blatt.regeln.dienste, 'luanti'); if (soll) for (let i = 0; i < 40 && w.kopf?.fuehrt && !geht(this.g.blatt.regeln.dienste, 'luanti'); i++) await new Promise<void>(ja => { this.uhr.nach(1000, ja); }); if (this.zu_ || this.welt !== w || soll !== !geht(this.g.blatt.regeln.dienste, 'luanti')) return; await w.verschliesse(soll); }
  /** Eine Datei mit der ganzen Welt, zum Aufbewahren außerhalb der Gruppe. */
  async alsDatei(): Promise<Uint8Array<ArrayBuffer>> { const w = this.welt, k = await w?.frisches(); if (!w || !k?.stand) throw new Error('In dieser Welt war noch niemand.'); return packe(await w.oeffne(k.stand)); }
  async ausDatei(b: Uint8Array) { if (!this.welt) throw new Error('Lege zuerst eine Welt an.'); await this.welt.setzeEin(entpacke(b)); }
}
const KENNUNG = 'blattwerk-welt 1\n';
export function packe(d: Dateien): Uint8Array<ArrayBuffer> { const kopf = new TextEncoder().encode(KENNUNG + JSON.stringify([...d].map(([n, b]) => [n, b.length])) + '\n'), e = new Uint8Array([...d.values()].reduce((s, b) => s + b.length, kopf.length)); e.set(kopf); let i = kopf.length; for (const b of d.values()) { e.set(b, i); i += b.length; } return e; }
export function entpacke(b: Uint8Array): Dateien {
  const nein = () => new Error('Das ist keine gesicherte Welt.'), a = KENNUNG.length; if (new TextDecoder().decode(b.subarray(0, a)) !== KENNUNG) throw nein(); const i = b.indexOf(10, a); if (i < 0 || i > a + 2000) throw nein(); let l: [string, number][]; try { l = JSON.parse(new TextDecoder().decode(b.subarray(a, i))) as [string, number][]; } catch { throw nein(); }
  const d: Dateien = new Map(); let p = i + 1; if (!Array.isArray(l)) throw nein(); for (const x of l) { if (!Array.isArray(x) || typeof x[0] !== 'string' || d.has(x[0]) || !Number.isSafeInteger(x[1]) || x[1] < 0 || p + x[1] > b.length) throw nein(); d.set(x[0], b.slice(p, p + x[1])); p += x[1]; } if (p !== b.length) throw nein(); pruefeDateien(d); return d;
}
