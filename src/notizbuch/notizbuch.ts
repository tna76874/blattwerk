import type { EditorView } from '@codemirror/view';
import { dateiname, h, lade, speicher } from '../dom'; import { mdEl } from '../md'; import { editor } from '../umgebung/umgebung'; import { fuegeEin, ohneMarke, STUFEN, suche, type Baustein } from './bausteine'; import { ablage, type Aenderung, type Stand, unterschied, wende } from './ablage'; import { dateifenster } from './dateien'; import { type PyErgebnis, terminal } from './terminal';
interface Zelle { art: 'code' | 'text'; q: string }
interface Ziel { aus: HTMLElement; nr: HTMLElement }
interface Sicht { z: Zelle; el: HTMLElement; aus: HTMLElement; ed?: EditorView; nr: HTMLElement }
const START: Zelle[] = [{ art: 'text', q: '## Mein Notizbuch\nHier läuft **echtes Python** im Browser. Starte eine Zelle mit ▶ oder Umschalt+Enter.' }, { art: 'code', q: "for i in range(3):\n    print('Hallo', i)" }, { art: 'code', q: 'import turtle\nfor i in range(36):\n    turtle.forward(100)\n    turtle.right(170)' }];
const basis = () => new URL(import.meta.env.BASE_URL + 'pyodide/', location.href.split('#')[0]).href;

export function notizbuch(anfang?: Zelle[], schl = 'notizbuch', offen: { terminal?: boolean } = {}): HTMLElement {
  const ab = ablage(); let stand0: Stand = new Map();
  let zellen: Sicht[] = [], arb: Worker | null = null, lauf: { s: Ziel; fertig: (d?: PyErgebnis) => void } | null = null, id = 0, zaehler = 0, aktiv: Sicht | null = null; const liste = h('div', { class: 'zellen' }), stand = h('span', { class: 'stand', role: 'status' }, 'Python startet beim ersten Ausführen.'), vorrat = h('textarea', { rows: '2', placeholder: 'nur nötig, wenn dein Browser input() nicht unterstützt' }), datei = h('input', { type: 'file', accept: '.ipynb,.py', hidden: true, onchange: () => void oeffne() });
  let python: ReturnType<typeof import('../netz/python').netzFuerPython> | null = null;
  const merke = () => speicher.setze(schl, zellen.map(s => s.z));
  const arbeiter = () => { if (arb) return arb; stand.textContent = 'Python wird geladen …'; stand0 = new Map(); arb = new Worker(new URL('./arbeiter.ts', import.meta.url), { type: 'module' }); arb.onmessage = e => empfange(e.data); arb.onerror = e => { stand.textContent = 'Python konnte nicht geladen werden: ' + e.message; stopp(); }; return arb; };
  function empfange(d: { t: string; art?: string; id: number; text?: string; wert?: string; svg?: string; bild?: string; fehler?: string; dateien?: Aenderung }) {
    if (d.t === 'bereit') { stand.textContent = lauf ? 'Python läuft …' : 'Python ist bereit.'; return; } if (!lauf) return; const a = lauf.s.aus;
    if (d.t === 'netz') { const w = arb; void (async () => { python ??= (await import('../netz/python')).netzFuerPython(); w?.postMessage({ t: 'netz', text: await python.frage(d.art!, d.text!) }); })(); }
    if (d.t === 'aus') { let p = a.querySelector<HTMLElement>('pre:last-child'); if (!p) { p = h('pre', { class: 'konsole' }); a.append(p); } if ((p.textContent?.length ?? 0) < 50000) p.append(d.text!); }
    if (d.t === 'frage') { const i = h('input', { 'aria-label': d.text || 'Eingabe', onkeydown: (e: KeyboardEvent) => { if (e.key !== 'Enter') return; const p = h('pre', { class: 'konsole' }, d.text + i.value + '\n'); z.replaceWith(p); arb?.postMessage({ t: 'antwort', text: i.value }); } }), z = h('p', { class: 'eingabe' }, d.text + ' ', i); a.append(z); i.focus(); }
    if (d.t === 'fertig') {
      if (d.dateien) { wende(stand0, d.dateien); ab.uebernimm(d.dateien); }
      if (d.wert) a.append(h('pre', { class: 'wert' }, d.wert)); if (d.fehler) a.append(h('pre', { class: 'meldung schlecht' }, d.fehler)); if (d.svg) a.append(h('img', { class: 'turtlebild', alt: 'Turtle-Zeichnung', src: 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(d.svg) })); (d.bild ?? '').split('|').filter(Boolean).forEach(b => a.append(h('img', { alt: 'Diagramm', src: 'data:image/png;base64,' + b })));
      lauf.s.nr.textContent = `[${++zaehler}]`; stand.textContent = 'Python ist bereit.'; const f = lauf.fertig; lauf = null; f({ aus: '', fehler: d.fehler, svg: d.svg, bild: d.bild });
    }
  }
  const starte = (s: Sicht) => new Promise<void>(r => { if (lauf) { r(); return; } s.aus.replaceChildren(); s.nr.textContent = '[*]'; lauf = { s, fertig: () => r() }; void schicke({ code: s.z.q, vorrat: vorrat.value }); });
  /** Vor jedem Lauf bekommt Python, was sich in der Ablage geändert hat. */
  async function schicke(d: object) { const w = arbeiter(); await ab.bereit; if (w !== arb) return; const a = unterschied(stand0, ab.dateien); wende(stand0, a); w.postMessage({ t: 'lauf', id: ++id, basis: basis(), dateien: a, ...d }); }
  /** Ein Programm aus dem Terminal: eigener Namensraum, Ausgabe erst live und dann als Text zurück. */
  const skript = (code: string, args: string[], stdin: string, ordner: string, live: HTMLElement) => new Promise<PyErgebnis>(r => { if (lauf) { r({ aus: '', fehler: 'Python arbeitet gerade noch an einer Zelle im Notizbuch.' }); return; } lauf = { s: { aus: live, nr: h('span', {}) }, fertig: d => { zaehler--; r({ ...d, aus: [...live.querySelectorAll('pre.konsole')].map(p => p.textContent).join(''), fehler: d ? d.fehler : 'Abgebrochen.' }); } }; void schicke({ code, vorrat: stdin, args, ordner }); });
  const stopp = () => { python?.ende(); python = null; arb?.terminate(); arb = null; const l = lauf; lauf = null; if (l) { l.s.nr.textContent = '[ ]'; l.s.aus.append(h('pre', { class: 'meldung schlecht' }, 'Abgebrochen. Alle Variablen sind gelöscht.')); l.fertig(); } if (!stand.textContent?.startsWith('Python konnte')) stand.textContent = 'Python wurde angehalten.'; };
  function neu(z: Zelle, nach?: Sicht) {
    const inhalt = h('div', { class: 'zellinhalt' }), aus = h('div', { class: 'ausgabe' }), nr = h('span', { class: 'nr' }, z.art === 'code' ? '[ ]' : ''), s: Sicht = { z, el: h('div', { class: 'zelle ' + z.art }), aus, nr }, b = (t: string, l: string, f: () => void) => h('button', { type: 'button', class: 'klein', title: l, 'aria-label': l, onclick: f }, t);
    const schieb = (d: number) => { const i = zellen.indexOf(s), j = i + d; if (j < 0 || j >= zellen.length) return; const o = zellen[j];[zellen[i], zellen[j]] = [o, s]; if (d < 0) o.el.before(s.el); else o.el.after(s.el); merke(); };
    if (z.art === 'code') s.ed = editor(inhalt, z.q, t => { z.q = t; merke(); }, () => void starte(s)); else { const zeig = () => inhalt.replaceChildren(h('div', { ondblclick: schreib, title: 'Doppelklick zum Ändern' }, mdEl(z.q || '*Leerer Text*'))), schreib = () => { const t = h('textarea', { rows: String(Math.max(3, z.q.split('\n').length + 1)), value: z.q, oninput: () => { z.q = t.value; merke(); }, onblur: zeig, 'aria-label': 'Textzelle' }); inhalt.replaceChildren(t); t.focus(); }; zeig(); s.el.addEventListener('aendern', schreib); }
    s.el.append(h('div', { class: 'zellkopf' }, z.art === 'code' ? b('▶', 'Zelle ausführen', () => void starte(s)) : b('✎', 'Text ändern', () => s.el.dispatchEvent(new Event('aendern'))), nr, h('span', { class: 'luft' }), b('▲', 'nach oben', () => schieb(-1)), b('▼', 'nach unten', () => schieb(1)), b('+ Code', 'Codezelle darunter', () => neu({ art: 'code', q: '' }, s)), b('+ Text', 'Textzelle darunter', () => neu({ art: 'text', q: '' }, s)), b('✕', 'Zelle löschen', () => { zellen = zellen.filter(x => x !== s); s.el.remove(); s.ed?.destroy(); if (!zellen.length) neu({ art: 'code', q: '' }); merke(); })), inhalt, aus);
    if (z.art === 'code') s.el.addEventListener('focusin', () => { aktiv = s; });
    if (nach) { zellen.splice(zellen.indexOf(nach) + 1, 0, s); nach.el.after(s.el); } else { zellen.push(s); liste.append(s.el); } merke();
  }
  /** In die zuletzt benutzte Codezelle, sonst in die letzte; gibt es keine, kommt eine neue dazu. */
  function einbauen(b: Baustein) {
    let s = aktiv && zellen.includes(aktiv) ? aktiv : zellen.filter(x => x.z.art === 'code').pop(); if (!s) { neu({ art: 'code', q: '' }); s = zellen[zellen.length - 1]; }
    const v = s.ed!, davor = zellen.slice(0, zellen.indexOf(s)).some(x => x.z.art === 'code' && new RegExp(`^\\s*(import|from) ${b.modul}\\b`, 'm').test(x.z.q)), n = fuegeEin(v.state.doc.toString(), s === aktiv ? v.state.selection.main.head : v.state.doc.length, b, !!b.modul && davor);
    v.dispatch({ changes: { from: 0, to: v.state.doc.length, insert: n.text }, selection: { anchor: n.von, head: n.bis }, userEvent: 'input' }); v.focus(); s.el.scrollIntoView({ block: 'nearest' }); aktiv = s;
  }
  /** Erst einschalten, dann die Klasse wählen: Vorher ist nichts zu sehen. */
  const hilfe = h('aside', { class: 'bausteine', hidden: true, 'aria-label': 'Hilfsbausteine' }), schalter = h('button', { type: 'button', 'aria-pressed': 'false', onclick: () => zeigHilfe(!!hilfe.hidden) }, 'Hilfsbausteine'), dat = dateifenster(ab, einbauen);
  const term = terminal(ab, { python: skript, eingaben: () => vorrat.value, oeffne: p => { if (dat.el.hidden) kDat.click(); dat.oeffne(p); dat.el.scrollIntoView({ block: 'nearest' }); } });
  if (offen.terminal) term.classList.add('zuerst');
  const umschalter = (t: string, el: HTMLElement, schl: string, an: boolean, dann?: () => void) => { const k = h('button', { type: 'button', 'aria-pressed': 'false', onclick: () => setze(!!el.hidden, true) }, t), setze = (w: boolean, merk = false) => { el.hidden = !w; k.setAttribute('aria-pressed', String(w)); if (merk) { speicher.setze(schl, w); if (w) dann?.(); } }; setze(an); return k; };
  const kDat = umschalter('Dateien', dat.el, 'nb:dateien', speicher.lies('nb:dateien', false)), kTerm = umschalter('Terminal', term, 'nb:terminal', !!offen.terminal || speicher.lies('nb:terminal', false), () => { term.querySelector('input')?.focus({ preventScroll: true }); term.scrollIntoView({ block: 'nearest' }); });
  const zeigHilfe = (an: boolean) => { hilfe.hidden = !an; schalter.setAttribute('aria-pressed', String(an)); speicher.setze('nb:hilfe', an); if (an && !hilfe.childElementCount) kasten(speicher.lies('nb:stufe', '')); };
  function kasten(id: string) {
    const st = STUFEN.findIndex(s => s.id === id), stufen = h('div', { class: 'bsgruppen', role: 'group', 'aria-label': 'Klasse' }, ...STUFEN.map((s, i) => h('button', { type: 'button', class: 'klein', 'aria-pressed': String(i === st), onclick: () => { speicher.setze('nb:stufe', s.id); kasten(s.id); } }, s.name)));
    if (st < 0) { hilfe.replaceChildren(h('p', {}, h('b', {}, 'In welcher Klasse bist du?')), stufen); return; }
    const wo = h('div', { class: 'bsliste', 'aria-live': 'polite' }), karte = (b: Baustein, ort = '') => h('button', { type: 'button', class: 'baustein', title: 'Einfügen', onclick: () => einbauen(b) }, h('b', {}, b.name), ort ? h('small', {}, ort) : null, h('code', {}, ohneMarke(b.code)));
    const kn: [HTMLElement, () => void][] = [], reihe = (s: typeof STUFEN[number]) => h('div', { class: 'bsgruppen', role: 'group', 'aria-label': s.name }, ...s.gruppen.map(g => {
      const zeig = () => { feld.value = ''; reihen.forEach(r => { r.hidden = false; }); kn.forEach(([k]) => k.setAttribute('aria-pressed', String(k === b))); wo.replaceChildren(h('p', { title: 'Bildungsplan (Anhörungsfassung) ' + g.plan }, g.satz + '. Antippen fügt ein.'), ...g.teile.map(x => karte(x))); };
      const b = h('button', { type: 'button', class: 'klein', 'aria-pressed': 'false', onclick: zeig }, g.name); kn.push([b, zeig]); return b; }));
    const sucht = () => { reihen.forEach(r => { r.hidden = !!feld.value.trim(); }); if (!feld.value.trim()) { kn[0][1](); return; } const t = suche(feld.value, id); kn.forEach(([k]) => k.setAttribute('aria-pressed', 'false')); wo.replaceChildren(h('p', {}, t.length ? `${t.length} gefunden` : 'Nichts gefunden. Probier ein anderes Wort.'), ...t.map(x => karte(x.b, x.wo))); };
    const feld = h('input', { type: 'search', placeholder: 'Suchen, z. B. Schleife', 'aria-label': 'Baustein suchen', autocomplete: 'off', oninput: sucht }) as HTMLInputElement;
    const reihen: HTMLElement[] = STUFEN.slice(0, st + 1).reverse().map(s => h('div', { class: 'bsstufe' }, h('b', {}, s.name), reihe(s)));
    hilfe.replaceChildren(stufen, feld, ...reihen, wo); kn[0][1]();
  }
  const setze = (z: Zelle[]) => { zellen.forEach(s => s.ed?.destroy()); zellen = []; liste.replaceChildren(); z.forEach(x => neu({ ...x })); };
  async function oeffne() { const f = datei.files?.[0]; if (!f) return; try { const t = await f.text(); setze(f.name.endsWith('.py') ? [{ art: 'code', q: t }] : (JSON.parse(t).cells as { cell_type: string; source: string | string[] }[]).map(c => ({ art: c.cell_type === 'code' ? 'code' as const : 'text' as const, q: [c.source].flat().join('') }))); stand.textContent = `${f.name} geöffnet.`; } catch { stand.textContent = 'Diese Datei ist kein Notizbuch (.ipynb) und kein Python-Programm (.py).'; } datei.value = ''; }
  const ipynb = () => JSON.stringify({ nbformat: 4, nbformat_minor: 5, metadata: { kernelspec: { name: 'python3', display_name: 'Python 3', language: 'python' }, language_info: { name: 'python' } }, cells: zellen.map((s, i) => s.z.art === 'code' ? { id: 'z' + i, cell_type: 'code', metadata: {}, execution_count: null, outputs: [], source: s.z.q } : { id: 'z' + i, cell_type: 'markdown', metadata: {}, source: s.z.q }) }, null, 1);
  const k = (t: string, f: () => void, c = '') => h('button', { type: 'button', class: c, onclick: f }, t); setze(speicher.lies(schl, anfang ?? START));
  if (speicher.lies('nb:hilfe', false)) zeigHilfe(true);
  return h('div', { class: 'notizbuch' }, h('div', { class: 'leiste' }, k('▶▶ Alles ausführen', async () => { for (const s of [...zellen]) if (s.z.art === 'code') { await starte(s); if (!arb) break; } }, 'haupt'), k('■ Anhalten', stopp), k('Öffnen …', () => datei.click()), k('Speichern (.ipynb)', () => lade(dateiname('notizbuch') + '.ipynb', ipynb(), 'application/x-ipynb+json')), k('Neu', () => { if (confirm('Alle Zellen löschen und neu beginnen?')) setze(START); }), schalter, kDat, kTerm, h('span', { class: 'luft' }), stand), h('div', { class: 'nbflaeche' }, h('div', { class: 'nbseite' }, hilfe, dat.el), h('div', { class: 'nbmitte' }, liste, term)), h('details', {}, h('summary', {}, 'Eingaben im Voraus (eine je Zeile)'), vorrat), datei);
}
