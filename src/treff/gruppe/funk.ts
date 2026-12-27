/** Verbindung einer Gruppe zu einem Server. Er sieht nur Kennungen, Zeiten und Größen; was in den Paketen steckt, ist schon verschlüsselt. */
import { serverName } from '../adresse'; import { b64 } from '../krypto'; import { type Kanal, oeffneKanal } from '../leitung'; import { type Einladung, kennung, serverZeichen, tuerPub } from './schluessel';
export interface Ohr { da(ich: number, wer: { nr: number; id: string }[], zeit: number): void; kommt(nr: number, id: string): void; geht(nr: number): void; von(nr: number, d: string): void; getrennt(): void; nein(grund: string): void; geloescht(): void;
  /** Nummer der eigenen Tür für die Einwahl mit PIN, und wer daran klopft. */ tuer(nr: string): void; klopf(nr: number, d: string): void; /** Jemand anderes hat eine Marke geändert. */ marke?(m: Zettel): void }
/** Ein kleiner versiegelter Zettel mit Nummer, den der Server für die Gruppe aufhebt. Ersetzen kann ihn nur, wer die jetzige Nummer nennt. nr 0: gibt es nicht. */
export interface Zettel { name: string; nr: number; marke: string }
type Zeichne = (zweck: string, ...t: string[]) => string;
export interface Funk { an(nr: number, d: string): void; stau(): number; leitung(was: 'sperre' | 'loesche', zeichne: Zeichne, ids?: string[]): void; tuer(zeichne: Zeichne, nr: string): void; /** Liest (nr -1), hält oder ersetzt einen Zettel. Wirft, wenn keine Antwort kommt. */ marke(x: { name: string; nr: number; marke?: string; halt?: boolean; frei?: boolean }, zeichne?: Zeichne): Promise<Zettel & { ok: boolean; grund: string }>; zu(): void }
export type Funker = (e: Einladung, server: string, ohr: Ohr) => Promise<Funk>;
interface Meldung { t: string; nonce: string; nr: number; id: string; wer?: { nr: number; id: string }[]; zeit: number; d: string; f: string; name?: string; marke?: string; frage?: string; ok?: boolean }
const lies = (t: string): Meldung | null => { try { return JSON.parse(t) as Meldung; } catch { return null; } };
export const funke: Funker = async (e, server, ohr) => {
  const g = await kennung(e.pub), name = serverName(server), k = await oeffneKanal(server); let nonce = '', aus = false, fragen = 0; const wartet = new Map<string, { ja: (x: Meldung) => void; nein: (e: Error) => void }>(), ende = () => { wartet.forEach(w => w.nein(new Error('getrennt'))); wartet.clear(); if (aus) return; aus = true; ohr.getrennt(); }, sag = (x: object) => void k.schreib(JSON.stringify(x)).catch(() => 0);
  k.ende = ende; k.nimm = m => {
    const x = lies(m); if (!x || aus) return;
    if (x.t === 'frage' && !nonce) { nonce = x.nonce; sag({ t: 'hallo', gruppe: g, id: e.id, pub: b64(tuerPub(e.tuer)), pass: b64(e.pass), zeichen: serverZeichen(e.tuer, 'beweis', name, nonce, g, e.id) }); }
    else if (x.t === 'da') ohr.da(x.nr, x.wer ?? [], x.zeit); else if (x.t === 'kommt') ohr.kommt(x.nr, x.id); else if (x.t === 'geht') ohr.geht(x.nr); else if (x.t === 'von') { if (typeof x.d === 'string') ohr.von(x.nr, x.d); }
    else if (x.t === 'marke') { const w = x.frage && wartet.get(x.frage); if (w) { wartet.delete(x.frage!); w.ja(x); } else if (!x.frage && typeof x.name === 'string') ohr.marke?.({ name: x.name, nr: x.nr || 0, marke: x.marke ?? '' }); }
    else if (x.t === 'tuer') ohr.tuer(x.id); else if (x.t === 'klopf') { if (typeof x.d === 'string') ohr.klopf(x.nr, x.d); }
    else if (x.t === 'nein') { aus = true; k.zu(); ohr.nein(x.f); } else if (x.t === 'geloescht') { aus = true; k.zu(); ohr.geloescht(); } else if (x.t === 'fehler') console.warn('Server:', x.f);
  };
  return { an: (nr, d) => sag({ t: 'an', an: nr, d }), stau: () => k.stau(), leitung: (was, zeichne, ids = []) => sag({ t: was, ids, zeichen: zeichne(was, name, nonce, g, ...ids) }), tuer: (zeichne, nr) => sag({ t: 'tuer', id: nr, zeichen: zeichne('tuer', name, nonce, g) }),
    marke: (x, zeichne) => new Promise<Meldung>((ja, nein) => { if (aus) { nein(new Error('getrennt')); return; } const frage = String(++fragen), u = setTimeout(() => { wartet.delete(frage); nein(new Error('Der Server antwortet nicht')); }, 6000), marke = x.marke ?? ''; wartet.set(frage, { ja: m => { clearTimeout(u); ja(m); }, nein: e => { clearTimeout(u); nein(e); } }); sag({ t: 'marke', ...x, marke, frage, ...(zeichne ? { zeichen: zeichne('marke', name, nonce, g, x.name, String(x.nr), marke) } : {}) }); }).then(m => ({ name: x.name, nr: m.nr || 0, marke: m.marke ?? '', ok: !!m.ok, grund: m.f ?? '' })),
    zu: () => { aus = true; wartet.forEach(w => w.nein(new Error('getrennt'))); wartet.clear(); k.zu(); } };
};
/** Fragt ohne Ausweis, ob es die Gruppe noch gibt. null: Server nicht erreichbar. */
export async function gruppenstand(server: string, id: string): Promise<'da' | 'weg' | 'unbekannt' | null> {
  let k: Kanal; try { k = await oeffneKanal(server); } catch { return null; }
  return new Promise(ja => { const fertig = (x: 'da' | null) => { clearTimeout(uhr); k.zu(); ja(x); }, uhr = setTimeout(() => fertig(null), 8000); k.ende = () => fertig(null); k.nimm = m => { const x = lies(m); if (x?.t === 'frage') void k.schreib(JSON.stringify({ t: 'stand', gruppe: id })).catch(() => 0); else if (x?.t === 'stand') fertig(x.f as 'da'); }; });
}
