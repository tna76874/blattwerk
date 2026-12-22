import type { Anweisung, Ausdruck } from './baum';

const RANG: Record<string, number> = { or: 1, and: 2, not: 3, v: 4, '+': 5, '-': 5, '*': 6, '/': 6, '//': 6, '%': 6, u: 7, '**': 8 };
const text = (s: string) => "'" + s.replace(/\\/g, '\\\\').replace(/'/g, "\\'").replace(/\n/g, '\\n') + "'";

export function ausdruck(e: Ausdruck, aussen = 0): string {
  const kl = (r: number, s: string) => r < aussen ? `(${s})` : s;
  switch (e.t) {
    case 'zahl': return e.dez && Number.isInteger(e.w) ? e.w.toFixed(1) : String(e.w);
    case 'text': return text(e.w);
    case 'fstring': return "f'" + e.teile.map(t => typeof t === 'string' ? text(t).slice(1, -1) : `{${ausdruck(t.e).replace(/'/g, '"')}${t.form ? ':' + t.form : ''}}`).join('') + "'";
    case 'wahr': return e.w === null ? 'None' : e.w ? 'True' : 'False';
    case 'name': return e.n;
    case 'rechne': { const r = RANG[e.op]; return kl(r, e.op === '**' ? `${ausdruck(e.a, r + 1)} ** ${ausdruck(e.b, 7)}` : `${ausdruck(e.a, r)} ${e.op} ${ausdruck(e.b, r + 1)}`); }
    case 'vergleich': return kl(4, `${ausdruck(e.a, 5)} ${e.op} ${ausdruck(e.b, 5)}`);
    case 'logik': { const r = RANG[e.op]; return kl(r, `${ausdruck(e.a, r)} ${e.op} ${ausdruck(e.b, r + 1)}`); }
    case 'nicht': return kl(3, `not ${ausdruck(e.a, 3)}`);
    case 'minus': return kl(7, `-${ausdruck(e.a, 7)}`);
    case 'ruf': return `${e.fn}(${e.args.map(a => ausdruck(a)).join(', ')})`;
    case 'methode': return `${ausdruck(e.a, 9)}.${e.n}(${e.args.map(a => ausdruck(a)).join(', ')})`;
    case 'liste': return `[${e.e.map(a => ausdruck(a)).join(', ')}]`;
    case 'index': return `${ausdruck(e.a, 9)}[${ausdruck(e.i)}]`;
  }
}

/** Programmtext und Zuordnung Zeile -> Block-ID. */
export function schreibe(p: Anweisung[]): { text: string; ids: Map<number, string> } {
  const z: string[] = [], ids = new Map<number, string>();
  const raus = (s: string, t: number, a?: Anweisung) => { z.push('    '.repeat(t) + s); if (a?.id) ids.set(z.length, a.id); };
  const folge = (k: Anweisung[], t: number) => k.length ? k.forEach(a => eine(a, t)) : raus('pass', t);
  function wenn(a: Extract<Anweisung, { t: 'wenn' }>, t: number, w: string) {
    raus(`${w} ${ausdruck(a.b)}:`, t, a); folge(a.k, t + 1);
    if (a.s.length === 1 && a.s[0].t === 'wenn') wenn(a.s[0], t, 'elif');
    else if (a.s.length) { raus('else:', t); folge(a.s, t + 1); }
  }
  function eine(a: Anweisung, t: number): void {
    switch (a.t) {
      case 'setze': return raus(`${a.n} ${a.op}= ${ausdruck(a.w)}`, t, a);
      case 'tue': return raus(ausdruck(a.e), t, a);
      case 'fuer': raus(`for ${a.n} in ${ausdruck(a.in)}:`, t, a); return folge(a.k, t + 1);
      case 'solange': raus(`while ${ausdruck(a.b)}:`, t, a); return folge(a.k, t + 1);
      case 'wenn': return wenn(a, t, 'if');
      case 'def': raus(`def ${a.n}(${a.p.join(', ')}):`, t, a); return folge(a.k, t + 1);
      case 'zurueck': return raus(a.w ? `return ${ausdruck(a.w)}` : 'return', t, a);
      case 'import': return raus(a.text, t, a);
      default: return raus(a.t, t, a);
    }
  }
  p.forEach(a => eine(a, 0));
  return { text: z.join('\n') + (z.length ? '\n' : ''), ids };
}
