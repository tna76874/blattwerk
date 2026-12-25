import { h } from '../dom'; import { mdEl } from '../md'; import { de } from '../mathe/term'; import { alsZahl } from '../uebungen/pruefen';
export type Opt = Record<string, unknown>;
export const wahl = (t: string, l: string[], f: () => void, w = l[0]) => { const s = h('select', { onchange: f, 'aria-label': t }, ...l.map(x => h('option', { value: x }, x))); s.value = w; return { s, el: h('label', { class: 'regler' }, t + ' ', s) }; };
/** Schieberegler mit Komma-Anzeige. */
export const zug = (t: string, a: number, b: number, w: number, schritt: number, einheit: string, f: () => void) => { const z = h('output', {}), zeig = () => { z.textContent = de(Number(s.value)) + (einheit ? (einheit === '°' ? '' : ' ') + einheit : ''); s.style.setProperty('--p', `${(Number(s.value) - a) / (b - a) * 100}%`); }, s = h('input', { type: 'range', min: String(a), max: String(b), step: String(schritt), value: String(w), 'aria-label': t, oninput: () => { zeig(); f(); } }); zeig(); return { v: () => Number(s.value), setze: (x: number) => { s.value = String(x); zeig(); }, /** wie mit der Hand gezogen: rundet auf den Schritt und meldet die Änderung */ nimm: (x: number) => { const vor = s.value; s.value = String(x); if (s.value !== vor) s.dispatchEvent(new Event('input', { bubbles: true })); }, schritt, el: h('label', { class: 'zug' }, h('span', {}, t), s, z) }; };
/** Aufbau eines Labors: Vorspann, Bild, Steuerpult, alles Weitere. Aufeinanderfolgende Regler kommen zusammen auf ein Pult. */
export const kasten = (...k: (Node | string | null)[]) => {
  const l = k.filter(x => x !== null) as (Node | string)[], ist = (x: Node | string, w: string) => x instanceof HTMLElement && x.matches(w), regler = (x: Node | string) => ist(x, '.reihe-regler,.regler,.zug,.spieler'), i = l.findIndex(x => ist(x, '.koord,.svg') || ist(x, '.zweispaltig') && !!(x as HTMLElement).querySelector(':scope>.koord'));
  if (i > 0) { const j = l.findIndex(regler); if (j >= 0 && j < i) l.splice(j, 0, ...l.splice(i, 1)); }
  const aus: (Node | string)[] = []; let pult: HTMLElement | null = null; for (const x of l) { if (!regler(x)) { pult = null; aus.push(x); continue; } if (!pult) { pult = h('div', { class: 'pult' }); aus.push(pult); } pult.append(x); } return h('div', { class: 'labor' }, ...aus);
};
export const reihe = (...k: (Node | null)[]) => h('div', { class: 'reihe-regler' }, ...k);
export const werte = (...z: [string, string][]) => h('dl', { class: 'werte' }, ...z.map(([a, b]) => h('div', {}, h('dt', {}, a), h('dd', {}, b))));
const glatt = (x: string) => x.toLowerCase().replace(/[\s·]/g, '').replace(/[•]/g, '.').replace(/[—–−]/g, '-');
/** Ergebnisfeld: Der Wert steht nicht da, sondern wird selbst berechnet. Nach drei Versuchen kann man ihn ansehen. */
export type Ziel = { name: string; zeig: string; soll: number | string; einheit?: string; liste?: string[]; /** Formel oder Hinweis, erscheint nach dem ersten Fehlversuch */ tipp?: string };
export const rechne = (offen: boolean, ...z: Ziel[]) => offen ? werte(...z.map(x => [x.name, x.zeig] as [string, string])) : h('div', { class: 'werte rechne' }, ...z.map(x => {
  const f = x.liste ? h('select', { 'aria-label': x.name }, h('option', { value: '' }, 'wählen …'), ...x.liste.map(l => h('option', { value: l }, l))) : h('input', { 'aria-label': x.name, inputmode: typeof x.soll === 'number' ? 'decimal' : 'text', autocomplete: 'off', onkeydown: (e: Event) => { if ((e as KeyboardEvent).key === 'Enter') { e.preventDefault(); e.stopPropagation(); los(); } } }), info = h('small', { role: 'status' }); let n = 0;
  const fertig = (gut: boolean) => el.replaceChildren(h('b', {}, x.name), h('span', { class: gut ? 'stimmt' : '' }, (gut ? '✓ ' : '') + x.zeig)), los = () => {
    const w = f.value; if (!w.trim()) { info.textContent = 'Trage zuerst dein Ergebnis ein.'; return; }
    if (typeof x.soll === 'number' ? Math.abs(alsZahl(w) - x.soll) <= Math.max(Math.abs(x.soll) * .006, 1e-12) : glatt(w) === glatt(x.soll)) { fertig(true); return; }
    n++; info.textContent = x.liste ? 'Noch nicht. Überlege noch einmal.' : 'Noch nicht. Rechne noch einmal nach.'; if (n === 1 && x.tipp) el.append(h('small', { class: 'formeltipp' }, 'Tipp: ', mdEl(x.tipp, true))); if (n === 3) el.append(h('button', { type: 'button', onclick: () => fertig(false) }, 'Ergebnis zeigen'));
  }, el = h('div', {}, h('b', {}, x.name), h('span', { class: 'eingabe' }, f, x.einheit ?? '', h('button', { type: 'button', onclick: () => los() }, 'Prüfen')), info); return el;
}));
/** Zeichen für Zeichen selbst übersetzen. Falsche Felder werden markiert, danach gibt es Tipps. */
export const stueckweise = (z: { oben: string; soll: string }[], o: { breite?: number; fertig?: () => void } = {}) => {
  const f = z.map(x => /^[\s\p{P}]$/u.test(x.soll) && x.oben === x.soll ? null : h('input', { style: `width:${(o.breite ?? 1) + 1.6}em`, autocomplete: 'off', autocapitalize: 'off', spellcheck: 'false', 'aria-label': `Lösung für ${x.oben}` })), info = h('p', { role: 'status' }), ok = (i: number) => !f[i] || glatt(f[i]!.value) === glatt(z[i].soll);
  const tipp = h('button', { type: 'button', hidden: true, onclick: () => { const i = z.findIndex((_, k) => !ok(k)); if (i >= 0) { f[i]!.value = z[i].soll; f[i]!.className = 'gut'; f[i]!.focus(); } } }, 'Tipp: ein Zeichen'), pr = () => { let n = 0, leer = 0; f.forEach((x, i) => { if (!x) return; const l = !x.value.trim(); x.className = ok(i) ? 'gut' : l ? '' : 'falsch'; if (l) leer++; else if (!ok(i)) n++; }); const g = !n && !leer; info.className = 'meldung ' + (g ? 'gut' : n ? 'schlecht' : 'info'); info.textContent = g ? 'Alles richtig!' : n ? `${n} ${n === 1 ? 'Feld stimmt' : 'Felder stimmen'} noch nicht.` : `Bis hierher richtig. ${leer} ${leer === 1 ? 'Feld fehlt' : 'Felder fehlen'} noch.`; tipp.hidden = g; if (g) o.fertig?.(); };
  if (o.breite === undefined || o.breite === 1) f.forEach((x, i) => x?.addEventListener('input', () => { if (x.value.length >= z[i].soll.length) f.slice(i + 1).find(Boolean)?.focus(); }));
  return { el: h('div', {}, h('div', { class: 'stuecke' }, ...z.map((x, i) => h('label', {}, h('span', {}, x.oben === ' ' ? '␣' : x.oben), f[i] ?? h('i', {}, x.soll === ' ' ? '␣' : x.soll)))), h('div', { class: 'reihe-regler' }, h('button', { type: 'button', class: 'haupt', onclick: pr }, 'Prüfen'), tipp), info), wert: () => f.map((x, i) => x ? x.value : z[i].soll) };
};
export const klappe = (t: string, ...k: (Node | string)[]) => h('details', { class: 'nachsehen' }, h('summary', {}, t), ...k);

export const zufall = (a: number, b: number) => a + Math.floor(Math.random() * (b - a + 1));
export const eins = <T>(l: readonly T[]): T => l[zufall(0, l.length - 1)];
/** Herausforderung auf der Laborseite: etwas gezielt einstellen. ok() liefert true oder einen Hinweis. In Lektionen (ohne o.seite) erscheint sie nicht. */
export interface Auftrag { text: string; ok: () => true | string }
export const auftrag = (o: Opt, neu: () => Auftrag): HTMLElement | null => {
  if (!o.seite) return null;
  const text = h('div'), info = h('p', { role: 'status' }), stand = h('span', { class: 'zaehler' }); let a: Auftrag, n = 0, da = false;
  const zieh = () => { a = neu(); da = false; text.replaceChildren(mdEl(a.text)); info.className = ''; info.textContent = ''; weiter.classList.remove('haupt'); };
  const weiter = h('button', { type: 'button', onclick: () => zieh() }, 'Neue Aufgabe'), pr = h('button', { type: 'button', class: 'haupt', onclick: () => { const e = a.ok(); info.className = 'meldung ' + (e === true ? 'gut' : 'schlecht'); info.textContent = e === true ? 'Geschafft!' : e; if (e === true) { if (!da) { da = true; n++; } stand.textContent = `${n} geschafft`; weiter.classList.add('haupt'); } } }, 'Prüfen');
  zieh(); return h('section', { class: 'auftrag' }, h('h3', {}, 'Herausforderung'), text, reihe(pr, weiter, stand), info);
};
