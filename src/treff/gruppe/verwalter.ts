/** Was die Leitung an ihrer Gruppe sieht und ändert, aufbereitet für die Oberfläche. Dazu der Leitungsschlüssel. */
import { istServer } from '../adresse'; import { b64url, vonB64 } from '../krypto'; import type { Runde } from '../treff'; import { Gruppe, type Mensch, type Regeln } from './gruppe'; import type { Gemerkt } from './lager'; import { type B, liesEinladung } from './schluessel';
export interface Nutzer { name: string; echt: string; da: boolean; wo: string; aus: boolean; leitung?: boolean }
export interface Sicht { id: string; name: string; regeln: Regeln; topologie: string; stand: number; pause: boolean; nutzer: Nutzer[]; runden: Runde[]; zeit: number }
export class Verwalter {
  private nr = 1; private wecker = new Set<() => void>(); private kappe: ReturnType<typeof setTimeout> | undefined;
  constructor(readonly g: Gruppe) { g.geregt = () => { clearTimeout(this.kappe); this.kappe = setTimeout(() => { this.nr++; const l = [...this.wecker]; this.wecker.clear(); l.forEach(f => f()); }, 120); }; }
  sicht(): Sicht {
    const g = this.g, b = g.blatt, da = g.anwesend(), n = (m: Mensch): Nutzer => ({ name: m.name, echt: m.echt, da: da.has(m.id), wo: da.get(m.id) ?? '', aus: b.aus.includes(m.name) });
    return { id: g.id, name: b.name, regeln: b.regeln, topologie: b.topologie, stand: this.nr, pause: b.pause, nutzer: [{ name: g.name, echt: '', wo: '', aus: b.aus.includes(g.name), da: true, leitung: true }, ...g.menschen.filter(m => !m.gesperrt).map(n)], runden: g.alleRunden(), zeit: g.jetzt() };
  }
  warte(ab: number, halt: AbortSignal) { return new Promise<Sicht>((ja, nein) => { if (this.nr !== ab) { ja(this.sicht()); return; } const f = () => ja(this.sicht()); this.wecker.add(f); halt.addEventListener('abort', () => { this.wecker.delete(f); nein(new Error('aus')); }, { once: true }); }); }
  async tu(was: string, d: object = {}): Promise<Sicht> {
    const g = this.g, x = d as { regeln: Regeln; topologie: string; an: boolean; name: string; minuten: number; runde: Parameters<Gruppe['neueRunde']>[0] & { id: string } }; if (!g.bereit) throw new Error('Diese Gruppe ist auf diesem Gerät noch leer. Warte, bis jemand aus der Gruppe online ist.');
    if (was === 'regeln') await g.setzeBlatt({ regeln: { ...g.blatt.regeln, ...x.regeln } }); else if (was === 'topologie') await g.setzeBlatt({ topologie: x.topologie }); else if (was === 'pause') await g.setzeBlatt({ pause: x.an }); else if (was === 'ausfall') await g.setzeBlatt({ aus: [...g.blatt.aus.filter(n => n !== x.name), ...(x.an ? [x.name] : [])] });
    else if (was === 'runde.neu') await g.neueRunde(x.runde, x.minuten); else if (was === 'runde.ende' || was === 'runde.weg') await g.beendeRunde(x.runde.id, was === 'runde.weg'); else throw new Error('Das geht nicht'); this.nr++; return this.sicht();
  }
}
/** Leitungsschlüssel als Text: Server, Name und Wurzel. Wer ihn hat, leitet die Gruppe. */
export const schreibeLeitung = (server: string[], name: string, w: B) => `blattwerk-leitung!${server.join('!')}!${b64url(new TextEncoder().encode(name) as B)}!${b64url(w)}`;
export function liesLeitung(t: string): { server: string[]; name: string; wurzel: B } | null { const p = t.match(/blattwerk-leitung!(\S+)/)?.[1].split('!') ?? [], w = p.pop() ?? '', n = p.pop() ?? ''; if (!p.length || !p.every(istServer) || !/^[\w-]{43}$/.test(w)) return null; try { return { server: p, name: new TextDecoder().decode(vonB64(n)), wurzel: vonB64(w) as B }; } catch { return null; } }
export async function oeffneGemerkt(x: Gemerkt): Promise<Gruppe> { const e = x.einladung && await liesEinladung(x.einladung); if (!e) throw new Error('Auf diesem Gerät fehlt der Schlüssel dieser Gruppe.'); return Gruppe.oeffne(e, x.wurzel ? { wurzel: vonB64(x.wurzel) as B } : {}); }
