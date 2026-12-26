import type { Vorlage } from '../ueben/ziehen';
/** Übersetzungstafel: je Zeile „kennung<Tab>Übersetzung“. Die Kennung ist die Prüfsumme des deutschen Textes: Ändert sich der, gilt die Übersetzung nicht mehr, statt falsch zu werden. Reines Rechnen ohne Wörter steht nicht darin. */
export type Tafel = Map<string, string>;
/** Zeichnungen, Formeln und Zahlenplatzhalter ändern sich nie: In der Tafel steht dafür <1>, <2> … So gilt ein Satzmuster für viele Aufgaben, und an den Zahlen kann nichts verrutschen. Formeln mit Wörtern darin (\text) bleiben stehen. */
const FEST = /\$[^$]*\$|\{[^{}]*\}/g, BILD = '](skizze:';
export function kern(t: string): { text: string; fest: string[] } {
  const F: string[] = [], marke = (z: string) => `<${F.push(z)}>`, glatt = (x: string) => x.replace(FEST, z => /\\text\{[^}]*\p{L}{2}/u.test(z) ? z : marke(z)); let aus = '', i = 0;
  // Adressen von Zeichnungen enthalten selbst Klammern, deshalb wird bis zur passenden gezählt.
  for (let j; (j = t.indexOf(BILD, i)) >= 0;) { let k = j + 1, tief = 0; do { if (t[k] === '(') tief++; else if (t[k] === ')') tief--; k++; } while (tief && k < t.length); aus += glatt(t.slice(i, j + 1)) + marke(t.slice(j + 1, k)); i = k; }
  return { text: aus + glatt(t.slice(i)), fest: F };
}
export function schluessel(t: string): string { let x = 0x811c9dc5; for (const b of new TextEncoder().encode(kern(t).text)) x = Math.imul(x ^ b, 0x01000193) >>> 0; return x.toString(36).padStart(7, '0'); }
/** Enthält der Text Wörter, also mehr als Formeln, Platzhalter und einzelne Buchstaben? */
export const hatWorte = (t: string) => /\p{L}{2,}/u.test(kern(t).text.replace(/<\d+>|(?<!\p{L})[IVXLCDM]+(?!\p{L})/gu, ' ').replace(/(?<![\p{L}])(?:cm|dm|mm|km|kg|mg|ml|ha|min|kWh|kW|kJ|MJ|mA|kPa|hPa|Pa|Hz|kHz|mV|sin|cos|tan|ln|log|lg|kΩ|MW|GW)(?![\p{L}])/gu, ' '));
export const liesTafel = (roh: string): Tafel => new Map(roh.split('\n').filter(z => z && z[0] !== '#').map(z => { const i = z.indexOf('\t'); return [z.slice(0, i), z.slice(i + 1)] as const; }));
/** Felder mit Text, der im Test zu sehen ist; der Titel t steht dort nicht. Alles andere (Zahlen, Bedingungen, Lösungen) bleibt, wie es ist. */
const FELDER = ['text', 'weg', 'tipp', 'fragen', 'aussagen', 'paare', 'karten', 'reihen', 'sorten', 'fehler', 'falsch', 'ordne', 'einheit', 'felder'] as const;
/** Alle Texte einer Vorlage, die übersetzt werden müssen */
export function texte(v: Vorlage): string[] { const a: string[] = []; wandle(v, t => { if (hatWorte(t)) a.push(t); return t; }); return a; }
function wandle(v: Vorlage, f: (t: string) => string): Vorlage {
  // „+ Aussage | Erklärung“: Zeichen und Trennstrich bleiben, beide Teile werden einzeln übersetzt. „!“ kennzeichnet eine Erklärung.
  const satz = (t: string) => { const m = t.match(/^(!(?!\[)|[+-] )?([\s\S]*)$/)!; return (m[1] ?? '') + (/^[+-] /.test(t) ? m[2].split(' | ').map(f).join(' | ') : f(m[2])); };
  const geh = (x: unknown, k = ''): unknown => typeof x === 'string' ? satz(x) : Array.isArray(x) ? x.map((y, i) => k === 'ordne' && i === 1 ? y : geh(y, k === 'ordne' ? 'o2' : k)) : x && typeof x === 'object' ? Object.fromEntries(Object.entries(x).map(([a, b]) => k === 'felder' ? [a, a === 'name' || a === 'einheit' ? geh(b) : b] : [f(a), geh(b)])) : x;
  const neu = { ...v } as Record<string, unknown>; for (const k of FELDER) if (neu[k] !== undefined) neu[k] = k === 'ordne' ? (neu[k] as [string, string][]).map(([a, b]) => [satz(String(a)), b]) : geh(neu[k], k); return neu as unknown as Vorlage;
}
export function uebersetze(v: Vorlage, T: Tafel): Vorlage | null {
  let fehlt = false; const neu = wandle(v, t => { if (!hatWorte(t)) return t; const u = T.get(schluessel(t)); if (u === undefined) { fehlt = true; return t; } const F = kern(t).fest; return u.replace(/<(\d+)>/g, (_, n) => F[Number(n) - 1] ?? ''); }); return fehlt ? null : neu;
}
