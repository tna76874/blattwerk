import { speicher } from '../dom'; import { ausText } from '../los/bericht'; import { heute, lade, MODELLE, type Kern } from './kern';
/** Ein Netz über alle Fächer: Was in einem Fach auffällt, etwa das Lesen langer Aufgaben, hilft beim Einschätzen der anderen. Alles bleibt in diesem Browser. */
interface Lager { d?: string; n: number }
/** Speicherort eines Fachs: fürs Üben und für den Selbsttest (Stufe offen). Derselbe Aufbau wie in seiten/los.ts. */
export const ort = (fach: string, test: boolean) => 'los' + (fach === 'mathe' ? '' : '-' + fach) + (test ? '-test-0' : '');
/** Der Stand mit den meisten Antworten, aus Üben oder Selbsttest. */
export function gesichert(fach: string): { bytes: Uint8Array; n: number; test: boolean } | null {
  const da = [true, false].map(test => ({ test, l: speicher.lies<Lager>(ort(fach, test), { n: 0 }) })).filter(x => x.l.d && x.l.n > 0).sort((a, b) => b.l.n - a.l.n)[0]; if (!da) return null;
  try { return { bytes: ausText(da.l.d!), n: da.l.n, test: da.test }; } catch { return null; }
}
/** Bringt die Stände aller anderen Fächer ein. Vor neu() oder laden() aufrufen. */
export function verbinde(k: Kern, fach: string) { for (const f of MODELLE) if (f !== fach) { const g = gesichert(f); if (g) k.verbinde(f, g.bytes, heute()); } }
/** Lernstand eines Fachs, eingeschätzt mit allem, was über die anderen bekannt ist. */
export async function ueberblick(fach: string) { const g = gesichert(fach); if (!g) return null; const k = await lade(fach); if (!k) return null; verbinde(k, fach); return k.laden(g.bytes) ? { kern: k, stand: k.stand(heute()), test: g.test, n: g.n } : null; }
