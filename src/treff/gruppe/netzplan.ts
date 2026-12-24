/** Die gespielte Verkabelung im Raum, wie in blattwerk-treffpunkt/kern/raum.go. */
export const LEITSTELLE = 'treffpunkt';
export function kantenVon(art: string, n: number): [number, number][] { const k: [number, number][] = []; for (let i = 1; i < n; i++) k.push(art === 'stern' ? [0, i] : [i - 1, i]); if ((art === 'ring' || art === 'masche') && n > 2) k.push([n - 1, 0]); if (art === 'masche' && n > 3) for (let i = 0; i < n; i++) if (n > 4 || i < 2) k.push([i, (i + 2) % n]); return k; }
/** Kürzester Weg, null: nicht erreichbar. */
export function wegVon(art: string, knoten: string[], aus: string[], von: string, an: string): string[] | null {
  const da = (n: string) => knoten.includes(n) && !aus.includes(n); if (!da(von) || !da(an)) return null; const vor = new Map([[von, von]]), reihe = [von], kanten = kantenVon(art, knoten.length).map(([a, b]) => [knoten[a], knoten[b]]);
  while (reihe.length && !vor.has(an)) { const x = reihe.shift()!; for (const [a, b] of kanten) { const n = a === x ? b : b === x ? a : ''; if (n && da(n) && !vor.has(n)) { vor.set(n, x); reihe.push(n); } } } if (!vor.has(an)) return null; const w = [an]; for (let x = an; x !== von; x = vor.get(x)!) w.unshift(vor.get(x)!); return w;
}
