/** Virtuelles Netzwerk der Gruppe. Das Programm dazu (src/netzwerk) lädt erst, wenn jemand den Reiter öffnet oder schon eingesteckt war. */
import { h, speicher } from '../../dom'; import type { Teil } from '../../netz/seite';
export function netzwerkTeil(): Teil {
  const el = h('div', {}, h('p', { class: 'leise' }, 'Lade das Netzwerk …')); let da = false;
  const lade = async () => { if (da) return; da = true; try { const { netzwerk } = await import('../../netzwerk/seite'); el.replaceChildren(netzwerk()); } catch (e) { da = false; el.replaceChildren(h('p', { class: 'meldung warn' }, 'Das Netzwerk ließ sich nicht laden. Lade die Seite neu.')); console.error(e); } };
  const eingesteckt = () => { const p = speicher.lies<{ geraete?: { id: string; art: string }[]; kabel?: { a: string; b: string }[] } | null>('netzwerk', null), d = p?.geraete?.find?.(g => g.art === 'dose'); return !!d && !!p!.kabel?.some?.(k => k.a === d.id || k.b === d.id); };
  return { el, neu: () => { if (!da) queueMicrotask(() => { if (!el.hidden || eingesteckt()) void lade(); }); } };
}
