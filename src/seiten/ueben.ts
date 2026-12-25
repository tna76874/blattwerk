import { h, speicher } from '../dom'; import { mdEl } from '../md'; import { zeigeLektion } from '../uebungen/anzeige'; import { FAECHER, fach, liesNummer, nummer } from '../faecher'; import { liesHeft, mische, type Heft, type Vorlage } from '../ueben/ziehen'; import { zieheSicher } from '../ueben/pruefer'; import { robo } from '../bilder'; import type { Eintrag } from '../main';
const HEFTE = import.meta.glob<string>('../../training/*/*.yaml', { query: '?raw', import: 'default' });
const STUFEN = [[1, 'Einstieg'], [2, 'Training'], [3, 'Knobelei']] as const;
const pfad = (f: string, k: string) => `../../training/${f}/${k}.yaml`;
export const heft = async (f: string, k: string): Promise<Heft> => { const l = HEFTE[pfad(f, k)]; return l ? liesHeft(await l()) : {}; };
export const klassenMitHeft = () => Object.keys(HEFTE).filter(p => !/\/diagnose\b/.test(p)).map(p => p.match(/training\/([^/]+)\/([^/]+)\.yaml$/)!.slice(1) as [string, string]);
const sterne = (s: number) => h('span', { class: 'sterne', 'aria-hidden': 'true' }, '★'.repeat(s), h('i', {}, '★'.repeat(3 - s)));

/** Übungsrunde: immer eine Aufgabe, immer neue Zahlen, Lösung jederzeit. */
export function runde(vorlagen: Vorlage[], schl: string): HTMLElement {
  const stand = speicher.lies<Record<string, number>>('ueb:' + schl, {}), da = STUFEN.filter(([s]) => vorlagen.some(v => v.s === s)); let s = speicher.lies<number>('uebstufe:' + schl, 1), serie = 0, daneben = 0, stapel: Vorlage[] = [], letzte: Vorlage | null = null;
  if (!da.some(x => x[0] === s)) s = da[0][0];
  const wo = h('div', { class: 'uebkarte' }), hinweis = h('div', { role: 'status' }), reihe = h('p', { class: 'serie' });
  const kn = da.map(([n, t]) => h('button', { type: 'button', class: 'reiter', onclick: () => { stufe(n); } }, sterne(n), ' ' + t, h('small', {})));
  const male = () => { kn.forEach((b, i) => { const n = da[i][0]; b.setAttribute('aria-pressed', String(n === s)); b.querySelector('small')!.textContent = stand[n] ? `${stand[n]} geschafft` : ''; }); reihe.replaceChildren(...[0, 1, 2].map(i => h('i', { class: i < serie ? 'an' : '' })), serie ? `${serie} richtig in Folge` : 'Schaffst du drei in Folge?'); };
  const stufe = (n: number) => { s = n; serie = daneben = 0; stapel = []; speicher.setze('uebstufe:' + schl, s); neu(); };
  const biete = (n: number, satz: string) => { const x = da.find(y => y[0] === n); if (x) hinweis.replaceChildren(h('div', { class: 'meldung gut angebot' }, h('span', {}, satz), h('button', { type: 'button', onclick: () => stufe(n) }, sterne(n), ' ' + x[1]))); };
  function neu() {
    if (!stapel.length) { stapel = mische(vorlagen.filter(v => v.s === s), Math.random); if (stapel.length > 1 && stapel[stapel.length - 1] === letzte) stapel.reverse(); }
    const g = zieheSicher(letzte = stapel.pop()!); let gewertet = false; hinweis.replaceChildren(); male();
    const werte = (ok: boolean) => { if (gewertet) return; gewertet = true; if (ok) { stand[s] = (stand[s] ?? 0) + 1; speicher.setze('ueb:' + schl, stand); serie++; daneben = 0; if (serie >= 3) biete(s + 1, serie === 3 ? 'Drei in Folge! Trau dich an die nächste Stufe.' : 'Das sitzt. Die nächste Stufe wartet.'); } else { serie = 0; if (++daneben >= 2) biete(s - 1, 'Ganz schön knifflig? Übe erst noch eine Stufe leichter.'); } male(); };
    const z = zeigeLektion({ kopf: { titel: '' }, teile: [{ art: 'uebung', nr: 0, u: g.u }] }, { schluessel: 'ueb', vorschau: true, sofort: true, nur: [0], weg: g.weg ? () => mdEl(g.weg!) : undefined, geloest: () => werte(false), stand: (_n, _a, e) => { if (!e) return; if (e.ok) { werte(true); weiter.classList.add('haupt'); } else werte(false); } });
    const weiter = h('button', { type: 'button', class: 'weiter', onclick: () => { neu(); wo.scrollIntoView({ behavior: 'smooth', block: 'nearest' }); } }, 'Nächste Aufgabe →'); wo.replaceChildren(z.el, h('div', { class: 'leiste' }, weiter));
  }
  neu(); return h('div', { class: 'ueben' }, h('div', { class: 'reiterleiste', role: 'group', 'aria-label': 'Schwierigkeit' }, ...kn), reihe, wo, hinweis);
}
/** #/ueben, #/ueben/M7-3.2, #/ueben/mathe-7 (bunt gemischt) */
export async function uebenSeite(b: string, liste: Eintrag[]): Promise<HTMLElement> {
  const o = liesNummer(b.replace(/([ab])$/i, '')), l = o && liste.find(x => x.fach === o.fach && x.klasse === o.klasse && x.nr === o.nr), g = b.match(/^([a-z]+)-(\w+)$/), nr = o && nummer({ ...o, teil: undefined });
  if (l && nr) { const v = (await heft(l.fach, l.klasse))[l.nr]; if (!v) throw new Error(`Zu ${nr} gibt es noch keine Zusatzaufgaben.`); return h('div', { class: 'f-' + l.fach }, h('div', { class: 'lektionskopf' }, h('a', { class: 'zurueck', href: '#/' + nr }, '← ' + nr), h('h1', {}, 'Mehr üben: ' + l.kopf.titel)), runde(v, nr), h('p', {}, h('a', { href: `#/ueben/${l.fach}-${l.klasse}` }, 'Lieber bunt gemischt aus allen Themen'))); }
  if (g && HEFTE[pfad(g[1], g[2])]) return h('div', { class: 'f-' + g[1] }, h('div', { class: 'lektionskopf' }, h('a', { class: 'zurueck', href: '#/ueben' }, '← Mehr üben'), h('h1', {}, `Bunt gemischt: ${fach(g[1])!.name} ${/^\d/.test(g[2]) ? 'Klasse ' : ''}${g[2]}`)), runde(Object.values(await heft(g[1], g[2])).flat(), b));
  const i = h('input', { placeholder: 'z. B. M7-2.3', 'aria-label': 'Nummer vom Arbeitsblatt', autocomplete: 'off', enterkeyhint: 'go' }), info = h('p', { class: 'suchinfo', role: 'status' }, b ? `Zu „${b}“ gibt es keine Zusatzaufgaben.` : '');
  const teile = await Promise.all(klassenMitHeft().sort((a, c) => FAECHER.findIndex(f => f.id === a[0]) - FAECHER.findIndex(f => f.id === c[0]) || a[1].localeCompare(c[1], 'de', { numeric: true })).map(async ([f, k]) => { const da = await heft(f, k); return h('details', { class: 'f-' + f + ' uebheft' }, h('summary', {}, h('b', {}, `${fach(f)!.name} ${/^\d/.test(k) ? 'Klasse ' : ''}${k}`)), h('div', { class: 'kacheln klein' }, h('a', { class: 'kachel', href: `#/ueben/${f}-${k}` }, h('b', {}, 'Bunt gemischt'), h('small', {}, 'Alle Themen durcheinander')), ...liste.filter(x => x.fach === f && x.klasse === k && da[x.nr]).map(x => h('a', { class: 'kachel', href: '#/ueben/' + nummer(x) }, h('span', { class: 'nummer' }, nummer(x)), h('b', {}, x.kopf.titel))))); }));
  return h('div', {}, h('section', { class: 'held klein' }, h('div', {}, h('h1', {}, 'Blatt fertig? Mehr üben!'), h('p', {}, 'Hier gibt es immer neue Aufgaben. Du bestimmst, wie schwer sie sind.'), h('form', { class: 'suche', onsubmit: (e: Event) => { e.preventDefault(); const n = liesNummer(i.value.trim().replace(/([ab])$/i, '')); if (n) location.hash = '#/ueben/' + nummer({ ...n, teil: undefined }); else info.textContent = 'Tippe die Nummer von deinem Blatt ein, zum Beispiel 7-2.3.'; } }, h('label', {}, 'Welche Nummer steht auf deinem Blatt?'), h('div', {}, i, h('button', { class: 'haupt' }, 'Los')), info)), robo('froh')), ...teile);
}
