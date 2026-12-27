import type { Strecke } from '../umgebung/welten';
export type Ansicht = 'bloecke' | 'text' | 'struktogramm';
interface Kern { typ: string; titel?: string; text?: string; punkte?: number; stufe?: 1 | 2 | 3; hilfe?: string[]; /** Auftrag, der zuerst auf Papier erledigt wird */ papier?: string; /** Aufgabe auf dem Arbeitsblatt */ blatt?: string; salz?: string; pruef?: string[][]; geheim?: string[] }
export interface Programm extends Kern { typ: 'programm'; welt: 'turtle' | 'gitter' | 'konsole' | 'bau'; start?: string; loesung?: string; ansicht?: Ansicht[]; bausteine?: string[]; karten?: string[]; feld?: [number, number]; startpunkt?: number[]; eingaben?: string[][]; muss?: string[]; verboten?: string[]; max?: number; frei?: boolean; zielbild?: Strecke[] }
export interface AusgabeFrage extends Kern { typ: 'ausgabe'; code: string; ansicht?: Ansicht; loesung?: string }
export interface Auswahl extends Kern { typ: 'auswahl'; optionen: string[]; richtig?: number | number[]; erklaerung?: string }
export interface WahrFalsch extends Kern { typ: 'wahrfalsch'; aussagen: { a: string; w?: boolean; b?: string }[] }
export interface Luecken extends Kern { typ: 'luecken'; inhalt: string; woerter?: string[] }
export interface Eingabe extends Kern { typ: 'eingabe'; loesung?: string | number | (string | number)[]; einheit?: string; gross?: boolean; toleranz?: number }
export interface Zuordnen extends Kern { typ: 'zuordnen'; paare: [string, string][]; rechts?: string[] }
export interface Reihenfolge extends Kern { typ: 'reihenfolge'; zeilen: string[]; gemischt?: boolean }
export interface Offen extends Kern { typ: 'offen'; muster?: string; zeilen?: number }
export interface Labor extends Kern { typ: 'labor'; name: string;[k: string]: unknown }
/** Rechenaufgabe mit wechselnden Zahlen. Im Katalog stehen nur fertige Texte und Prüfwerte (varianten). */
export interface Rechenfeld { name?: string; loesung?: string | number; einheit?: string; toleranz?: number }
export interface Rechnen extends Kern { typ: 'rechnen'; zahlen?: Record<string, string | number | number[]>; dazu?: Record<string, string>; wenn?: string; loesung?: string | number; einheit?: string; toleranz?: number; felder?: Rechenfeld[]; varianten?: { t: string; p?: string[][] }[] }
/** Punkte im Koordinatensystem setzen; gerade: zwei beliebige Punkte auf y = m·x + c. */
export interface Punkte extends Kern { typ: 'punkte'; x: [number, number]; y: [number, number]; raster?: number; schritt?: [number, number]; xname?: string; yname?: string; graphen?: string[]; fest?: [number, number, string?][]; anzahl?: number; verbinde?: boolean; art?: 'gerade' | 'punkte'; gerade?: [number, number]; loesung?: [number, number][] }
export type Uebung = Rechnen | Punkte | Programm | AusgabeFrage | Auswahl | WahrFalsch | Luecken | Eingabe | Zuordnen | Reihenfolge | Offen | Labor;
export type Antwort = string | number[] | string[] | (boolean | null)[] | null;
export interface Kopf { titel: string; klasse?: number | string; nr?: string; einheit?: string; ziele?: string[]; kompetenzen?: string[]; modus?: 'uebung' | 'test'; minuten?: number; schluessel?: string }
export type Teil = { art: 'md'; text: string } | { art: 'uebung'; nr: number; u: Uebung };
export interface Lektion { kopf: Kopf; teile: Teil[] }
export interface Ergebnis { punkte: number; max: number; ok: boolean; meldung: string; einzeln?: boolean[]; gruende?: string[]; offen?: boolean }
