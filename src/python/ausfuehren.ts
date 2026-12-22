import { PyFehler, type Anweisung, type Ausdruck } from './baum';

/** Dezimalzahl (float); ganze Zahlen sind normale JS-Zahlen. */
export class Dez { constructor(public v: number) { } }
export type Wert = number | Dez | string | boolean | null | Wert[] | undefined;
export type Befehl = (args: Wert[]) => Wert;
export type Schritt = { art: 'zeile'; zeile: number; vars: Map<string, Wert> } | { art: 'eingabe'; frage: string } | { art: 'welt' };
type Lauf<T> = Generator<Schritt, T, string | undefined>;

export const typ = (w: Wert) => w === null || w === undefined ? 'NoneType' : typeof w === 'boolean' ? 'bool' : typeof w === 'string' ? 'str' : w instanceof Dez ? 'float' : typeof w === 'number' ? 'int' : 'list';
const TYPDE: Record<string, string> = { int: 'eine ganze Zahl (int)', float: 'eine Dezimalzahl (float)', str: 'ein Text (str)', bool: 'ein Wahrheitswert (bool)', NoneType: 'nichts (None)', list: 'eine Liste (list)' };
export const zahl = (w: Wert): number => w instanceof Dez ? w.v : w === true ? 1 : w === false ? 0 : w as number;
const istZahl = (w: Wert) => typeof w === 'number' || w instanceof Dez || typeof w === 'boolean';

export function alsText(w: Wert, innen = false): string {
  if (w instanceof Dez) return Number.isInteger(w.v) && Math.abs(w.v) < 1e16 ? w.v.toFixed(1) : String(w.v);
  if (w === null || w === undefined) return 'None';
  if (typeof w === 'boolean') return w ? 'True' : 'False';
  if (typeof w === 'string') return innen ? (w.includes("'") ? `"${w}"` : `'${w}'`) : w;
  if (Array.isArray(w)) return '[' + w.map(x => alsText(x, true)).join(', ') + ']';
  return String(w);
}
const wahr = (w: Wert) => w instanceof Dez ? w.v !== 0 : Array.isArray(w) ? w.length > 0 : !!w;
const gleich = (a: Wert, b: Wert): boolean => istZahl(a) && istZahl(b) ? zahl(a) === zahl(b) : Array.isArray(a) && Array.isArray(b) ? a.length === b.length && a.every((x, i) => gleich(x, b[i])) : a === b;
const ABBRUCH = Symbol('break');
class Zurueck { constructor(public w: Wert) { } }

function formatiere(w: Wert, f: string): string {
  const m = f.match(/^(0?)(\d*)(?:\.(\d+))?([bdxf]?)$/);
  if (!f) return alsText(w);
  if (!m) throw new PyFehler('ValueError', `Das Format „${f}“ kenne ich nicht.`);
  if (m[4] && !istZahl(w)) throw new PyFehler('ValueError', `Das Format „${f}“ passt nur zu Zahlen.`);
  const s = m[4] === 'b' ? zahl(w).toString(2) : m[4] === 'x' ? zahl(w).toString(16) : m[3] ? zahl(w).toFixed(Number(m[3])) : alsText(w);
  return s.padStart(Number(m[2] || 0), m[1] ? '0' : ' ');
}

export interface Umwelt { befehle: Record<string, Befehl>; drucke: (t: string) => void; maxSchritte?: number }

export function* fuehreAus(prog: Anweisung[], u: Umwelt): Lauf<Map<string, Wert>> {
  const global = new Map<string, Wert>(), fn = new Map<string, Extract<Anweisung, { t: 'def' }>>();
  let zeile = 1, schritte = 0, tiefe = 0; const max = u.maxSchritte ?? 200000;
  const fehler = (art: string, t: string): never => { throw new PyFehler(art, t, zeile); };
  const ganz = (w: Wert, wofuer: string) => typeof w === 'number' ? w : fehler('TypeError', `${wofuer} braucht eine ganze Zahl, bekommen hat es ${TYPDE[typ(w)]}.`);

  const viel = (s: string, n: number) => s.length * n > 1e5 ? fehler('Zu groß', 'Dieser Text wäre zu lang.') : s.repeat(Math.max(0, n));
  function rechne(op: string, a: Wert, b: Wert): Wert {
    if (op === '+' && typeof a === 'string' && typeof b === 'string') return a + b;
    if (op === '+' && Array.isArray(a) && Array.isArray(b)) return [...a, ...b];
    if (op === '*' && typeof a === 'string' && typeof b === 'number') return viel(a, b);
    if (op === '*' && typeof b === 'string' && typeof a === 'number') return viel(b, a);
    if (!istZahl(a) || !istZahl(b)) return fehler('TypeError', `${TYPDE[typ(a)]} und ${TYPDE[typ(b)]} lassen sich nicht mit ${op} verbinden.` + ([typ(a), typ(b)].includes('str') ? ' Tipp: str(…) macht aus einer Zahl einen Text, int(…) aus einem Text eine Zahl.' : ''));
    const x = zahl(a), y = zahl(b), d = a instanceof Dez || b instanceof Dez;
    if (y === 0 && ['/', '//', '%'].includes(op)) return fehler('ZeroDivisionError', 'Durch 0 kann man nicht teilen.');
    const r = op === '+' ? x + y : op === '-' ? x - y : op === '*' ? x * y : op === '/' ? x / y : op === '//' ? Math.floor(x / y) : op === '%' ? x - y * Math.floor(x / y) : x ** y;
    if (!d && op !== '/' && !(op === '**' && y < 0) && !Number.isSafeInteger(r)) return fehler('Zu groß', 'Diese Zahl ist für die Werkstatt zu groß. Im Python-Notizbuch rechnet Python auch damit.');
    return d || op === '/' || (op === '**' && y < 0) ? new Dez(r) : r;
  }
  function vergleiche(op: string, a: Wert, b: Wert): boolean {
    if (op === '==') return gleich(a, b);
    if (op === '!=') return !gleich(a, b);
    if (op === 'in') return typeof b === 'string' && typeof a === 'string' ? b.includes(a) : Array.isArray(b) ? b.some(x => gleich(x, a)) : fehler('TypeError', '„in“ braucht rechts einen Text oder eine Liste.');
    if (!(istZahl(a) && istZahl(b)) && !(typeof a === 'string' && typeof b === 'string')) return fehler('TypeError', `${TYPDE[typ(a)]} und ${TYPDE[typ(b)]} kann man nicht mit ${op} vergleichen. Tipp: input() liefert immer einen Text, int(…) macht daraus eine Zahl.`);
    const [x, y] = typeof a === 'string' ? [a, b as string] : [zahl(a), zahl(b)];
    return op === '<' ? x < y : op === '>' ? x > y : op === '<=' ? x <= y : x >= y;
  }
  function eingebaut(n: string, a: Wert[]): Wert {
    const braucht = (k: number) => { if (a.length !== k) fehler('TypeError', `${n}() braucht ${k === 1 ? 'genau einen Wert' : k + ' Werte'} in der Klammer, bekommen hat es ${a.length}.`); };
    switch (n) {
      case 'print': u.drucke(a.map(x => alsText(x)).join(' ')); return null;
      case 'int': {
        braucht(1); const w = a[0];
        if (typeof w === 'string') return /^\s*[-+]?\d+\s*$/.test(w) ? parseInt(w, 10) : fehler('ValueError', `Aus dem Text '${w}' kann int() keine ganze Zahl machen.`);
        return istZahl(w) ? Math.trunc(zahl(w)) : fehler('TypeError', `int() kann ${TYPDE[typ(w)]} nicht umwandeln.`);
      }
      case 'float': { braucht(1); const w = a[0], v = typeof w === 'string' ? Number(w) : zahl(w); return Number.isNaN(v) || w === '' ? fehler('ValueError', `Aus '${alsText(w)}' kann float() keine Zahl machen.${String(w).includes(',') ? ' Tipp: Python schreibt Dezimalzahlen mit Punkt.' : ''}`) : new Dez(v); }
      case 'str': braucht(1); return alsText(a[0]);
      case 'bool': braucht(1); return wahr(a[0]);
      case 'len': braucht(1); return typeof a[0] === 'string' ? [...a[0]].length : Array.isArray(a[0]) ? a[0].length : fehler('TypeError', `len() zählt Zeichen eines Textes oder Einträge einer Liste, bekommen hat es ${TYPDE[typ(a[0])]}.`);
      case 'type': braucht(1); return `<class '${typ(a[0])}'>`;
      case 'abs': { braucht(1); const v = Math.abs(zahl(a[0])); return a[0] instanceof Dez ? new Dez(v) : v; }
      case 'round': { const f = 10 ** (a[1] === undefined ? 0 : zahl(a[1])), r = Math.round((zahl(a[0]) + Number.EPSILON) * f) / f; return a[1] === undefined ? r : new Dez(r); }
      case 'ord': braucht(1); return typeof a[0] === 'string' && [...a[0]].length === 1 ? a[0].codePointAt(0)! : fehler('TypeError', 'ord() braucht genau ein Zeichen, zum Beispiel ord(\'B\').');
      case 'chr': braucht(1); return String.fromCodePoint(ganz(a[0], 'chr()'));
      case 'format': return formatiere(a[0], alsText(a[1] ?? ''));
      case 'min': case 'max': { const l = (a.length === 1 && Array.isArray(a[0]) ? a[0] : a) as Wert[]; return l.reduce((x, y) => vergleiche(n === 'min' ? '<' : '>', y, x) ? y : x); }
      case 'range': {
        const [v, b, s] = a.length === 1 ? [0, ganz(a[0], 'range()'), 1] : [ganz(a[0], 'range()'), ganz(a[1], 'range()'), a[2] === undefined ? 1 : ganz(a[2], 'range()')], r: number[] = [];
        if (!s) fehler('ValueError', 'Die Schrittweite von range() darf nicht 0 sein.');
        if (Math.abs((b - v) / s) > max) fehler('ValueError', 'Diese Schleife hätte zu viele Durchläufe.');
        for (let x = v; s > 0 ? x < b : x > b; x += s) r.push(x); return r;
      }
      case 'random.randint': { braucht(2); const v = ganz(a[0], 'randint()'), b = ganz(a[1], 'randint()'); return v > b ? fehler('ValueError', 'randint(a, b): a darf nicht größer als b sein.') : v + Math.floor(Math.random() * (b - v + 1)); }
      case 'random.choice': { const l = typeof a[0] === 'string' ? [...a[0]] : a[0] as Wert[]; return l[Math.floor(Math.random() * l.length)]; }
    }
    const nah = [...Object.keys(u.befehle), ...EINGEBAUT, ...fn.keys()].find(k => k.toLowerCase() === n.toLowerCase() || k.split('.').pop() === n);
    return fehler('NameError', `Den Befehl „${n}()“ gibt es nicht.${nah ? ` Meinst du „${nah}()“?` : ''}`);
  }
  function methode(w: Wert, n: string, a: Wert[]): Wert {
    if (typeof w === 'string') switch (n) {
      case 'upper': return w.toUpperCase(); case 'lower': return w.toLowerCase(); case 'count': return w.split(alsText(a[0])).length - 1;
      case 'replace': return w.split(alsText(a[0])).join(alsText(a[1])); case 'isalpha': return /^\p{L}+$/u.test(w); case 'isdigit': return /^\d+$/.test(w); case 'strip': return w.trim();
      case 'index': case 'find': { const i = w.indexOf(alsText(a[0])); return i < 0 && n === 'index' ? fehler('ValueError', `'${alsText(a[0])}' kommt im Text nicht vor.`) : i; }
    }
    if (Array.isArray(w)) { if (n === 'append') { w.push(a[0]); return null; } if (n === 'count') return w.filter(x => gleich(x, a[0])).length; }
    return fehler('AttributeError', `${TYPDE[typ(w)]} hat keinen Befehl „.${n}()“.`);
  }
  function* wert(e: Ausdruck, v: Map<string, Wert>): Lauf<Wert> {
    switch (e.t) {
      case 'zahl': return e.dez ? new Dez(e.w) : e.w;
      case 'text': case 'wahr': return e.w;
      case 'fstring': { let s = ''; for (const t of e.teile) s += typeof t === 'string' ? t : formatiere(yield* wert(t.e, v), t.form); return s; }
      case 'name': {
        if (e.n === '___') return fehler('SyntaxError', 'Hier ist noch eine Lücke. Setze einen Wert ein.');
        if (v.has(e.n)) return v.get(e.n)!; if (global.has(e.n)) return global.get(e.n)!;
        if (fn.has(e.n) || e.n in u.befehle || EINGEBAUT.includes(e.n)) return fehler('TypeError', `„${e.n}“ ist ein Befehl. Es fehlen die Klammern: ${e.n}()`);
        const nah = [...v.keys(), ...global.keys()].find(k => k.toLowerCase() === e.n.toLowerCase());
        return fehler('NameError', `Die Variable „${e.n}“ gibt es noch nicht.${nah ? ` Meinst du „${nah}“? Python unterscheidet Groß- und Kleinschreibung.` : ' Ist sie ein Text? Dann fehlen Anführungszeichen.'}`);
      }
      case 'rechne': { const a = yield* wert(e.a, v); return rechne(e.op, a, yield* wert(e.b, v)); }
      case 'vergleich': { const a = yield* wert(e.a, v); return vergleiche(e.op, a, yield* wert(e.b, v)); }
      case 'logik': { const a = yield* wert(e.a, v); return (e.op === 'and') === wahr(a) ? yield* wert(e.b, v) : a; }
      case 'nicht': return !wahr(yield* wert(e.a, v));
      case 'minus': { const a = yield* wert(e.a, v); return istZahl(a) ? rechne('-', 0, a) : fehler('TypeError', `Vor ${TYPDE[typ(a)]} darf kein Minus stehen.`); }
      case 'liste': { const l: Wert[] = []; for (const x of e.e) l.push(yield* wert(x, v)); return l; }
      case 'index': {
        const a = yield* wert(e.a, v), i = ganz(yield* wert(e.i, v), 'Die Position in [ ]'), l = typeof a === 'string' ? [...a] : Array.isArray(a) ? a : fehler('TypeError', `${TYPDE[typ(a)]} hat keine Positionen.`), k = i < 0 ? l.length + i : i;
        return k >= 0 && k < l.length ? l[k] : fehler('IndexError', `Position ${i} gibt es nicht. Python zählt ab 0, die letzte Position ist ${l.length - 1}.`);
      }
      case 'methode': { const a = yield* wert(e.a, v), r: Wert[] = []; for (const x of e.args) r.push(yield* wert(x, v)); return methode(a, e.n, r); }
      case 'ruf': {
        const r: Wert[] = []; for (const x of e.args) r.push(yield* wert(x, v));
        const f = fn.get(e.fn);
        if (f) {
          if (f.p.length !== r.length) fehler('TypeError', `${e.fn}() braucht ${f.p.length} Werte, bekommen hat es ${r.length}.`);
          if (++tiefe > 200) fehler('RecursionError', 'Die Funktion ruft sich zu oft selbst auf.');
          const l = new Map(f.p.map((p, i) => [p, r[i]] as [string, Wert])), x = yield* folge(f.k, l), z = zeile; tiefe--; zeile = z; return x instanceof Zurueck ? x.w : null;
        }
        if (e.fn === 'input') { const t = yield { art: 'eingabe', frage: r.length ? alsText(r[0]) : '' }; return t ?? ''; }
        if (Object.hasOwn(u.befehle, e.fn)) { try { const w = u.befehle[e.fn](r); yield { art: 'welt' }; return w; } catch (x) { if (x instanceof PyFehler && !x.zeile) x.zeile = zeile; throw x; } }
        return eingebaut(e.fn, r);
      }
    }
  }
  function* folge(k: Anweisung[], v: Map<string, Wert>): Lauf<Zurueck | typeof ABBRUCH | null> {
    for (const a of k) {
      zeile = a.z;
      if (++schritte > max) fehler('Abbruch', 'Das Programm läuft schon sehr lange. Hast du eine Endlosschleife gebaut?');
      yield { art: 'zeile', zeile, vars: v };
      switch (a.t) {
        case 'setze': { const w = yield* wert(a.w, v); if (a.op && !v.has(a.n)) fehler('NameError', `Die Variable „${a.n}“ hat noch keinen Startwert.`); v.set(a.n, a.op ? rechne(a.op, v.get(a.n)!, w) : w); break; }
        case 'tue': yield* wert(a.e, v); break;
        case 'wenn': { const r = yield* folge(wahr(yield* wert(a.b, v)) ? a.k : a.s, v); if (r) return r; break; }
        case 'solange':
          while (wahr(yield* wert(a.b, v))) {
            const r = yield* folge(a.k, v); if (r === ABBRUCH) break; if (r) return r; zeile = a.z;
            if (++schritte > max) fehler('Abbruch', 'Das Programm läuft schon sehr lange. Hast du eine Endlosschleife gebaut?');
            yield { art: 'zeile', zeile, vars: v };
          } break;
        case 'fuer': {
          const l = yield* wert(a.in, v), e = typeof l === 'string' ? [...l] : Array.isArray(l) ? l : fehler('TypeError', `Eine for-Schleife kann nicht über ${TYPDE[typ(l)]} laufen. Meinst du range(…)?`);
          for (const [i, x] of e.entries()) { v.set(a.n, x); if (i) { zeile = a.z; yield { art: 'zeile', zeile, vars: v }; } const r = yield* folge(a.k, v); if (r === ABBRUCH) break; if (r) return r; } break;
        }
        case 'def': fn.set(a.n, a); break;
        case 'zurueck': return new Zurueck(a.w ? yield* wert(a.w, v) : null);
        case 'break': return ABBRUCH;
      }
    }
    return null;
  }
  try { yield* folge(prog, global); } catch (e) { if (e instanceof PyFehler && !e.zeile) e.zeile = zeile; throw e; }
  return global;
}
export const EINGEBAUT = ['print', 'input', 'int', 'float', 'str', 'bool', 'len', 'type', 'abs', 'round', 'ord', 'chr', 'format', 'min', 'max', 'range', 'random.randint', 'random.choice'];
