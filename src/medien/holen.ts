/** Abrufe bei fremden Anbietern: Schlagzeilen (RSS) und die Suche bei mediathekviewweb.de. Beide nur nach Zustimmung, mit Zeit- und Größengrenze, kurz zwischengespeichert. */
import { pruefeErlaubnis } from './einwilligung'; import { sichereAdresse, type Allgemein, type Feed } from './daten'; import { baueFilter, type Muster, type Video } from './filter';
export interface Meldung { titel: string; adresse: string; datum: Date | null; quelle: string }
const ZEIT = 12000, GROSS = 3_000_000, FRISCH = 15 * 60_000, lager = new Map<string, [number, string]>();
async function text(adresse: string, init: RequestInit = {}): Promise<string> {
  pruefeErlaubnis(); const k = adresse + (init.body ?? ''), da = lager.get(k); if (da && Date.now() - da[0] < FRISCH) return da[1];
  const a = await fetch(adresse, { ...init, credentials: 'omit', referrerPolicy: 'no-referrer', signal: AbortSignal.timeout(ZEIT) }); if (!a.ok) throw new Error(a.status === 429 ? 'Gerade fragen dort zu viele. Versuch es später noch einmal.' : `Der Anbieter antwortet nicht richtig (${a.status}).`);
  if (Number(a.headers.get('content-length')) > GROSS) throw new Error('Die Antwort ist zu groß.'); const t = await a.text(); if (t.length > GROSS) throw new Error('Die Antwort ist zu groß.'); lager.set(k, [Date.now(), t]); return t;
}
/** RSS lesen. Titel kommen als reiner Text heraus, Adressen nur von freigegebenen Seiten. */
export function liesFeed(xml: string, quelle: string, hosts: string[]): Meldung[] {
  const d = new DOMParser().parseFromString(xml, 'text/xml'); if (d.querySelector('parsererror')) throw new Error('Die Liste ist nicht lesbar.');
  return [...d.getElementsByTagName('item')].slice(0, 80).flatMap(i => { const w = (n: string) => (i.getElementsByTagName(n)[0]?.textContent ?? '').trim(), adresse = sichereAdresse(w('link'), hosts), z = Date.parse(w('pubDate')), titel = w('title').replace(/\s+/g, ' ').slice(0, 200); return adresse && titel ? [{ titel, adresse, datum: Number.isNaN(z) ? null : new Date(z), quelle }] : []; });
}
export const holeFeed = async (f: Feed, a: Allgemein) => { const u = sichereAdresse(f.u, a.hosts); if (!u) throw new Error('Diese Liste ist nicht freigegeben.'); return liesFeed(await text(u), f.q, a.hosts); };
/** Mehrere Listen zusammen, neueste zuerst, jede Meldung einmal. Fällt eine aus, zählen die anderen. */
export async function holeFeeds(l: Feed[], a: Allgemein): Promise<Meldung[]> {
  const r = await Promise.allSettled(l.map(f => holeFeed(f, a))), gut = r.flatMap(x => x.status === 'fulfilled' ? x.value : []); if (!gut.length && r.length && r.every(x => x.status === 'rejected')) throw (r[0] as PromiseRejectedResult).reason;
  const da = new Set<string>(); return gut.filter(m => !da.has(m.adresse) && !!da.add(m.adresse)).sort((x, y) => (y.datum?.getTime() ?? 0) - (x.datum?.getTime() ?? 0));
}
const API = 'https://mediathekviewweb.de/api/query';
export interface Fund extends Video { url_website: string; timestamp: number }
/** Eine einzige Anfrage je Suche: Titel mit einem der Suchwörter und Reihe aus unserer Liste, höchstens 60 Treffer. */
export function anfrage(begriffe: string[], reihen: string[], min: number, max: number) {
  return { queries: [...begriffe.map(b => ({ fields: ['title'], query: b.replace(/\./g, '') })), ...reihen.map(r => ({ fields: ['topic'], query: r }))], sortBy: 'timestamp', sortOrder: 'desc', future: false, offset: 0, size: 60, duration_min: min * 60, duration_max: max * 60 };
}
async function frag(koerper: object, a: Allgemein): Promise<Fund[]> {
  const j = JSON.parse(await text(API, { method: 'POST', headers: { 'content-type': 'text/plain' }, body: JSON.stringify(koerper) })) as { err: unknown; result?: { results: Video[] } }; if (j.err || !j.result) throw new Error('Die Suche hat die Anfrage nicht verstanden.');
  return j.result.results.flatMap(v => { const u = sichereAdresse(v.url_website, a.hosts); return u && typeof v.title === 'string' ? [{ ...v, topic: String(v.topic ?? ''), channel: String(v.channel ?? ''), url_website: u, timestamp: Number(v.timestamp) || 0 }] : []; });
}
export async function sucheThema(m: Muster, nr: string, fach: string, a: Allgemein, anzahl = 8): Promise<Fund[]> { const f = baueFilter(m, nr, fach, a); return f.waehle(await frag(anfrage(m.b.slice(0, 8), m.w === 'A' ? [] : f.namen, m.min, m.max), a), anzahl); }
/** Freie Suche: nur Reihen mit Lehrfilmen, Wissens- und Kindersendungen, damit keine Krimis und Talkshows auftauchen. */
export async function sucheFrei(wort: string, a: Allgemein, anzahl = 12): Promise<Fund[]> { const m: Muster = { b: [wort], min: 1, max: 62, w: 'W' }, f = baueFilter(m, '11-1.1', '', a), n = [...new Set(a.reihen.map(r => r[0]))]; return f.waehle(await frag(anfrage([wort], n, 1, 62), a), anzahl); }
