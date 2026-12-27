/** Der Bauroboter-Editor im Spielfenster: dieselbe Umgebung wie auf der Programmierseite (Blöcke, Python, Struktogramm), nur ist die Bühne das Spiel.
 *  Er läuft in einem Rahmen, damit seine Tasten nicht im Spiel landen, und kennt weder Gruppe noch Namen: Alles geht über public/luanti/spiel.js. */
import '@fontsource/atkinson-hyperlegible/latin-400.css'; import '@fontsource/atkinson-hyperlegible/latin-700.css'; import '../stil.css'; import './editor.css';
import { h } from '../dom'; import { Umgebung } from '../umgebung/umgebung'; import { type Platz, BauWelt, bloeckeAus } from './bauwelt'; import { Schlange } from './schlange'; import type { Antwort, Robo } from './ordnung';

const wartet = new Map<number, (a: Antwort) => void>(); let nr = 0;
const an = (m: object) => parent.postMessage(m, location.origin), frag = (x: Robo) => new Promise<Antwort>(ja => { wartet.set(++nr, ja); an({ a: 'frag', nr, x }); });
const platz: Platz = { seite: 13, bloecke: new Map() }, team = h('span', {}, 'Bauroboter'), wer = h('small'), app = document.getElementById('app')!;
let u: Umgebung | null = null, offen = false, text = '', uhr = 0;
const s = new Schlange(frag, t => { u?.stopp(t); void lies(); });
/** Holt Platz und Programm. Das Programm gehört dem Team: Hat jemand anderes es geändert und ich nicht, gilt das neue. */
async function lies() {
  const a = await frag({ was: 'karte' }); if (!a.ok) { melde(a.t ?? ''); return; } if (s.leer) { platz.seite = Number(a.seite) || 13; platz.bloecke.clear(); for (const [k, c] of bloeckeAus(a.bloecke)) platz.bloecke.set(k, c); } zeige(a);
  if (!u) { text = String(a.text ?? ''); u = new Umgebung({ typ: 'programm', welt: 'bau' } as never, text, { hoehe: 400, aenderung: t => { clearTimeout(uhr); uhr = window.setTimeout(() => { text = t; void frag({ was: 'text', text: t }); }, 700); }, welt: () => { s.neu(); return new BauWelt(platz, z => s.schritt(z)); } }); app.append(u.el); }
}
function zeige(a: Antwort) { team.textContent = 'Roboter von ' + String(a.team ?? ''); const l = Array.isArray(a.andere) ? a.andere.map(String) : []; wer.textContent = l.length ? `Auch dabei: ${l.join(', ')}. Ihr schreibt am selben Programm.` : ''; if (u && !u.laeuft && typeof a.text === 'string' && a.text !== text && u.code() === text) { text = a.text; u.neuerCode(text); } }
const melde = (t: string) => { if (u) u.sage(t, 'schlecht'); else wer.textContent = t; };
const knopf = (t: string, f: () => void, k = '') => h('button', { type: 'button', class: k, onclick: f }, t);
const leeren = knopf('Platz leeren', () => { if (leeren.dataset.ja) { ruhig(); u?.zurueck(); s.weg(); platz.bloecke.clear(); void frag({ was: 'leeren' }).then(a => { if (!a.ok) melde(a.t ?? ''); void lies(); }); } else { leeren.dataset.ja = '1'; leeren.textContent = 'Wirklich alles weg?'; setTimeout(ruhig, 3000); } }), ruhig = () => { delete leeren.dataset.ja; leeren.textContent = 'Platz leeren'; };
app.append(h('div', { class: 'rkopf' }, h('h1', {}, team, wer), knopf('Hingehen', () => void frag({ was: 'hin' }).then(a => { if (!a.ok) melde(a.t ?? ''); })), leeren, knopf('Schließen', () => an({ a: 'zu' }))));
addEventListener('message', e => {
  if (e.source !== parent || e.origin !== location.origin) return; const m = e.data as { a?: string; nr?: number; w?: Antwort; an?: boolean };
  if (m.a === 'antwort' && typeof m.nr === 'number') { wartet.get(m.nr)?.(m.w ?? { ok: false }); wartet.delete(m.nr); } else if (m.a === 'offen') { offen = m.an === true; if (offen) void lies(); }
});
// Esc schließt wie bei jedem Fenster im Spiel, außer es schließt gerade ein Menü im Editor.
document.addEventListener('keydown', e => { if ((e.key === 'Escape' && !e.defaultPrevented && !document.querySelector('.blocklyDropDownDiv[style*="opacity: 1"],.blocklyWidgetDiv input')) || e.key === 'F9') { e.preventDefault(); an({ a: 'zu' }); } });
setInterval(() => { if (offen && u) void frag({ was: 'stand' }).then(a => { if (a.ok) zeige(a); }); }, 3000); an({ a: 'da' });
