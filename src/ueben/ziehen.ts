import { load } from 'js-yaml'; import { fuelle, bereich } from '../uebungen/rechnen'; import { term, type Werte } from '../mathe/term'; import type { Rechenfeld, Uebung } from '../uebungen/typen';
/**
 * „Mehr üben“: Vorlagen aus training/<fach>/<klasse>.yaml, aus denen immer neue Aufgaben gezogen werden.
 * Diese Aufgaben sind zusätzlich zu den Blättern, ihre Lösungen dürfen offen im Projekt stehen. Schreibweise: docs/UEBEN.md
 */
export interface Vorlage {
  s: 1 | 2 | 3; t: string; text?: string | string[]; weg?: string; tipp?: string | string[]; zahlen?: Record<string, string | number | number[]>; dazu?: Record<string, string>; wenn?: string; loesung?: string | number; einheit?: string; toleranz?: number; felder?: Rechenfeld[];
  aussagen?: string[]; fragen?: string[][]; paare?: [string, string][]; karten?: string[][]; reihen?: string[][]; macher?: string; woerter?: string[]; schluessel?: string; code?: string; programm?: string; ansicht?: string | string[]; /** Neues Roboterfeld: Zahl der geraden Strecken */ gitter?: number; eingaben?: string[][]; extra?: Record<string, unknown>;
  /** Fehler finden: richtige Zeilen; falsch: [Nummer der ersten falschen Zeile, falsche Zeile, passende Folgezeilen …, '!Erklärung'] */
  fehler?: string[]; falsch?: (string | number)[][];
  /** Sortieren: Gruppe → Beispiele, fünf werden gezogen */
  sorten?: Record<string, string[]>;
  /** Der Größe nach ordnen: [Anzeige, Wert als Term] */
  ordne?: [string, string | number][];
}
export type Heft = Record<string, Vorlage[]>;
export type Zufall = () => number;
export interface Gezogen { u: Uebung; weg?: string; v: Vorlage; /** gezogene Zahlen */ werte?: Werte; /** Nummer der gezogenen Frage oder Fehlerfassung */ fall?: number; /** Platz jeder angezeigten Antwort in der Vorlage: bei Fragen 0 = richtig, dann die falschen; bei Aussagen die Nummer der Aussage */ folge?: number[] }
/** „!…“ ist die Erklärung, „![…](skizze:…)“ dagegen eine Antwort als Bild. */
const erklaert = (y: unknown) => /^!(?!\[)/.test(String(y));
export const liesHeft = (roh: string) => load(roh) as Heft;
const einer = <T>(a: T[], z: Zufall): T => a[Math.floor(z() * a.length)];
export const mische = <T>(a: T[], z: Zufall): T[] => { const r = [...a]; for (let i = r.length - 1; i > 0; i--) { const j = Math.floor(z() * (i + 1));[r[i], r[j]] = [r[j], r[i]]; } return r; };

const AZ = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', schiebe = (w: string, k: number) => [...w].map(c => AZ[(AZ.indexOf(c) + k + 26) % 26]).join('');
const MORSE: Record<string, string> = { A: '·−', B: '−···', C: '−·−·', D: '−··', E: '·', F: '··−·', G: '−−·', H: '····', I: '··', J: '·−−−', K: '−·−', L: '·−··', M: '−−', N: '−·', O: '−−−', P: '·−−·', Q: '−−·−', R: '·−·', S: '···', T: '−', U: '··−', V: '···−', W: '·−−', X: '−··−', Y: '−·−−', Z: '−−··' };
const morse = (w: string) => [...w].map(c => MORSE[c]).join(' / '), bits = (w: string) => [...w].map(c => c.charCodeAt(0).toString(2).padStart(7, '0')).join(' ');
/** Aufgaben mit Wörtern: Frage, Lösung, Lösungsweg. */
const MACHER: Record<string, (w: string, k: number, z: Zufall) => [string, string, string]> = {
  'caesar-ver': (w, k) => [`Verschlüssle **${w}** mit dem Schlüssel ${k}. Schiebe also jeden Buchstaben um ${k} weiter.`, schiebe(w, k), [...w].map(c => `${c} → ${schiebe(c, k)}`).join(', ')],
  'caesar-ent': (w, k) => [`Entschlüssle **${schiebe(w, k)}**. Der Schlüssel ist ${k}.`, w, [...schiebe(w, k)].map(c => `${c} → ${schiebe(c, -k)}`).join(', ')],
  'caesar-knacken': (w, k) => [`Knacke den Geheimtext **${schiebe(w, k)}**. Den Schlüssel verrät dir niemand. Gib den Klartext ein.`, w, `Der Schlüssel ist ${k}. Zurückgeschoben: ${[...schiebe(w, k)].map(c => `${c} → ${schiebe(c, -k)}`).join(', ')}`],
  'morse-lesen': w => [`Übersetze in Buchstaben: **${morse(w)}**`, w, [...w].map(c => `${MORSE[c]} = ${c}`).join(', ')],
  'ascii-lesen': w => [`Welches Wort steckt in diesen ASCII-Nummern? **${[...w].map(c => c.charCodeAt(0)).join(' ')}** (A ist 65, danach geht es der Reihe nach weiter.)`, w, [...w].map(c => `${c.charCodeAt(0)} = ${c}`).join(', ')],
  'ascii-bits': w => [`Welches Wort steckt in dieser Bitfolge? **${bits(w)}** (7 Bit je Zeichen, A ist 1000001.)`, w, [...w].map(c => `${bits(c)} = ${c.charCodeAt(0)} = ${c}`).join(', ')],
  'tabelle': (w, _k, z) => { const t = mische([...AZ], z), v = (c: string) => t[AZ.indexOf(c)], b = mische([...new Set([...w, ...mische([...AZ], z).slice(0, 4)])], z).sort(); return [`Verschlüssle **${w}** mit dieser Tabelle.\n\n| Klartext | ${b.join(' | ')} |\n|---|${b.map(() => '---|').join('')}\n| Geheimtext | ${b.map(v).join(' | ')} |`, [...w].map(v).join(''), [...w].map(c => `${c} → ${v(c)}`).join(', ')]; },
  'zeilen': (_w, _k, z) => { const a: number[] = []; let s = 0, n = 8; while (s < n) { const x = Math.min(n - s, 1 + Math.floor(z() * 4)); a.push(x); s += x; } const erst = z() < .5 ? 0 : 1, r = a.map((x, i) => String((i + erst) % 2).repeat(x)).join(''); return [`Eine Pixelzeile hat 8 Pixel und beginnt mit ${erst ? 'Schwarz (1)' : 'Weiß (0)'}. Die Längen der Farbstreifen sind **${a.join(', ')}**. Schreibe die Bitfolge auf.`, r, a.map((x, i) => `${x}-mal ${(i + erst) % 2}`).join(', ')]; },
};
/** Roboterfeld mit genau einem Gang, der sich nicht selbst berührt, einem Stern und dem passenden Programm. */
function gang(strecken: number, z: Zufall): { karte: string; loesung: string } {
  for (let versuch = 0; versuch < 500; versuch++) {
    let x = 0, y = 0, dx = 1, dy = 0; const w: [number, number][] = [[0, 0]], p: string[] = [], da = (a: number, b: number) => w.some(q => q[0] === a && q[1] === b); let gut = true;
    for (let i = 0; i < strecken && gut; i++) {
      if (i) { const l = z() < .5; [dx, dy] = l ? [dy, -dx] : [-dy, dx]; p.push(l ? 'links()' : 'rechts()'); }
      for (let n = 2 + Math.floor(z() * 2); n > 0; n--) { x += dx; y += dy; if ([[x, y], [x + 1, y], [x - 1, y], [x, y + 1], [x, y - 1]].filter(q => da(q[0], q[1])).length > 1) { gut = false; break; } w.push([x, y]); p.push('vor()'); }
    }
    const X = w.map(q => q[0]), Y = w.map(q => q[1]), x0 = Math.min(...X), y0 = Math.min(...Y), b = Math.max(...X) - x0 + 1, h = Math.max(...Y) - y0 + 1; if (!gut || b > 9 || h > 7) continue;
    const stern = 1 + Math.floor(z() * (w.length - 2)), g = Array.from({ length: h }, () => Array(b).fill('#') as string[]); w.forEach((q, i) => { g[q[1] - y0][q[0] - x0] = i === 0 ? '>' : i === w.length - 1 ? 'Z' : i === stern ? '*' : '.'; });
    let n = 0; const l = p.flatMap(c => c === 'vor()' && ++n === stern ? [c, 'nimm()'] : [c]); return { karte: g.map(r => r.join('')).join('\n'), loesung: l.join('\n') + '\n' };
  }
  throw new Error('Kein Roboterfeld gefunden.');
}
/** Lösungsweg mit einem Fehler. null: Mit diesen Zahlen ist die falsche Zeile zufällig richtig. */
function fehlerweg(v: Vorlage, f: (s: string) => string, z: Zufall): { u: object; weg: string; fall: number } | null {
  const fall = Math.floor(z() * v.falsch!.length), [nr, ...rest] = v.falsch![fall], i = Number(nr) - 1, neu = rest.map(String), warum = neu.find(x => x[0] === '!') ?? '', falsch = neu.filter(x => x[0] !== '!').map(f), gut = v.fehler!.map(x => f(String(x))), o = gut.map((x, k) => falsch[k - i] ?? x);
  if (o[i] === gut[i] || new Set(o).size < o.length) return null;
  return { u: { typ: 'auswahl', optionen: o, richtig: i }, weg: `Der Fehler steckt in Zeile ${i + 1}. ${f(warum.slice(1))} Richtig ist: ${gut[i]}`, fall };
}
const FEHLERFRAGE = 'In welcher Zeile passiert der **erste Fehler**?', ORDNEN = 'Ordne der Größe nach. Oben steht der kleinste Wert.';
export function ziehe(v: Vorlage, z: Zufall = Math.random): Gezogen {
  const kern = { titel: v.t, stufe: v.s }, tipps = v.tipp ? [v.tipp].flat() : [], mit = (u: object, weg?: string, dazu?: Partial<Gezogen>): Gezogen => ({ u: { ...kern, ...(tipps.length ? { hilfe: tipps } : {}), ...u, ...v.extra } as Uebung, weg, v, ...dazu });
  let text = Array.isArray(v.text) ? einer(v.text, z) : v.text ?? '';
  if (v.zahlen) {
    const B = Object.entries(v.zahlen).map(([n, b]) => [n, bereich(b)] as const), ok = v.wenn ? term(v.wenn) : null;
    for (let i = 0; i < 3000; i++) {
      const w: Werte = {}; for (const [n, b] of B) w[n] = einer(b, z); for (const [n, t] of Object.entries(v.dazu ?? {})) w[n] = term(t)(w); if (ok && !ok(w)) continue;
      const f = (s: string) => fuelle(s, w), hilfe = tipps.length ? { hilfe: tipps.map(f) } : {}, weg = v.weg && f(v.weg);
      if (v.fehler) { const e = fehlerweg(v, f, z); if (!e) continue; return mit({ ...e.u, text: `${f(text)}\n\n${FEHLERFRAGE}`, ...hilfe }, e.weg, { werte: w, fall: e.fall }); }
      if (v.ordne) { const o = v.ordne.map(([a, b]) => [f(String(a)), term(String(b))(w)] as const).sort((a, b) => a[1] - b[1]); if (o.some((x, k) => k && x[1] - o[k - 1][1] < 1e-9) || new Set(o.map(x => x[0])).size < o.length) continue; return mit({ typ: 'reihenfolge', text: f(text || ORDNEN), zeilen: o.map(x => x[0]), ...hilfe }, weg, { werte: w }); }
      if (v.programm) return mit({ typ: 'programm', welt: /turtle/.test(v.programm) ? 'turtle' : 'konsole', text: f(text), loesung: f(v.programm), ...(v.ansicht ? { ansicht: [v.ansicht].flat() } : {}), ...(v.eingaben ? { eingaben: v.eingaben.map(e => e.map(f)) } : {}), ...hilfe }, weg);
      if (v.code) return mit({ typ: 'ausgabe', text: f(text || 'Gib an, was dieses Programm ausgibt.'), code: f(v.code), ...(v.ansicht ? { ansicht: v.ansicht } : {}), ...hilfe }, weg);
      if (v.fragen) { const roh = einer(v.fragen, z), [q, r, ...x] = roh.map(f), e = x.find(erklaert), alle = [r, ...x.filter(y => !erklaert(y))], o = mische([...new Set(alle)], z); return mit({ typ: 'auswahl', text: q, optionen: o, richtig: o.indexOf(r), ...hilfe }, weg ?? e?.slice(1), { werte: w, fall: v.fragen.indexOf(roh), folge: o.map(y => alle.indexOf(y)) }); }
      return mit({ typ: 'rechnen', text, zahlen: Object.fromEntries(Object.entries(w).filter(([n]) => n in v.zahlen!).map(([n, x]) => [n, [x]])), dazu: v.dazu, ...(v.felder ? { felder: v.felder.map(x => x.name ? { ...x, name: f(x.name) } : x) } : { loesung: v.loesung, einheit: v.einheit, toleranz: v.toleranz }), ...hilfe }, weg, { werte: w });
    }
    throw new Error(`„${v.t}“: keine passenden Zahlen gefunden.`);
  }
  if (v.fehler) { const e = fehlerweg(v, s => s, z)!; return mit({ ...e.u, text: `${text}\n\n${FEHLERFRAGE}` }, e.weg, { fall: e.fall }); }
  if (v.sorten) { const G = Object.entries(v.sorten).map(([g, l]) => mische(l, z).map(x => [String(x), g] as [string, string])), erst = G.map(l => l[0]), mehr = mische(G.flatMap(l => l.slice(1)), z); return mit({ typ: 'zuordnen', text: text || 'Sortiere ein.', paare: mische([...erst, ...mehr.slice(0, Math.max(0, 5 - erst.length))], z), rechts: Object.keys(v.sorten) }, v.weg); }
  if (v.gitter) { const g = gang(v.gitter, z); return mit({ typ: 'programm', welt: 'gitter', text, karten: [g.karte], start: '', loesung: g.loesung, ...(v.ansicht ? { ansicht: [v.ansicht].flat() } : {}) }); }
  if (v.macher) { const [q, l, weg] = MACHER[v.macher](einer(v.woerter ?? ['X'], z), v.schluessel ? einer(bereich(v.schluessel), z) : 0, z); return mit({ typ: 'eingabe', text: q, loesung: l }, weg); }
  if (v.aussagen) { const A = mische(v.aussagen, z).slice(0, 4); return mit({ typ: 'wahrfalsch', text, aussagen: A.map(a => { const m = a.match(/^([+-]) (.*?)(?: \| (.*))?$/)!; return { a: m[2], w: m[1] === '+', b: m[3] }; }) }, undefined, { folge: A.map(a => v.aussagen!.indexOf(a)) }); }
  if (v.fragen) { const roh = einer(v.fragen, z), [q, r, ...x] = roh, e = x.find(erklaert), alle = [r, ...x.filter(y => !erklaert(y))], o = mische(alle, z); return mit({ typ: 'auswahl', text: (text ? text + '\n\n' : '') + q, optionen: o, richtig: o.indexOf(r) }, e?.slice(1), { fall: v.fragen.indexOf(roh), folge: o.map(y => alle.indexOf(y)) }); }
  if (v.karten) { const [q, l, e] = einer(v.karten, z).map(String); return mit({ typ: 'eingabe', text: (text ? text + '\n\n' : '') + q, loesung: l.split('/') }, e?.replace(/^!/, '')); }
  if (v.paare) { const p = mische(v.paare, z), da = new Set<string>(), q = p.filter(x => !da.has(x[1]) && da.add(x[1])).slice(0, 4); return mit({ typ: 'zuordnen', text, paare: q }); }
  if (v.reihen) { const [q, ...r] = einer(v.reihen, z); return mit({ typ: 'reihenfolge', text: q, zeilen: r }); }
  if (v.programm) return mit({ typ: 'programm', welt: v.eingaben || !/turtle/.test(v.programm) ? 'konsole' : 'turtle', text, loesung: v.programm, ...(v.ansicht ? { ansicht: [v.ansicht].flat() } : {}), ...(v.eingaben ? { eingaben: v.eingaben } : {}) }, v.weg);
  if (v.code) return mit({ typ: 'ausgabe', text: text || 'Gib an, was dieses Programm ausgibt.', code: v.code, ...(v.ansicht ? { ansicht: v.ansicht } : {}) }, v.weg);
  throw new Error(`„${v.t}“: Diese Vorlage ist unvollständig.`);
}
