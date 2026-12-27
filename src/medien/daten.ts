/** Lädt die Auswahl aus dem Medienkatalog (public/medien, erzeugt von auswahl.py). Alles liegt auf der eigenen Seite, nichts davon fragt fremde Anbieter. */
import type { Listen, Muster } from './filter';
export interface Beitrag { c: string; a: 'artikel' | 'video' | 'ton' | 'lernspiel' | 'sammlung'; t: string; q: string; u: string; d: string; l: string; th: string[]; w: string; r?: string; m?: number; b?: string; h?: string; n?: 1 }
export interface Feed { id: string; t: string; q: string; u: string; w: string; f: string[]; k: string; l: string }
export type Code = { a: 'b'; t?: string; q?: string; th?: string[]; /** überholt */ v?: 1; /** Code des Ersatzes */ e?: string } | { a: 's'; z: string; t: string } | { a: 'm'; z: string; t: string; q: string; u: string };
export interface Allgemein extends Listen { stand: string; hosts: string[]; feeds: Feed[] }
export type Themen = Record<string, { t: string; e: string; m?: Muster }>;
const lager = new Map<string, Promise<unknown>>();
const hole = <T>(name: string): Promise<T> => { let p = lager.get(name); if (!p) { p = fetch(`medien/${name}.json`).then(a => { if (!a.ok) throw new Error('Die Medienliste ließ sich nicht laden.'); return a.json(); }); p.catch(() => lager.delete(name)); lager.set(name, p); } return p as Promise<T>; };
export const allgemein = () => hole<Allgemein>('allgemein'), beitraege = () => hole<Beitrag[]>('beitraege'), codes = () => hole<Record<string, Code>>('codes'), themen = (fach: string) => hole<Themen>('muster/' + fach);
/** Nur https und nur freigegebene Seiten. Alles andere wird kein Link, egal, woher die Adresse kommt. */
export function sichereAdresse(u: string | undefined, hosts: string[]): string | null {
  try { const x = new URL((u ?? '').trim().replace(/^http:/, 'https:')); return x.protocol === 'https:' && !x.username && !x.password && !x.port && hosts.includes(x.hostname) ? x.href : null; } catch { return null; }
}
