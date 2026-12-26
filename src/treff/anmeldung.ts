/** Anmeldung der Lehrkraft beim Treffpunkt-Server und der Server, der zu dieser Website gehört. Klein gehalten, weil jede Seite es lädt. */
import { liesServer } from './adresse';
export interface Anmeldung { server: string; token: string; wer: string; bis: number; /** Der Server gibt dieser Person Arbeitsblätter und Lösungen. */ material?: boolean }
export const MERK = 'treffserver';
export const anmeldung = (): Anmeldung | null => { try { const a = JSON.parse(sessionStorage.getItem(MERK) ?? '') as Anmeldung; return a.bis > Date.now() ? a : null; } catch { return null; } };
export const hatMaterial = () => !!anmeldung()?.material;
let server = '';
/** Der eingetragene Treffpunkt, sonst leer. Dann gibt es oben den Anmeldeknopf. */
export const eigenerServer = () => server;
/** einstellungen.json liegt neben der Website. Im Docker-Image kommt sie aus BLATTWERK_TREFFPUNKT (docs/DOCKER.md). */
export async function ladeEinstellungen(): Promise<void> { try { const a = await fetch('einstellungen.json', { cache: 'no-cache' }), t = a.ok ? (await a.json() as { treffpunkt?: unknown }).treffpunkt : ''; if (typeof t === 'string' && liesServer(t)?.art === 'internet') server = t; } catch { /* ohne eigenen Server */ } }
