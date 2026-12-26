import { ausVier, dicht, GRUPPE, pruef, vier, weit } from './kodierung'; import { idAus, idBytes } from './sitzung'; import { MIND, type Personenzahlen, type Schaetzung } from './statistik';
/**
 * Klassenbericht für den Fachvorsitz: je Person nur Kennung, Zeit und Zahlen je Kompetenzbereich, dazu die Einschätzung des Lernmodells für die Klasse.
 * Keine Fragen, keine Antworten, keine Klasse mit Namen. Weil die Kennungen mitkommen, zählt niemand doppelt, auch wenn Einzelblätter und Klassenbericht zusammen eintreffen.
 * Große Klassen brauchen mehrere QR-Codes. Jeder Teil ist für sich lesbar.
 */
export interface Person { id: string; zeit: number; z: Personenzahlen }
export interface Gruppe { /** Kennung des Klassenberichts, bleibt beim erneuten Drucken gleich */ id: string; zeit: number; stufe: number; schaetzung: Schaetzung; personen: Person[] }
export interface Teil extends Gruppe { teil: number; teile: number }
const FASSUNG = 1, JE_TEIL = 10, OHNE = 255;
export function packeGruppe(g: Gruppe): string[] {
  const teile = Math.max(1, Math.ceil(g.personen.length / JE_TEIL)); return Array.from({ length: teile }, (_, t) => {
    const P = g.personen.slice(t * JE_TEIL, (t + 1) * JE_TEIL), b = [GRUPPE, FASSUNG, ...idBytes(g.id), ...vier(g.zeit), g.stufe, t + 1, teile, g.schaetzung.length, ...g.schaetzung.flatMap(s => s ? [Math.min(254, s.n), s.anteil, s.von, s.bis] : [OHNE, 0, 0, 0]), P.length, ...P.flatMap(p => [...idBytes(p.id), ...vier(p.zeit), ...p.z.flatMap(([n, r]) => [Math.min(255, n), Math.min(255, r)])])];
    const p = pruef(Uint8Array.from(b)); return '*' + dicht(Uint8Array.from([...b, p >> 8, p & 255])) + 'E';
  });
}
export function liesGruppe(s: string): Teil {
  if (s[0] !== '*' || s.at(-1) !== 'E') throw new Error('Der Code ist unvollständig.'); const b = weit(s.slice(1, -1)), e = b.length - 2, kaputt = () => new Error('Der Code ist beschädigt.'); if (e < 16 || pruef(b.subarray(0, e)) !== (b[e] << 8 | b[e + 1])) throw kaputt();
  if (b[0] !== GRUPPE) throw new Error('Das ist kein Klassenbericht.'); if (b[1] !== FASSUNG) throw new Error('Der Klassenbericht stammt aus einer neueren Fassung von Blattwerk. Lade die Seite neu.');
  const k = b[14], o = 15 + 4 * k, n = b[o], breit = 9 + 2 * k; if (o + 1 + n * breit !== e) throw kaputt();
  return { id: idAus(b.subarray(2, 7)), zeit: ausVier(b, 7), stufe: b[11], teil: b[12], teile: b[13], schaetzung: Array.from({ length: k }, (_, i) => { const [m, anteil, von, bis] = b.subarray(15 + 4 * i, 19 + 4 * i); return m === OHNE ? null : { n: m, anteil, von, bis }; }), personen: Array.from({ length: n }, (_, i) => { const a = o + 1 + i * breit; return { id: idAus(b.subarray(a, a + 5)), zeit: ausVier(b, a + 5), z: Array.from({ length: k }, (_, j): [number, number] => [b[a + 9 + 2 * j], b[a + 10 + 2 * j]]) }; }) };
}
/** Setzt die Teile zusammen. Wurde ein Klassenbericht später noch einmal erzeugt, gilt nur der neue. */
export function fuegeZusammen(T: Teil[]): { gruppen: Gruppe[]; /** etwa „K7QM-3XRP: Teil 2 von 3 fehlt“ */ luecken: { id: string; fehlt: number[]; teile: number }[] } {
  const M = new Map<string, Map<number, Teil>>(); for (const t of T) { let m = M.get(t.id); const alt = m?.values().next().value; if (!m || t.zeit > alt!.zeit) M.set(t.id, m = new Map()); else if (t.zeit < alt!.zeit) continue; m.set(t.teil, t); }
  const gruppen: Gruppe[] = [], luecken: { id: string; fehlt: number[]; teile: number }[] = []; for (const [id, m] of M) { const X = [...m.values()].sort((a, b) => a.teil - b.teil), { zeit, stufe, schaetzung, teile } = X[0]; gruppen.push({ id, zeit, stufe, schaetzung, personen: X.flatMap(x => x.personen) }); const fehlt = Array.from({ length: teile }, (_, i) => i + 1).filter(i => !m.has(i)); if (fehlt.length) luecken.push({ id, fehlt, teile }); } return { gruppen, luecken };
}
/** Mittel mehrerer Einschätzungen, gewichtet nach Personen. Die Spanne wird genauso gemittelt, das ist eher zu breit als zu schmal. */
export function mittlere(S: Schaetzung[]): Schaetzung { return Array.from({ length: Math.max(0, ...S.map(s => s.length)) }, (_, i) => { const X = S.map(s => s[i]).filter(x => !!x), n = X.reduce((a, x) => a + x.n, 0), m = (k: 'anteil' | 'von' | 'bis') => Math.round(X.reduce((a, x) => a + x.n * x[k], 0) / n / 5) * 5; return n >= MIND ? { n, anteil: m('anteil'), von: m('von'), bis: m('bis') } : null; }); }
export interface Sammlung { stufe: number; personen: Person[]; schaetzung: Schaetzung }
/** Fügt Klassenberichte und einzelne Personen zusammen. Jede Kennung zählt einmal, mit ihrem neuesten Stand. einzeln: aus Einzelblättern, mit der Stufe ihres Tests. schaetze: Einschätzung für die Einzelblätter einer Stufe, die in keinem Klassenbericht stehen. */
export function vereine(gruppen: Gruppe[], einzeln: (Person & { stufe: number })[], schaetze: (ids: Set<string>, stufe: number) => Schaetzung): { sammlungen: Sammlung[]; doppelt: number } {
  const neu = new Map<string, Person & { stufe: number }>(); let alle = 0; const auf = (p: Person & { stufe: number }) => { alle++; const da = neu.get(p.id); if (!da || p.zeit > da.zeit) neu.set(p.id, { ...p, stufe: da?.stufe ?? p.stufe }); };
  for (const g of gruppen) for (const p of g.personen) auf({ ...p, stufe: g.stufe }); const inGruppe = new Set(neu.keys()); for (const p of einzeln) auf(p);
  const G = [...gruppen].sort((a, b) => b.personen.length - a.personen.length), zaehlt: Gruppe[] = []; for (const g of G) if (g.personen.some(p => !zaehlt.some(x => x.personen.some(y => y.id === p.id)))) zaehlt.push(g); // steckt ganz in einem anderen Bericht: Einschätzung nicht doppelt gewichten
  const stufen = [...new Set([...neu.values()].map(p => p.stufe))].sort((a, b) => a - b), sammlungen = stufen.map(stufe => { const P = [...neu.values()].filter(p => p.stufe === stufe), rest = new Set(P.filter(p => !inGruppe.has(p.id)).map(p => p.id)); return { stufe, personen: P.map(({ stufe: _, ...p }) => p), schaetzung: mittlere([...zaehlt.filter(g => g.stufe === stufe).map(g => g.schaetzung), ...(rest.size ? [schaetze(rest, stufe)] : [])]) }; });
  return { sammlungen, doppelt: alle - neu.size };
}
