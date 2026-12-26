import { liesTafel, schluessel, uebersetze, type Tafel } from './tafel'; import type { Vorlage } from '../ueben/ziehen';
/** Sprachen für „Wo stehe ich?“. Die Nummer steht in Codes und Berichten: nie ändern, neue hinten anhängen. Texte liegen in training/sprachen/<kürzel>/<ordner>.txt, siehe docs/SPRACHEN.md. */
export interface Sprache { nr: number; kurz: string; eigen: string; deutsch: string; rtl?: boolean }
export const SPRACHEN: Sprache[] = [
  { nr: 1, kurz: 'en', eigen: 'English', deutsch: 'Englisch' }, { nr: 2, kurz: 'tr', eigen: 'Türkçe', deutsch: 'Türkisch' }, { nr: 3, kurz: 'uk', eigen: 'Українська', deutsch: 'Ukrainisch' },
  { nr: 4, kurz: 'ar', eigen: 'العربية', deutsch: 'Arabisch', rtl: true }, { nr: 5, kurz: 'ru', eigen: 'Русский', deutsch: 'Russisch' }, { nr: 6, kurz: 'ro', eigen: 'Română', deutsch: 'Rumänisch' },
];
export const sprache = (nr: number) => SPRACHEN.find(s => s.nr === nr);
const DATEIEN = import.meta.glob('../../training/sprachen/*/*.txt', { query: '?raw', import: 'default' }) as Record<string, () => Promise<string>>, ort = (k: string, o: string) => `../../training/sprachen/${k}/${o}.txt`;
/** Nur Sprachen, für die dieses Fach übersetzt ist. In Deutsch ist die Sprache selbst der Gegenstand, dort gibt es keine Wahl. */
export const sprachenFuer = (fach: string) => SPRACHEN.filter(s => ort(s.kurz, fach) in DATEIEN);
const tafeln = new Map<string, Promise<Tafel>>(); const hole = (k: string, o: string) => { const w = ort(k, o); if (!tafeln.has(w)) tafeln.set(w, w in DATEIEN ? DATEIEN[w]().then(liesTafel) : Promise.resolve(new Map())); return tafeln.get(w)!; };
/** Dieselbe Vorlage in einer anderen Sprache, mit denselben Zahlen und derselben Reihenfolge. null: nicht vollständig übersetzt, dann bleibt es bei Deutsch. */
export async function inSprache(v: Vorlage, fach: string, nr: number): Promise<Vorlage | null> { const s = sprache(nr); return s ? uebersetze(v, await hole(s.kurz, fach)) : null; }
/** Texte der Oberfläche: Schlüssel ist der deutsche Text, was fehlt, bleibt deutsch. */
export async function oberflaeche(nr: number): Promise<(t: string) => string> { const s = sprache(nr); if (!s) return t => t; const T = await hole(s.kurz, 'oberflaeche'); return t => T.get(schluessel(t)) ?? t; }
