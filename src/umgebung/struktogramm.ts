import type { Anweisung, Ausdruck } from '../python/baum';
import { ausdruck, schreibe } from '../python/schreiben';
import { lies } from '../python/lesen';
import { BEFEHL } from './befehle';
import { h } from '../dom';

type Ort = { liste: Anweisung[]; i: number };
const vgl: Record<string, string> = { '==': '=', '!=': '≠', '<=': '≤', '>=': '≥' };
const klar = (e: Ausdruck): string => {
  if (e.t === 'ruf') { const b = BEFEHL.get(e.fn); if (b && b.args.length === e.args.length) return b.auswahl && e.args[0].t === 'text' ? b.text.replace('%1', b.auswahl.find(x => x[1] === (e.args[0] as { w: string }).w)?.[0] ?? ausdruck(e.args[0])) : e.args.reduce<string>((s, a, i) => s.replace('%' + (i + 1), klar(a)), b.text); }
  if (e.t === 'vergleich' || e.t === 'rechne') { const kl = (x: Ausdruck) => x.t === 'rechne' && e.t === 'rechne' && !['+'].includes(e.op) ? `(${klar(x)})` : klar(x); return `${kl(e.a)} ${vgl[e.op] ?? e.op} ${kl(e.b)}`; }
  if (e.t === 'nicht') return `nicht (${klar(e.a)})`; if (e.t === 'logik') return `${klar(e.a)} ${e.op === 'and' ? 'und' : 'oder'} ${klar(e.b)}`; if (e.t === 'wahr') return e.w ? 'wahr' : 'falsch'; return ausdruck(e);
};
const zeile = (a: Anweisung) => schreibe([a]).text.split('\n')[0];
function satz(a: Anweisung): string {
  switch (a.t) {
    case 'pass': return '∅'; case 'setze': return a.op ? `${a.n} = ${a.n} ${a.op} ${klar(a.w)}` : a.w.t === 'ruf' && a.w.fn === 'input' ? `Eingabe: ${a.n}` : `${a.n} = ${klar(a.w)}`; case 'tue': return klar(a.e); case 'zurueck': return 'Rückgabe: ' + (a.w ? klar(a.w) : '–');
    case 'solange': return `Wiederhole solange ${klar(a.b)}`; case 'wenn': return klar(a.b) + '?'; case 'def': return `Funktion ${a.n}(${a.p.join(', ')})`;
    case 'fuer': { const r = a.in; if (r.t === 'ruf' && r.fn === 'range') { const [v, b, s] = r.args.length === 1 ? [null, r.args[0], null] : [r.args[0], r.args[1], r.args[2] ?? null], ende = b.t === 'zahl' ? String(b.w - 1) : `${ausdruck(b)} − 1`; return s ? `Zähle ${a.n} von ${ausdruck(v!)} bis vor ${ausdruck(b)}, Schritt ${ausdruck(s)}` : `Zähle ${a.n} von ${v ? klar(v) : 0} bis ${ende}`; } return `Für jedes ${a.n} in ${klar(r)}`; }
    default: return zeile(a);
  }
}
const NEU: [string, string, string][] = [['Anweisung', "print('Hallo')", 'anw'], ['Zählschleife', 'for i in range(4):\n    pass', 'mal'], ['Schleife mit Bedingung', 'while 1 < 2:\n    pass', 'solange'], ['Verzweigung', 'if 1 < 2:\n    pass\nelse:\n    pass', 'wennsonst']];

/** Nassi-Shneiderman-Diagramm; Klick wählt einen Baustein, Doppelklick oder Enter ändert seinen Text (als Python). */
export class Struktogramm {
  el = h('div', { class: 'strukto' }); private p: Anweisung[] = []; private wahl: string | null = null; private leiste = h('div', { class: 'strukto-leiste' }); private bild = h('div', { class: 'strukto-bild', tabindex: '0' });
  constructor(private o: { fest?: boolean; bausteine?: string[]; erste?: string; aenderung?: (p: Anweisung[]) => void }) { this.el.append(...(o.fest ? [] : [this.leiste]), this.bild); this.leiste_(); this.bild.addEventListener('keydown', e => { if (e.target !== this.bild || o.fest) return; if (e.key === 'Delete' || e.key === 'Backspace') { e.preventDefault(); this.tue('weg'); } if (e.key === 'Enter') { e.preventDefault(); this.bearbeite(); } }); }
  private leiste_() {
    const b = (t: string, f: () => void, titel = '') => h('button', { type: 'button', class: 'klein', title: titel, onclick: f }, t), er = this.o.bausteine;
    this.leiste.append(h('span', {}, 'Einfügen:'), ...NEU.filter(n => n[2] === 'anw' || !er || er.includes(n[2]) || (n[2] === 'mal' && er.includes('zaehle')) || (n[2] === 'wennsonst' && er.includes('wenn'))).map(n => b(n[0], () => this.neu(n[2] === 'anw' ? this.o.erste ?? n[1] : n[1]))), h('span', { class: 'luft' }), b('Ändern', () => this.bearbeite(), 'Text des gewählten Bausteins ändern'), b('▲', () => this.tue('hoch'), 'nach oben'), b('▼', () => this.tue('runter'), 'nach unten'), b('Löschen', () => this.tue('weg')));
  }
  zeige(p: Anweisung[]) { if (this.bild.querySelector('input')) return; this.p = structuredClone(p); this.male(); }
  private ort(pfad = this.wahl): Ort | null { if (!pfad) return null; let l = this.p, i = 0; const t = pfad.split('.'); for (let k = 0; k < t.length; k++) { i = Number(t[k]); if (k === t.length - 1) break; const a = l[i], z = t[++k]; if (!a) return null; l = z === 's' ? (a as { s: Anweisung[] }).s : (a as { k: Anweisung[] }).k; } return l?.[i] || !l?.length ? { liste: l, i } : null; }
  private melde() { this.male(); this.o.aenderung?.(structuredClone(this.p)); }
  private neu(code: string) {
    const n = lies(code)[0], o = this.ort(); if (!o || !this.p.length) { this.p.push(n); this.wahl = String(this.p.length - 1); }
    else if (o.liste[o.i]?.t === 'pass') o.liste[o.i] = n; else { o.liste.splice(o.i + 1, 0, n); this.wahl = this.wahl!.replace(/\d+$/, String(o.i + 1)); }
    this.melde();
  }
  private tue(w: 'weg' | 'hoch' | 'runter') {
    const o = this.ort(); if (!o || !o.liste.length) return; const { liste: l, i } = o;
    if (w === 'weg') { l.splice(i, 1); if (!l.length && l !== this.p) l.push({ t: 'pass', z: 0 }); this.wahl = l.length ? this.wahl!.replace(/\d+$/, String(Math.max(0, i - 1))) : null; } else { const j = i + (w === 'hoch' ? -1 : 1); if (j < 0 || j >= l.length) return;[l[i], l[j]] = [l[j], l[i]]; this.wahl = this.wahl!.replace(/\d+$/, String(j)); } this.melde();
  }
  private bearbeite() {
    const o = this.ort(), z = this.bild.querySelector<HTMLElement>('.gewaehlt > .kopf, .gewaehlt.zeile'); if (!o || !z || this.o.fest) return; const a = o.liste[o.i], alt = a.t === 'pass' ? '' : zeile(a), ein = h('input', { class: 'strukto-ein', value: alt, spellcheck: 'false', 'aria-label': 'Python-Zeile' }), hin = h('small', { class: 'fehler' }); let fertig = false;
    const los = () => {
      if (fertig) return; const t = ein.value.trim(); if (!t || t === alt) { fertig = true; return this.male(); }
      try { const zus = /^(for|while|if|def)\b/.test(t), n = lies(zus ? t.replace(/:?\s*$/, ':') + '\n    pass' : t)[0]; if ('k' in a && !('k' in n)) throw new Error('Hier muss die Schleife oder Bedingung stehen bleiben.'); if ('k' in a && 'k' in n) n.k = a.k; if (a.t === 'wenn' && n.t === 'wenn') n.s = a.s; fertig = true; ein.remove(); o.liste[o.i] = n; this.melde(); } catch (e) { hin.textContent = (e as Error).message; }
    };
    ein.addEventListener('keydown', e => { e.stopPropagation(); if (e.key === 'Enter') los(); if (e.key === 'Escape') { fertig = true; ein.remove(); this.male(); } }); ein.addEventListener('blur', los); z.replaceChildren(ein, hin); ein.focus(); ein.select();
  }
  private male() { this.bild.replaceChildren(this.p.length ? this.liste(this.p, '') : h('div', { class: 'zeile leer' }, this.o.fest ? '' : 'Noch leer: Füge oben einen Baustein ein.')); }
  private liste(l: Anweisung[], vor: string): HTMLElement { return h('div', { class: 'folge' }, ...l.map((a, i) => this.eine(a, vor + i))); }
  private eine(a: Anweisung, pfad: string): HTMLElement {
    let e: HTMLElement; const kopf = (...x: (Node | string)[]) => h('div', { class: 'kopf' }, ...x);
    if (a.t === 'wenn') { const svg = '<svg preserveAspectRatio="none" viewBox="0 0 100 100"><path d="M0 0L50 100L100 0" fill="none" stroke="currentColor" vector-effect="non-scaling-stroke"/></svg>', r = h('div', { class: 'raute' }); r.innerHTML = svg; e = h('div', { class: 'wenn' }, kopf(r, h('span', { class: 'bed' }, satz(a)), h('span', { class: 'ja' }, 'wahr'), h('span', { class: 'nein' }, 'falsch')), h('div', { class: 'zwei' }, this.liste(a.k, pfad + '.k.'), a.s.length ? this.liste(a.s, pfad + '.s.') : h('div', { class: 'folge' }, h('div', { class: 'zeile leer' }, '∅')))); }
    else if ('k' in a) e = h('div', { class: 'schleife ' + a.t }, kopf(satz(a)), h('div', { class: 'innen' }, this.liste(a.k, pfad + '.k.')));
    else e = h('div', { class: 'zeile' }, satz(a));
    if (a.id) e.dataset.id = a.id; e.dataset.z = String(a.z);
    if (!this.o.fest) { if (pfad === this.wahl) e.classList.add('gewaehlt'); e.addEventListener('click', x => { x.stopPropagation(); if ((x.target as HTMLElement).tagName === 'INPUT') return; if (this.wahl !== pfad) { this.wahl = pfad; this.bild.querySelectorAll('.gewaehlt').forEach(y => y.classList.remove('gewaehlt')); e.classList.add('gewaehlt'); } }); e.addEventListener('dblclick', x => { x.stopPropagation(); this.wahl = pfad; this.bearbeite(); }); }
    return e;
  }
  markiere(z: number | null) { this.bild.querySelectorAll('.laeuft').forEach(e => e.classList.remove('laeuft')); if (z) this.bild.querySelector(`[data-z="${z}"]`)?.classList.add('laeuft'); }
}
