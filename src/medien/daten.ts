/** Lädt die Auswahl aus dem Medienkatalog (public/medien, erzeugt von auswahl.py). Alles liegt auf der eigenen Seite, nichts davon fragt fremde Anbieter. */
import type { Listen, Muster } from './filter';
export interface Beitrag { c: string; a: 'artikel' | 'video' | 'ton' | 'lernspiel' | 'sammlung' | 'versuch'; t: string; q: string; u: string; d: string; l: string; th: string[]; w: string; r?: string; m?: number; b?: string; h?: string; n?: 1 }
export interface Feed { id: string; t: string; q: string; u: string; w: string; f: string[]; k: string; l: string }
export type Code = { a: 'b'; t?: string; q?: string; th?: string[]; /** überholt */ v?: 1; /** Code des Ersatzes */ e?: string } | { a: 's'; z: string; t: string } | { /** Erklärvideo, z = Lektion */ a: 'e'; z: string; t: string } | { a: 'm'; z: string; t: string; q: string; u: string } | { a: 'q'; t: string } | { /** Labor mit fertigem Aufbau, z: „schaltung/reihe“ */ a: 'l'; z: string; t: string };
/** Quelle eines Blatts. m: Medienart, t: Titel, q: Urheber, u: Adresse, p: feste Fassung, l: Lizenz, d: abgerufen, g: zuletzt mit dem Original verglichen, b: Blätter, o: Titel beim Anbieter, v: Notenvorlage, w: nicht mehr da */
export interface Quelle { m: 'text' | 'gesetz' | 'bild' | 'daten' | 'karte' | 'noten'; t: string; q: string; u: string; l: string; b: string[]; d?: string; g?: string; p?: string; o?: string; v?: string; w?: 1 }
export interface Allgemein extends Listen { stand: string; hosts: string[]; feeds: Feed[] }
export type Themen = Record<string, { t: string; e: string; m?: Muster }>;
const lager = new Map<string, Promise<unknown>>();
const hole = <T>(name: string): Promise<T> => { let p = lager.get(name); if (!p) { p = fetch(`medien/${name}.json`).then(a => { if (!a.ok) throw new Error('Die Medienliste ließ sich nicht laden.'); return a.json(); }); p.catch(() => lager.delete(name)); lager.set(name, p); } return p as Promise<T>; };
export const allgemein = () => hole<Allgemein>('allgemein'), beitraege = () => hole<Beitrag[]>('beitraege'), codes = () => hole<Record<string, Code>>('codes'), quellen = () => hole<Record<string, Quelle>>('quellen'), themen = (fach: string) => hole<Themen>('muster/' + fach);
/** Nur https und nur freigegebene Seiten. Alles andere wird kein Link, egal, woher die Adresse kommt. */
export function sichereAdresse(u: string | undefined, hosts: string[]): string | null {
  try { const x = new URL((u ?? '').trim().replace(/^http:/, 'https:')); return x.protocol === 'https:' && !x.username && !x.password && !x.port && hosts.includes(x.hostname) ? x.href : null; } catch { return null; }
}
/** Quellen der Blätter liegen auf vielen Seiten, deshalb ohne Hostliste. Nur https, ohne Anmeldedaten und ohne eigenen Port. */
/** zeno.org bietet kein https an. Dort stehen nur gemeinfreie Texte, und es bleibt bei einem Link: Die Website lädt nichts von dort. */
const OHNE_TLS = 'www.zeno.org';
export function quellAdresse(u: string | undefined): string | null { try { const x = new URL(u ?? ''); return (x.protocol === 'https:' || x.protocol === 'http:' && x.hostname === OHNE_TLS) && !x.username && !x.password && !x.port ? x.href : null; } catch { return null; } }
