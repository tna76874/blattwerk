import { h, lade } from '../dom'; import { type Ablage, alsText, BEISPIELE, groesse, type Inhalt, pfad } from './ablage';
/** Codezeilen, die eine Datei einlesen, passend zur Endung. */
export function leseCode(p: string): { code: string; modul?: string } {
  const n = JSON.stringify(p), e = p.split('.').pop()!.toLowerCase();
  return e === 'csv' ? { code: `with open(${n}) as datei:\n    for zeile in csv.DictReader(datei, delimiter=';'):\n        print(‹zeile›)`, modul: 'csv' } : e === 'json' ? { code: `with open(${n}) as datei:\n    ‹daten› = json.load(datei)\nprint(daten)`, modul: 'json' } : { code: `with open(${n}) as datei:\n    ‹text› = datei.read()\nprint(text)` };
}
const BILD: Record<string, string> = { png: 'image/png', jpg: 'image/jpeg', jpeg: 'image/jpeg', gif: 'image/gif', webp: 'image/webp' };
/** Fenster „Dateien“: zeigt die Ablage; einfuegen bringt Lesecode in die aktuelle Zelle. */
export function dateifenster(ab: Ablage, einfuegen: (b: { name: string; code: string; modul?: string }) => void) {
  const wahl = h('input', { type: 'file', multiple: true, hidden: true, onchange: () => { void nimm(wahl.files); wahl.value = ''; } }), liste = h('ul', { class: 'dateiliste' }), sicht = h('div', { class: 'dateisicht' }), hinweis = h('p', { role: 'status' });
  const kn = (t: string, f: () => void, titel = '') => h('button', { type: 'button', class: 'klein', onclick: f, ...(titel ? { title: titel, 'aria-label': titel } : {}) }, t); let offen = '';
  async function nimm(f: FileList | null | undefined) { if (!f?.length) return; const s: [string, Inhalt][] = []; for (const d of Array.from(f)) { const p = pfad(d.name); if (p) s.push([p, new Uint8Array(await d.arrayBuffer())]); } ab.uebernimm({ setze: s, weg: [] }); }
  function oeffne(p: string) {
    offen = p; const i = ab.dateien.get(p); if (!i) { sicht.replaceChildren(); return; } const t = alsText(i), art = BILD[p.split('.').pop()!.toLowerCase()];
    const kopf = (...k: (Node | null)[]) => h('div', { class: 'leiste' }, h('b', {}, p, h('small', {}, groesse(i.length))), ...k, kn('✕', () => { offen = ''; sicht.replaceChildren(); }, 'Datei schließen'));
    if (art) { const u = URL.createObjectURL(new Blob([i], { type: art })); sicht.replaceChildren(kopf(), h('img', { alt: p, src: u, onload: () => URL.revokeObjectURL(u) })); return; }
    if (t === null || t.length > 300_000) { sicht.replaceChildren(kopf(), h('p', {}, t === null ? 'Diese Datei enthält keinen Text.' : 'Diese Datei ist zu lang zum Anzeigen.')); return; }
    const feld = h('textarea', { rows: '9', value: t, spellcheck: false, 'aria-label': 'Inhalt von ' + p }) as HTMLTextAreaElement, sich = kn('Speichern', () => { ab.schreibe(p, feld.value); });
    sicht.replaceChildren(kopf(sich), feld);
  }
  function neu() { const n = prompt('Wie soll die Datei heißen?', 'text.txt'); if (n === null) return; const p = pfad(n); if (!p) { hinweis.textContent = 'Dieser Name geht nicht.'; return; } if (!ab.dateien.has(p)) ab.schreibe(p, ''); oeffne(p); (sicht.querySelector('textarea') as HTMLElement | null)?.focus(); }
  function zeig() {
    const alle = ab.liste().filter(p => !/(^|\/)\.git(\/|config$)/.test(p)); hinweis.textContent = ab.fehler || (alle.length ? '' : 'Noch keine Dateien. Zieh welche hierher oder nimm die Beispiele.');
    liste.replaceChildren(...alle.map(p => { const ordner = p.endsWith('/'), i = ab.dateien.get(p), tief = p.replace(/\/$/, '').split('/').length - 1, name = p.replace(/\/$/, '').split('/').pop()!, weg = kn('✕', () => { if (confirm(`„${p}“ löschen?`)) { if (offen === p || (ordner && offen.startsWith(p))) { offen = ''; sicht.replaceChildren(); } ab.loesche(p); } }, `${p} löschen`);
      return h('li', { style: `padding-left:${tief * .9}rem` }, ordner ? h('b', {}, name + '/') : h('button', { type: 'button', class: 'dateiname', title: `Ansehen und ändern (${groesse(i?.length ?? 0)})`, onclick: () => oeffne(p) }, name), ordner || alsText(i!) === null ? null : kn('Lesen', () => { const c = leseCode(p); einfuegen({ name: p, ...c }); }, `Code zum Lesen von ${p} einfügen`), ordner ? null : kn('↓', () => lade(name, i!, 'application/octet-stream'), `${p} herunterladen`), weg); }));
    if (offen && !ab.dateien.has(offen)) { offen = ''; sicht.replaceChildren(); } else if (offen) { const f = sicht.querySelector('textarea'), t = alsText(ab.dateien.get(offen)!); if (f && t !== null && document.activeElement !== f && f.value !== t) f.value = t; }
  }
  const el = h('aside', { class: 'bausteine dateien', hidden: true, 'aria-label': 'Dateien', ondragover: (e: DragEvent) => { e.preventDefault(); el.classList.add('drueber'); }, ondragleave: () => el.classList.remove('drueber'), ondrop: (e: DragEvent) => { e.preventDefault(); el.classList.remove('drueber'); void nimm(e.dataTransfer?.files); } },
    h('div', { class: 'leiste' }, h('b', {}, 'Dateien'), h('span', { class: 'luft' }), kn('Hochladen', () => wahl.click()), kn('Neu', neu, 'Neue Datei'), kn('Beispiele', () => { ab.uebernimm({ setze: BEISPIELE.filter(([p]) => !ab.dateien.has(p)).map(([p, t]) => [p, new TextEncoder().encode(t) as Inhalt]), weg: [] }); }, 'Beispieldateien dazulegen')), hinweis, liste, sicht, wahl) as HTMLElement;
  ab.hoere(zeig); zeig(); return { el, oeffne };
}
