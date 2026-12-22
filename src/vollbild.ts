import { h } from './dom';
/** Knopf „Vollbild“ für eine ganze Seite. Der Browser zeigt sein ganzes Dokument groß (nicht nur ein Element),
 *  damit Menüs, die Blockly an den Seitenrand hängt, sichtbar bleiben. Geht das nicht (iPhone), füllt die Seite wenigstens das Fenster. */
export function vollbildKnopf(seite: () => HTMLElement | null) {
  let an = false; const k = h('button', { type: 'button', class: 'vollknopf', 'aria-pressed': 'false', onclick: () => schalte(!an) }, 'Vollbild');
  const passe = () => { requestAnimationFrame(() => window.dispatchEvent(new Event('resize'))); };
  function schalte(neu: boolean, nurStil = false) {
    if (neu === an) return; an = neu; seite()?.classList.toggle('voll', an); document.documentElement.classList.toggle('hatvoll', an); k.textContent = an ? 'Vollbild beenden' : 'Vollbild'; k.setAttribute('aria-pressed', String(an));
    if (an) { document.addEventListener('fullscreenchange', wechsel); document.addEventListener('keydown', taste); window.addEventListener('hashchange', weg); void document.documentElement.requestFullscreen?.().then(passe).catch(() => 0); } else { document.removeEventListener('fullscreenchange', wechsel); document.removeEventListener('keydown', taste); window.removeEventListener('hashchange', weg); if (!nurStil && document.fullscreenElement) void document.exitFullscreen().then(passe).catch(() => 0); } passe();
  }
  const wechsel = () => { if (!document.fullscreenElement) schalte(false, true); }, weg = () => schalte(false), taste = (e: KeyboardEvent) => { if (e.key === 'Escape' && !e.defaultPrevented && !document.fullscreenElement) schalte(false); };
  return k;
}
