/** Einwahl mit Adresse und PIN. Sie geht nur, solange die Leitung ihr Blattwerk offen hat: Ihr Browser prüft die PIN und schickt der Person ihre
 *  persönliche Einladung. Der Server reicht nur durch. Beide beweisen einander die PIN (PAKE), erraten lässt sie sich nur durch Klopfen.
 *  Die PIN besteht aus der Nummer der Tür (kennt der Server) und sechs geheimen Ziffern (kennt er nicht). */
import { aes, auf, b64, bytes, gleich, PinSeite, text, vonB64, wuerfle, zu } from '../krypto'; import { type Kanal, oeffneKanal } from '../leitung';
const WO = (nr: string) => `tuer ${nr}`, VERSUCHE = 20; type B = Uint8Array<ArrayBuffer>;
export const neuePin = () => { let s = ''; while (s.length < 6) { const x = wuerfle(1)[0]; if (x < 250) s += x % 10; } return s; };
export const schoen = (p: string) => p.replace(/(\d+)(\d{3})(\d{3})$/, '$1 $2 $3');
const KEINE = 'Von deiner Lehrkraft kommt keine Antwort. Ihr Blattwerk muss gerade offen sein.';

export async function waehleEin(server: string, pin: string, name: string, kanal: (s: string) => Promise<Kanal> = s => oeffneKanal(s, !s.includes('~') ? false : true)): Promise<string> {
  const p = pin.replace(/\D/g, ''); if (p.length < 8 || p.length > 11) throw new Error('Die PIN hat mindestens acht Ziffern.'); if (name.trim().length < 2) throw new Error('Gib deinen Namen ein, damit deine Lehrkraft weiß, wer du bist.');
  const nr = p.slice(0, -6), k = await kanal(server), da: { t: string; d: string; f: string }[] = []; let wach = () => {}, aus = false; k.ende = () => { aus = true; wach(); }; k.nimm = m => { da.push(JSON.parse(m)); wach(); };
  const naechste = async (t: string) => { const bis = Date.now() + 25_000; for (;;) { const x = da.shift(); if (x?.t === 'nein') throw new Error(x.f); if (x?.t === t) return x.d; if (x) continue; if (aus || Date.now() >= bis) throw new Error(KEINE); await new Promise<void>(r => { const u = setTimeout(r, bis - Date.now()); wach = () => { clearTimeout(u); r(); }; }); } }, sag = (x: object) => k.schreib(JSON.stringify({ t: 'klopf', id: nr, d: JSON.stringify(x) }));
  try {
    await naechste('frage'); const gast = wuerfle(16); await sag({ g: b64(gast) }); const a = JSON.parse(await naechste('klopf')) as { h: string; y: string }, s = await PinSeite.neu(p.slice(-6), WO(nr), gast, vonB64(a.h)), g = await s.geheimnis(vonB64(a.y), s.y, vonB64(a.y)), schl = await aes(g.umschlag);
    await sag({ y: b64(s.y), b: b64(g.gast), n: b64(await zu(schl, bytes(name.trim().slice(0, 60)), 'name')) }); const r = JSON.parse(await naechste('klopf')) as { b?: string; u?: string; f?: string }; if (r.f) throw new Error(r.f);
    if (!gleich(vonB64(r.b!), g.host)) throw new Error('Achtung: Hier antwortet nicht deine Lehrkraft. Sag ihr Bescheid.'); const u = JSON.parse(text(await auf(schl, vonB64(r.u!), 'einladung'))) as { link?: string; f?: string }; if (!u.link) throw new Error(u.f ?? 'Das hat nicht geklappt.'); return u.link;
  } finally { k.zu(); }
}

/** Die Seite der Leitung. gib liefert die Einladung zu einem Namen oder wirft den Grund, warum es keine gibt. */
export class Pforte {
  falsch = 0; private reihe: Promise<unknown> = Promise.resolve(); private gaeste = new Map<string, { gast: B; host: B; seite: PinSeite }>();
  constructor(readonly pin: string, readonly bis: number, private gib: (name: string) => Promise<string>, private zuviel: () => void) {}
  /** Einer nach dem anderen: Sonst kämen viele gleichzeitig an der Grenze für falsche PINs vorbei. */
  klopf(server: string, tuer: string, nr: number, d: string): Promise<object | null> { const p = this.reihe.then(() => this.klopf_(server, tuer, nr, d)).catch(() => ({ f: 'Die PIN stimmt nicht.' })); this.reihe = p; return p; }
  private async klopf_(server: string, tuer: string, nr: number, d: string): Promise<object | null> {
    const k = `${server} ${nr}`, da = this.gaeste.get(k); let x: { g?: string; y?: string; b?: string; n?: string }; try { x = JSON.parse(d); } catch { return null; } if (this.falsch >= VERSUCHE || Date.now() > this.bis) return { f: 'Diese PIN gilt nicht mehr.' };
    if (!da) { const gast = vonB64(String(x.g)), host = wuerfle(16) as B; if (gast.length !== 16) return null; if (this.gaeste.size > 200) this.gaeste.clear(); const seite = await PinSeite.neu(this.pin, WO(tuer), gast, host); this.gaeste.set(k, { gast, host, seite }); return { h: b64(host), y: b64(seite.y) }; }
    this.gaeste.delete(k); let g: Awaited<ReturnType<PinSeite['geheimnis']>> | null = null; try { const y = vonB64(String(x.y)), h = await da.seite.geheimnis(y, y, da.seite.y); if (gleich(vonB64(String(x.b)), h.gast)) g = h; } catch { /* unzulässig */ }
    if (!g) { if (++this.falsch >= VERSUCHE) this.zuviel(); return { f: 'Die PIN stimmt nicht.' }; }
    const schl = await aes(g.umschlag); let u: { link?: string; f?: string }; try { u = { link: await this.gib(text(await auf(schl, vonB64(String(x.n)), 'name')).replace(/\s+/g, ' ').trim().slice(0, 60)) }; } catch (e) { u = { f: (e as Error).message }; } return { b: b64(g.host), u: b64(await zu(schl, bytes(JSON.stringify(u)), 'einladung')) };
  }
}
