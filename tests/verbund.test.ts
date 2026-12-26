import { ORT } from './ort'; import { existsSync, readFileSync, writeFileSync } from 'node:fs'; import { describe, expect, it } from 'vitest'; import { ausBytes, type Kern } from '../src/lernmodell/kern'; import { alsText } from '../src/los/bericht';
const WASM = 'src/lernmodell/lernmodell.wasm', tag = 20812, auf = async (f: string) => (await ausBytes(readFileSync(WASM), ORT, f))!;
/** Lesestoff je Vorlage, aus der öffentlichen Aufgabe selbst bestimmt: ab 100 Zeichen Text, bei Auswahlfragen ab 240 Zeichen mit den Antworten. Eine Zeichnung zählt 20 Zeichen, nicht mit ihren Angaben. */
import { load } from 'js-yaml'; type V = { text?: unknown; loesung?: unknown; felder?: unknown; fragen?: unknown[] };
const texte = new Map<string, V>(); for (const [d, v] of [['training/mathe', ''], ['training/diagnose', 'd']] as const) for (let k = 5; k <= 11; k++) { const p = `${d}/${k}.yaml`; if (existsSync(p)) for (const [nr, l] of Object.entries(load(readFileSync(p, 'utf8')) as Record<string, V[]>)) if (Array.isArray(l)) l.forEach((x, i) => texte.set(`${v}${k}:${nr}:${i}`, x)); }
const zeichen = (x: unknown): number => Array.isArray(x) ? x.reduce((n: number, y) => n + zeichen(y), 0) : String(x ?? '').replace(/!\[[^\]]*\]\(skizze:\S*\)/g, ' '.repeat(20)).length, je = (x: unknown) => zeichen(x) / (Array.isArray(x) && x.length || 1);
const lang = (v: string) => { const x = texte.get(v); return !!x && (x.loesung !== undefined || x.felder !== undefined ? je(x.text) >= 100 : !!x.fragen && Math.round(je(x.text) + je(x.fragen)) >= 240); };
const uebe = (k: Kern, n: number, richtig: (v: string, i: number) => boolean) => { for (let i = 0; i < n; i++) { const v = k.naechste(tag).v; k.antwort(tag, { v, anteil: richtig(v, i) ? 1 : 0, angesehen: false, werte: {}, eingaben: [], signale: { ms: 25000 + 900 * (i % 7), erste: 8000, tasten: 3, geloescht: 0, wechsel: 0, weg: 0, optionen: [] } }); } };
describe.skipIf(!existsSync(WASM))('Ein Netz über alle Fächer', () => {
  /* Nur in der CI: Ein eigener Bau zum Ausprobieren darf auf localhost laufen, der veröffentlichte nicht. */
  it.skipIf(!process.env.CI)('öffnet nicht auf localhost', async () => { for (const o of ['localhost', '127.0.0.1', '']) for (const f of ['mathe', 'deutsch', 'physik']) expect(await ausBytes(readFileSync(WASM), o, f)).toBeNull(); expect(await auf('mathe')).toBeTruthy(); });
  it('Scheitern nur an langen Aufgaben führt zum Lesen in Deutsch, allgemeine Schwäche nicht', async () => {
    let gut = 0, falsch = 0; const alle: string[] = [];
    for (let s = 1; s <= 8; s++) { const a = await auf('mathe'), b = await auf('mathe'); a.neu(s); b.neu(s); uebe(a, 45, (v, i) => !lang(v) && i % 9 !== 4); uebe(b, 45, (_, i) => (i * 7 + s) % 5 < 2); const x = a.stand(tag).anderswo; if (x.some(y => y.fach === 'deutsch')) { gut++; alle.push(alsText(a.sichern())); } falsch += b.stand(tag).anderswo.length; }
    expect(gut).toBeGreaterThanOrEqual(6); expect(falsch).toBeLessThanOrEqual(1); if (process.env.STAENDE) writeFileSync(process.env.STAENDE, JSON.stringify(alle));
  }, 40000);
  it('nimmt nur echte Stände an und übersteht neu() und laden()', async () => {
    const m = await auf('mathe'); m.neu(1); uebe(m, 20, v => !lang(v)); const d = await auf('deutsch'); expect(d.verbinde('mathe', m.sichern(), tag)).toBe(true); expect(d.verbinde('mathe', new Uint8Array([1, 2, 3]), tag)).toBe(false); expect(d.verbinde('kochen', m.sichern(), tag)).toBe(false);
    d.neu(3); uebe(d, 10, () => true); const e = await auf('deutsch'); e.verbinde('mathe', m.sichern(), tag); expect(e.laden(d.sichern())).toBe(true); expect(e.stand(tag)).toEqual(d.stand(tag));
  });
});
