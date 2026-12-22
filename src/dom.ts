type Kind = Node | string | null | undefined | false;
/** Kleiner Helfer: h('button', {class:'x', onclick}, 'Text'). Text wird nie als HTML gelesen. */
export function h<K extends keyof HTMLElementTagNameMap>(tag: K, a: Record<string, unknown> = {}, ...kinder: Kind[]): HTMLElementTagNameMap[K] {
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(a)) { if (v === false || v === undefined || v === null) continue; if (k.startsWith('on')) e.addEventListener(k.slice(2), v as EventListener); else if (k === 'value') (e as unknown as HTMLInputElement).value = String(v); else if (k === 'checked' || k === 'disabled') (e as unknown as Record<string, boolean>)[k] = !!v; else e.setAttribute(k, v === true ? '' : String(v)); }
  e.append(...kinder.filter(k => k || k === '') as (Node | string)[]); return e;
}
export const speicher = {
  lies<T>(k: string, sonst: T): T { try { const s = localStorage.getItem('iw:' + k); return s ? JSON.parse(s) as T : sonst; } catch { return sonst; } },
  setze(k: string, w: unknown) { try { localStorage.setItem('iw:' + k, JSON.stringify(w)); } catch { /* privat oder voll */ } }, weg(k: string) { try { localStorage.removeItem('iw:' + k); } catch { /* egal */ } },
};
export function lade(name: string, inhalt: string | Uint8Array<ArrayBuffer>, art = 'text/plain') { const u = URL.createObjectURL(new Blob([inhalt], { type: art + ';charset=utf-8' })), a = h('a', { href: u, download: name }); document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(u), 2000); }
export const dateiname = (s: string) => s.normalize('NFC').replace(/ä/g, 'ae').replace(/ö/g, 'oe').replace(/ü/g, 'ue').replace(/ß/g, 'ss').replace(/[^\w-]+/g, '_').replace(/^_|_$/g, '') || 'datei';
