/** Verwaltung eines Treffpunkts: dieselben Aufträge an das Programm auf diesem Rechner (localhost) und an einen Server (mit OIDC angemeldet). */
import { netzweg } from '../notizbuch/bruecke'; import { serverAdresse, type Ziel } from './leitung'; import { sha, b64url, wuerfle } from './krypto'; import type { Runde } from './treff'; import type { Nachricht } from '../netz/netz';
export interface Nutzer { name: string; echt: string; geprueft: number; wie: string; da: boolean; seit: number; wo: string; woher: string; abfrage: string; zuletzt: number; bytes: number; aus: boolean; leitung?: boolean }
export interface Zettel { code: string; name: string; konto?: string; zeit?: number }
export interface Regeln { nurGeprueft: boolean; neue: boolean; dienste: Record<string, boolean> }
export interface Sicht { id: string; name: string; offen: boolean; pin: string; pinAb: number; link: string; linkAb: number; regeln: Regeln; topologie: string; stand: number; pause: boolean; nutzer: Nutzer[]; zettel: Zettel[]; runden: Runde[]; zeit: number; kannInternet: boolean }
export interface Verwalter { art: 'host' | 'server'; name: string; ziel: () => Ziel; tu(was: string, d?: object): Promise<Sicht>; dabei(d: { raum: string; pub?: string; buendel?: string }): Promise<{ buendel?: string; schein?: string }>; raeume(): Promise<Sicht[]>; warte(raum: string, ab: number, halt: AbortSignal): Promise<Sicht>; pakete(raum: string, ab: number): Promise<Nachricht[]> }
export class Abgemeldet extends Error {}
function verwalter(basis: string, token: () => string, art: Verwalter['art'], name: string, ziel: () => Ziel): Verwalter {
  const ruf = async <T>(pfad: string, body?: object, signal?: AbortSignal): Promise<T> => { let a: Response; const kopf: Record<string, string> = body ? { 'Content-Type': 'application/json' } : {}, t = token(); if (t) kopf.Authorization = 'Bearer ' + t; try { a = await fetch(basis + pfad, { method: body ? 'POST' : 'GET', headers: kopf, body: body && JSON.stringify(body), signal }); } catch (e) { if (signal?.aborted) throw e; throw new Error(art === 'host' ? 'Das Treffpunkt-Programm antwortet nicht. Ist sein Fenster noch offen?' : 'Der Server antwortet nicht.'); } if (a.status === 401 || a.status === 409) throw new Abgemeldet(await a.text()); if (!a.ok) throw new Error(await a.text()); return await a.json() as T; };
  return { art, name, ziel, tu: (w, d = {}) => ruf('/v/' + w, d), dabei: d => ruf('/v/dabei', d), raeume: () => ruf('/v/raeume', {}), warte: (r, ab, halt) => ruf(`/warte?raum=${r}&ab=${ab}`, undefined, halt), pakete: (r, ab) => ruf(`/pakete?raum=${r}&ab=${ab}`) };
}
// ---- Programm auf diesem Rechner
export interface HostStand { name: string; version: string; protokoll: number; treff: boolean; datenbank: boolean; finger: string; adressen: { name: string; adresse: string }[]; port: string; datei: string }
export const hostStand = async (): Promise<HostStand | null> => { try { const a = await fetch(netzweg.bruecke + '/'); const z = await a.json() as HostStand; return a.ok ? z : null; } catch { return null; } };
export async function hostTu(was: 'oeffne' | 'schliesse' | 'loesche', d: object = {}): Promise<HostStand> { const a = await fetch(`${netzweg.bruecke}/${was}`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(d) }); if (!a.ok) throw new Error(await a.text()); return await a.json() as HostStand; }
export const hostVerwalter = (h: HostStand) => verwalter(netzweg.bruecke, () => '', 'host', 'dieser Computer', () => ({ art: 'host', adressen: h.adressen.slice(0, 6).map(a => `${a.adresse}:${h.port}`), finger: h.finger }));
// ---- Server
interface Anmeldung { server: string; token: string; wer: string; bis: number }
const MERK = 'treffserver', LAUF = 'treffserver:lauf';
export const angemeldet = (): Anmeldung | null => { try { const a = JSON.parse(sessionStorage.getItem(MERK) ?? '') as Anmeldung; return a.bis > Date.now() ? a : null; } catch { return null; } };
export const serverVerwalter = (a: Anmeldung) => verwalter(serverAdresse(a.server), () => a.token, 'server', a.server, () => ({ art: 'server', adressen: [a.server], finger: '' }));
/** Zur Anmeldung beim Server: Nur diese Seite kennt das Geheimnis, mit dem sich der Schein nachher einlösen lässt. */
export async function geheZurAnmeldung(server: string) {
  let a: Response; try { a = await fetch(serverAdresse(server) + '/'); } catch { throw new Error('Dieser Server antwortet nicht, oder er lässt diese Webseite nicht zu.'); } const z = a.ok ? await a.json() as { name: string; server?: boolean } : null; if (z?.name !== 'blattwerk-treffpunkt' || !z.server) throw new Error('Unter dieser Adresse läuft kein Treffpunkt.');
  const geheim = b64url(wuerfle(32)); sessionStorage.setItem(LAUF, JSON.stringify({ server, geheim })); location.href = `${serverAdresse(server)}/anmelden?zurueck=${encodeURIComponent(location.href.split('#')[0].split('?')[0])}&pruef=${await sha(geheim)}`;
}
export async function loeseEin(schein: string): Promise<void> {
  let l: { server: string; geheim: string }; try { l = JSON.parse(sessionStorage.getItem(LAUF) ?? '') as typeof l; } catch { throw new Error('Diese Anmeldung gehört nicht zu diesem Tab. Melde dich noch einmal an.'); } sessionStorage.removeItem(LAUF);
  const a = await fetch(serverAdresse(l.server) + '/schein', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ schein, geheim: l.geheim }) }); if (!a.ok) throw new Error(await a.text()); sessionStorage.setItem(MERK, JSON.stringify({ server: l.server, ...await a.json() as object }));
}
export async function meldeAb() { const a = angemeldet(); sessionStorage.removeItem(MERK); if (a) await fetch(serverAdresse(a.server) + '/abmelden', { method: 'POST', headers: { 'Content-Type': 'application/json', Authorization: 'Bearer ' + a.token }, body: '{}' }).catch(() => 0); }
