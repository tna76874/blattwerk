/** Vier gewinnt für zwei. Der Spielstand entsteht allein aus den Nachrichten, beide Seiten rechnen dasselbe. */
import { lies, type Nachricht } from './netz';
export const SPALTEN = 7, ZEILEN = 6;
export interface Partie { id: string; gelb: string; rot: string; stand: 'gefragt' | 'laeuft' | 'sieg' | 'remis' | 'aus'; dran: string; sieger: string; feld: string[][]; reihe: string[]; zuege: number; zeit: number }
interface Zug { id: string; art: 'frage' | 'ja' | 'nein' | 'zug'; spalte: number }
/** Vier in einer Reihe durch das zuletzt belegte Feld? Liefert die Felder als „spalte,zeile“. */
export function vier(f: string[][], s: number, z: number): string[] {
  const wer = f[s]?.[z]; if (!wer) return [];
  for (const [ds, dz] of [[1, 0], [0, 1], [1, 1], [1, -1]]) { const r = [`${s},${z}`]; for (const v of [1, -1]) for (let i = 1; f[s + v * i * ds]?.[z + v * i * dz] === wer; i++) r.push(`${s + v * i * ds},${z + v * i * dz}`); if (r.length > 3) return r; } return [];
}
export function partien(post: Nachricht[]): Partie[] {
  const m = new Map<string, Partie>();
  for (const n of post) {
    if (n.dienst !== 'spiel') continue; const x = lies<Zug>(n); if (!x || typeof x.id !== 'string') continue; const p = m.get(x.id);
    if (x.art === 'frage') { if (!p && n.von !== n.an) m.set(x.id, { id: x.id, gelb: n.von, rot: n.an, stand: 'gefragt', dran: n.an, sieger: '', feld: Array.from({ length: SPALTEN }, () => []), reihe: [], zuege: 0, zeit: n.zeit }); continue; }
    if (!p || ![p.gelb, p.rot].includes(n.von) || ![p.gelb, p.rot].includes(n.an)) continue; p.zeit = n.zeit;
    if (x.art === 'ja' && p.stand === 'gefragt' && n.von === p.rot) { p.stand = 'laeuft'; p.dran = p.gelb; }
    else if (x.art === 'nein' && (p.stand === 'gefragt' || p.stand === 'laeuft')) { p.stand = 'aus'; p.dran = ''; }
    else if (x.art === 'zug' && p.stand === 'laeuft' && n.von === p.dran) {
      const s = Number.isInteger(x.spalte) ? p.feld[x.spalte!] : null; if (!s || s.length >= ZEILEN) continue; s.push(n.von); p.zuege++; p.reihe = vier(p.feld, x.spalte!, s.length - 1);
      if (p.reihe.length) { p.stand = 'sieg'; p.sieger = n.von; p.dran = ''; } else if (p.zuege === SPALTEN * ZEILEN) { p.stand = 'remis'; p.dran = ''; } else p.dran = p.dran === p.gelb ? p.rot : p.gelb;
    }
  }
  return [...m.values()].sort((a, b) => b.zeit - a.zeit);
}
