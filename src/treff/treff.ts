/** Der eigene Platz in einem Treffpunkt: Einwahl, Konto, Arbeitsstand, Nachrichten und Runden. Alles Persönliche wird hier im Browser verschlüsselt. */
import { eigen, TREFF, TREFF_LEITUNG } from '../dom'; import { ablage, type Inhalt } from '../notizbuch/ablage';
import { ausPasswort, ausRettung, b64, type Bund, bytes, neuerBund, neuerRettungscode, packe, packeAus, Schluessel, text, vonB64 } from './krypto'; import { Leitung, mitPin, type Ziel } from './leitung';
export interface Mitglied { name: string; adresse: string; aus?: boolean; pub?: string; leitung?: boolean }
export interface Raum { raum: string; leitung: string; topologie: string; pause: boolean; regeln: { nurGeprueft: boolean; neue: boolean; dienste: Record<string, boolean> }; mitglieder: Mitglied[]; kanten: [string, string][]; alle: Mitglied[] }
export interface Post { nr: number; zeit: number; von: string; an: string; dienst: string; inhalt?: string; geheim: Record<string, string>; weg?: string[]; verpasst?: string[] }
export interface Punkte { team: number; nr: number[]; punkte: number; zuletzt: number }
export interface Runde { id: string; art: 'battle' | 'live' | 'duell'; titel: string; themen: string[]; stufe: number; anzahl: number; saat: string; start: number; ende: number; teams: number; von?: string; an?: string; stand: Record<string, Punkte> }
interface Willkommen { name: string; buendel: string; wieder: string; echt: string; raum: Raum; post: Post[]; runden: Runde[]; zeit: number; leitung?: boolean }
interface Gruss { raum: string; id: string; neue: boolean }
interface Merk { ziel: Ziel; gruss: Gruss; name: string; wieder: string; bund: Bund }
interface Eintrag { k: string; z: number; w?: string }
export type Zustand = 'aus' | 'tuer' | 'drin' | 'getrennt';
export type Anlass = 'zustand' | 'raum' | 'post' | 'runde' | 'pruef' | 'stand' | 'grund';
/** Was nicht mit dem Konto wandert: Zwischenstände der Oberfläche. */
const HIER = /^(treff:|nb:terminal)/, MAX = 2_100_000;

class Treff {
  /** Als Leitung dabei: Man kann schreiben und mitmachen, der eigene Arbeitsstand bleibt aber in diesem Browser. */
  leitung = false;
  zustand: Zustand = 'aus'; ziel: Ziel | null = null; gruss: Gruss | null = null; name = ''; echt = ''; raum: Raum | null = null; post: Post[] = []; runden: Runde[] = []; pruef = false; grund = ''; zuGross = new Set<string>(); fehler = ''; versatz = 0; vorbei = false;
  private l: Leitung | null = null; private bund: Bund | null = null; private s: Schluessel | null = null; private wieder = ''; private hoerer = new Set<(a: Anlass, neu?: Post) => void>(); private z: Record<string, number> = {}; private offen = new Set<string>(); private uhr = 0; private laeuft: Promise<void> | null = null; private still = false; private reihe: Promise<unknown> = Promise.resolve(); private wo = ''; private konto = '';
  hoere(f: (a: Anlass, neu?: Post) => void) { this.hoerer.add(f); return () => { this.hoerer.delete(f); }; }
  private sag(a: Anlass, neu?: Post) { for (const f of [...this.hoerer]) f(a, neu); }
  private setze(z: Zustand) { this.zustand = z; this.sag('zustand'); }
  /** Jetzt nach der Uhr des Treffpunkts, damit Runden überall gleich enden. */
  jetzt() { return Date.now() + this.versatz; }
  get verbunden() { return this.zustand === 'drin'; }
  /** Ist hier jemand angemeldet, auch wenn die Leitung gerade fehlt? */
  get angemeldet() { return !!this.bund; }

  // ---- Einwahl
  async einwahl(ziel: Ziel, w: { link?: string; pin?: string; raum?: string }) {
    if (this.verbunden) throw new Error('Du bist schon angemeldet. Melde dich zuerst ab.'); let schein = ''; if (w.pin) ({ ziel, schein } = await mitPin(ziel, w.pin.replace(/\D/g, ''), w.raum ?? ''));
    const l = await Leitung.zu(ziel); try { this.gruss = await l.frage<Gruss>('einlass', schein ? { schein } : { link: w.link }); } catch (e) { l.zu(); throw e; }
    this.l?.zu(); this.l = l; this.ziel = ziel; this.grund = ''; l.ende = () => { if (this.l === l) { this.l = null; if (this.zustand === 'tuer') { this.grund = 'Die Verbindung zum Treffpunkt ist abgerissen. Wähle dich noch einmal ein.'; this.setze('aus'); } } }; this.setze('tuer'); return this.gruss;
  }
  /** Die Leitung kommt mit einem Schein aus der Verwaltung herein, siehe dabei.ts. */
  async leite(ziel: Ziel, gruss: Gruss, bund: Bund, schein: string) {
    if (this.bund && !this.leitung) throw new Error(`In diesem Tab bist du als ${this.name} im Raum ${this.gruss?.raum}. Melde dich dort ab oder öffne die Verwaltung in einem neuen Tab.`); if (this.bund) this.raeume(); else if (this.l) this.verlasse();
    const l = await Leitung.zu(ziel); this.l = l; this.ziel = ziel; this.gruss = gruss; this.grund = ''; try { await this.herein(await l.frage<Willkommen>('weiter', schein), bund); } catch (e) { l.zu(); this.l = null; if (this.bund) this.raeume(); this.setze('aus'); throw e; }
  }
  verlasse() { const l = this.l; this.l = null; l?.zu(); this.gruss = null; this.ziel = null; this.setze('aus'); }
  async anlegen(name: string, pass: string, mitnehmen: boolean): Promise<string> {
    const g = this.gruss!, l = this.l; if (!l) throw new Error('Wähle dich zuerst ein.'); const code = neuerRettungscode(), [bund, p, r] = await Promise.all([neuerBund(), ausPasswort(pass, g.id, name), ausRettung(code, g.id, name)]);
    const w = await l.frage<Willkommen>('anlegen', { name, nachweis: p.nachweis, buendel: await packe(bund, p.riegel), rettNach: r.nachweis, rettung: await packe(bund, r.riegel), pub: bund.pub });
    const alt = mitnehmen ? await this.bisher() : null; await this.herein(w, bund); if (alt) { alt.werte.forEach(([k, v]) => { try { sessionStorage.setItem(k, v); } catch { /* voll */ } eigen.geaendert(k.slice(3)); }); if (alt.dateien.length) ablage().uebernimm({ setze: alt.dateien, weg: [] }); } return code;
  }
  private async bisher() { const a = ablage(); await a.bereit; return { werte: Object.keys(localStorage).filter(k => k.startsWith('iw:') && !HIER.test(k.slice(3))).map(k => [k, localStorage.getItem(k)!] as [string, string]), dateien: [...a.dateien] as [string, Inhalt][] }; }
  async anmelden(name: string, pass: string) { const g = this.gruss!, l = this.l; if (!l) throw new Error('Wähle dich zuerst ein.'); const p = await ausPasswort(pass, g.id, name), w = await l.frage<Willkommen>('anmelden', { name, nachweis: p.nachweis }); await this.herein(w, await packeAus(w.buendel, p.riegel)); }
  async retten(name: string, code: string, pass: string) {
    const g = this.gruss!, l = this.l; if (!l) throw new Error('Wähle dich zuerst ein.'); const r = await ausRettung(code, g.id, name), { rettung } = await l.frage<{ rettung: string }>('retten', { name, rettNach: r.nachweis }), bund = await packeAus(rettung, r.riegel), p = await ausPasswort(pass, g.id, name);
    await this.herein(await l.frage<Willkommen>('retten', { name, rettNach: r.nachweis, neuNachweis: p.nachweis, buendel: await packe(bund, p.riegel) }), bund);
  }
  async neuesPasswort(alt: string, neu: string) { const g = this.gruss!, [a, n] = await Promise.all([ausPasswort(alt, g.id, this.name), ausPasswort(neu, g.id, this.name)]); await this.frage('passwort', { nachweis: a.nachweis, neuNachweis: n.nachweis, buendel: await packe(this.bund!, n.riegel) }); }
  async loescheKonto() { await this.frage('loeschen'); }

  /** Angemeldet: eigenen Stand laden, auf Meldungen hören. */
  private async herein(w: Willkommen, bund: Bund) {
    const l = this.l!; this.leitung = !!w.leitung; const fremd = !this.leitung && eigen.an && (this.konto !== `${this.gruss!.id}|${w.name}`); if (fremd) this.leere(); this.konto = `${this.gruss!.id}|${w.name}`; this.bund = bund; this.s = await Schluessel.aus(bund); if (!this.leitung && !eigen.an) { for (const k of Object.keys(sessionStorage)) if (k.startsWith('iw:')) sessionStorage.removeItem(k); this.z = {}; this.offen.clear(); eigen.an = true; await ablage().wechsle(false); }
    this.name = w.name; this.echt = w.echt; this.wieder = w.wieder; this.raum = w.raum; this.versatz = w.zeit - Date.now(); this.runden = w.runden; this.pruef = false; this.vorbei = false; this.merke(); this.hakeEin();
    this.post = []; for (const p of w.post) this.post.push(await this.entschluessle(p));
    l.melde = (t, d) => { this.reihe = this.reihe.then(() => this.nimm(t, d)).catch(e => console.error(e)); }; l.ende = () => { if (this.l !== l) return; this.l = null; if (!this.bund) return; this.setze('getrennt'); if (!this.still) void this.nochmal(); };
    this.still = false; this.wo = ''; if (!this.leitung) await this.gleicheAb(); this.setze('drin'); if (!this.leitung) this.zeigeWo(document.title);
  }
  private hakeEin() { if (this.leitung) return; eigen.geaendert = k => { if (!HIER.test(k)) this.spaeter('s:' + k); }; ablage().geaendert = p => p.forEach(x => this.spaeter('d:' + x)); }
  private merke() { const m: Merk = { ziel: this.ziel!, gruss: this.gruss!, name: this.name, wieder: this.wieder, bund: this.bund! }; try { sessionStorage.setItem(this.leitung ? TREFF_LEITUNG : TREFF, JSON.stringify(m)); } catch { /* dann eben ohne Neuladen */ } }
  private async nimm(t: string, d: unknown) {
    if (t === 'raum') { this.raum = d as Raum; this.sag('raum'); }
    else if (t === 'post') { const p = await this.entschluessle(d as Post); if (this.post.some(x => x.nr === p.nr)) return; this.post = [...this.post, p].slice(-600); this.sag('post', p); }
    else if (t === 'runde') { const r = d as Runde; this.runden = [...this.runden.filter(x => x.id !== r.id), r].sort((a, b) => a.start - b.start); this.sag('runde'); }
    else if (t === 'runde.weg') { this.runden = this.runden.filter(x => x.id !== d); this.sag('runde'); }
    else if (t === 'pruef') { this.pruef = true; this.sag('pruef'); }
    else if (t === 'ende') { this.still = true; this.grund = String(d); this.vorbei = true; if (this.leitung) { this.raeume(); this.setze('aus'); } else if (/gelöscht/.test(this.grund)) { this.raeume(); this.setze('aus'); } this.sag('grund'); }
  }
  /** Seite neu geladen: Der Tab kennt die Anmeldung noch. */
  async weiter(): Promise<boolean> {
    if (this.bund) return true; let m: Merk; const ich = sessionStorage.getItem(TREFF); try { m = JSON.parse(ich ?? sessionStorage.getItem(TREFF_LEITUNG) ?? '') as Merk; } catch { return false; } this.leitung = !ich;
    this.konto = `${m.gruss.id}|${m.name}`; this.ziel = m.ziel; this.gruss = m.gruss; this.name = m.name; this.wieder = m.wieder; this.bund = m.bund; this.s = await Schluessel.aus(m.bund); try { this.z = Object.fromEntries(Object.entries(JSON.parse(sessionStorage.getItem('treff:z') ?? '{}') as Record<string, number>).filter(([k]) => k.startsWith('s:'))); this.offen = new Set((JSON.parse(sessionStorage.getItem('treff:offen') ?? '[]') as string[]).filter(k => k.startsWith('s:'))); } catch { /* von vorn */ }
    this.hakeEin(); this.setze('getrennt'); await this.verbindeNeu(); return true;
  }
  private async verbindeNeu(): Promise<boolean> {
    if (!this.bund || !this.ziel || this.l) return !!this.l; let l: Leitung; try { l = await Leitung.zu(this.ziel); } catch { if (!this.still) void this.nochmal(); return false; }
    try { this.l = l; await this.herein(await l.frage<Willkommen>('weiter', this.wieder), this.bund); this.grund = ''; return true; } catch (e) { this.l = null; l.zu(); if (l.offen) { this.still = this.vorbei = true; this.grund = (e as Error).message; if (this.leitung) { this.raeume(); this.grund = ''; this.setze('aus'); return false; } this.sag('grund'); } this.setze('getrennt'); return false; }
  }
  private pause = 0; private async nochmal() { if (this.pause) return; this.pause = window.setTimeout(() => { this.pause = 0; void this.verbindeNeu(); }, 1500 + Math.random() * 2500); }
  /** Alles Eigene aus diesem Tab entfernen. */
  private leere() { if (!this.leitung) { eigen.an = false; eigen.geaendert = () => 0; ablage().geaendert = () => 0; } for (const k of Object.keys(sessionStorage)) if (k.startsWith('iw:') || k.startsWith('treff:') || k === TREFF || k === TREFF_LEITUNG) sessionStorage.removeItem(k); this.bund = null; this.s = null; this.raum = null; this.post = []; this.runden = []; this.name = this.echt = this.wieder = this.konto = ''; this.z = {}; this.offen.clear(); this.pruef = false; this.zuGross.clear(); clearTimeout(this.uhr); clearTimeout(this.pause); this.pause = 0; }
  private raeume() { this.leere(); if (!this.leitung) void ablage().wechsle(true); this.leitung = false; const l = this.l; this.l = null; l?.zu(); }
  /** Meldet ab. Erst sichern, dann vergessen. */
  async abmelden(trotzdem = false) { if (this.l) { await this.sichere(); if (!this.offen.size || trotzdem) await this.l?.frage('abmelden').catch(() => 0); } if (this.offen.size && !trotzdem) throw new Error('Ein Teil deiner Arbeit ist noch nicht beim Treffpunkt angekommen.'); this.raeume(); this.grund = ''; this.gruss = null; this.ziel = null; this.setze('aus'); }
  frage<T>(t: string, d?: unknown, geduld?: number): Promise<T> { return this.l ? this.l.frage<T>(t, d, geduld) : Promise.reject(new Error('Gerade gibt es keine Verbindung zum Treffpunkt.')); }
  zeigeWo(t: string) { t = t.replace(/ – Blattwerk$/, ''); if (t === this.wo || !this.l || this.zustand !== 'drin') return; this.wo = t; void this.frage('wo', t).catch(() => 0); }
  async code(c: string) { const r = await this.frage<{ echt: string }>('code', c); this.pruef = false; this.echt = r.echt; this.sag('pruef'); return r.echt; }

  // ---- Nachrichten, Ende zu Ende verschlüsselt
  private pub(n: string) { return n === this.name ? this.bund!.pub : (this.raum!.mitglieder.find(m => m.name === n) ?? this.raum!.alle.find(m => m.name === n))?.pub; }
  private async entschluessle(p: Post): Promise<Post> { const c = p.geheim[this.name], k = this.pub(p.von); if (c && k) try { return { ...p, inhalt: await this.s!.lies(k, `${p.von}>${p.an}>${p.dienst}`, c) }; } catch { /* unten */ } return p; }
  async sende(an: string, dienst: string, inhalt: string) {
    if (!this.raum) throw new Error('Du bist in keinem Treffpunkt.'); const l = an === 'alle' ? this.raum.mitglieder.filter(m => m.pub && m.name !== this.name).map(m => m.name) : [an], geheim: Record<string, string> = {}, dazu = `${this.name}>${an}>${dienst}`; if (!l.length) throw new Error('Es ist noch niemand sonst da.');
    for (const n of [...l, ...(dienst === 'web' ? [] : [this.name])]) { const k = this.pub(n); if (k) geheim[n] = await this.s!.schreibe(k, dazu, inhalt); } if (an !== 'alle' && !geheim[an]) throw new Error(`${an} gibt es hier nicht.`); await this.frage('sende', { an, dienst, geheim });
  }
  async pruefzeichen(n: string) { const k = this.pub(n); return k && this.s ? this.s.pruefzeichen(k) : ''; }
  async ping(ziel: string) { const t = performance.now(), r = await this.frage<{ weg: string[] }>('ping', ziel); return { ms: performance.now() - t, weg: r.weg }; }

  // ---- Arbeitsstand
  get gesichert() { return !this.offen.size && !this.laeuft; }
  private spaeter(k: string) { this.offen.add(k); this.merkeStand(); clearTimeout(this.uhr); this.uhr = window.setTimeout(() => void this.sichere(), 1500); this.sag('stand'); }
  private merkeStand() { try { sessionStorage.setItem('treff:z', JSON.stringify(this.z)); sessionStorage.setItem('treff:offen', JSON.stringify([...this.offen])); } catch { /* voll */ } }
  private inhalt(k: string): { art: 'j' | 'b' | 'weg'; b: Uint8Array } { if (k.startsWith('s:')) { const w = sessionStorage.getItem('iw:' + k.slice(2)); return w === null ? { art: 'weg', b: new Uint8Array() } : { art: 'j', b: bytes(w) }; } const d = ablage().dateien.get(k.slice(2)); return d ? { art: 'b', b: d } : { art: 'weg', b: new Uint8Array() }; }
  private async uebernimm(name: string, e: Eintrag) {
    const { k, art, inhalt } = await this.s!.packeAus(name, e.w!); this.z[k] = e.z; if (k.startsWith('s:')) { try { if (art === 'weg') sessionStorage.removeItem('iw:' + k.slice(2)); else sessionStorage.setItem('iw:' + k.slice(2), text(inhalt)); } catch { /* voll */ } return; }
    const a = ablage(), f = a.geaendert; a.geaendert = () => 0; try { a.uebernimm(art === 'weg' ? { setze: [], weg: [k.slice(2)] } : { setze: [[k.slice(2), inhalt]], weg: [] }); } finally { a.geaendert = f; }
  }
  /** Nach dem Anmelden: Neueres vom Treffpunkt holen, Eigenes hinschicken. */
  private async gleicheAb() {
    const da = await this.frage<Eintrag[]>('stand.liste'), namen = new Map<string, string>(); for (const k of new Set([...Object.keys(this.z), ...this.offen])) namen.set(await this.s!.name(k), k);
    const holen = da.filter(e => { const k = namen.get(e.k); return !k || (this.z[k] ?? 0) < e.z && !this.offen.has(k); }); let i = 0;
    await Promise.all(Array.from({ length: 6 }, async () => { while (i < holen.length) { const e = holen[i++], v = await this.frage<Eintrag | null>('stand.lies', e.k); if (v) await this.uebernimm(e.k, v).catch(x => console.error('Eintrag unlesbar', x)); } })); this.merkeStand(); if (this.offen.size) void this.sichere();
  }
  sichere(): Promise<void> { return this.laeuft ??= this.sichereAlles().finally(() => { this.laeuft = null; this.sag('stand'); if (this.offen.size && this.l && !this.fehler) this.uhr = window.setTimeout(() => void this.sichere(), 800); }); }
  private async sichereAlles() {
    clearTimeout(this.uhr); this.fehler = ''; for (const k of [...this.offen]) {
      if (!this.l || !this.s) return; const { art, b } = this.inhalt(k); if (b.length > MAX) { this.offen.delete(k); this.zuGross.add(k.slice(2)); continue; } this.zuGross.delete(k.slice(2)); const name = await this.s.name(k), z = Math.max(this.jetzt(), (this.z[k] ?? 0) + 1); this.offen.delete(k);
      try { const neuer = await this.frage<Eintrag | null>('stand.setze', { k: name, z, w: await this.s.packe(k, art, b) }); if (neuer?.w) await this.uebernimm(name, neuer); else this.z[k] = z; } catch (e) { this.offen.add(k); this.fehler = (e as Error).message; break; }
    } this.merkeStand();
  }
  /** Für git und Ähnliches: Der Treffpunkt holt etwas aus dem Internet, wenn die Leitung es erlaubt. */
  get internet() { return !(this.leitung && this.ziel?.art === 'host') && !!this.raum?.regeln.dienste.internet && this.verbunden; }
  async holeNetz(methode: string, pfad: string, frage: string, b: Uint8Array) { const r = await this.frage<{ art: string; inhalt: string }>('netz', { methode, pfad, frage, inhalt: b64(b) }, 130_000); return { art: r.art, inhalt: vonB64(r.inhalt) }; }
}
export const treff = new Treff();
if (typeof document !== 'undefined') document.addEventListener('visibilitychange', () => { if (document.hidden && treff.angemeldet) void treff.sichere(); });
