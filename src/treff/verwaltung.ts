/** Zugang zu einem Server für die Lehrkraft: Gruppen öffnen, auflisten, löschen. Mehr gibt es dort nicht zu verwalten. Ob der Server auf diesem Computer
 *  läuft (Zugang hat, wer davor sitzt) oder im Internet (Anmeldung mit OIDC), ist danach gleich. */
import { netzweg } from '../notizbuch/bruecke'; import { schreibeServer, webAdresse } from './adresse'; import { anmeldung, MERK } from './anmeldung'; import { b64, b64url, sha, wuerfle } from './krypto'; import type { Wurzel } from './gruppe/schluessel';
export const PROTOKOLL = 2;
export interface Zugang { /** Siehe adresse.ts. */ server: string; wer: string; ruf<T>(was: 'auf' | 'weg' | 'liste', d?: object): Promise<T>; /** Mit Anmeldung holen, mit d als POST. */ hol(pfad: string, d?: object): Promise<Response> }
export class Abgemeldet extends Error {}
const zugang = (basis: string, server: string, wer: string, token = ''): Zugang => ({ server, wer, async hol(pfad: string, d?: object) {
  let a: Response; try { a = await fetch(basis + pfad, { method: d ? 'POST' : 'GET', headers: { ...(d ? { 'Content-Type': 'application/json' } : {}), ...(token ? { Authorization: 'Bearer ' + token } : {}) }, body: d && JSON.stringify(d) }); } catch { throw new Error('Der Server antwortet nicht.'); }
  if (a.status === 401) throw new Abgemeldet('Deine Anmeldung ist abgelaufen. Melde dich noch einmal an.'); if (!a.ok) throw new Error(await a.text()); return a;
}, async ruf<T>(was: string, d: object = {}) { return await (await this.hol('/gruppen/' + was, d)).json() as T; } });
/** Öffnet eine Gruppe an diesem Server. Schon offen ist auch gut. */
export async function oeffneAm(z: Zugang, w: Wurzel): Promise<void> { const { serverName } = await import('./adresse'); if (await z.ruf<string>('auf', { pub: b64(w.pub), zeichen: w.server('auf', serverName(z.server)) }) !== w.gruppe) throw new Error('Der Server hat unerwartet geantwortet.'); }

// ---- auf diesem Computer
export interface HostStand { name: string; version: string; protokoll: number; server: string; adressen: { name: string; adresse: string }[]; port: string; /** Das Programm kann zu Luanti-Servern weiterleiten. */ luanti?: boolean }
export const hostStand = async (): Promise<HostStand | null> => { try { const a = await fetch(netzweg.bruecke + '/'); return a.ok ? await a.json() as HostStand : null; } catch { return null; } };
export async function hostTu(was: 'starte' | 'schliesse'): Promise<HostStand> { const a = await fetch(`${netzweg.bruecke}/${was}`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: '{}' }); if (!a.ok) throw new Error(await a.text()); return await a.json() as HostStand; }
/** Luanti-Server, die das Programm auf diesem Rechner erreichen darf. Adressen nennt es nie zurück. */
export async function hostLuanti(was: 'liste' | 'frei' | 'weg', x: object = {}): Promise<{ id: string; name: string }[]> { const a = await fetch(`${netzweg.bruecke}/luanti/${was}`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(x) }); if (!a.ok) throw new Error(await a.text()); return await a.json() as { id: string; name: string }[]; }
export const hostZugang = (h: HostStand): Zugang | null => h.server && h.adressen.length ? zugang(netzweg.bruecke, schreibeServer(h.adressen.map(a => `${a.adresse}:${h.port}`), h.server), 'dieser Computer') : null;
// ---- im Internet
const LAUF = 'treffserver:lauf';
export const netzZugang = (): Zugang | null => { const a = anmeldung(); return a && zugang(webAdresse(a.server), a.server, a.wer, a.token); };
/** Nur diese Seite kennt das Geheimnis, mit dem sich der Schein nach der Anmeldung einlösen lässt. zurueck: wohin es danach geht, „#/fach/mathe“. */
export async function geheZurAnmeldung(server: string, zurueck = '') {
  let a: Response; try { a = await fetch(webAdresse(server) + '/'); } catch { throw new Error('Dieser Server antwortet nicht, oder er lässt diese Webseite nicht zu.'); } const z = a.ok ? await a.json() as { name: string; server?: string; protokoll?: number } : null; if (z?.name !== 'blattwerk-treffpunkt') throw new Error('Unter dieser Adresse läuft kein Blattwerk-Server.'); if (z.protokoll !== PROTOKOLL) throw new Error('Server und Website passen nicht zusammen. Bring den Server auf den neuesten Stand.'); if (z.server !== server) throw new Error(`Dieser Server heißt ${z.server}. Gib genau diese Adresse ein.`);
  const geheim = b64url(wuerfle(32)); sessionStorage.setItem(LAUF, JSON.stringify({ server, geheim, zurueck })); location.href = `${webAdresse(server)}/anmelden?zurueck=${encodeURIComponent(location.href.split('#')[0].split('?')[0])}&pruef=${await sha(geheim)}`;
}
/** Liefert die Seite, auf der die Anmeldung begonnen hat. */
export async function loeseEin(schein: string): Promise<string> {
  let l: { server: string; geheim: string; zurueck?: string }; try { l = JSON.parse(sessionStorage.getItem(LAUF) ?? '') as typeof l; } catch { throw new Error('Diese Anmeldung gehört nicht zu diesem Tab. Melde dich noch einmal an.'); } sessionStorage.removeItem(LAUF);
  const a = await fetch(webAdresse(l.server) + '/schein', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ schein, geheim: l.geheim }) }); if (!a.ok) throw new Error(await a.text()); sessionStorage.setItem(MERK, JSON.stringify({ server: l.server, ...await a.json() as object })); dispatchEvent(new Event('lehrkraft')); return l.zurueck?.startsWith('#/') ? l.zurueck : '';
}
export async function meldeAb() { const a = anmeldung(); sessionStorage.removeItem(MERK); dispatchEvent(new Event('lehrkraft')); if (a) await fetch(webAdresse(a.server) + '/abmelden', { method: 'POST', headers: { 'Content-Type': 'application/json', Authorization: 'Bearer ' + a.token }, body: '{}' }).catch(() => 0); }
