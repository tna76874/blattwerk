/** Luanti: gemeinsam bauen. Hier stehen Knöpfe und Zustand, das Programm (src/luanti, public/luanti) lädt erst bei Bedarf. */
import { h } from '../../dom'; import type { Teil } from '../../netz/seite';
export function luantiTeil(): Teil {
  const el = h('div', {}, h('p', { class: 'leise' }, 'Einen Moment …')); let da = false;
  const lade = async () => { if (da) return; da = true; try { const { luantiSeite } = await import('../../luanti/seite'); el.replaceChildren(luantiSeite()); } catch (e) { da = false; el.replaceChildren(h('p', { class: 'meldung warn' }, 'Luanti ließ sich nicht laden. Lade die Seite neu.')); console.error(e); } };
  return { el, neu: () => { if (!da) queueMicrotask(() => { if (!el.hidden && !el.parentElement?.hidden) void lade(); }); } };
}
