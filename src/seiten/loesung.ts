import { kannstDuNoch } from '../medien/vorwissen'; import { h } from '../dom'; import { hatMaterial } from '../treff/anmeldung'; import { FAECHER, liesNummer } from '../faecher'; import { setzeFormeln } from '../md'; import { oeffne, saubererCode, type Inhalt, type Tresor } from '../tresor';
/** Nummern der Blätter, zu denen es verschlüsselte Lösungen gibt. */
const DA = import.meta.glob<string>('../../loesungen/*.json', { query: '?url', import: 'default' });
/** „7-2.3“, „M7-3.1a“. Ein Übungsteil dahinter („7-2.3-1“) wird überlesen. */
// Kürzel mit mehreren Buchstaben kommen aus der Fächerliste, damit ein neues Fach nicht vergessen wird.
const NUMMER = new RegExp(`^(${FAECHER.map(f => f.kuerzel).filter(k => k.length > 1).join('|')}|[a-z])?(j?\\d+)-(\\d+\\.\\d+)([ab]?)(?:-\\d+)?$`, 'i');
export const liesBlatt = (s: string) => { const m = s.replace(/\s/g, '').replace(/^blatt/i, '').replace(',', '.').match(NUMMER); return m ? `${(m[1] ?? '').toUpperCase().replace(/^I$/, '')}${m[2].toUpperCase()}-${m[3]}${m[4].toLowerCase()}` : null; };
/** Ältere Ausdrucke tragen nur „1.1a“. Dann kommen mehrere Blätter in Frage: eins je Fach und Klasse. */
export const kurzeNummer = (s: string) => s.replace(/\s/g, '').replace(/^blatt/i, '').replace(',', '.').match(/^\d+\.\d+[ab]?$/i)?.[0].toLowerCase() ?? null;
export const passende = (s: string) => { const k = kurzeNummer(s); return k ? Object.keys(DA).map(p => p.replace(/^.*\/|\.json$/g, '')).filter(b => [k, k + 'a', k + 'b'].includes(b.slice(b.indexOf('-') + 1))).sort((x, y) => x.localeCompare(y, 'de', { numeric: true })) : []; };
/** Wohin die Eingabe führt: die Nummer selbst, die kurze Nummer (dann wird gefragt) oder nirgendwohin. */
export const zielZu = (s: string) => { const n = liesBlatt(s); return n && blaetterZu(n).length ? n : passende(s).length ? kurzeNummer(s) : null; };
export const gibtEs = (b: string) => `../../loesungen/${b}.json` in DA;
export const blaetterZu = (nr: string) => [nr, nr + 'a', nr + 'b'].filter(gibtEs);
const merke = { lies: (b: string): string[] => { try { return JSON.parse(sessionStorage.getItem('bw:codes:' + b) ?? '[]'); } catch { return []; } }, setze: (b: string, c: string[]) => { try { sessionStorage.setItem('bw:codes:' + b, JSON.stringify(c)); } catch { /* egal */ } } };
/** Der Inhalt ist echt: Beim Entschlüsseln fällt jede Veränderung auf. */
const ansicht = (o: Inhalt) => { const e = h('div', { class: 'blattlsg' }); e.innerHTML = o.html; return setzeFormeln(e); };
/** Nach dem Schließen des Tabs muss der Code neu eingegeben werden. */
export async function tresor(b: string): Promise<HTMLElement> {
  if (!crypto.subtle) throw new Error('Lösungen lassen sich nur über https oder localhost öffnen.');
  const t = await (await fetch(await DA[`../../loesungen/${b}.json`]())).json() as Tresor, offen = new Map<number, Inhalt>(), gezeigt = new Map<number, string>(), lehrkraft = hatMaterial(), codes = merke.lies(b), wo = h('div'), info = h('p', { role: 'status', class: 'suchinfo' });
  const feld = h('input', { placeholder: 'XXXX-XXXX', 'aria-label': 'Lösungscode', autocomplete: 'off', autocapitalize: 'characters', spellcheck: 'false', maxlength: 12 }), knopf = h('button', { class: 'haupt' }, 'Öffnen');
  const codezettel = (c: string, wozu: string) => h('p', { class: 'codezettel' }, h('span', {}, wozu), h('b', {}, c));
  /** Für angemeldete Lehrkräfte: Der Code kommt vom Treffpunkt-Server, öffnet die Lösung hier und bleibt groß stehen, damit die Klasse ihn abschreiben kann. n = 0: das ganze Blatt. */
  const zeige = async (n: number, k: HTMLButtonElement) => {
    k.disabled = true; info.textContent = 'Einen Moment …';
    try { const C = await (await import('../treff/blaetter')).holeCodes(b), c = n ? C.aufgaben[n - 1] : C.alles, r = c ? await nimm(c) : []; if (!r.length) throw new Error('Der Code vom Server passt nicht zu dieser Lösung. Das Material dort ist wohl älter als die Website.'); gezeigt.set(n, c); info.textContent = n ? `Aufgabe ${n} ist offen.` : 'Das ganze Blatt ist offen.'; const auf = [...wo.querySelectorAll<HTMLDetailsElement>('details')].filter(d => d.open).map(d => Number(d.dataset.n)); male(); wo.querySelectorAll<HTMLDetailsElement>('details').forEach(d => { d.open = !n || auf.includes(Number(d.dataset.n)) || Number(d.dataset.n) === n; }); } catch (e) { info.textContent = (e as Error).message; k.disabled = false; }
  };
  const zeigeKnopf = (n: number, text: string) => { const k = h('button', { type: 'button', class: 'klein', 'aria-label': n ? `Aufgabe ${n}: ${text}` : text, onclick: () => void zeige(n, k) }, text); return k; };
  const male = () => wo.replaceChildren(...(lehrkraft ? [gezeigt.has(0) ? codezettel(gezeigt.get(0)!, `Code für das ganze Blatt ${b}`) : offen.size < t.aufgaben.length ? h('p', { class: 'leiste' }, zeigeKnopf(0, 'Alle Lösungen anzeigen')) : null] : []).filter(x => !!x), ...t.aufgaben.map(a => { const o = offen.get(a.n); if (!o && lehrkraft) return h('div', { class: 'tresor zu' }, h('b', {}, `Aufgabe ${a.n}`), zeigeKnopf(a.n, 'Lösung anzeigen')); return h('details', { 'data-n': a.n, class: 'tresor' + (o ? ' offen' : '') }, h('summary', {}, h('b', {}, `Aufgabe ${a.n}`), h('span', {}, o ? 'offen' : 'verschlossen')), ...(o ? [gezeigt.has(a.n) ? codezettel(gezeigt.get(a.n)!, `Code für ${b}, Aufgabe ${a.n}`) : null, ansicht(o)] : [h('p', {}, 'Dafür brauchst du den Code dieser Aufgabe oder den Code fürs ganze Blatt.')])); }));
  const nimm = async (c: string) => { const r = await oeffne(t, c); r.forEach((v, k) => offen.set(k, v)); return [...r.keys()]; };
  for (const c of codes) await nimm(c); male();
  const form = h('form', { class: 'suche', onsubmit: async (e: Event) => {
    e.preventDefault(); const c = saubererCode(feld.value); if (c.length !== 8) { info.textContent = 'Ein Code hat 8 Zeichen, zum Beispiel K7XM-42R9.'; return; }
    knopf.disabled = true; info.textContent = 'Einen Moment …';
    try { const n = await nimm(c); if (!n.length) info.textContent = 'Dieser Code passt nicht zu diesem Blatt. Schau noch einmal genau hin.'; else { codes.push(c); merke.setze(b, [...new Set(codes)]); male(); wo.querySelectorAll<HTMLDetailsElement>('details').forEach(d => { d.open = n.includes(Number(d.dataset.n)); }); info.textContent = n.length === t.aufgaben.length && n.length > 1 ? 'Das ganze Blatt ist offen.' : `Aufgabe ${n[0]} ist offen.`; feld.value = ''; } } finally { knopf.disabled = false; }
  } }, h('label', {}, 'Welchen Code hast du bekommen?'), h('div', {}, feld, knopf), info);
  return h('section', { class: 'f-' + (liesNummer(b)?.fach ?? '') }, h('h2', {}, `${b} · ${t.titel}`), form, wo);
}
export async function loesungSeite(b: string): Promise<HTMLElement> {
  const nr = liesBlatt(b), da = nr ? blaetterZu(nr) : []; if (da.length) { const el = h('div', {}, h('h1', {}, 'Lösungen vergleichen')); if (hatMaterial()) { const { nummerBlock, spaeter } = await import('../treff/regal'); el.append(spaeter(k => nummerBlock(k, nr!))); } for (const x of da) el.append(await tresor(x)); el.append(h('p', {}, h('a', { class: 'knopf haupt', href: '#/ueben/' + nr!.replace(/[ab]$/, '') }, 'Mehr üben'))); const noch = await kannstDuNoch(nr!.replace(/[ab]$/, '')); if (noch) { noch.classList.add('f-' + liesNummer(nr!)!.fach); el.append(noch); } return el; }
  const wahl = passende(b); if (wahl.length) return h('div', {}, h('h1', {}, 'Welches Blatt hast du?'), h('p', {}, `Blatt ${kurzeNummer(b)} gibt es in mehreren Fächern und Klassen. Oben auf deinem Blatt stehen Fach und Klasse.`), ...FAECHER.map(f => { const x = wahl.filter(n => liesNummer(n)?.fach === f.id); return x.length ? h('section', { class: 'f-' + f.id }, h('h2', {}, f.name), h('p', { class: 'knoepfe umbruch' }, ...x.map(n => { const k = liesNummer(n)!.klasse; return h('a', { class: 'knopf', href: '#/loesung/' + n }, `${/^J/.test(k) ? k : 'Klasse ' + k} · ${n}`); }))) : null; }));
  const i = h('input', { placeholder: 'z. B. M7-2.3a', 'aria-label': 'Nummer vom Arbeitsblatt', autocomplete: 'off', value: b }), info = h('p', { class: 'suchinfo', role: 'status' }, b ? `Zu „${b}“ gibt es keine Lösungen.` : '');
  return h('div', {}, h('h1', {}, 'Lösungen vergleichen'), h('form', { class: 'suche', onsubmit: (e: Event) => { e.preventDefault(); const n = zielZu(i.value); if (n) location.hash = '#/loesung/' + n; else info.textContent = `Zu „${i.value}“ gibt es keine Lösungen.`; } }, h('label', {}, 'Welche Nummer hat dein Blatt?'), h('div', {}, i, h('button', { class: 'haupt' }, 'Weiter')), info));
}
