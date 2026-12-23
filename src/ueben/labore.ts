import { load } from 'js-yaml'; import type { Vorlage } from './ziehen';
/**
 * Aufträge und Übungen zu den Laboren aus training/labore.yaml. Schreibweise: docs/UEBEN.md
 * probiere: [Auftrag, Erklärung zum Aufklappen]; aus: passende Hefte, z. B. mathe/7:3.2; aufgaben: eigene Vorlagen
 */
export interface Laborheft { probiere: [string, string][]; aus?: string[]; aufgaben: Vorlage[] }
export const liesLaborhefte = (roh: string) => load(roh) as Record<string, Laborheft>;
/** 'mathe/7:3.2' → Fach, Klasse, Nummer */
export const liesQuelle = (q: string) => { const m = q.match(/^(\w+)\/(\w+):([\d.]+)$/); if (!m) throw new Error(`Die Quelle „${q}“ ist nicht verständlich. Beispiel: mathe/7:3.2`); return { fach: m[1], klasse: m[2], nr: m[3] }; };
