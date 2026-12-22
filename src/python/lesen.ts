import { PyFehler, type Anweisung, type Ausdruck } from './baum';

interface Marke { t: 'zahl' | 'text' | 'f' | 'name' | 'op' | 'nz' | 'ein' | 'aus' | 'ende'; w: string; z: number }
const WORTE = new Set(['for', 'in', 'while', 'if', 'elif', 'else', 'def', 'return', 'and', 'or', 'not', 'True', 'False', 'None', 'break', 'pass', 'import', 'from']);
const ESC: Record<string, string> = { n: '\n', t: '\t', '\\': '\\', "'": "'", '"': '"' };

function marken(text: string): Marke[] {
  const m: Marke[] = [], tiefen = [0];
  let klammer = 0;
  text.split('\n').forEach((roh, i) => {
    const z = i + 1, zeile = roh.replace(/\t/g, '    ').replace(/\s+$/, '');
    let p = zeile.length - zeile.trimStart().length;
    if (!zeile.trim() || zeile.trim().startsWith('#')) return;
    if (!klammer) {
      if (p > tiefen.at(-1)!) { tiefen.push(p); m.push({ t: 'ein', w: '', z }); }
      while (p < tiefen.at(-1)!) { tiefen.pop(); m.push({ t: 'aus', w: '', z }); }
      if (p !== tiefen.at(-1)) throw new PyFehler('IndentationError', 'Diese Zeile ist anders eingerückt als die Zeilen darüber.', z);
    }
    while (p < zeile.length) {
      const r = zeile.slice(p); let x: RegExpMatchArray | null;
      if (r[0] === ' ') { p++; continue; }
      if (r[0] === '#') break;
      if ((x = r.match(/^\d+(\.\d+)?/))) { m.push({ t: 'zahl', w: x[0], z }); p += x[0].length; continue; }
      if ((x = r.match(/^(f?)(['"])/))) {
        const q = x[2]; let j = x[0].length, s = '';
        for (; ; j++) {
          if (j >= r.length) throw new PyFehler('SyntaxError', `Hier fehlt das schließende Anführungszeichen ${q}.`, z);
          if (r[j] === '\\' && r[j + 1] in ESC) { s += ESC[r[++j]]; continue; }
          if (r[j] === q) break;
          s += r[j];
        }
        m.push({ t: x[1] ? 'f' : 'text', w: s, z }); p += j + 1; continue;
      }
      if ((x = r.match(/^[\p{L}_][\p{L}\p{N}_]*/u))) { m.push({ t: WORTE.has(x[0]) ? 'op' : 'name', w: x[0], z }); p += x[0].length; continue; }
      if ((x = r.match(/^(\*\*|\/\/|==|!=|<=|>=|\+=|-=|\*=|\/=|[-+*/%<>=()[\],:.])/))) {
        if ('(['.includes(x[0])) klammer++;
        if (')]'.includes(x[0])) klammer = Math.max(0, klammer - 1);
        m.push({ t: 'op', w: x[0], z }); p += x[0].length; continue;
      }
      if (/^[„“”‚‘’]/.test(r)) throw new PyFehler('SyntaxError', `Benutze gerade Anführungszeichen (' oder ") statt ${r[0]}.`, z);
      throw new PyFehler('SyntaxError', `Das Zeichen ${r[0]} kennt Python hier nicht.`, z);
    }
    if (!klammer) m.push({ t: 'nz', w: '', z });
  });
  const z = m.at(-1)?.z ?? 1;
  if (klammer) throw new PyFehler('SyntaxError', 'Eine Klammer wurde nicht geschlossen.', z);
  while (tiefen.pop()) m.push({ t: 'aus', w: '', z });
  m.push({ t: 'ende', w: '', z });
  return m;
}

export function lies(text: string): Anweisung[] {
  const m = marken(text); let i = 0;
  const ist = (w: string) => m[i].t === 'op' && m[i].w === w;
  const nimm = (w: string) => ist(w) ? (i++, true) : false;
  const fehler = (t: string): never => { throw new PyFehler('SyntaxError', t, m[i].t === 'ende' || m[i].t === 'nz' ? m[Math.max(0, i - 1)].z || m[i].z : m[i].z); };
  const muss = (w: string, t: string) => { if (!nimm(w)) fehler(t); };
  const name = (t: string) => m[i].t === 'name' ? m[i++].w : fehler(t);

  function koerper(was: string): Anweisung[] {
    muss(':', `Nach „${was}“ fehlt am Zeilenende ein Doppelpunkt.`);
    if (m[i].t !== 'nz') return [einfache()];
    i++;
    if (m[i].t !== 'ein') { throw new PyFehler('IndentationError', `Nach „${was} …:“ muss die nächste Zeile eingerückt sein (4 Leerzeichen).`, m[i].z); }
    i++;
    const k: Anweisung[] = [];
    while (m[i].t !== 'aus' && m[i].t !== 'ende') k.push(anweisung());
    if (m[i].t === 'aus') i++;
    return k;
  }
  function wenn(z: number): Anweisung {
    const b = ausdruck();
    if (ist('=')) fehler('Zum Vergleichen brauchst du == (zwei Gleichheitszeichen).');
    const k = koerper('if'); let s: Anweisung[] = [];
    if (ist('elif')) { const zz = m[i++].z; s = [wenn(zz)]; } else if (nimm('else')) s = koerper('else');
    return { t: 'wenn', b, k, s, z };
  }
  function anweisung(): Anweisung {
    const z = m[i].z;
    if (m[i].t === 'ein') throw new PyFehler('IndentationError', 'Diese Zeile darf nicht eingerückt sein.', z);
    if (nimm('if')) return wenn(z);
    if (nimm('while')) { const b = ausdruck(); if (ist('=')) fehler('Zum Vergleichen brauchst du == (zwei Gleichheitszeichen).'); return { t: 'solange', b, k: koerper('while'), z }; }
    if (nimm('for')) { const n = name('Nach „for“ kommt der Name der Zählvariable.'); muss('in', 'Es heißt „for … in …“.'); const e = ausdruck(); return { t: 'fuer', n, in: e, k: koerper('for'), z }; }
    if (nimm('def')) {
      const n = name('Nach „def“ kommt der Name der Funktion.'), p: string[] = []; muss('(', 'Nach dem Funktionsnamen fehlt „(“.');
      while (!ist(')')) { p.push(name('Hier wird ein Parametername erwartet.')); if (!nimm(',')) break; }
      muss(')', 'Hier fehlt „)“.'); return { t: 'def', n, p, k: koerper('def'), z };
    }
    if (ist('else') || ist('elif')) fehler(`„${m[i].w}“ braucht ein passendes „if“ auf derselben Einrückungsebene.`);
    return einfache();
  }
  function einfache(): Anweisung {
    const z = m[i].z; let a: Anweisung;
    if (nimm('break')) a = { t: 'break', z };
    else if (nimm('pass')) a = { t: 'pass', z };
    else if (ist('import') || ist('from')) { const w: string[] = []; while (m[i].t !== 'nz' && m[i].t !== 'ende') w.push(m[i++].w); a = { t: 'import', text: w.join(' ').replace(/ \. /g, '.'), z }; }
    else if (nimm('return')) a = { t: 'zurueck', w: m[i].t === 'nz' ? null : ausdruck(), z };
    else if (m[i].t === 'name' && m[i + 1].t === 'op' && /^[-+*/]?=$/.test(m[i + 1].w)) { const n = m[i++].w, op = m[i++].w.replace('=', ''); a = { t: 'setze', n, op, w: ausdruck(), z }; }
    else a = { t: 'tue', e: ausdruck(), z };
    if (m[i].t === 'nz') i++;
    else if (m[i].t !== 'ende') fehler(m[i].w === '=' ? 'Links vom Gleichheitszeichen darf nur ein Variablenname stehen.' : `Hier stört „${m[i].w}“. Fehlt davor ein Zeichen, zum Beispiel ein Komma, ein Operator oder eine Klammer?`);
    return a;
  }
  const ausdruck = (): Ausdruck => { let a = und(); while (nimm('or')) a = { t: 'logik', op: 'or', a, b: und() }; return a; };
  const und = (): Ausdruck => { let a = nicht(); while (nimm('and')) a = { t: 'logik', op: 'and', a, b: nicht() }; return a; };
  const nicht = (): Ausdruck => nimm('not') ? { t: 'nicht', a: nicht() } : vergleich();
  function vergleich(): Ausdruck {
    const a = summe();
    if (m[i].t === 'op' && /^(==|!=|<=|>=|<|>|in)$/.test(m[i].w)) { const op = m[i++].w; return { t: 'vergleich', op, a, b: summe() }; }
    return a;
  }
  function summe(): Ausdruck { let a = produkt(); while (ist('+') || ist('-')) { const op = m[i++].w; a = { t: 'rechne', op, a, b: produkt() }; } return a; }
  function produkt(): Ausdruck { let a = vorz(); while (ist('*') || ist('/') || ist('//') || ist('%')) { const op = m[i++].w; a = { t: 'rechne', op, a, b: vorz() }; } return a; }
  const vorz = (): Ausdruck => nimm('-') ? { t: 'minus', a: vorz() } : potenz();
  function potenz(): Ausdruck { const a = nach(); return nimm('**') ? { t: 'rechne', op: '**', a, b: vorz() } : a; }
  function args(): Ausdruck[] {
    const r: Ausdruck[] = [];
    while (!ist(')')) { r.push(ausdruck()); if (!nimm(',')) break; }
    muss(')', 'Hier fehlt eine schließende Klammer „)“.'); return r;
  }
  function nach(): Ausdruck {
    let a = atom();
    for (; ;) {
      if (nimm('.')) {
        const n = name('Nach dem Punkt fehlt der Name des Befehls.');
        if (a.t === 'name' && MODULE.has(a.n)) { muss('(', `Nach „${a.n}.${n}“ fehlen Klammern: ${a.n}.${n}()`); a = { t: 'ruf', fn: `${a.n}.${n}`, args: args() }; }
        else { muss('(', `Nach „.${n}“ fehlen Klammern.`); a = { t: 'methode', a, n, args: args() }; }
      } else if (ist('(') && a.t === 'name') { i++; a = { t: 'ruf', fn: a.n, args: args() }; }
      else if (nimm('[')) { const x = ausdruck(); muss(']', 'Hier fehlt „]“.'); a = { t: 'index', a, i: x }; }
      else return a;
    }
  }
  function atom(): Ausdruck {
    const k = m[i];
    if (k.t === 'zahl') { i++; return { t: 'zahl', w: Number(k.w), dez: k.w.includes('.') }; }
    if (k.t === 'text') { i++; return { t: 'text', w: k.w }; }
    if (k.t === 'f') { i++; return fstring(k); }
    if (k.t === 'name') { i++; return { t: 'name', n: k.w }; }
    if (nimm('True')) return { t: 'wahr', w: true };
    if (nimm('False')) return { t: 'wahr', w: false };
    if (nimm('None')) return { t: 'wahr', w: null };
    if (nimm('(')) { const a = ausdruck(); muss(')', 'Hier fehlt eine schließende Klammer „)“.'); return a; }
    if (nimm('[')) { const e: Ausdruck[] = []; while (!ist(']')) { e.push(ausdruck()); if (!nimm(',')) break; } muss(']', 'Hier fehlt „]“.'); return { t: 'liste', e }; }
    return fehler(k.t === 'nz' || k.t === 'ende' ? 'Am Ende dieser Zeile fehlt noch etwas.' : `„${k.w}“ passt hier nicht.`);
  }
  function fstring(k: Marke): Ausdruck {
    const teile: (string | { e: Ausdruck; form: string })[] = [];
    k.w.split(/(\{[^{}]*\})/).forEach(s => {
      if (!s) return;
      if (s[0] !== '{') { teile.push(s); return; }
      const [, e, form] = s.slice(1, -1).match(/^(.*?)(?::([^:]*))?$/s)!, a = lies(e)[0];
      if (a?.t !== 'tue') throw new PyFehler('SyntaxError', 'In den geschweiften Klammern fehlt ein Ausdruck.', k.z);
      teile.push({ e: a.e, form: form ?? '' });
    });
    return { t: 'fstring', teile };
  }
  const r: Anweisung[] = [];
  while (m[i].t !== 'ende') r.push(anweisung());
  return r;
}
export const MODULE = new Set(['turtle', 'random']);
