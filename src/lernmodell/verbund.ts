import { speicher } from '../dom'; import { ausText } from '../los/bericht'; import { heute, lade, MODELLE, type Kern } from './kern';
/** Ein Netz über alle Fächer: Was in einem Fach auffällt, etwa das Lesen langer Aufgaben, hilft beim Einschätzen der anderen. Alles bleibt in diesem Browser. */
interface Lager { d?: string; n: number }
/** Speicherort eines Fachs: fürs Üben und für den Selbsttest (Stufe 0: offen). Derselbe Aufbau wie in seiten/los.ts. */
export const ort = (fach: string, test: boolean, stufe = 0) => 'los' + (fach === 'mathe' ? '' : '-' + fach) + (test ? '-test-' + stufe : '');
export const STUFEN = [0, 5, 6, 7, 8, 9, 10, 11, 12, 13];
export interface Gesichert { bytes: Uint8Array; n: number; test: boolean; stufe: number }
/** Alle Stände eines Fachs, der mit den meisten Antworten zuerst. */
export function staende(fach: string): Gesichert[] {
  return [{ test: false, stufe: 0 }, ...STUFEN.map(stufe => ({ test: true, stufe }))].map(x => ({ ...x, l: speicher.lies<Lager>(ort(fach, x.test, x.stufe), { n: 0 }) })).filter(x => x.l.d && x.l.n > 0).sort((a, b) => b.l.n - a.l.n).flatMap(({ l, ...x }) => { try { return [{ ...x, bytes: ausText(l.d!), n: l.n }]; } catch { return []; } });
}
/** Der Stand mit den meisten Antworten, aus Üben oder Selbsttest. */
export const gesichert = (fach: string): Gesichert | null => staende(fach)[0] ?? null;
/** Geladene Berichte aus früheren Tests, als Vorwissen für einen neuen. code: Text aus PDF oder QR-Code, siehe kodierung.ts */
export interface Vorwissen { fach: string; bericht: string; /** Kennung des alten Durchgangs */ id?: string; /** Minuten seit 1970 */ zeit?: number; n: number }
export const vorwissen = { alle: () => speicher.lies<Vorwissen[]>('vorwissen', []), setze: (v: Vorwissen[]) => v.length ? speicher.setze('vorwissen', v) : speicher.weg('vorwissen'),
  /** Je Durchgang nur einmal, der neuere gilt. */ dazu(x: Vorwissen) { const V = this.alle().filter(v => !(v.fach === x.fach && (v.id ? v.id === x.id : v.bericht === x.bericht))); this.setze([...V, x].slice(-8)); } };
/** Bringt geladene Berichte ein. Vor neu() oder laden() aufrufen. */
export function bringeEin(k: Kern, V: Vorwissen[]) { for (const v of V) try { k.verbinde(v.fach, ausText(v.bericht), heute()); } catch { /* beschädigt: ohne diesen Bericht */ } }
/** Bringt die Stände aller anderen Fächer ein. selbst: beim Üben auch den Selbsttest desselben Fachs, damit die Aufgaben von Anfang an passen. Vor neu() oder laden() aufrufen. */
export function verbinde(k: Kern, fach: string, selbst = false) {
  for (const f of MODELLE) if (f !== fach) { const g = gesichert(f); if (g) k.verbinde(f, g.bytes, heute()); }
  const eigen = selbst ? staende(fach).find(x => x.test) : undefined; if (eigen) k.verbinde(fach, eigen.bytes, heute());
}
/** Lernstand eines Fachs, eingeschätzt mit allem, was über die anderen bekannt ist. */
export async function ueberblick(fach: string) { const g = gesichert(fach); if (!g) return null; const k = await lade(fach); if (!k) return null; verbinde(k, fach, !g.test); return k.laden(g.bytes) ? { kern: k, stand: k.stand(heute()), test: g.test, stufe: g.stufe, n: g.n } : null; }
