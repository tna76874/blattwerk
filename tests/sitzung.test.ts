import { beforeEach, describe, expect, it, vi } from 'vitest'; import { neueste, packeCode, sichte } from '../src/los/kodierung'; import { getrennt, gueltig, halte, idFuerNeustart, neueId, SITZUNG } from '../src/los/sitzung';
/** Bericht, von dem hier nur Nummer und Punkte zählen */
const b = (karte: number, punkte: number) => new Uint8Array([76, 66, 4, 7, punkte & 255, punkte >> 8, karte & 255, karte >> 8, 0, 0, 0, 0, 0]), code = (id: string, zeit: number, karte: number, punkte: number) => packeCode(b(karte, punkte), [], { id, zeit });
describe('Neu anfangen, ohne zu fragen', () => {
  beforeEach(() => { const M = new Map<string, string>(); vi.stubGlobal('localStorage', { getItem: (k: string) => M.get(k) ?? null, setItem: (k: string, w: string) => void M.set(k, w), removeItem: (k: string) => void M.delete(k) }); });
  it('in derselben Sitzung bleibt die Kennung, auch bei anderer Klassenstufe, später nicht', () => { const id = neueId(); halte('mathe', id, 1000); expect(idFuerNeustart('mathe', 1001)).toBe(id); expect(idFuerNeustart('mathe', 1000 + SITZUNG)).toBe(id); expect(idFuerNeustart('mathe', 1001 + SITZUNG)).not.toBe(id); expect(idFuerNeustart('deutsch', 1001)).not.toBe(id); });
});
describe('Einsammeln', () => {
  const id = neueId(), alt = code(id, 100, 1, 900), neu = code(id, 130, 2, 800), klick = code(id, 140, 3, 60);
  it('es zählt der letzte brauchbare Durchgang', () => { expect(neueste([alt, neu])).toEqual([neu]); expect(neueste([neu, alt])).toEqual([neu]); expect(neueste([alt, klick])).toEqual([alt]); });
  it('nur kurze Durchgänge: der mit den meisten ernsthaften Antworten', () => { const x = code(id, 150, 4, 200); expect(neueste([x, klick, code(id, 160, 5, 20)])).toEqual([x]); });
  it('die Lehrkraft erfährt es und kann zwei Personen daraus machen', () => { expect(sichte([alt, neu]).mehrfach).toEqual([{ id, durchgaenge: 2 }]); expect(sichte([alt, neu], undefined, [id]).codes).toHaveLength(2); const g = getrennt(id, 2); expect(gueltig(g)).toBe(true); expect(g).not.toBe(id); expect(getrennt(id, 2)).toBe(g); expect(getrennt(id, 1)).not.toBe(g); });
  it('späterer Stand desselben Durchgangs ist kein zweiter', () => { expect(sichte([alt, code(id, 120, 1, 950)]).mehrfach).toEqual([]); });
});
