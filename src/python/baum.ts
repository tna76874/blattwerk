/** Syntaxbaum der Python-Teilmenge, die Blöcke und Text gemeinsam verstehen. */
export type Ausdruck =
  | { t: 'zahl'; w: number; dez: boolean }
  | { t: 'text'; w: string }
  | { t: 'fstring'; teile: (string | { e: Ausdruck; form: string })[] }
  | { t: 'wahr'; w: boolean | null }
  | { t: 'name'; n: string }
  | { t: 'rechne'; op: string; a: Ausdruck; b: Ausdruck }
  | { t: 'vergleich'; op: string; a: Ausdruck; b: Ausdruck }
  | { t: 'logik'; op: 'and' | 'or'; a: Ausdruck; b: Ausdruck }
  | { t: 'nicht'; a: Ausdruck }
  | { t: 'minus'; a: Ausdruck }
  | { t: 'ruf'; fn: string; args: Ausdruck[] }
  | { t: 'methode'; a: Ausdruck; n: string; args: Ausdruck[] }
  | { t: 'liste'; e: Ausdruck[] }
  | { t: 'index'; a: Ausdruck; i: Ausdruck };

interface Basis { z: number; id?: string }
export type Anweisung = Basis & (
  | { t: 'setze'; n: string; op: string; w: Ausdruck }
  | { t: 'tue'; e: Ausdruck }
  | { t: 'fuer'; n: string; in: Ausdruck; k: Anweisung[] }
  | { t: 'solange'; b: Ausdruck; k: Anweisung[] }
  | { t: 'wenn'; b: Ausdruck; k: Anweisung[]; s: Anweisung[] }
  | { t: 'def'; n: string; p: string[]; k: Anweisung[] }
  | { t: 'zurueck'; w: Ausdruck | null }
  | { t: 'break' } | { t: 'pass' } | { t: 'import'; text: string }
);

export class PyFehler extends Error {
  constructor(public art: string, text: string, public zeile = 0) { super(text); }
}
