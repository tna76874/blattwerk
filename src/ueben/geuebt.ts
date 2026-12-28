/** Eine gelöste oder misslungene Übung, gleich wo auf der Website. Wer wissen will, ob jemand übt, hört hier zu (src/luanti/fleiss.ts). Ohne Zuhörer passiert nichts. */
import { h } from '../dom'; import type { Antwort } from '../uebungen/typen';
/** Woher die Übung kommt. n: Thema wie M7-3.2. Üben (u): v ist die Vorlage im Heft, s der Zufall, aus dem sie gezogen ist. Lektion (l): v ist die Nummer. Runde oder Duell (r): s ist die Kennung, v die Nummer. */
export interface Quelle { q: 'u' | 'l' | 'r'; n: string; v: number; s?: string }
/** ok gilt für den ersten Versuch. d: Sekunden bis dahin. m: So lange dauert es mindestens, die Aufgabe zu lesen. */
export interface Versuch extends Quelle { ok: boolean; a: Antwort; d: number; m: number }
const hoerer = new Set<(v: Versuch) => void>(), schauer = new Set<() => void>(); let vorrat: Versuch[] = [], text = '';
export function geuebt(v: Versuch) { if (hoerer.size) for (const f of [...hoerer]) f(v); else if (vorrat.push(v) > 100) vorrat.shift(); }
/** Was seit dem Öffnen der Seite geübt wurde, kommt gleich mit: Man darf auch erst üben und dann in die Gruppe gehen. */
export function hoereGeuebt(f: (v: Versuch) => void) { hoerer.add(f); const l = vorrat; vorrat = []; for (const v of l) f(v); return () => { hoerer.delete(f); }; }
/** Lesezeit in Sekunden, knapp gerechnet. */
export const lesezeit = (t: string) => Math.max(3, Math.min(15, Math.round(t.replace(/\s+/g, ' ').length / 25)));
/** Was über den Übungen steht, zum Beispiel „Noch 3 Aufgaben, dann geht Luanti weiter.“ */
export function sagStand(t: string) { if (t === text) return; text = t; for (const f of [...schauer]) f(); }
export function standzeile(): HTMLElement { const el = h('p', { class: 'meldung fleiss', role: 'status' }); let war = false; const male = () => { if (el.isConnected) war = true; else if (war) { schauer.delete(male); return; } el.textContent = text; el.hidden = !text; }; schauer.add(male); male(); return el; }
