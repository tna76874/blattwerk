/** Der Spielstand einer gemeinsamen Welt, verteilt auf die Browser einer Gruppe. Reine Logik: Netz, Speicher, Uhr und Verschlüsselung kommen von außen.
 *  Warum es so gebaut ist und was in welchem Fall gilt, steht in docs/luanti/TECHNIK.md.
 *
 *  Der Stand besteht aus unveränderlichen Teilen, jedes heißt nach seiner Prüfsumme. Ein Verzeichnis, selbst ein Teil, nennt alle Teile eines Stands.
 *  Welches Verzeichnis gilt, sagt allein die Marke beim Server. Sie hat eine fortlaufende Nummer, und ersetzen kann sie nur, wer die jetzige nennt.
 *  Darum gibt es immer genau einen gültigen Stand, ohne dass eine Uhr stimmen muss. */

/** Was in der Marke steht. amt: zählt hoch, sobald jemand anderes führt. stand: Adresse des Verzeichnisses, leer bei einer neuen Welt. vor: Prüfsumme der Marke davor. zu: Die Leitung hat die Welt verschlossen, nur sie kann weiterschreiben. wahl: zählt hoch, wenn die Leitung entscheidet, welcher Stand gilt. Was eine kleinere Zahl trägt, zählt nicht mehr. */
export interface Kopf { welt: string; nr: number; amt: number; fuehrt: string; geraet: string; stand: string; vor: string; wahl: number; zu?: 1 }
export interface Marke { nr: number; d: string }
export interface Antwort { ok: boolean; m: Marke | null; grund: string }
/** Die Marke beim Server. Wirft, wenn er nicht antwortet: Dann ist offen, ob es geklappt hat. */
export interface Register {
  lies(): Promise<Marke | null>; setze(nr: number, d: string, o: { frei?: boolean; chef?: boolean }): Promise<Antwort>;
  /** Führende melden sich so. false: Jemand anderes führt. */ halte(nr: number): Promise<boolean>; hoere(f: (m: Marke) => void): () => void;
}
export interface Siegel {
  kopfZu(k: Kopf): Promise<string>; /** null: unecht oder unlesbar. */ kopfAuf(d: string): Promise<{ kopf: Kopf; von: string; chef: boolean } | null>;
  teilZu(b: Uint8Array): Promise<Uint8Array>; /** Wirft, wenn es unlesbar oder ausgepackt größer als hoechst ist. */ teilAuf(b: Uint8Array, hoechst: number): Promise<Uint8Array>; hash(b: Uint8Array | string): Promise<string>;
}
/** Speicher dieses Browsers. setze ist erst fertig, wenn alles wirklich abgelegt ist. */
export interface Teilelager { hat(a: string): Promise<boolean>; hole(a: string): Promise<Uint8Array | null>; setze(l: [string, Uint8Array][]): Promise<void>; liste(): Promise<string[]>; loesche(l: string[]): Promise<void>; notiz<T>(k: string): Promise<T | null>; setzeNotiz(k: string, w: unknown): Promise<void> }
/** Nachrichten an andere in der Gruppe. Dürfen verloren gehen. */
export interface Bote { readonly ich: string; an(wem: string, m: Nachricht): void; hoere(f: (von: string, m: unknown) => void): () => void; anwesend(): string[]; istLeitung(n: string): boolean }
export interface Uhr { jetzt(): number; nach(ms: number, f: () => void): () => void }
export type Nachricht = { t: 'halte'; s: string } | { t: 'habe'; s: string } | { t: 'will'; l: string[] } | { t: 'teil'; a: string; d: Uint8Array } | { t: 'fehlt'; l: string[] } | { t: 'marke'; nr: number; d: string } | { t: 'passt'; nr: number } | { t: 'staende' } | { t: 'stand'; l: Frueher[] };
export type Dateien = Map<string, Uint8Array>;
/** Ein früherer Stand: die Marke von damals, damit niemand einen erfinden kann. */
export interface Frueher { nr: number; d: string; zeit: number }
/** Die letzten Marken: Nummer, Prüfsumme, und bei den jüngsten die Marke selbst als Beleg. */
type Kette = [number, string, string?][];
const MAX_KETTE = 2000, MAX_BELEGE = 200;
interface Verzeichnis { v: 1; dateien: [string, number, string[]][] }

/** Nur diese Dateien gehören zum Spielstand. Kein Programmtext, keine Einstellungen, keine Pfade. */
export const DATEIEN = ['map.sqlite', 'players.sqlite', 'mod_storage.sqlite', 'map_meta.txt', 'env_meta.txt', 'force_loaded.txt', 'beds_spawns'] as const;
export const TEIL = 32_768, MAX_WELT = 64 * 1024 * 1024, MAX_KLEIN = 1024 * 1024, MAX_TEIL = 200_000, MAX_VERZEICHNIS = 256_000, MAX_LAGER = 9000;
const ADRESSE = /^[\w-]{43}$/, FENSTER = 8, GEDULD = 6000, /** Meldet sich eine Führung so lange nicht beim Server, hört sie auf. Der gibt sie erst später frei (20 s). */ HALTEFRIST = 14_000, HALTETAKT = 4000;
const NUL = new TextEncoder().encode('SQLite format 3\0');
export class Gescheitert extends Error { constructor(readonly art: 'fehlt' | 'gehalten' | 'server' | 'keine' | 'bruch' | 'voll', t: string) { super(t); } }

export class Welt {
  /** Die neueste Marke, die dieser Browser geprüft hat. */
  marke: Marke | null = null; kopf: Kopf | null = null;
  /** Die Marke passt nicht zu dem, was dieser Browser schon weiß. Dann geht nichts mehr, bis die Leitung entscheidet. */ bruch = '';
  /** Führe ich gerade? */ fuehre = false; private bestaetigt = 0; private sichert: Promise<unknown> = Promise.resolve();
  private ab: (() => void)[] = []; private aus = false; private bekannt = new Map<string, string>(); private wartetTeil = new Map<string, () => void>(); private fehltBei = new Map<string, Set<string>>(); private habe = new Map<string, Set<string>>(); private frisch = new Map<string, number>(); private annahme: Promise<unknown> = Promise.resolve(); private raeumt = false; private holt = new Map<string, Promise<void>>(); private lauscht = new Set<() => void>(); private alteStaende: ((von: string, l: Frueher[]) => void) | null = null;
  /** anders: Die gültige Marke hat gewechselt. weg: Ich führe nicht mehr, obwohl ich wollte. */
  anders: () => void = () => 0; weg: (grund: string) => void = () => 0;
  constructor(readonly id: string, readonly geraet: string, private r: Register, private s: Siegel, private l: Teilelager, private b: Bote, private u: Uhr, /** Von der Leitung aufgehobene Stände. */ public aufgehoben: () => string[] = () => []) {
    this.ab.push(b.hoere((von, m) => void this.hoere(von, m).catch(e => console.warn('Welt:', (e as Error).message))), r.hoere(m => void this.nimm(m).catch(() => 0)));
  }
  zu() { this.aus = true; this.fuehre = false; this.ab.splice(0).forEach(f => f()); }
  private schlaf(ms: number) { return new Promise<void>(ja => { this.u.nach(ms, ja); }); }

  // ---- Die Marke
  /** Zeigt der Server verschiedenen Mitgliedern verschiedene Fortsetzungen, merkt es ein einzelner Browser nicht unbedingt: Fehlen ihm Marken dazwischen, weil er weg war, passt jede neuere.
   *  Darum nennen sich die Mitglieder ihre Marken gegenseitig, verschlüsselt über die Gruppe. Zu einer Nummer darf es nur eine geben. */
  private gabel = ''; private kette: Kette = []; private luecken: Marke[] = []; private gewartet = false; private passt: (nr: number) => void = () => 0; private dran = 0; /** Höchste Zahlen, die jemand in einer echten Marke genannt hat. */ private hoechste = { nr: 0, wahl: 0 };
  private hoch(m: Marke, k: Kopf) { if (m.nr < (this.marke?.nr ?? 0) + 100_000) this.hoechste.nr = Math.max(this.hoechste.nr, m.nr); if (k.wahl < (this.kopf?.wahl ?? 0) + 1000) this.hoechste.wahl = Math.max(this.hoechste.wahl, k.wahl); }
  private async merke(m: Marke, neu: boolean, luecke: Marke | null) {
    if (neu) { this.kette = []; this.luecken = []; this.gabel = ''; } if (luecke) { this.luecken = [...this.luecken, luecke].slice(-5); this.gewartet = false; } this.kette.push([m.nr, await this.s.hash(m.d), m.d]); if (this.kette.length > MAX_KETTE) this.kette.splice(0, this.kette.length - MAX_KETTE); const x = this.kette[this.kette.length - 1 - MAX_BELEGE]; if (x) x.length = 2; await this.schreibeKette();
  }
  private schreibeKette() { return this.l.setzeNotiz('kette', { k: this.kette, l: this.luecken, g: this.gabel }); }
  /** Nennt anderen die eigene Marke, reihum zweien oder allen, dazu jede vor einer Lücke, die noch niemand bestätigt hat. */
  private nenne(alle: boolean) { const l = this.b.anwesend().filter(n => n !== this.b.ich), wem = alle ? l : l.length ? [...new Set([l[this.dran++ % l.length], l[this.dran++ % l.length]])] : []; for (const n of wem) for (const m of [...this.luecken, this.marke!]) this.b.an(n, { t: 'marke', nr: m.nr, d: m.d }); }
  private async gabelt(nr: number, von: string) { if (this.gabel) return; const t = `Zu Nummer ${nr} gibt es zwei verschiedene Einträge, einer ist von ${von}. Die Lehrkraft muss entscheiden, welcher Stand gilt.`; this.gabel = this.bruch = t; await this.schreibeKette(); this.verliere(t); this.anders(); }
  private async vergleiche(von: string, m: Marke) {
    await this.merkeMich(); if (!Number.isSafeInteger(m.nr) || typeof m.d !== 'string' || m.d.length > 4000) return; const x = await this.s.kopfAuf(m.d), ich = this.marke; if (!x || x.kopf.welt !== this.id || x.kopf.nr !== m.nr || !ich) return; this.hoch(m, x.kopf); if (x.kopf.wahl !== this.kopf!.wahl) return;
    if (m.nr > ich.nr) { if (m.nr === ich.nr + 1 && x.kopf.vor !== await this.s.hash(ich.d)) await this.gabelt(m.nr, x.von); this.b.an(von, { t: 'marke', nr: ich.nr, d: ich.d }); return; }
    const eigen = this.kette.find(k => k[0] === m.nr); if (!eigen) return; if (eigen[1] === await this.s.hash(m.d)) { this.b.an(von, { t: 'passt', nr: m.nr }); return; }
    if (!this.gabel && eigen[2]) this.b.an(von, { t: 'marke', nr: m.nr, d: eigen[2] }); await this.gabelt(m.nr, x.von);
  }
  private async bestaetige(nr: number) { if (!this.luecken.some(m => m.nr === nr)) return; this.luecken = this.luecken.filter(m => m.nr !== nr); await this.schreibeKette(); this.passt(nr); }
  /** War ich weg, frage ich die anderen kurz, ob meine letzte Marke in ihre Reihe passt, bevor ich weiterspiele. Weiß es niemand, geht es trotzdem weiter. */
  private async nachLuecke() { if (!this.luecken.length || this.gewartet) return; if (this.b.anwesend().some(n => n !== this.b.ich)) { await new Promise<void>(ja => { this.passt = () => { if (!this.luecken.length) ja(); }; this.nenne(true); this.u.nach(1500, ja); }); this.gewartet = true; } if (this.bruch) throw new Gescheitert('bruch', this.bruch); }
  /** Holt die Marke vom Server. null: Es gibt keine Welt. */
  async frisches(): Promise<Kopf | null> { await this.merkeMich(); let m: Marke | null; try { m = await this.r.lies(); } catch { throw new Gescheitert('server', 'Der Server der Welt antwortet nicht.'); } if (!m) { if (this.marke) { this.bruch = 'Der Server hat den Eintrag dieser Welt verloren. Die Lehrkraft muss entscheiden, welcher Stand gilt.'; this.anders(); throw new Gescheitert('bruch', this.bruch); } return null; } await this.nimm(m); if (this.bruch) throw new Gescheitert('bruch', this.bruch); return this.kopf; }
  private gelesen = false; private async merkeMich() { if (this.gelesen) return; this.gelesen = true; const x = await this.l.notiz<Marke>('marke'), k = x && await this.s.kopfAuf(x.d); if (x && k && k.kopf.welt === this.id && !this.marke) { this.marke = x; this.kopf = k.kopf; const y = await this.l.notiz<{ k: Kette; l: Marke[]; g: string }>('kette'); if (y) { this.kette = y.k; this.luecken = y.l; this.gabel = this.bruch = y.g; } } }
  /** Prüft eine Marke und übernimmt sie, wenn sie neuer ist. Nacheinander, damit nie eine ältere gewinnt. */
  nimm(m: Marke): Promise<void> { const r = this.annahme.then(() => this.pruefe(m)); this.annahme = r.catch(() => 0); return r; }
  private async pruefe(m: Marke) {
    await this.merkeMich(); if (this.aus) return; const alt = this.marke, ak = this.kopf; if (alt && m.nr === alt.nr && m.d === alt.d) { if (this.bruch !== this.gabel) { this.bruch = this.gabel; this.anders(); } return; } const x = await this.s.kopfAuf(m.d); if (this.aus) return;
    const brich = (t: string) => { this.bruch = t; this.verliere(t); this.anders(); };
    if (!x || x.kopf.nr !== m.nr) return brich('Der Eintrag der Welt beim Server ist unlesbar. Die Lehrkraft kann einen früheren Stand wiederherstellen.'); const k = x.kopf, neu = !!ak && k.wahl > ak.wahl, folgt = !!alt && m.nr === alt.nr + 1; if (k.welt !== this.id) return brich('Die Lehrkraft hat eine andere Welt angelegt.');
    if ((k.zu || ak?.zu && folgt) && !x.chef) return brich('Jemand hat die Welt verändert, während sie ausgeschaltet war. Die Lehrkraft kann den letzten gültigen Stand wiederherstellen.');
    if (neu && folgt && !x.chef) return brich('Jemand hat den Spielstand geändert, ohne die Welt zu führen. Die Lehrkraft muss entscheiden, welcher Stand gilt.');
    if (alt && ak && !neu) {
      if (m.nr <= alt.nr || k.wahl < ak.wahl) return brich('Der Server nennt einen älteren Spielstand als den, den dieser Browser schon kennt. Die Lehrkraft muss entscheiden, welcher gilt.');
      if (folgt) { if (k.vor !== await this.s.hash(alt.d)) return brich('Der Server hat widersprüchliche Angaben gemacht. Die Lehrkraft muss entscheiden, welcher Stand gilt.'); const selbst = ak.fuehrt === x.von; if (!x.chef && (!selbst && k.stand !== ak.stand || k.amt < ak.amt || (k.fuehrt !== ak.fuehrt || k.geraet !== ak.geraet) && k.fuehrt && k.amt <= ak.amt)) return brich('Jemand hat den Spielstand geändert, ohne die Welt zu führen. Die Lehrkraft muss entscheiden, welcher Stand gilt.'); }
    }
    if (!x.chef && k.fuehrt && k.fuehrt !== x.von) return brich('Jemand hat eine andere Person als Führung eingetragen. Die Lehrkraft muss entscheiden, welcher Stand gilt.');
    this.marke = m; this.kopf = k; await this.merke(m, neu, alt && !neu && !folgt ? alt : null); this.bruch = this.gabel; await this.l.setzeNotiz('marke', m); this.nenne(false); await this.verlaufe(m, k);
    if (this.fuehre && !(k.fuehrt === this.b.ich && k.geraet === this.geraet)) this.verliere('Die Welt führt jetzt jemand anderes, oder die Lehrkraft hat einen anderen Stand gewählt.');
    this.anders(); this.lauscht.forEach(f => f()); void this.haltMit(); void this.raeumeAuf();
  }
  private verliere(grund: string) { if (!this.fuehre) return; this.fuehre = false; this.weg(grund); }
  /** Setzt die nächste Marke nach alt, und nur nach genau dieser: Auf ihr beruht, was geschrieben wird. Kam keine Antwort, sieht er nach, ob es trotzdem geklappt hat. */
  private async schreibe(alt: Marke, x: Pick<Kopf, 'amt' | 'fuehrt' | 'geraet' | 'stand'>, o: { frei?: boolean; chef?: boolean }): Promise<Antwort> {
    const d = await this.s.kopfZu({ welt: this.id, nr: alt.nr + 1, vor: await this.s.hash(alt.d), wahl: this.kopf!.wahl, ...x }); let a: Antwort | null = null;
    for (let i = 0; !a; i++) try { a = await this.r.setze(alt.nr, d, o); } catch { if (i >= 2) throw new Gescheitert('server', 'Der Server der Welt antwortet nicht.'); await this.schlaf(400); }
    if (!a.ok && a.m?.d === d) a = { ...a, ok: true }; if (a.m) await this.nimm(a.m); return a;
  }

  // ---- Führen
  /** Übernimmt die Führung und gibt die Dateien des gültigen Stands zurück. Klappt nur, wenn wirklich alle Teile da sind: Lieber gar nicht spielen als mit einem alten oder halben Stand. */
  async uebernimm(): Promise<Dateien> {
    const k = await this.frisches(); if (!k) throw new Gescheitert('keine', 'Es gibt noch keine Welt.'); if (k.zu) throw new Gescheitert('gehalten', 'Die Lehrkraft hat die Welt geschlossen.'); if (this.fuehre) throw new Error('Ich führe schon.'); await this.nachLuecke(); const basis = this.marke!; /* frisches kann schon überholt sein */ if (basis.nr !== k.nr) throw new Gescheitert('gehalten', 'Jemand anderes war schneller.');
    const e = await this.l.notiz<{ nr: number; stand: string }>('entwurf'), entwurf = e && e.nr === basis.nr && await this.ganz(e.stand) ? e.stand : ''; if (!entwurf && k.stand) await this.hole(k.stand); const d = await this.lies(entwurf || k.stand), start = this.u.jetzt();
    const a = await this.schreibe(basis, { amt: k.amt + 1, fuehrt: this.b.ich, geraet: this.geraet, stand: k.stand }, {}); if (!a.ok) throw new Gescheitert('gehalten', a.grund === 'gehalten' ? 'Die Welt führt noch jemand anderes.' : 'Jemand anderes war schneller.');
    if (this.kopf?.geraet !== this.geraet || this.bruch) throw new Gescheitert('gehalten', 'Jemand anderes war schneller.'); this.fuehre = true; this.bestaetigt = start; if (entwurf) { await this.l.setzeNotiz('entwurf', { nr: a.m!.nr, stand: entwurf }); this.ungesichert = true; } void this.halteFest(); return d;
  }
  /** Es gibt einen Stand, den noch niemand sonst hat. */ ungesichert = false;
  /** Meldet sich beim Server, solange ich führe. Der Takt kann auch von außen kommen (takt), falls der Browser Uhren im Hintergrund bremst. */
  private async halteFest() { while (this.fuehre && !this.aus) { await this.takt(true); await this.schlaf(HALTETAKT); } }
  private fragt = false; private gefragt = -1e9;
  async takt(sofort = false) {
    if (!this.fuehre || this.aus) return; const j = this.u.jetzt(); if (j - this.bestaetigt > HALTEFRIST) return this.verliere('Die Verbindung zum Server ist abgerissen.'); if (this.fragt || !sofort && j - this.gefragt < HALTETAKT) return; this.fragt = true; this.gefragt = j; const nr = this.marke!.nr;
    try { if (await this.r.halte(nr)) this.bestaetigt = Math.max(this.bestaetigt, j); else if (this.fuehre && this.marke!.nr === nr) { const m = await this.r.lies(); if (m) await this.nimm(m); else this.verliere('Die Lehrkraft hat die Welt gelöscht.'); } } catch { /* beim nächsten Mal */ } finally { this.fragt = false; }
  }
  /** Sichert den Stand: erst alle Teile hier, dann bei mindestens einem anderen Gerät, erst dann gilt er. Bricht es irgendwo ab, gilt weiter der vorige ganz.
   *  Ist niemand sonst da, bleibt er als Entwurf in diesem Browser. Nur die Leitung darf allein sichern. ende: Führung danach abgeben. */
  sichere(d: Dateien, ende = false): Promise<'gilt' | 'entwurf' | 'gleich'> { const r = this.sichert.then(() => this.sichere_(d, ende)); this.sichert = r.catch(() => 0); return r; }
  private async sichere_(d: Dateien, ende: boolean): Promise<'gilt' | 'entwurf' | 'gleich'> {
    if (!this.fuehre) throw new Gescheitert('gehalten', 'Ich führe die Welt nicht mehr.'); pruefeDateien(d); this.packt++; try { return await this.packe(d, ende); } finally { this.packt--; }
  }
  private packt = 0; private raeumung: Promise<unknown> = Promise.resolve();
  private async packe(d: Dateien, ende: boolean): Promise<'gilt' | 'entwurf' | 'gleich'> {
    await this.raeumung; const basis = this.marke!, entwirf = (stand: string, nr = basis.nr) => this.l.setzeNotiz('entwurf', { nr, stand }); /* Der Entwurf zählt nur, solange die Marke noch diese Nummer hat. Hat inzwischen jemand weitergespielt, ist er hinfällig. */
    const v: Verzeichnis = { v: 1, dateien: [] }, neu: [string, Uint8Array][] = [], gebraucht = new Map<string, string>();
    for (const n of DATEIEN) { const b = d.get(n); if (!b) continue; const l: string[] = []; for (let i = 0; i < b.length; i += TEIL) { const t = b.subarray(i, i + TEIL), h = await this.s.hash(t); let a = gebraucht.get(h) ?? this.bekannt.get(h); if (!a) { const z = await this.s.teilZu(t); a = await this.s.hash(z); neu.push([a, z]); } gebraucht.set(h, a); l.push(a); } v.dateien.push([n, b.length, l]); }
    const vt = new TextEncoder().encode(JSON.stringify(v)), vh = await this.s.hash(vt); let s = this.bekannt.get(vh); if (!s) { const z = await this.s.teilZu(vt); s = await this.s.hash(z); neu.push([s, z]); } gebraucht.set(vh, s);
    this.frisch.set(s, this.u.jetzt()); await this.l.setze(neu); this.bekannt = gebraucht; if (!this.fuehre) { await entwirf(s); throw new Gescheitert('gehalten', 'Ich führe die Welt nicht mehr.'); } const gleich = s === this.kopf!.stand; if (!gleich) { this.ungesichert = true; await entwirf(s); }
    if (gleich && !ende) { this.ungesichert = false; return 'gleich'; } const sicher = gleich || await this.verteile(s, ende ? 2 : 4); if (!this.fuehre) throw new Gescheitert('gehalten', 'Ich führe die Welt nicht mehr.');
    if (!sicher && !this.b.istLeitung(this.b.ich)) { if (ende) { const a = await this.schreibe(basis, { amt: this.kopf!.amt, fuehrt: '', geraet: '', stand: this.kopf!.stand }, { frei: true }); this.fuehre = false; if (a.ok) await entwirf(s, a.m!.nr); } return 'entwurf'; }
    if (ende) { this.fuehre = false; } const k = this.kopf!, a = await this.schreibe(basis, { amt: k.amt, fuehrt: ende ? '' : this.b.ich, geraet: ende ? '' : this.geraet, stand: s }, { frei: ende }); if (!a.ok) { if (!ende) this.verliere('Die Welt führt jetzt jemand anderes.'); throw new Gescheitert('gehalten', 'Ich führe die Welt nicht mehr.'); } this.ungesichert = false; await this.l.setzeNotiz('entwurf', null); return 'gilt';
  }
  /** Führung ohne neuen Stand abgeben. Ein Entwurf in diesem Browser gilt weiter, bis jemand anderes übernimmt. */
  async gibAuf() { if (!this.fuehre) return; this.fuehre = false; const k = this.kopf!, e = await this.l.notiz<{ nr: number; stand: string }>('entwurf'), alt = this.marke!; try { const a = await this.schreibe(alt, { amt: k.amt, fuehrt: '', geraet: '', stand: k.stand }, { frei: true }); if (a.ok && e?.nr === alt.nr) await this.l.setzeNotiz('entwurf', { nr: a.m!.nr, stand: e.stand }); } catch { /* dann läuft sie von selbst ab */ } }
  /** Bittet andere, alle Teile aufzuheben. true, sobald zwei andere Geräte alles sicher abgelegt haben, nach einigen Sekunden reicht auch eines. */
  private async verteile(s: string, runden: number) {
    for (let i = 0; i < runden && this.fuehre; i++) { for (const n of this.halter()) if (!this.habe.get(s)?.has(n)) this.b.an(n, { t: 'halte', s }); const bis = this.u.jetzt() + GEDULD; while (this.u.jetzt() < bis && this.fuehre) { if ((this.habe.get(s)?.size ?? 0) >= Math.min(2, Math.max(1, this.halter().length))) return true; if (!this.halter().length) break; await this.schlaf(100); } if (this.habe.get(s)?.size) return true; if (!this.halter().length) return false; } return !!this.habe.get(s)?.size;
  }
  /** Wer den Stand aufheben soll: höchstens sechs, die Leitung zuerst. Alle rechnen dasselbe aus. */
  halter(): string[] { return this.reihe().filter(n => n !== this.b.ich).slice(0, 6); }
  private reihe() { const wert = (n: string) => { let h = 7; for (const c of this.id + n) h = Math.imul(h ^ c.charCodeAt(0), 0x01000193) >>> 0; return h; }; return [...new Set([...this.b.anwesend(), this.b.ich])].sort((a, b) => Number(this.b.istLeitung(b)) - Number(this.b.istLeitung(a)) || wert(a) - wert(b) || (a < b ? -1 : 1)); }
  /** Hebt den gültigen Stand mit auf, auch ohne selbst zu spielen. */
  private async haltMit() { const s = this.kopf?.stand; if (!s || this.fuehre || !this.reihe().slice(0, 7).includes(this.b.ich)) return; try { await this.hole(s); } catch { /* beim nächsten Stand wieder */ } }

  /** Ab und zu: nachsehen, ob es Neues gibt, und fehlende Teile nachholen. */
  async pflege() { if (this.fuehre || !await this.frisches()) return; this.nenne(false); await this.haltMit(); void this.raeumeAuf(); }

  // ---- Teile
  private async verzeichnis(s: string): Promise<Verzeichnis | null> { const z = await this.l.hole(s); if (!z) return null; const v = JSON.parse(new TextDecoder().decode(await this.s.teilAuf(z, MAX_VERZEICHNIS))) as Verzeichnis; pruefeVerzeichnis(v); return v; }
  private async fehlende(s: string): Promise<string[]> { const v = await this.verzeichnis(s); if (!v) return [s]; const l: string[] = []; for (const a of new Set(v.dateien.flatMap(x => x[2]))) if (!await this.l.hat(a)) l.push(a); return l; }
  private async ganz(s: string) { try { return !(await this.fehlende(s)).length; } catch { return false; } }
  /** Holt alle Teile eines Stands von denen, die da sind. Wirft, wenn etwas nirgends zu bekommen ist. */
  hole(s: string): Promise<void> { let p = this.holt.get(s); if (!p) { p = this.hole_(s).finally(() => this.holt.delete(s)); this.holt.set(s, p); } return p; }
  fortschritt: (da: number, von: number) => void = () => 0;
  private async hole_(s: string) {
    this.frisch.set(s, this.u.jetzt()); await this.raeumung;
    for (let runde = 0; runde < 2; runde++) { let l = await this.fehlende(s); if (!l.length) return; if (l.length === 1 && l[0] === s) { await this.besorge(l); l = await this.fehlende(s); } if (l.length && l[0] !== s) await this.besorge(l); if (!(await this.fehlende(s)).length) return; await this.schlaf(500); }
    throw new Gescheitert('fehlt', 'Ein Teil des Spielstands liegt nur bei Personen, die gerade nicht da sind. Sobald eine davon den Treffpunkt öffnet, geht es weiter.');
  }
  private async besorge(alle: string[]) {
    const offen = [...alle]; let da = 0; const einer = async () => { for (let l = offen.splice(0, FENSTER); l.length; l = offen.splice(0, FENSTER)) { const leute = this.b.anwesend().filter(n => n !== this.b.ich), start = leute.length ? Math.floor(da / FENSTER) % leute.length : 0; for (const n of [...leute.slice(start), ...leute.slice(0, start)]) { l = l.filter(a => !this.fehltBei.get(a)?.has(n)).concat(l.filter(a => this.fehltBei.get(a)?.has(n))); const frage = l.filter(a => !this.fehltBei.get(a)?.has(n)); if (!frage.length) continue; await this.frage(n, frage); const rest: string[] = []; for (const a of l) if (await this.l.hat(a)) this.fortschritt(++da, alle.length); else rest.push(a); l = rest; if (!l.length || this.aus) break; } } };
    this.fehltBei.clear(); await Promise.all([einer(), einer(), einer()]);
  }
  private frage(n: string, l: string[]) { return new Promise<void>(ja => { const offen = new Set(l); let ab = () => 0 as unknown; const fertig = () => { ab(); l.forEach(a => this.wartetTeil.delete(a)); ja(); }, warte = () => { ab(); ab = this.u.nach(GEDULD, fertig); }; for (const a of l) this.wartetTeil.set(a, () => { offen.delete(a); if (offen.size) warte(); else fertig(); }); warte(); this.b.an(n, { t: 'will', l }); }); }
  private async lies(s: string): Promise<Dateien> {
    const d: Dateien = new Map(); this.bekannt = new Map(); if (!s) return d; const v = (await this.verzeichnis(s))!; this.bekannt.set(await this.s.hash(new TextEncoder().encode(JSON.stringify(v))), s);
    for (const [n, lang, l] of v.dateien) { const b = new Uint8Array(lang); for (const [i, a] of l.entries()) { const t = await this.s.teilAuf((await this.l.hole(a))!, TEIL); if (t.length !== Math.min(TEIL, lang - i * TEIL)) throw new Gescheitert('fehlt', 'Ein Teil des Spielstands ist beschädigt.'); b.set(t, i * TEIL); this.bekannt.set(await this.s.hash(t), a); } d.set(n, b); } pruefeDateien(d); return d;
  }
  /** Dateien eines beliebigen Stands, für die Leitung. */
  async oeffne(s: string) { await this.hole(s); const merk = this.bekannt, d = await this.lies(s); if (this.fuehre) this.bekannt = merk; return d; }

  private async hoere(von: string, x: unknown) {
    if (this.aus || !x || typeof x !== 'object' || von === this.b.ich) return; const m = x as Record<string, unknown>, adressen = (l: unknown) => Array.isArray(l) && l.length <= FENSTER && l.every(a => typeof a === 'string' && ADRESSE.test(a)) ? l as string[] : null;
    if (m.t === 'will') { const l = adressen(m.l); if (!l) return; const fehlt: string[] = []; for (const a of l) { const d = await this.l.hole(a); if (d) this.b.an(von, { t: 'teil', a, d }); else fehlt.push(a); } if (fehlt.length) this.b.an(von, { t: 'fehlt', l: fehlt }); }
    else if (m.t === 'teil') { const a = m.a, d = m.d; if (typeof a !== 'string' || !(d instanceof Uint8Array) || d.length > MAX_TEIL || !this.wartetTeil.has(a) || await this.s.hash(d) !== a) return; await this.l.setze([[a, d]]); this.wartetTeil.get(a)?.(); }
    else if (m.t === 'fehlt') { for (const a of adressen(m.l) ?? []) { const s = this.fehltBei.get(a) ?? new Set(); this.fehltBei.set(a, s); s.add(von); this.wartetTeil.get(a)?.(); } }
    else if (m.t === 'habe') { if (typeof m.s !== 'string' || !this.frisch.has(m.s)) return; const s = this.habe.get(m.s) ?? new Set(); this.habe.set(m.s, s); s.add(von); }
    else if (m.t === 'halte') { const s = m.s; if (typeof s !== 'string' || !ADRESSE.test(s) || this.kopf?.fuehrt !== von) return; await this.hole(s); this.b.an(von, { t: 'habe', s }); }
    else if (m.t === 'marke') await this.vergleiche(von, { nr: m.nr as number, d: m.d as string });
    else if (m.t === 'passt') await this.bestaetige(m.nr as number);
    else if (m.t === 'staende') this.b.an(von, { t: 'stand', l: (await this.verlauf()).slice(-20) });
    else if (m.t === 'stand' && Array.isArray(m.l)) this.alteStaende?.(von, (m.l as Frueher[]).slice(0, 20));
  }

  // ---- Frühere Stände
  verlauf = async () => await this.l.notiz<Frueher[]>('verlauf') ?? [];
  private async verlaufe(m: Marke, k: Kopf) { const l = await this.verlauf(); if (!k.stand) return; const letzte = l.at(-1), alt = letzte && await this.s.kopfAuf(letzte.d); if (alt?.kopf.stand === k.stand) return; l.push({ ...m, zeit: this.u.jetzt() }); await this.l.setzeNotiz('verlauf', duenne(l, this.u.jetzt())); }
  /** Räumt weg, was zu keinem aufgehobenen Stand gehört. */
  async raeumeAuf() {
    if (this.raeumt || this.aus || this.holt.size) return; this.raeumt = true;
    try { const liste = await this.l.liste(), j = this.u.jetzt(), e = await this.l.notiz<{ stand: string }>('entwurf'), s = new Set([this.kopf?.stand ?? '', e?.stand ?? '', ...this.aufgehoben()]); for (const [a, z] of this.frisch) if (j - z < 120_000) s.add(a); else { this.frisch.delete(a); this.habe.delete(a); }
      const verlauf = await this.verlauf(), nr = this.marke?.nr, bleibt = new Set<string>(), nimmMit = async (st: string) => { if (!st || bleibt.has(st)) return; bleibt.add(st); try { for (const x of (await this.verzeichnis(st))?.dateien ?? []) x[2].forEach(a => bleibt.add(a)); } catch { /* unlesbar */ } }; for (const st of s) await nimmMit(st);
      const behalten: Frueher[] = []; for (const f of [...verlauf].reverse()) { const st = (await this.s.kopfAuf(f.d))?.kopf.stand ?? ''; if (bleibt.size > MAX_LAGER) break; await nimmMit(st); behalten.unshift(f); } if (behalten.length < verlauf.length) await this.l.setzeNotiz('verlauf', behalten);
      for (const a of this.bekannt.values()) bleibt.add(a); const weg = liste.filter(a => !bleibt.has(a)); if (nr !== this.marke?.nr || this.holt.size || this.packt || !weg.length) return; /* ab hier wartet jeder, der Teile braucht */ await (this.raeumung = this.l.loesche(weg)); } finally { this.raeumt = false; }
  }
  /** Fragt alle nach früheren Ständen, die sie noch haben. Nur echte Marken dieser Welt zählen. */
  async frueher(): Promise<{ stand: string; nr: number; zeit: number; bei: string[]; ganz: boolean }[]> {
    const alle = new Map<string, { stand: string; nr: number; zeit: number; bei: string[]; ganz: boolean }>(), nimm = async (von: string, l: Frueher[]) => { for (const f of l) { if (!f || typeof f.d !== 'string' || f.d.length > 4000 || typeof f.zeit !== 'number') continue; const k = await this.s.kopfAuf(f.d); if (!k || k.kopf.welt !== this.id || !k.kopf.stand || k.kopf.nr !== f.nr) continue; this.hoch(f, k.kopf); const x = alle.get(k.kopf.stand) ?? { stand: k.kopf.stand, nr: f.nr, zeit: f.zeit, bei: [], ganz: false }; if (!x.bei.includes(von)) x.bei.push(von); if (von === this.b.ich) x.zeit = f.zeit; alle.set(x.stand, x); } };
    await nimm(this.b.ich, await this.verlauf()); const w: Promise<void>[] = []; this.alteStaende = (von, l) => { w.push(nimm(von, l)); }; for (const n of this.b.anwesend()) this.b.an(n, { t: 'staende' }); await this.schlaf(900); this.alteStaende = null; await Promise.all(w); for (const x of alle.values()) x.ganz = await this.ganz(x.stand); return [...alle.values()].sort((a, b) => b.nr - a.nr);
  }

  // ---- Nur die Leitung
  /** Erklärt einen Stand für gültig. Wer gerade führt, hört damit sofort auf. Ist die Marke beim Server kaputt oder alt, wird sie ersetzt. */
  async bestimme(stand: string) {
    if (stand) await this.hole(stand); let roh: Marke | null; try { roh = await this.r.lies(); } catch { throw new Gescheitert('server', 'Der Server der Welt antwortet nicht.'); } await this.merkeMich(); const war = this.fuehre; this.fuehre = false; if (war) this.weg('Du hast einen anderen Stand gewählt.');
    const zu = this.kopf?.zu ? { zu: 1 as const } : {}, hoch = Math.max(roh?.nr ?? 0, this.marke?.nr ?? 0, this.hoechste.nr), wahl = Math.max(this.kopf?.wahl ?? 0, this.hoechste.wahl, (roh && await this.s.kopfAuf(roh.d))?.kopf.wahl ?? 0) + 1, amt = Math.max(this.kopf?.amt ?? 0, roh ? (await this.s.kopfAuf(roh.d))?.kopf.amt ?? 0 : 0) + 1; if (roh && roh.nr < hoch) { await this.r.setze(roh.nr, '', { chef: true }); roh = null; }
    const d = await this.s.kopfZu({ welt: this.id, nr: hoch + 1, amt, fuehrt: '', geraet: '', stand, ...zu, wahl, vor: roh ? await this.s.hash(roh.d) : '' }), a = await this.r.setze(hoch, d, { frei: true, chef: true }); if (!a.ok) throw new Gescheitert('gehalten', 'In diesem Moment hat jemand gespeichert. Versuche es noch einmal.'); if (stand) await this.l.setzeNotiz('entwurf', null); await this.nimm(a.m!);
  }
  /** Verschließt die Welt oder öffnet sie wieder. Was jemand trotzdem schreibt, während sie zu ist, erkennt jeder Browser als ungültig. */
  async verschliesse(zu: boolean) {
    const k = await this.frisches(); if (!k || !!k.zu === zu) return; const m = this.marke!, a = await this.r.setze(m.nr, await this.s.kopfZu({ welt: this.id, nr: m.nr + 1, amt: k.amt + 1, fuehrt: '', geraet: '', stand: k.stand, vor: await this.s.hash(m.d), wahl: k.wahl, ...(zu ? { zu: 1 } : {}) }), { frei: true, chef: true }); if (!a.ok) throw new Gescheitert('gehalten', 'In diesem Moment hat jemand gespeichert.'); await this.nimm(a.m!);
  }
  /** Legt Dateien als neuen gültigen Stand fest, zum Beispiel aus einer gesicherten Datei. */
  async setzeEin(d: Dateien) { pruefeDateien(d); const v: Verzeichnis = { v: 1, dateien: [] }, neu: [string, Uint8Array][] = []; for (const [n, b] of d) { const l: string[] = []; for (let i = 0; i < b.length; i += TEIL) { const z = await this.s.teilZu(b.subarray(i, i + TEIL)), a = await this.s.hash(z); neu.push([a, z]); l.push(a); } v.dateien.push([n, b.length, l]); } const z = await this.s.teilZu(new TextEncoder().encode(JSON.stringify(v))), s = await this.s.hash(z); this.frisch.set(s, this.u.jetzt()); await this.l.setze([...neu, [s, z]]); await this.bestimme(s); return s; }
}

/** Behält die letzten drei Stände, dazu je Viertelstunde der letzten Stunde, je Stunde des letzten Tags und je Tag der letzten Woche einen. */
export function duenne(l: Frueher[], jetzt: number): Frueher[] {
  const M = 60_000, fach = (z: number) => { const a = jetzt - z; return a < 60 * M ? `v${Math.floor(z / (15 * M))}` : a < 1440 * M ? `s${Math.floor(z / (60 * M))}` : a < 7 * 1440 * M ? `t${Math.floor(z / (1440 * M))}` : ''; }, da = new Set<string>(); return l.filter((f, i) => { const k = fach(f.zeit); if (i >= l.length - 3) return true; if (!k || da.has(k)) return false; da.add(k); return true; }).slice(-16);
}
function pruefeVerzeichnis(v: Verzeichnis) {
  const nein = () => { throw new Gescheitert('bruch', 'Der Spielstand ist unlesbar.'); }; if (v?.v !== 1 || !Array.isArray(v.dateien) || v.dateien.length > DATEIEN.length) nein(); const da = new Set<string>(); let summe = 0;
  for (const x of v.dateien) { if (!Array.isArray(x)) nein(); const [n, lang, l] = x; if (!(DATEIEN as readonly string[]).includes(n) || da.has(n) || !Number.isSafeInteger(lang) || lang < 0 || (summe += lang) > MAX_WELT || !Array.isArray(l) || l.length !== Math.ceil(lang / TEIL) || l.some(a => typeof a !== 'string' || !ADRESSE.test(a))) nein(); da.add(n); }
}
/** Nur bekannte Namen, begrenzte Größe, und wo SQLite draufsteht, ist SQLite drin. */
export function pruefeDateien(d: Dateien) {
  let summe = 0; for (const [n, b] of d) { summe += b.length; if (!(DATEIEN as readonly string[]).includes(n)) throw new Gescheitert('bruch', 'Im Spielstand steckt eine fremde Datei.'); if (n.endsWith('.sqlite') ? b.length > 0 && !NUL.every((x, i) => b[i] === x) : b.length > MAX_KLEIN) throw new Gescheitert('bruch', 'Der Spielstand ist beschädigt.'); } if (summe > MAX_WELT) throw new Gescheitert('voll', `Die Welt ist zu groß geworden. Erlaubt sind ${MAX_WELT / 1024 / 1024} MB.`);
}
