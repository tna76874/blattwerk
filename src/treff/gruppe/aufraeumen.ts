/** Beim Öffnen der Seite: Wurde eine Gruppe gelöscht, verschwindet auch alles, was hier von ihr liegt. Es genügt, dass ein Server der Gruppe das sagt.
 *  Unbekanntes und Unerreichbares bleibt. */
import { gruppenstand } from './funk'; import { GRUPPEN, lager } from './lager';
export async function raeumeAuf(): Promise<void> { try { const l = lager(), da = await l.gruppen(); await Promise.all(da.map(async g => { if ((await Promise.all(g.server.map(s => gruppenstand(s, g.id)))).includes('weg')) await l.loesche(g.id); })); if (!(await l.gruppen()).length) localStorage.removeItem(GRUPPEN); } catch { /* beim nächsten Mal */ } }
