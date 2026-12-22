import { h } from '../dom'; import { setzeFormeln } from '../md'; import { oeffne, saubererCode, type Inhalt, type Tresor } from '../tresor';
/** Nummern der Blätter, zu denen es verschlüsselte Lösungen gibt. */
const DA = import.meta.glob<string>('../../loesungen/*.json', { query: '?url', import: 'default' });
/** „7-2.3“, „M7-3.1a“. Ein Übungsteil dahinter („7-2.3-1“) wird überlesen. */
export const liesBlatt = (s: string) => { const m = s.replace(/\s/g, '').replace(',', '.').match(/^([a-z]?)(j?\d+)-(\d+\.\d+)([ab]?)(?:-\d+)?$/i); return m ? `${m[1].toUpperCase().replace(/^I$/, '')}${m[2].toUpperCase()}-${m[3]}${m[4].toLowerCase()}` : null; };
export const gibtEs = (b: string) => `../../loesungen/${b}.json` in DA;
export const blaetterZu = (nr: string) => [nr, nr + 'a', nr + 'b'].filter(gibtEs);
const merke = { lies: (b: string): string[] => { try { return JSON.parse(sessionStorage.getItem('bw:codes:' + b) ?? '[]'); } catch { return []; } }, setze: (b: string, c: string[]) => { try { sessionStorage.setItem('bw:codes:' + b, JSON.stringify(c)); } catch { /* egal */ } } };
/** Der Inhalt ist echt: Beim Entschlüsseln fällt jede Veränderung auf. */
const ansicht = (o: Inhalt) => { const e = h('div', { class: 'blattlsg' }); e.innerHTML = o.html; return setzeFormeln(e); };
/** Nach dem Schließen des Tabs muss der Code neu eingegeben werden. */
export async function tresor(b: string): Promise<HTMLElement> {
  if (!crypto.subtle) throw new Error('Lösungen lassen sich nur über https oder localhost öffnen.');
  const t = await (await fetch(await DA[`../../loesungen/${b}.json`]())).json() as Tresor, offen = new Map<number, Inhalt>(), codes = merke.lies(b), wo = h('div'), info = h('p', { role: 'status', class: 'suchinfo' });
  const feld = h('input', { placeholder: 'XXXX-XXXX', 'aria-label': 'Code vom Lösungsblatt', autocomplete: 'off', autocapitalize: 'characters', spellcheck: 'false', maxlength: 12 }), knopf = h('button', { class: 'haupt' }, 'Öffnen');
  const male = () => wo.replaceChildren(...t.aufgaben.map(a => { const o = offen.get(a.n); return h('details', { class: 'tresor' + (o ? ' offen' : '') }, h('summary', {}, h('b', {}, `Aufgabe ${a.n}`), h('span', {}, o ? 'offen' : 'verschlossen')), ...(o ? [ansicht(o)] : [h('p', {}, 'Dafür brauchst du den Code dieser Aufgabe oder den Code fürs ganze Blatt.')])); }));
  const nimm = async (c: string) => { const r = await oeffne(t, c); r.forEach((v, k) => offen.set(k, v)); return [...r.keys()]; };
  for (const c of codes) await nimm(c); male();
  const form = h('form', { class: 'suche', onsubmit: async (e: Event) => {
    e.preventDefault(); const c = saubererCode(feld.value); if (c.length !== 8) { info.textContent = 'Ein Code hat 8 Zeichen, zum Beispiel K7XM-42R9.'; return; }
    knopf.disabled = true; info.textContent = 'Einen Moment …';
    try { const n = await nimm(c); if (!n.length) info.textContent = 'Dieser Code passt nicht zu diesem Blatt. Schau noch einmal genau hin.'; else { codes.push(c); merke.setze(b, [...new Set(codes)]); male(); wo.querySelectorAll('details').forEach((d, i) => { d.open = n.includes(t.aufgaben[i].n); }); info.textContent = n.length === t.aufgaben.length && n.length > 1 ? 'Das ganze Blatt ist offen.' : `Aufgabe ${n[0]} ist offen.`; feld.value = ''; } } finally { knopf.disabled = false; }
  } }, h('label', {}, 'Welcher Code steht auf dem Lösungsblatt?'), h('div', {}, feld, knopf), info);
  return h('section', {}, h('h2', {}, `${b} · ${t.titel}`), form, wo);
}
export async function loesungSeite(b: string): Promise<HTMLElement> {
  const nr = liesBlatt(b), da = nr ? blaetterZu(nr) : []; if (da.length) { const el = h('div', {}, h('h1', {}, 'Lösungen vergleichen')); for (const x of da) el.append(await tresor(x)); el.append(h('p', {}, h('a', { class: 'knopf haupt', href: '#/ueben/' + nr!.replace(/[ab]$/, '') }, 'Mehr üben'))); return el; }
  const i = h('input', { placeholder: 'z. B. 7-2.3', 'aria-label': 'Nummer vom Arbeitsblatt', autocomplete: 'off', value: b }), info = h('p', { class: 'suchinfo', role: 'status' }, b ? `Zu „${b}“ gibt es keine Lösungen.` : '');
  return h('div', {}, h('h1', {}, 'Lösungen vergleichen'), h('form', { class: 'suche', onsubmit: (e: Event) => { e.preventDefault(); const n = liesBlatt(i.value); if (n && blaetterZu(n).length) location.hash = '#/loesung/' + n; else info.textContent = `Zu „${i.value}“ gibt es keine Lösungen.`; } }, h('label', {}, 'Welche Nummer hat dein Blatt?'), h('div', {}, i, h('button', { class: 'haupt' }, 'Weiter')), info));
}
