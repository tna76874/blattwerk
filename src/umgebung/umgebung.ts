import { EditorState, StateEffect, StateField } from '@codemirror/state';
import { Decoration, EditorView, keymap, lineNumbers, type DecorationSet } from '@codemirror/view';
import { defaultKeymap, history, historyKeymap, indentWithTab } from '@codemirror/commands';
import { python } from '@codemirror/lang-python'; import type { Extension } from '@codemirror/state';
import { indentUnit, syntaxHighlighting, defaultHighlightStyle } from '@codemirror/language';
import { BlockAnsicht } from './bloecke'; import { Struktogramm } from './struktogramm';
import { lies } from '../python/lesen'; import { schreibe } from '../python/schreiben'; import { PyFehler, type Anweisung } from '../python/baum';
import { alsText, fuehreAus, typ, type Schritt, type Wert } from '../python/ausfuehren';
import { neueWelt, zielbild } from '../uebungen/pruefen'; import type { Welt } from './welten'; import type { Ansicht, Programm } from '../uebungen/typen'; import { h, speicher } from '../dom';

const setzeZeile = StateEffect.define<{ z: number; art: string } | null>();
const markierung = StateField.define<DecorationSet>({ create: () => Decoration.none, update(d, tr) { d = d.map(tr.changes); for (const e of tr.effects) if (e.is(setzeZeile)) d = e.value && e.value.z >= 1 && e.value.z <= tr.state.doc.lines ? Decoration.set([Decoration.line({ class: e.value.art }).range(tr.state.doc.line(e.value.z).from)]) : Decoration.none; return d; }, provide: f => EditorView.decorations.from(f) });
export function editor(el: HTMLElement, text: string, aenderung?: (t: string) => void, los?: () => void, sprache: [string, Extension] = ['Python', python()]): EditorView {
  return new EditorView({ parent: el, state: EditorState.create({ doc: text, extensions: [lineNumbers(), history(), keymap.of([...(los ? [{ key: 'Shift-Enter', run: () => { los(); return true; } }, { key: 'Ctrl-Enter', run: () => { los(); return true; } }] : []), ...defaultKeymap, ...historyKeymap, indentWithTab]), sprache[1], syntaxHighlighting(defaultHighlightStyle), indentUnit.of('    '), markierung, EditorView.lineWrapping, EditorView.contentAttributes.of({ 'aria-label': sprache[0] + '-Editor' }), ...(aenderung ? [EditorView.updateListener.of(u => { if (u.docChanged) aenderung(u.state.doc.toString()); })] : [EditorState.readOnly.of(true)])] }) });
}
const NAMEN: Record<Ansicht, string> = { bloecke: 'Blöcke', text: 'Python', struktogramm: 'Struktogramm' };
const TEMPO = [900, 450, 180, 45, 0];

export class Umgebung {
  el = h('div', { class: 'umgebung' }); private text = ''; private p: Anweisung[] = []; private ids = new Map<number, string>(); private spalten = new Map<Ansicht, HTMLElement>(); private bl?: BlockAnsicht; private st?: Struktogramm; private ed?: EditorView; private quelle = '';
  private welt: Welt; private lauf?: Generator<Schritt, unknown, string | undefined>; private uhr = 0; private feld = 0; private wartet = false; private info = h('div', { class: 'meldung', role: 'status' }); private aus = h('pre', { class: 'konsole', 'aria-label': 'Ausgabe' }); private varis = h('div', { class: 'varis' }); private leinwand = h('canvas', { width: '800', height: '600', role: 'img', 'aria-label': 'Bühne' }); private start; private stop; private tempo;
  constructor(private u: Programm, code?: string, private o: { aenderung?: (t: string) => void; hoehe?: number; /** Eigene Welt je Lauf, etwa der Bauroboter in Luanti. */ welt?: () => Welt; } = {}) {
    this.welt = this.macheWelt(); const arten = u.ansicht?.length ? u.ansicht : ['bloecke', 'text', 'struktogramm'] as Ansicht[], merk = speicher.lies<Ansicht[]>('ansichten', ['bloecke', 'text']), schmal = matchMedia('(max-width:760px)'), reiter: [HTMLElement, HTMLElement][] = [], wahl = h('div', { class: 'reiterleiste', role: 'group', 'aria-label': 'Ansichten' }), alle = u.ansicht?.length ? u.ansicht : arten.filter(a => merk.includes(a)), an = schmal.matches ? alle.slice(0, 1) : alle, feld = h('div', { class: 'ansichten' });
    const kn = (t: string, f: () => void, k = '') => h('button', { type: 'button', class: k, onclick: f }, t); this.start = kn('▶ Start', () => this.schalte(), 'haupt'); this.stop = kn('■ Zurück', () => this.zurueck());
    this.tempo = h('input', { type: 'range', min: '0', max: '4', value: String(speicher.lies('tempo', 2)), 'aria-label': 'Tempo', onchange: () => speicher.setze('tempo', Number(this.tempo.value)) });
    const kopf = h('div', { class: 'leiste' }, this.start, kn('Schritt', () => this.einSchritt()), this.stop, h('label', { class: 'tempo' }, 'Tempo ', this.tempo), h('span', { class: 'luft' }));
    for (const a of arten) { const s = h('section', { class: 'ansicht ' + a, 'aria-label': NAMEN[a] }, h('h4', {}, NAMEN[a]), h('div', { class: 'inhalt' })); this.spalten.set(a, s); s.hidden = !an.includes(a); feld.append(s); if (arten.length > 1) { const c = h('button', { type: 'button', class: 'reiter', 'aria-pressed': String(!s.hidden), onclick: () => { const offen = [...this.spalten.entries()].filter(([, x]) => !x.hidden); if (schmal.matches) { if (!s.hidden) return; offen.forEach(([, x]) => { x.hidden = true; }); s.hidden = false; } else { if (!s.hidden && offen.length === 1) return; s.hidden = !s.hidden; if (!u.ansicht) speicher.setze('ansichten', arten.filter(x => !this.spalten.get(x)!.hidden)); } reiter.forEach(([k, x]) => k.setAttribute('aria-pressed', String(!x.hidden))); this.baue(a); this.zeige(a); } }, NAMEN[a]); reiter.push([c, s]); wahl.append(c); } }
    const buehne = h('div', { class: 'buehne ' + u.welt }); if ((u.karten?.length ?? 0) > 1) buehne.append(h('div', { class: 'felder' }, ...u.karten!.map((_, i) => kn('Feld ' + (i + 1), () => { this.feld = i; this.zurueck(); buehne.querySelectorAll('.felder button').forEach((b, j) => b.classList.toggle('aktiv', i === j)); }, i ? 'klein' : 'klein aktiv'))));
    if (u.welt !== 'konsole' && u.welt !== 'bau') buehne.append(this.leinwand); if (u.welt !== 'gitter') buehne.append(this.aus); buehne.append(this.varis);
    if (arten.length > 1) kopf.append(wahl); this.el.append(kopf, h('div', { class: 'arbeitsflaeche' }, buehne, feld), this.info); this.el.style.setProperty('--hoehe', (o.hoehe ?? 400) + 'px');
    if (u.welt === 'turtle') { const [b, hh] = u.feld ?? [400, 300]; this.leinwand.height = Math.round(800 * hh / b); } if (u.welt === 'gitter') { const g = this.welt as unknown as { b: number; h: number }; this.leinwand.height = Math.round(800 * g.h / g.b); }
    this.setze(code ?? u.start ?? '', ''); requestAnimationFrame(() => { for (const a of this.spalten.keys()) if (!this.spalten.get(a)!.hidden) { this.baue(a); this.zeige(a); } this.male(); });
  }
  private macheWelt(): Welt { return this.o.welt?.() ?? neueWelt(this.u, this.feld, zielbild(this.u)); }
  /** Hält von außen an, zum Beispiel wenn der Roboter im Spiel nicht weiterkommt. */
  stopp(t: string) { this.halt(); this.lauf = undefined; this.sage(t, 'schlecht'); }
  get laeuft() { return !!this.uhr; }
  code() { return this.text; }
  neuerCode(t: string) { this.zurueck(); this.setze(t, ''); this.o.aenderung?.(t); }
  private baue(a: Ansicht) {
    const el = this.spalten.get(a)!.querySelector<HTMLElement>('.inhalt')!; if (el.childElementCount) return; const er = this.u.bausteine;
    if (a === 'bloecke') this.bl = new BlockAnsicht(el, { welt: this.u.welt, bausteine: er, aenderung: p => this.vonBaum(p, 'bloecke') }); if (a === 'text') this.ed = editor(el, this.text, t => { if (this.quelle !== 'still') this.vonText(t); }, () => this.schalte());
    if (a === 'struktogramm') { this.st = new Struktogramm({ bausteine: er, erste: this.u.welt === 'turtle' ? 'turtle.forward(50)' : ['gitter', 'bau'].includes(this.u.welt) ? 'vor()' : undefined, aenderung: p => this.vonBaum(p, 'struktogramm') }); el.append(this.st.el); }
  }
  private zeige(a: Ansicht) { if (this.spalten.get(a)!.hidden) return; if (a === 'bloecke') this.bl?.zeige(this.p); if (a === 'struktogramm') this.st?.zeige(this.p); if (a === 'text' && this.ed && this.ed.state.doc.toString() !== this.text) { const q = this.quelle; this.quelle = 'still'; this.ed.dispatch({ changes: { from: 0, to: this.ed.state.doc.length, insert: this.text } }); this.quelle = q; } }
  private nummern() { const geh = (p: Anweisung[]) => p.forEach(a => { a.id = 'z' + a.z; if ('k' in a) geh(a.k); if (a.t === 'wenn') geh(a.s); }); geh(this.p); this.ids = new Map(); }
  private setze(t: string, von: string) { this.text = t; try { this.p = lies(t); this.nummern(); this.el.classList.remove('kaputt'); if (!this.lauf) this.sage('', ''); } catch (e) { this.el.classList.add('kaputt'); this.sage(`Zeile ${(e as PyFehler).zeile}: ${(e as Error).message}`, 'warn'); return; } for (const a of this.spalten.keys()) if (a !== von) this.zeige(a); }
  private vonText(t: string) { this.halt(); this.quelle = 'text'; this.setze(t, 'text'); this.quelle = ''; this.o.aenderung?.(t); }
  private vonBaum(p: Anweisung[], von: Ansicht) { const { text, ids } = schreibe(p); if (text === this.text && !this.el.classList.contains('kaputt')) return; this.halt(); this.text = text; this.el.classList.remove('kaputt'); this.sage('', ''); try { this.p = lies(text); this.nummern(); } catch { this.p = p; } this.ids = ids; for (const a of this.spalten.keys()) if (a !== von) this.zeige(a); this.o.aenderung?.(text); }
  sage(t: string, art = 'gut') { this.info.textContent = t; this.info.className = 'meldung ' + (t ? art : ''); }
  private male() { const c = this.leinwand.getContext('2d'); if (c && this.u.welt !== 'konsole' && this.u.welt !== 'bau') this.welt.zeichne(c, this.leinwand.width, this.leinwand.height); }
  private halt() { clearTimeout(this.uhr); this.uhr = 0; this.start.textContent = '▶ Start'; }
  zurueck() { this.halt(); this.lauf = undefined; this.wartet = false; this.welt = this.macheWelt(); this.aus.replaceChildren(); this.varis.replaceChildren(); this.marke(0); this.sage('', ''); this.male(); }
  private beginne() { this.zurueck(); try { this.lauf = fuehreAus(lies(this.text), { befehle: this.welt.befehle, drucke: t => { this.aus.append(t + '\n'); this.aus.scrollTop = this.aus.scrollHeight; } }); return true; } catch (e) { this.fehler(e); return false; } }
  private schalte() { if (this.uhr) { this.halt(); return; } if (this.wartet) return; if (!this.lauf && !this.beginne()) return; this.start.textContent = '❚❚ Pause'; this.takt(); }
  private takt() { const ms = TEMPO[Number(this.tempo.value)]; let n = ms ? 1 : 400; while (n--) if (!this.weiter()) return; this.uhr = window.setTimeout(() => this.takt(), ms); }
  private einSchritt() { this.halt(); if (this.wartet) return; if (!this.lauf && !this.beginne()) return; this.weiter(); }
  /** Läuft bis zur nächsten Zeile; false, wenn Ende, Fehler oder Eingabe. */
  private weiter(ein?: string): boolean {
    try { let r = this.lauf!.next(ein); while (!r.done && r.value.art === 'welt') { this.male(); r = this.lauf!.next(); } this.male(); if (r.done) { this.halt(); this.lauf = undefined; this.marke(0); this.sage('Programm beendet.', 'info'); return false; } if (r.value.art === 'eingabe') { this.frage(r.value.frage); return false; } if (r.value.art === 'zeile') { this.marke(r.value.zeile); this.tafel(r.value.vars); } return true; } catch (e) { this.male(); this.fehler(e); return false; }
  }
  private frage(t: string) { const lief = !!this.uhr || this.start.textContent !== '▶ Start'; this.halt(); this.wartet = true; const i = h('input', { 'aria-label': t || 'Eingabe', onkeydown: (e: KeyboardEvent) => { if (e.key !== 'Enter') return; const w = i.value; i.replaceWith(w + '\n'); this.wartet = false; if (this.weiter(w) && lief) { this.start.textContent = '❚❚ Pause'; this.takt(); } } }); this.aus.append(t, i); i.focus(); this.sage('Gib etwas ein und drücke Enter.', 'info'); }
  private tafel(v: Map<string, Wert>) { this.varis.replaceChildren(...[...v].map(([n, w]) => h('span', { title: typ(w) }, `${n} = ${alsText(w, true)}`))); }
  private marke(z: number, art = 'laeuft') { this.ed?.dispatch({ effects: setzeZeile.of(z ? { z, art } : null) }); this.bl?.markiere(z ? this.ids.get(z) ?? 'z' + z : null); this.st?.markiere(z || null); }
  private fehler(e: unknown) { this.halt(); this.lauf = undefined; if (!(e instanceof PyFehler)) throw e; this.marke(e.zeile, 'falsch'); this.sage(`${e.zeile ? `Zeile ${e.zeile}: ` : ''}${e.message}`, 'schlecht'); }
  weg() { this.halt(); this.bl?.weg(); this.ed?.destroy(); }
}
/** Nur zeigen (Aufgaben „Gib die Ausgabe an“). */
export function zeigeCode(code: string, a: Ansicht = 'text', welt = 'konsole'): HTMLElement {
  const el = h('div', { class: 'code-fest ' + a }); const p = lies(code); if (a === 'text') editor(el, code.trimEnd()); if (a === 'struktogramm') { const s = new Struktogramm({ fest: true }); s.zeige(p); el.append(s.el); }
  if (a === 'bloecke') requestAnimationFrame(() => { const b = new BlockAnsicht(el, { welt, fest: true }); b.zeige(p); const r = b.ws.getBlocksBoundingBox(); el.style.height = Math.ceil((r.bottom - r.top) * b.ws.scale + 40) + 'px'; });
  return el;
}
