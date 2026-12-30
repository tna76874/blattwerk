/** Beim Öffnen der Seite: Hat die Leitung eine Gruppe gelöscht, verschwindet auch alles, was hier von ihr liegt. Es genügt, dass ein Server ihre Quittung
 *  zeigt. Behauptet er es nur, bleibt alles hier. Unbekanntes und Unerreichbares bleibt. */
import { gruppenstand } from './funk'; import { GRUPPEN, lager } from './lager'; import { echteQuittung } from './schluessel';
export async function raeumeAuf(): Promise<void> { try { const l = lager(), da = await l.gruppen(); await Promise.all(da.map(async g => { for (const x of await Promise.all(g.server.map(s => gruppenstand(s, g.id)))) if (x?.stand === 'weg' && await echteQuittung(g.id, x.quittung)) { await l.loesche(g.id); break; } })); if (!(await l.gruppen()).length) localStorage.removeItem(GRUPPEN); } catch { /* beim nächsten Mal */ } }
