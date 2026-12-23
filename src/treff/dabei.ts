/** Die Leitung ist selbst Mitglied ihres Raums, damit man mit ihr schreiben kann. Ihre Schlüssel liegen verschlüsselt im Treffpunkt,
 *  der Code dazu nur in diesem Browser. So kann auch ein Server ihre Nachrichten nicht lesen. */
import { ausRettung, type Bund, neuerBund, neuerRettungscode, packe, packeAus } from './krypto'; import { treff } from './treff'; import type { Sicht, Verwalter } from './verwaltung';
export class AndererBrowser extends Error {}
const platz = (v: Verwalter) => `treffleitung:${v.art === 'host' ? 'host' : v.name}`;
export const leitungscode = (v: Verwalter) => { try { return localStorage.getItem(platz(v)) ?? ''; } catch { return ''; } };
const riegel = async (code: string, raum: string) => (await ausRettung(code, raum, 'leitung')).riegel;
/** neu: Wer den Code nicht mehr hat, fängt mit neuen Schlüsseln an. Alte Nachrichten bleiben dann verschlossen. */
export async function dabei(v: Verwalter, r: Sicht, code = leitungscode(v), neu = false): Promise<void> {
  const { buendel } = await v.dabei({ raum: r.id }); let bund: Bund | null = null;
  if (buendel && code) try { bund = await packeAus(buendel, await riegel(code, r.id)); } catch { /* anderer Code */ }
  if (buendel && !bund) { if (!neu) throw new AndererBrowser(code && code !== leitungscode(v) ? 'Dieser Code passt nicht.' : ''); code = leitungscode(v); }
  if (!bund) { code ||= neuerRettungscode(); bund = await neuerBund(); }
  try { localStorage.setItem(platz(v), code); } catch { /* dann fragt er beim nächsten Mal */ }
  const { schein } = await v.dabei({ raum: r.id, pub: bund.pub, buendel: await packe(bund, await riegel(code, r.id)) }); await treff.leite(v.ziel(), { raum: r.name, id: r.id, neue: r.regeln.neue }, bund, schein!);
}
