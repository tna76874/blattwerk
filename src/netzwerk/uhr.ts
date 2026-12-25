/** Zeit für das Netz. Im Browser läuft die echte Uhr, in Tests eine, die man vorspult. */
export interface Uhr { jetzt(): number; /** Gibt eine Funktion zurück, die den Auftrag absagt. */ nach(ms: number, f: () => void): () => void }
const sofort: (() => void)[] = []; let bote: MessageChannel | null = null;
/** Ist der Tab im Hintergrund, bremst der Browser setTimeout auf eine Sekunde. Eilige Aufträge gehen darum über einen MessageChannel, sonst antwortet das Gerät den anderen zu spät. */
function eil(f: () => void) { if (!bote) { bote = new MessageChannel(); bote.port1.onmessage = () => sofort.shift()?.(); } sofort.push(f); bote.port2.postMessage(0); }
export const echteUhr: Uhr = {
  jetzt: () => performance.now(),
  nach(ms, f) { let gilt = true; const tu = () => { if (!gilt) return; gilt = false; try { f(); } catch (e) { console.error(e); } }; if (ms <= 0) { eil(tu); return () => { gilt = false; }; } const u = setTimeout(tu, ms); return () => { gilt = false; clearTimeout(u); }; },
};
export class Probeuhr implements Uhr {
  private t = 0; private nr = 0; private l: { t: number; nr: number; f: () => void }[] = [];
  jetzt() { return this.t; }
  nach(ms: number, f: () => void) { const a = { t: this.t + Math.max(0, ms), nr: this.nr++, f }; this.l.push(a); return () => { this.l = this.l.filter(x => x !== a); }; }
  /** Spult vor und wartet nach jedem Auftrag auf offene Versprechen. */
  async laufe(ms: number, hoechstens = 200_000) { const bis = this.t + ms; for (let i = 0; i < hoechstens; i++) { for (let j = 0; j < 12; j++) await Promise.resolve(); let a: typeof this.l[number] | undefined; for (const x of this.l) if (x.t <= bis && (!a || x.t < a.t || x.t === a.t && x.nr < a.nr)) a = x; if (!a) { this.t = bis; return i; } this.l.splice(this.l.indexOf(a), 1); this.t = a.t; a.f(); } throw new Error('Das Netz kommt nicht zur Ruhe'); }
  /** Spult vor, bis das Versprechen eingelöst ist. */
  async bis<T>(p: Promise<T>, ms = 600_000): Promise<T> { let fertig = false; void p.then(() => { fertig = true; }, () => { fertig = true; }); for (let n = 0; n < ms && !fertig; n += 50) await this.laufe(50); if (!fertig) throw new Error('kommt nicht'); return p; }
}
