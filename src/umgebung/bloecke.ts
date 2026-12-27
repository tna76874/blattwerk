import * as Blockly from 'blockly/core';
import * as De from 'blockly/msg/de';
import 'blockly/blocks';
import { BEFEHL, KATEGORIEN, STRUKTUR, WELT_KATS, baustein, verfuegbar, type BefehlInfo } from './befehle';
import type { Anweisung, Ausdruck } from '../python/baum';
import { ausdruck, schreibe } from '../python/schreiben';
import { lies } from '../python/lesen';
import { BEFEHLE } from './befehle';

type Zustand = { type: string; id?: string; fields?: Record<string, unknown>; inputs?: Record<string, { block?: Zustand; shadow?: Zustand }>; next?: { block: Zustand }; data?: string };
Blockly.setLocale(De as unknown as Record<string, string>);
const f = (k: string) => KATEGORIEN[k].farbe;
const NAME = { type: 'field_input', name: 'N', text: 'zahl' };
const def: Record<string, unknown>[] = [
  { type: 'x_zahl', message0: '%1', args0: [{ type: 'field_input', name: 'V', text: '0' }], output: null, colour: f('rechnen') }, { type: 'x_text', message0: '„ %1 “', args0: [{ type: 'field_input', name: 'V', text: '' }], output: null, colour: f('text') },
  { type: 'x_wahr', message0: '%1', args0: [{ type: 'field_dropdown', name: 'V', options: [['wahr', 'True'], ['falsch', 'False']] }], output: 'Boolean', colour: f('rechnen') }, { type: 'x_name', message0: '%1', args0: [NAME], output: null, colour: f('variablen') },
  { type: 'x_rechne', message0: '%1 %2 %3', args0: [{ type: 'input_value', name: 'A' }, { type: 'field_dropdown', name: 'O', options: [['+', '+'], ['−', '-'], ['·', '*'], [':', '/'], ['ganz geteilt', '//'], ['Rest', '%'], ['hoch', '**']] }, { type: 'input_value', name: 'B' }], output: null, colour: f('rechnen'), inputsInline: true },
  { type: 'x_vergleich', message0: '%1 %2 %3', args0: [{ type: 'input_value', name: 'A' }, { type: 'field_dropdown', name: 'O', options: [['=', '=='], ['≠', '!='], ['<', '<'], ['≤', '<='], ['>', '>'], ['≥', '>=']] }, { type: 'input_value', name: 'B' }], output: 'Boolean', colour: f('rechnen'), inputsInline: true },
  { type: 'x_logik', message0: '%1 %2 %3', args0: [{ type: 'input_value', name: 'A' }, { type: 'field_dropdown', name: 'O', options: [['und', 'and'], ['oder', 'or']] }, { type: 'input_value', name: 'B' }], output: 'Boolean', colour: f('rechnen'), inputsInline: true },
  { type: 'x_nicht', message0: 'nicht %1', args0: [{ type: 'input_value', name: 'A' }], output: 'Boolean', colour: f('rechnen'), inputsInline: true }, { type: 'x_roh', message0: 'Python: %1', args0: [{ type: 'field_input', name: 'V', text: '0' }], output: null, colour: f('frei') },
  { type: 's_mal', message0: 'wiederhole %1 mal %2 %3', args0: [{ type: 'input_value', name: 'A' }, { type: 'input_dummy' }, { type: 'input_statement', name: 'K' }], colour: f('steuerung') },
  { type: 's_zaehle', message0: 'zähle %1 von %2 bis vor %3 %4 %5', args0: [{ ...NAME, text: 'i' }, { type: 'input_value', name: 'A' }, { type: 'input_value', name: 'B' }, { type: 'input_dummy' }, { type: 'input_statement', name: 'K' }], colour: f('steuerung') },
  { type: 's_schritt', message0: 'zähle %1 von %2 bis vor %3 Schritt %4 %5 %6', args0: [{ ...NAME, text: 'i' }, { type: 'input_value', name: 'A' }, { type: 'input_value', name: 'B' }, { type: 'input_value', name: 'C' }, { type: 'input_dummy' }, { type: 'input_statement', name: 'K' }], colour: f('steuerung') },
  { type: 's_jedes', message0: 'für jedes %1 in %2 %3 %4', args0: [{ ...NAME, text: 'zeichen' }, { type: 'input_value', name: 'A' }, { type: 'input_dummy' }, { type: 'input_statement', name: 'K' }], colour: f('steuerung') },
  { type: 's_solange', message0: 'wiederhole solange %1 %2 %3', args0: [{ type: 'input_value', name: 'A' }, { type: 'input_dummy' }, { type: 'input_statement', name: 'K' }], colour: f('steuerung') },
  { type: 's_wenn', message0: 'falls %1 dann %2 %3', args0: [{ type: 'input_value', name: 'A' }, { type: 'input_dummy' }, { type: 'input_statement', name: 'K' }], colour: f('steuerung') },
  { type: 's_wennsonst', message0: 'falls %1 dann %2 %3 sonst %4 %5', args0: [{ type: 'input_value', name: 'A' }, { type: 'input_dummy' }, { type: 'input_statement', name: 'K' }, { type: 'input_dummy' }, { type: 'input_statement', name: 'S' }], colour: f('steuerung') },
  { type: 's_setze', message0: 'setze %1 auf %2', args0: [NAME, { type: 'input_value', name: 'A' }], colour: f('variablen') },
  { type: 's_aendere', message0: 'ändere %1 : %2 %3', args0: [NAME, { type: 'field_dropdown', name: 'O', options: [['+', '+'], ['−', '-'], ['·', '*'], [':', '/']] }, { type: 'input_value', name: 'A' }], colour: f('variablen') },
  { type: 's_def', message0: 'Funktion %1 ( %2 ) %3 %4', args0: [{ ...NAME, text: 'quadrat' }, { type: 'field_input', name: 'P', text: 'seite' }, { type: 'input_dummy' }, { type: 'input_statement', name: 'K' }], colour: f('funktionen') },
  { type: 's_zurueck', message0: 'gib zurück %1', args0: [{ type: 'input_value', name: 'A' }], colour: f('funktionen') }, { type: 's_roh', message0: 'Python: %1', args0: [{ type: 'field_input', name: 'V', text: 'pass' }], colour: f('frei') },
];
for (const d of def) if ((d.type as string).startsWith('s_')) Object.assign(d, { previousStatement: null, nextStatement: null, inputsInline: true });
for (const b of BEFEHLE) def.push({ type: 'b_' + b.fn, message0: b.text, args0: b.args.map((_, i) => b.auswahl ? { type: 'field_dropdown', name: 'V' + i, options: b.auswahl } : { type: 'input_value', name: 'A' + i }), colour: f(b.kat), inputsInline: true, ...(b.wert ? { output: b.wert === 'Boolean' ? 'Boolean' : null } : { previousStatement: null, nextStatement: null }) });
Blockly.defineBlocksWithJsonArray(def);

const zahlS = (n: number | string): Zustand => ({ type: 'x_zahl', fields: { V: String(n) } }), textS = (s: string): Zustand => ({ type: 'x_text', fields: { V: s } });
/** Einfache Zahlen und Texte werden überschreibbare Felder (shadow), alles andere ein Block. */
const steck = (e: Ausdruck) => e.t === 'zahl' || e.t === 'text' || (e.t === 'minus' && e.a.t === 'zahl') ? { shadow: aus(e) } : { block: aus(e) };
function aus(e: Ausdruck): Zustand {
  switch (e.t) {
    case 'zahl': return zahlS(ausdruck(e)); case 'text': return /[\n]/.test(e.w) ? roh(e) : textS(e.w);
    case 'minus': return e.a.t === 'zahl' ? zahlS(ausdruck(e)) : roh(e); case 'wahr': return e.w === null ? roh(e) : { type: 'x_wahr', fields: { V: e.w ? 'True' : 'False' } }; case 'name': return { type: 'x_name', fields: { N: e.n } };
    case 'rechne': return { type: 'x_rechne', fields: { O: e.op }, inputs: { A: steck(e.a), B: steck(e.b) } }; case 'vergleich': return e.op === 'in' ? roh(e) : { type: 'x_vergleich', fields: { O: e.op }, inputs: { A: steck(e.a), B: steck(e.b) } };
    case 'logik': return { type: 'x_logik', fields: { O: e.op }, inputs: { A: steck(e.a), B: steck(e.b) } }; case 'nicht': return { type: 'x_nicht', inputs: { A: steck(e.a) } };
    case 'ruf': return ruf(e, true) ?? roh(e); default: return roh(e);
  }
}
const roh = (e: Ausdruck): Zustand => ({ type: 'x_roh', fields: { V: ausdruck(e) } });
function ruf(e: Extract<Ausdruck, { t: 'ruf' }>, wert: boolean): Zustand | null {
  const b = BEFEHL.get(e.fn); if (!b || b.args.length !== e.args.length || !!b.wert !== wert) return null;
  if (b.auswahl) { const a = e.args[0]; return a.t === 'text' && b.auswahl.some(x => x[1] === a.w) ? { type: 'b_' + b.fn, fields: { V0: a.w } } : null; }
  return { type: 'b_' + b.fn, inputs: Object.fromEntries(e.args.map((a, i) => ['A' + i, steck(a)])) };
}
export const benutzt = (k: Anweisung[], n: string) => new RegExp(`(?<![\\p{L}\\p{N}_])${n}(?![\\p{L}\\p{N}_])`, 'u').test(schreibe(k).text);
function eine(a: Anweisung): Zustand | null {
  const id = a.id;
  switch (a.t) {
    case 'pass': return null; case 'setze': return a.op ? { type: 's_aendere', id, fields: { N: a.n, O: a.op }, inputs: { A: steck(a.w) } } : { type: 's_setze', id, fields: { N: a.n }, inputs: { A: steck(a.w) } };
    case 'tue': { const r = a.e.t === 'ruf' ? ruf(a.e, false) : null; return r ? { ...r, id } : { type: 's_roh', id, fields: { V: ausdruck(a.e) } }; }
    case 'fuer': {
      const r = a.in, k = kette(a.k);
      if (r.t === 'ruf' && r.fn === 'range') { if (r.args.length === 1 && !benutzt(a.k, a.n)) return { type: 's_mal', id, data: a.n, inputs: { A: steck(r.args[0]), ...k } }; const g = (w: number): Ausdruck => ({ t: 'zahl', w, dez: false }), [v, b, s] = r.args.length === 1 ? [g(0), r.args[0], g(1)] : [r.args[0], r.args[1], r.args[2] ?? g(1)]; const eins = s.t === 'zahl' && s.w === 1; return { type: eins ? 's_zaehle' : 's_schritt', id, fields: { N: a.n }, inputs: { A: steck(v), B: steck(b), ...(eins ? {} : { C: steck(s) }), ...k } }; }
      return { type: 's_jedes', id, fields: { N: a.n }, inputs: { A: steck(r), ...k } };
    }
    case 'solange': return { type: 's_solange', id, inputs: { A: { block: aus(a.b) }, ...kette(a.k) } };
    case 'wenn': return { type: a.s.length ? 's_wennsonst' : 's_wenn', id, inputs: { A: { block: aus(a.b) }, ...kette(a.k), ...(a.s.length ? kette(a.s, 'S') : {}) } };
    case 'def': return { type: 's_def', id, fields: { N: a.n, P: a.p.join(', ') }, inputs: kette(a.k) }; case 'zurueck': return a.w ? { type: 's_zurueck', id, inputs: { A: steck(a.w) } } : { type: 's_roh', id, fields: { V: 'return' } };
    case 'import': return { type: 's_roh', id, fields: { V: a.text } }; default: return { type: 's_roh', id, fields: { V: a.t } };
  }
}
function folge(p: Anweisung[]): Zustand | null { let kopf: Zustand | null = null; for (let i = p.length - 1; i >= 0; i--) { const z = eine(p[i]); if (z) { if (kopf) z.next = { block: kopf }; kopf = z; } } return kopf; }
const kette = (p: Anweisung[], n = 'K'): Record<string, { block: Zustand }> => { const b = folge(p); return b ? { [n]: { block: b } } : {}; };

const leer = (t: string): Ausdruck => ({ t: 'name', n: '___' + (t && '') });
function wertVon(b: Blockly.Block | null): Ausdruck {
  if (!b) return leer(''); const A = (n: string) => wertVon(b.getInputTargetBlock(n)), F = (n: string) => String(b.getFieldValue(n)), t = b.type;
  if (t.startsWith('b_')) { const i = BEFEHL.get(t.slice(2))!; return { t: 'ruf', fn: i.fn, args: argsVon(b, i) }; }
  switch (t) {
    case 'x_text': return { t: 'text', w: F('V') }; case 'x_wahr': return { t: 'wahr', w: F('V') === 'True' }; case 'x_name': return { t: 'name', n: name(F('N')) };
    case 'x_rechne': return { t: 'rechne', op: F('O'), a: A('A'), b: A('B') }; case 'x_vergleich': return { t: 'vergleich', op: F('O'), a: A('A'), b: A('B') }; case 'x_logik': return { t: 'logik', op: F('O') as 'and', a: A('A'), b: A('B') }; case 'x_nicht': return { t: 'nicht', a: A('A') };
    default: return rohWert(t === 'x_zahl' ? F('V').replace(',', '.') : F('V'));
  }
}
const name = (s: string) => s.trim().replace(/[^\p{L}\p{N}_]+/gu, '_').replace(/^(\d)/, '_$1') || '___';
const rohWert = (s: string): Ausdruck => { try { const p = lies(s); if (p.length === 1 && p[0].t === 'tue') return p[0].e; } catch { /* halb getippt */ } return leer(''); };
const argsVon = (b: Blockly.Block, i: BefehlInfo): Ausdruck[] => i.args.map((_, k) => i.auswahl ? { t: 'text', w: String(b.getFieldValue('V' + k)) } : wertVon(b.getInputTargetBlock('A' + k)));
function folgeVon(b: Blockly.Block | null): Anweisung[] {
  const r: Anweisung[] = []; for (; b; b = b.getNextBlock()) {
    const A = (n: string) => wertVon(b!.getInputTargetBlock(n)), F = (n: string) => String(b!.getFieldValue(n)), K = (n = 'K') => { const k = folgeVon(b!.getInputTargetBlock(n)); return k.length ? k : [{ t: 'pass', z: 0 } as Anweisung]; }, B = { z: 0, id: b.id }, t = b.type;
    if (t.startsWith('b_')) { const i = BEFEHL.get(t.slice(2))!; r.push({ ...B, t: 'tue', e: { t: 'ruf', fn: i.fn, args: argsVon(b, i) } }); continue; }
    const range = (args: Ausdruck[]): Ausdruck => ({ t: 'ruf', fn: 'range', args });
    switch (t) {
      case 's_mal': r.push({ ...B, t: 'fuer', n: b.data || 'i', in: range([A('A')]), k: K() }); break;
      case 's_zaehle': case 's_schritt': { const v = A('A'), s: Ausdruck = t === 's_schritt' ? A('C') : { t: 'zahl', w: 1, dez: false }, eins = s.t === 'zahl' && s.w === 1; r.push({ ...B, t: 'fuer', n: name(F('N')), in: range(eins ? (v.t === 'zahl' && v.w === 0 ? [A('B')] : [v, A('B')]) : [v, A('B'), s]), k: K() }); break; }
      case 's_jedes': r.push({ ...B, t: 'fuer', n: name(F('N')), in: A('A'), k: K() }); break; case 's_solange': r.push({ ...B, t: 'solange', b: A('A'), k: K() }); break;
      case 's_wenn': r.push({ ...B, t: 'wenn', b: A('A'), k: K(), s: [] }); break; case 's_wennsonst': r.push({ ...B, t: 'wenn', b: A('A'), k: K(), s: K('S') }); break;
      case 's_setze': r.push({ ...B, t: 'setze', n: name(F('N')), op: '', w: A('A') }); break; case 's_aendere': r.push({ ...B, t: 'setze', n: name(F('N')), op: F('O'), w: A('A') }); break;
      case 's_def': r.push({ ...B, t: 'def', n: name(F('N')), p: F('P').split(',').map(x => x.trim()).filter(Boolean).map(name), k: K() }); break; case 's_zurueck': r.push({ ...B, t: 'zurueck', w: A('A') }); break;
      default: try { r.push(...lies(F('V')).map(a => ({ ...a, id: b!.id }))); } catch { r.push({ ...B, t: 'tue', e: leer('') }); }
    }
  } return r;
}

function palette(welt: string, erlaubt?: string[]) {
  const kat = (n: string, contents: object[]) => ({ kind: 'category', name: KATEGORIEN[n].name, colour: KATEGORIEN[n].farbe, contents }), B = (z: Zustand) => ({ kind: 'block', ...z }), Z = (n: number) => ({ shadow: zahlS(n) }), da = (n: string) => STRUKTUR.includes(n) && baustein(n, erlaubt), frei = verfuegbar(welt, erlaubt), I = (b: BefehlInfo) => B({ type: 'b_' + b.fn, inputs: b.auswahl ? {} : Object.fromEntries(b.args.map((a, i) => ['A' + i, { shadow: typeof a === 'number' ? zahlS(a) : textS(String(a)) }])) });
  const l = WELT_KATS[welt].map(k => kat(k, frei.filter(b => b.kat === k).map(I)));
  l.push(kat('steuerung', [da('mal') && B({ type: 's_mal', inputs: { A: Z(4) } }), da('solange') && B({ type: 's_solange' }), da('wenn') && B({ type: 's_wenn' }), da('wennsonst') && B({ type: 's_wennsonst' }), da('zaehle') && B({ type: 's_zaehle', inputs: { A: Z(0), B: Z(5) } }), da('zaehle') && B({ type: 's_schritt', inputs: { A: Z(0), B: Z(10), C: Z(2) } }), da('zaehle') && B({ type: 's_jedes', inputs: { A: { shadow: textS('Hallo') } } })].filter(Boolean) as object[]));
  l.push(kat('rechnen', [da('rechne') && B({ type: 'x_rechne', inputs: { A: Z(1), B: Z(2) } }), da('vergleich') && B({ type: 'x_vergleich', inputs: { A: Z(1), B: Z(2) } }), da('logik') && B({ type: 'x_logik' }), da('logik') && B({ type: 'x_nicht' }), da('logik') && B({ type: 'x_wahr' }), ...frei.filter(b => b.kat === 'rechnen').map(I)].filter(Boolean) as object[]));
  l.push(kat('text', frei.filter(b => b.kat === 'text').map(I)));
  if (da('variablen')) l.push(kat('variablen', [B({ type: 's_setze', inputs: { A: Z(5) } }), B({ type: 's_aendere', inputs: { A: Z(1) } }), B({ type: 'x_name' })]));
  if (da('funktionen')) l.push(kat('funktionen', [B({ type: 's_def' }), B({ type: 's_zurueck', inputs: { A: Z(0) } }), B({ type: 's_roh', fields: { V: 'quadrat(50)' } }), B({ type: 'x_roh', fields: { V: 'flaeche(3, 4)' } })]));
  if (da('frei')) l.push(kat('frei', [B({ type: 's_roh', fields: { V: "print('Hallo')" } }), B({ type: 'x_roh', fields: { V: '[1, 2, 3]' } })]));
  const c = l.filter(k => k.contents.length); return c.length <= 1 || c.reduce((s, k) => s + k.contents.length, 0) <= 8 ? { kind: 'flyoutToolbox', contents: c.flatMap(k => k.contents) } : { kind: 'categoryToolbox', contents: c };
}
const thema = Blockly.Theme.defineTheme('werkstatt', { name: 'werkstatt', base: Blockly.Themes.Zelos, fontStyle: { family: 'system-ui, sans-serif', size: 11 }, componentStyles: { workspaceBackgroundColour: '#fbfcfd', toolboxBackgroundColour: '#eef2f6', flyoutBackgroundColour: '#e4eaf0', flyoutOpacity: 1 } } as never);

export class BlockAnsicht {
  ws: Blockly.WorkspaceSvg; private still = false;
  constructor(el: HTMLElement, o: { welt: string; bausteine?: string[]; fest?: boolean; aenderung?: (p: Anweisung[]) => void }) {
    this.ws = Blockly.inject(el, { renderer: 'zelos', theme: thema, media: (document.documentElement.dataset.wurzel ?? import.meta.env.BASE_URL) + 'blockly/', readOnly: o.fest, ...(o.fest ? {} : { toolbox: palette(o.welt, o.bausteine) as never, trashcan: true }), sounds: false, move: { scrollbars: true, drag: true, wheel: !o.fest }, zoom: { controls: !o.fest, wheel: false, startScale: .72, minScale: .4, maxScale: 1.4 } });
    this.ws.addChangeListener(e => { if (this.still || e.isUiEvent || this.ws.isDragging() || e.type === Blockly.Events.FINISHED_LOADING) return; const s = this.stapel(); this.ws.getTopBlocks(false).forEach(b => b.setDisabledReason(b !== s, 'lose')); o.aenderung?.(folgeVon(s)); });
    const ro = new ResizeObserver(() => { if (el.isConnected) Blockly.svgResize(this.ws); }); ro.observe(el);
  }
  /** Das Programm ist der oberste Stapel; lose Blöcke daneben zählen nicht. */
  private stapel() { return this.ws.getTopBlocks(true).filter(b => !b.outputConnection).sort((a, b) => b.getDescendants(false).length - a.getDescendants(false).length || a.getRelativeToSurfaceXY().y - b.getRelativeToSurfaceXY().y)[0] ?? null; }
  zeige(p: Anweisung[]) {
    this.still = true; Blockly.Events.disable();
    try { this.ws.clear(); const b = folge(p); if (b) Blockly.serialization.blocks.append({ ...b, x: 24, y: 24 } as never, this.ws); } finally { Blockly.Events.enable(); }
    setTimeout(() => { this.still = false; }); this.ws.scroll(8, 8);
  }
  markiere(id: string | null) { this.ws.highlightBlock(id); }
  weg() { this.ws.dispose(); }
}
