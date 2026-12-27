/** Der Bauplan eines Netzes: Geräte, Einstellungen, Kabel. So wird es gespeichert. Dateien können von überall kommen, darum prüft liesPlan jedes Feld. */
import { istIp, istMac, istMaske, istName, MASKE, neueMac, zahl } from './adressen';
export type Art = 'rechner' | 'laptop' | 'server' | 'switch' | 'router' | 'dose';
export interface Karte { mac: string; ip: string; maske: string; dhcp?: boolean }
export interface Route { netz: string; maske: string; ueber: string }
export interface DhcpDienst { an: boolean; von: string; bis: string; maske: string; gateway: string; dns: string }
export interface Dienste { web?: { an: boolean; seiten: Record<string, string> }; text?: { an: boolean; port: number; art: 'echo' | 'hand' }; dns?: { an: boolean; eintraege: [string, string][] }; dhcp?: DhcpDienst; mail?: { an: boolean; domain: string; konten: [string, string][] } }
export interface GeraetPlan { id: string; art: Art; name: string; x: number; y: number; karten: Karte[]; gateway: string; dns: string; routen: Route[]; /** Router tauschen ihre Wege selbst aus. */ rip?: boolean; dienste: Dienste }
export interface KabelPlan { a: string; ap: number; b: string; bp: number; /** Wackelkontakt: so viel Prozent der Pakete gehen verloren. */ verlust?: number }
export interface Plan { v: 1; geraete: GeraetPlan[]; kabel: KabelPlan[]; /** Kennung der Übung, zu der das Netz gehört. */ uebung?: string }
export const BREITE = 960, HOEHE = 540, SWITCHPORTS = 8, MAX_GERAETE = 60, MAX_SEITE = 20_000, MAX_SEITEN = 12;
export const ART: Record<Art, { name: string; text: string }> = { rechner: { name: 'Rechner', text: 'Ein Computer mit einem Netzwerkanschluss' }, laptop: { name: 'Laptop', text: 'Verhält sich wie ein Rechner' }, server: { name: 'Server', text: 'Ein Rechner, auf dem Dienste laufen sollen' }, switch: { name: 'Switch', text: 'Verbindet Geräte in einem Netz' }, router: { name: 'Router', text: 'Verbindet verschiedene Netze' }, dose: { name: 'Gruppendose', text: 'Der Anschluss zu den anderen in deiner Gruppe' } };
export const leer = (): Plan => ({ v: 1, geraete: [], kabel: [] });
export const ports = (g: GeraetPlan) => g.art === 'switch' ? SWITCHPORTS : g.art === 'dose' ? 1 : g.karten.length;
export const neueKarte = (zufall = Math.random, ip = '', maske = MASKE): Karte => ({ mac: neueMac(zufall), ip, maske });
export function neuesGeraet(art: Art, name: string, x: number, y: number, zufall = Math.random): GeraetPlan { return { id: art[0] + Math.floor(zufall() * 36 ** 6).toString(36).padStart(6, '0'), art, name, x, y, karten: art === 'switch' || art === 'dose' ? [] : Array.from({ length: art === 'router' ? 2 : 1 }, () => neueKarte(zufall)), gateway: '', dns: '', routen: [], dienste: {} }; }

type Roh = Record<string, unknown>; const ding = (x: unknown): Roh => x && typeof x === 'object' && !Array.isArray(x) ? x as Roh : {}, liste = (x: unknown, n: number): unknown[] => Array.isArray(x) ? x.slice(0, n) : [], wort = (x: unknown, n: number) => typeof x === 'string' ? x.replace(/[\p{Cc}\p{Cf}]/gu, '').slice(0, n) : '', ip = (x: unknown) => istIp(x) ? x : '', maske = (x: unknown) => istMaske(x) ? x : MASKE, zwischen = (x: unknown, a: number, b: number, sonst: number) => typeof x === 'number' && Number.isFinite(x) ? Math.min(b, Math.max(a, Math.round(x))) : sonst;
/** Seitennamen wie „index.html“ oder „bilder/hund.html“. */
export const istPfad = (x: string) => /^[\wäöüÄÖÜß-][\wäöüÄÖÜß.-]*(\/[\wäöüÄÖÜß-][\wäöüÄÖÜß.-]*){0,3}$/.test(x) && x.length <= 80;
function liesDienste(x: unknown): Dienste {
  const d = ding(x), r: Dienste = {}; if (d.web) { const w = ding(d.web); r.web = { an: !!w.an, seiten: Object.fromEntries(Object.entries(ding(w.seiten)).filter(([k, v]) => istPfad(k) && typeof v === 'string').slice(0, MAX_SEITEN).map(([k, v]) => [k, (v as string).slice(0, MAX_SEITE)])) }; }
  if (d.text) { const t = ding(d.text); r.text = { an: !!t.an, port: zwischen(t.port, 1, 65535, 5000), art: t.art === 'hand' ? 'hand' : 'echo' }; } if (d.dns) { const n = ding(d.dns); r.dns = { an: !!n.an, eintraege: liste(n.eintraege, 100).flatMap(e => Array.isArray(e) && istName(e[0]) && istIp(e[1]) ? [[e[0], e[1]] as [string, string]] : []) }; }
  if (d.dhcp) { const h = ding(d.dhcp); r.dhcp = { an: !!h.an, von: ip(h.von), bis: ip(h.bis), maske: maske(h.maske), gateway: ip(h.gateway), dns: ip(h.dns) }; } if (d.mail) { const m = ding(d.mail); r.mail = { an: !!m.an, domain: istName(m.domain) ? m.domain : '', konten: liste(m.konten, 40).flatMap(e => Array.isArray(e) && istName(e[0]) ? [[e[0], wort(e[1], 40)] as [string, string]] : []) }; } return r;
}
/** Baut den Plan aus geprüften Teilen neu auf. Unbrauchbares fällt weg. */
export function liesPlan(x: unknown, o: { breite?: number; hoehe?: number; geraete?: number } = {}): Plan {
  const { breite = BREITE, hoehe = HOEHE, geraete: hoechstens = MAX_GERAETE } = o;
  const p = ding(x); if (p.v !== 1 || !Array.isArray(p.geraete) || !Array.isArray(p.kabel)) throw new Error('In dieser Datei steckt kein Netz.'); const da = new Set<string>(), macs = new Set<string>(); let dose = false;
  const geraete = p.geraete.slice(0, hoechstens).flatMap((y): GeraetPlan[] => {
    const g = ding(y), art = g.art as Art; if (typeof g.id !== 'string' || !/^\w{1,20}$/.test(g.id) || da.has(g.id) || !Object.hasOwn(ART, String(art)) || art === 'dose' && dose) return []; da.add(g.id); if (art === 'dose') dose = true;
    const karten = art === 'switch' || art === 'dose' ? [] : liste(g.karten, art === 'router' ? 4 : 1).map((z): Karte => { const k = ding(z), mac = istMac(k.mac) && !macs.has(k.mac) && !(parseInt(k.mac.slice(0, 2), 16) & 1) ? k.mac : neueMac(Math.random); macs.add(mac); return { mac, ip: ip(k.ip), maske: maske(k.maske), ...(k.dhcp && art !== 'router' ? { dhcp: true } : {}) }; }); while (art !== 'switch' && art !== 'dose' && karten.length < (art === 'router' ? 2 : 1)) karten.push(neueKarte());
    return [{ id: g.id, art, name: wort(g.name, 24).trim() || ART[art].name, x: zwischen(g.x, 40, breite - 40, 100), y: zwischen(g.y, 40, hoehe - 50, 100), karten, gateway: ip(g.gateway), dns: ip(g.dns), routen: art === 'router' ? liste(g.routen, 40).flatMap(z => { const r = ding(z); return istIp(r.netz) && istMaske(r.maske) && istIp(r.ueber) ? [{ netz: r.netz, maske: r.maske, ueber: r.ueber }] : []; }) : [], ...(g.rip && art === 'router' ? { rip: true } : {}), dienste: art === 'switch' || art === 'dose' ? {} : liesDienste(g.dienste) }];
  });
  const belegt = new Set<string>(), von = (id: unknown) => geraete.find(g => g.id === id), kabel = p.kabel.slice(0, Math.max(200, 3 * hoechstens)).flatMap((y): KabelPlan[] => { const k = ding(y), a = von(k.a), b = von(k.b), ap = k.ap as number, bp = k.bp as number; if (!a || !b || a === b || !Number.isInteger(ap) || !Number.isInteger(bp) || ap < 0 || bp < 0 || ap >= ports(a) || bp >= ports(b) || belegt.has(`${a.id} ${ap}`) || belegt.has(`${b.id} ${bp}`)) return []; belegt.add(`${a.id} ${ap}`).add(`${b.id} ${bp}`); const v = zwischen(k.verlust, 0, 90, 0); return [{ a: a.id, ap, b: b.id, bp, ...(v ? { verlust: v } : {}) }]; });
  return { v: 1, geraete, kabel, ...(typeof p.uebung === 'string' && /^[\w-]{1,30}$/.test(p.uebung) ? { uebung: p.uebung } : {}) };
}
/** Bereich für DHCP: höchstens 250 Adressen, damit eine riesige Angabe nichts aufhält. */
export function bereich(von: string, bis: string): number[] { const a = zahl(von), b = zahl(bis); return a === null || b === null || b < a ? [] : Array.from({ length: Math.min(250, b - a + 1) }, (_, i) => a + i); }
