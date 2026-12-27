/** Hält den Dienst für die Gruppe dieses Tabs am Laufen. Er läuft auch, wenn man selbst nicht spielt: Dann hebt dieser Browser den Spielstand mit auf. */
import type { Gruppe } from '../treff/gruppe/gruppe'; import { neueKennung } from '../treff/gruppe/schluessel'; import { uhr } from './anschluss'; import { Dienst, type Fenster } from './dienst'; import { Kurzweltlager, Weltlager } from './lager';
let da: Dienst | null = null; const hoerer = new Set<() => void>();
export function starte(g: Gruppe): Dienst {
  if (da?.g === g) { da.pruefeRegel(); return da; } da?.zu(); da = new Dienst(g, { uhr, lager: async (gr, w) => { try { return await Weltlager.oeffne(gr, w); } catch (e) { console.warn('Luanti:', e); return new Kurzweltlager(); } } }); da.geregt = () => { for (const f of [...hoerer]) f(); }; return da;
}
export function beende() { da?.zu(); da = null; }
export const dienst = () => da;
export function hoere(f: () => void) { hoerer.add(f); return () => { hoerer.delete(f); }; }
const warne = (e: BeforeUnloadEvent) => { if (da?.spielt) e.preventDefault(); }; if (typeof window !== 'undefined') { window.addEventListener('beforeunload', warne); window.addEventListener('pagehide', () => { void da?.welt?.gibAuf(); }); }
/** Öffnet das Spiel in einem neuen Tab. Muss direkt aus einem Klick kommen, sonst blockiert der Browser das Fenster. */
export function oeffneSpiel(d: Dienst) {
  const n = 'luanti-' + neueKennung(), k = new BroadcastChannel(n); if (!window.open(new URL('luanti/#' + n, document.baseURI), '_blank')) { k.close(); throw new Error('Der Browser hat das neue Fenster blockiert. Erlaube Pop-ups für diese Seite.'); }
  let los = () => { /* gleich */ }; void navigator.locks?.request(n, () => new Promise<void>(ja => { los = ja; })); // Mit Sperre friert der Browser diesen Tab im Hintergrund nicht ein.
  const f: Fenster = { an: m => { try { k.postMessage(m); } catch { /* schon zu */ } }, hoere: g => { k.onmessage = (e: MessageEvent<unknown>) => { if (e.data && typeof e.data === 'object') g(e.data as Record<string, unknown>); }; }, zu: () => { los(); setTimeout(() => k.close(), 500); } }; d.spiele(f);
}
