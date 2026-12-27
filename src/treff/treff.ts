/** Der eigene Platz in einer Gruppe: Hineinkommen, Arbeitsstand, Nachrichten und Runden, für die Oberfläche aufbereitet. Alles liegt verschlüsselt in
 *  den Browsern der Gruppe (gruppe/gruppe.ts). Eigene Anwendungen bekommen mit treff.db('name') ihr Fach darin (gruppe/datenbank.ts). */
import { eigen, TREFF, TREFF_LEITUNG } from '../dom'; import { ablage, type Inhalt } from '../notizbuch/ablage';
import { b64, bytes, Schluessel, text, vonB64 } from './krypto'; import { geht } from './gruppe/regeln'; import type { Gruppe, Kanal } from './gruppe/gruppe'; import type { Einladung } from './gruppe/schluessel'; import type { Sammlung } from './gruppe/datenbank';
export interface Mitglied { name: string; adresse: string; aus?: boolean; pub?: string; leitung?: boolean }
export interface Raum { raum: string; leitung: string; leitname?: string; namen?: Record<string, string>; topologie: string; pause: boolean; regeln: { dienste: Record<string, boolean> }; mitglieder: Mitglied[]; kanten: [string, string][]; alle: Mitglied[] }
export interface Post { nr: number; zeit: number; von: string; an: string; dienst: string; inhalt?: string; geheim: Record<string, string>; weg?: string[]; verpasst?: string[] }
export interface Punkte { team: number; nr: number[]; punkte: number; zuletzt: number }
export interface Runde { id: string; art: 'battle' | 'live' | 'duell'; titel: string; themen: string[]; stufe: number; anzahl: number; saat: string; start: number; ende: number; teams: number; von?: string; an?: string; stand: Record<string, Punkte> }
interface Willkommen { name: string; echt: string; raum: Raum; post: Post[]; runden: Runde[]; zeit: number; leitung?: boolean }
interface Gruss { raum: string; id: string }
interface Merk { gruppe: string; einladung?: string }
interface Eintrag { k: string; z: number; w?: string }
export type Zustand = 'aus' | 'drin';
export type Anlass = 'zustand' | 'raum' | 'post' | 'runde' | 'pruef' | 'stand' | 'grund';
/** Was nicht mitwandert: Zwischenstände der Oberfläche. */
const HIER = /^(treff:|nb:terminal)/, MAX = 2_100_000;

class Treff {
  /** Als Leitung dabei: Man kann schreiben und mitmachen, der eigene Arbeitsstand bleibt aber in diesem Browser. */
  leitung = false;
  zustand: Zustand = 'aus'; gruss: Gruss | null = null; name = ''; echt = ''; raum: Raum | null = null; post: Post[] = []; runden: Runde[] = []; pruef = false; grund = ''; zuGross = new Set<string>(); fehler = ''; versatz = 0; vorbei = false;
  gruppe: Gruppe | null = null; /** Gelesen, aber noch nicht angenommen. */ einladung: Einladung | null = null; perPin = false;
  zeigeEinladung(e: Einladung | null, perPin = false) { this.einladung = e; this.perPin = perPin; this.sag('zustand'); }
  private s: Schluessel | null = null; private hoerer = new Set<(a: Anlass, neu?: Post) => void>(); private z: Record<string, number> = {}; private offen = new Set<string>(); private uhr = 0; private laeuft: Promise<void> | null = null; private reihe: Promise<unknown> = Promise.resolve(); private wo = '';
  /** Der Name, wie er auf dem Bildschirm steht. */
  nenne(n: string, kurz = false) { return this.gruppe?.nenne(n, kurz) ?? n; }
  hoere(f: (a: Anlass, neu?: Post) => void) { this.hoerer.add(f); return () => { this.hoerer.delete(f); }; }
  private sag(a: Anlass, neu?: Post) { for (const f of [...this.hoerer]) f(a, neu); }
  private setze(z: Zustand) { this.zustand = z; this.sag('zustand'); }
  /** Jetzt nach der Uhr der Gruppe, damit Runden überall gleich enden. */
  jetzt() { return Date.now() + this.versatz; }
  get verbunden() { return this.zustand === 'drin'; }
  get angemeldet() { return !!this.s; }

  /** Ein Fach der gemeinsamen Datenbank, siehe gruppe/datenbank.ts. */
  db<T>(app: string): Sammlung<T> { if (!this.gruppe) throw new Error('Du bist in keiner Gruppe.'); return this.gruppe.db<T>(app); }
  /** Flüchtige Pakete einer Anwendung an die, die gerade da sind, siehe gruppe/gruppe.ts. Aufbewahrt wird davon nichts. */
  kanal(app: string): Kanal { if (!this.gruppe) throw new Error('Du bist in keiner Gruppe.'); return this.gruppe.kanal(app); }

  // ---- Hineinkommen
  async inGruppe(g: Gruppe, mitnehmen = false) {
    if (this.s && (!this.leitung || !g.leitung)) { g.zu(); throw new Error(`In diesem Tab bist du als ${this.name} in ${this.gruss?.raum}. Melde dich dort ab oder öffne einen neuen Tab.`); } if (this.s) this.raeume();
    const alt = mitnehmen && !g.leitung ? await this.bisher() : null; this.gruppe = g; this.gruss = { raum: g.blatt.name, id: g.id }; this.grund = ''; this.einladung = null;
    try { await this.herein(await g.frage<Willkommen>('weiter'), g); } catch (e) { this.raeume(); this.setze('aus'); throw e; } if (alt) this.nimmMit(alt);
  }
  private nimmMit(alt: { werte: [string, string][]; dateien: [string, Inhalt][] }) { alt.werte.forEach(([k, v]) => { try { sessionStorage.setItem(k, v); } catch { /* voll */ } eigen.geaendert(k.slice(3)); }); if (alt.dateien.length) ablage().uebernimm({ setze: alt.dateien, weg: [] }); }
  private async bisher() { const a = ablage(); await a.bereit; return { werte: Object.keys(localStorage).filter(k => k.startsWith('iw:') && !HIER.test(k.slice(3))).map(k => [k, localStorage.getItem(k)!] as [string, string]), dateien: [...a.dateien] as [string, Inhalt][] }; }
  /** Angemeldet: eigenen Stand laden, auf Meldungen hören. */
  private async herein(w: Willkommen, g: Gruppe) {
    this.leitung = !!w.leitung; this.s = await Schluessel.aus(g.e.daten); if (!this.leitung && !eigen.an) { for (const k of Object.keys(sessionStorage)) if (k.startsWith('iw:')) sessionStorage.removeItem(k); this.z = {}; this.offen.clear(); eigen.an = true; await ablage().wechsle(false); }
    this.name = w.name; this.echt = w.echt; this.raum = w.raum; this.versatz = w.zeit - Date.now(); this.runden = w.runden; this.pruef = false; this.vorbei = false; this.merke(); this.hakeEin();
    this.post = [...w.post]; g.melde = (t, d) => { this.reihe = this.reihe.then(() => this.nimm(t, d)).catch(e => console.error(e)); }; g.ende = () => { if (this.gruppe === g) { this.raeume(); this.setze('aus'); } };
    this.wo = ''; if (!this.leitung) await this.gleicheAb(); this.setze('drin'); if (!this.leitung) this.zeigeWo(document.title);
  }
  private hakeEin() { if (this.leitung) return; eigen.geaendert = k => { if (!HIER.test(k)) this.spaeter('s:' + k); }; ablage().geaendert = p => p.forEach(x => this.spaeter('d:' + x)); }
  private merke() { const m: Merk = { gruppe: this.gruppe!.id, ...(this.leitung ? {} : { einladung: this.link }) }; try { sessionStorage.setItem(this.leitung ? TREFF_LEITUNG : TREFF, JSON.stringify(m)); } catch { /* dann eben ohne Neuladen */ } }
  private async nimm(t: string, d: unknown) {
    if (t === 'raum') { this.raum = d as Raum; if (this.gruss) this.gruss.raum = this.raum.raum; this.sag('raum'); if (!this.leitung && this.gruppe?.neuerStand()) void this.holeStand(); }
    else if (t === 'post') { const p = d as Post; if (this.post.some(x => x.nr === p.nr)) return; this.post = [...this.post, p].sort((a, b) => a.zeit - b.zeit).slice(-600); this.sag('post', p); }
    else if (t === 'runde') { const r = d as Runde; this.runden = [...this.runden.filter(x => x.id !== r.id), r].sort((a, b) => a.start - b.start); this.sag('runde'); }
    else if (t === 'runde.weg') { this.runden = this.runden.filter(x => x.id !== d); this.sag('runde'); }
    else if (t === 'pruef') { this.pruef = true; this.sag('pruef'); }
    else if (t === 'ende') { this.grund = String(d); this.vorbei = true; this.raeume(); this.setze('aus'); this.sag('grund'); }
  }
  /** Seite neu geladen: Der Tab kennt seinen Platz noch. */
  async weiter(): Promise<boolean> {
    if (this.s) return true; const ich = sessionStorage.getItem(TREFF); let m: Merk; try { m = JSON.parse(ich ?? sessionStorage.getItem(TREFF_LEITUNG) ?? '') as Merk; } catch { return false; } this.leitung = !ich;
    try { const [{ Gruppe }, { liesEinladung }, { lager }] = await Promise.all([import('./gruppe/gruppe'), import('./gruppe/schluessel'), import('./gruppe/lager')]), da = (await lager().gruppen()).find(x => x.id === m.gruppe), e = da && await liesEinladung(m.einladung || da.einladung || ''); if (!e) throw new Error('weg'); const g = await Gruppe.oeffne(e, da.wurzel && e.karte.l ? { wurzel: vonB64(da.wurzel) as Inhalt } : {});
      if (!this.leitung) { try { this.z = Object.fromEntries(Object.entries(JSON.parse(sessionStorage.getItem('treff:z') ?? '{}') as Record<string, number>).filter(([k]) => k.startsWith('s:'))); this.offen = new Set((JSON.parse(sessionStorage.getItem('treff:offen') ?? '[]') as string[]).filter(k => k.startsWith('s:'))); } catch { /* von vorn */ } } this.link = m.einladung ?? ''; await this.inGruppe(g); return true; } catch (e) { const weg = (e as Error).message === 'weg'; if (!weg) console.error(e); this.raeume(); this.grund = weg ? 'Die Gruppe gibt es auf diesem Gerät nicht mehr. Sie wurde gelöscht oder hier entfernt.' : (e as Error).message; this.setze('aus'); return false; }
  }
  /** Der Einladungslink, solange dieser Tab offen ist. */
  link = '';
  /** Nach einer Änderung an der Einladung, zum Beispiel einer neuen Adresse. */
  merkeLink() { void import('./gruppe/schluessel').then(({ schreibeEinladung }) => { if (this.gruppe && !this.leitung) { this.link = schreibeEinladung(this.gruppe.e); this.merke(); } }); }
  /** Alles Eigene aus diesem Tab entfernen. */
  private leere() { if (!this.leitung) { eigen.an = false; eigen.geaendert = () => 0; ablage().geaendert = () => 0; } for (const k of Object.keys(sessionStorage)) if (k.startsWith('iw:') || k.startsWith('treff:') || k === TREFF || k === TREFF_LEITUNG) sessionStorage.removeItem(k); this.s = null; this.raum = null; this.post = []; this.runden = []; this.name = this.echt = ''; this.z = {}; this.offen.clear(); this.pruef = false; this.zuGross.clear(); clearTimeout(this.uhr); }
  private raeume() { this.leere(); if (!this.leitung) void ablage().wechsle(true); this.leitung = false; const g = this.gruppe; this.gruppe = null; g?.zu(); this.link = ''; }
  /** Meldet ab. Erst sichern, dann vergessen. */
  async abmelden(trotzdem = false) { if (this.gruppe) await this.sichere(); if (this.offen.size && !trotzdem) throw new Error('Ein Teil deiner Arbeit ist noch nicht gesichert.'); this.raeume(); this.grund = ''; this.gruss = null; this.setze('aus'); }
  frage<T>(t: string, d?: unknown): Promise<T> { return this.gruppe ? this.gruppe.frage<T>(t, d) : Promise.reject(new Error('Du bist in keiner Gruppe.')); }
  zeigeWo(t: string) { t = t.replace(/ – Blattwerk$/, ''); if (t === this.wo || this.zustand !== 'drin') return; this.wo = t; void this.frage('wo', t).catch(() => 0); }
  async code(c: string) { const r = await this.frage<{ echt: string }>('code', c); this.pruef = false; this.echt = r.echt; this.sag('pruef'); return r.echt; }

  // ---- Nachrichten
  async sende(an: string, dienst: string, inhalt: string) { if (!this.gruppe) throw new Error('Du bist in keinem Treffpunkt.'); return this.gruppe.sende(an, dienst, inhalt); }
  async pruefzeichen(n: string) { return this.gruppe ? this.gruppe.pruefzeichen(n) : ''; }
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
  /** Nach dem Hineinkommen: Neueres aus der Gruppe holen, Eigenes ablegen. */
  private async gleicheAb() {
    const da = await this.frage<Eintrag[]>('stand.liste'), namen = new Map<string, string>(); for (const k of new Set([...Object.keys(this.z), ...this.offen])) namen.set(await this.s!.name(k), k);
    const holen = da.filter(e => { const k = namen.get(e.k); return !k || (this.z[k] ?? 0) < e.z && !this.offen.has(k); }); let i = 0;
    await Promise.all(Array.from({ length: 6 }, async () => { while (i < holen.length) { const e = holen[i++], v = await this.frage<Eintrag | null>('stand.lies', e.k); if (v) await this.uebernimm(e.k, v).catch(x => console.error('Eintrag unlesbar', x)); } })); this.merkeStand(); if (this.offen.size) void this.sichere();
  }
  /** Der eigene Stand kann auch später noch eintreffen, wenn erst jetzt jemand da ist, der ihn aufbewahrt. */
  private holt = false; private async holeStand() { if (this.holt || !this.s || this.zustand !== 'drin') return; this.holt = true; try { const vorher = JSON.stringify(this.z); await this.gleicheAb(); if (JSON.stringify(this.z) !== vorher) this.sag('stand'); } catch (e) { console.error(e); } finally { this.holt = false; } }
  sichere(): Promise<void> { return this.laeuft ??= this.sichereAlles().finally(() => { this.laeuft = null; this.sag('stand'); if (this.offen.size && this.gruppe && !this.fehler) this.uhr = window.setTimeout(() => void this.sichere(), 800); }); }
  private async sichereAlles() {
    clearTimeout(this.uhr); this.fehler = ''; for (const k of [...this.offen]) {
      if (!this.gruppe || !this.s) return; const { art, b } = this.inhalt(k); if (b.length > MAX) { this.offen.delete(k); this.zuGross.add(k.slice(2)); continue; } this.zuGross.delete(k.slice(2)); const name = await this.s.name(k), z = Math.max(this.jetzt(), (this.z[k] ?? 0) + 1); this.offen.delete(k);
      try { const neuer = await this.frage<Eintrag | null>('stand.setze', { k: name, z, w: await this.s.packe(k, art, b) }); if (neuer?.w) await this.uebernimm(name, neuer); else this.z[k] = z; } catch (e) { this.offen.add(k); this.fehler = (e as Error).message; break; }
    } this.merkeStand();
  }
  /** Für git und Ähnliches: Der Computer der Lehrkraft holt etwas aus dem Internet, wenn sie es erlaubt und da ist. */
  get internet() { return !!this.gruppe?.internet; }
  async holeNetz(methode: string, pfad: string, frage: string, b: Uint8Array) { const r = await this.frage<{ art: string; inhalt: string }>('netz', { methode, pfad, frage, inhalt: b64(b) }); return { art: r.art, inhalt: vonB64(r.inhalt) }; }
}
export const treff = new Treff();
/** Hat die Leitung Luanti eingeschaltet, hebt jeder Browser der Gruppe den Spielstand mit auf, egal welche Seite offen ist (src/luanti/start.ts). Beim Ausschalten sorgt derselbe Dienst dafür, dass sofort Schluss ist. */
let luanti: Promise<typeof import('../luanti/start')> | null = null;
treff.hoere(a => { if (a !== 'raum' && a !== 'zustand' || typeof indexedDB === 'undefined') return; const g = treff.zustand === 'drin' ? treff.gruppe : null; if (g && (luanti || geht(g.blatt.regeln.dienste, 'luanti'))) void (luanti ??= import('../luanti/start')).then(m => { if (treff.gruppe === g) m.starte(g); }).catch(e => console.error(e)); else if (!g) void luanti?.then(m => { if (!treff.gruppe) m.beende(); }); });
if (typeof document !== 'undefined') document.addEventListener('visibilitychange', () => { if (document.hidden && treff.angemeldet) void treff.sichere(); });
