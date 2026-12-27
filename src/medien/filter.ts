/** Entscheidet, ob ein Video oder ein Artikel zu einem Thema passt. Nachbau von filter.py im Medienkatalog, geprüft an tests/medien-proben.json: Wer hier etwas ändert, ändert es dort auch. */
export interface Muster { b: string[]; min: number; max: number; w: 'L' | 'W' | 'A'; aus?: string[]; muss?: string[]; auch?: string[]; art?: string[]; text?: 1; nein?: string[] }
export interface Video { title: string; topic: string; channel: string; duration: number; description?: string; timestamp?: number; url_website?: string }
export type Reihe = [name: string, art: string, rang: number, ab: number, bis: number];
export interface Listen { nie: string[]; fremd: string[]; fremdeSender: string[]; reihen: Reihe[] }
type Teil = [wort: string, genau: boolean][];

export const worte = (s: string): string[] => s.normalize('NFC').toLowerCase().replace(/ä/g, 'ae').replace(/ö/g, 'oe').replace(/ü/g, 'ue').replace(/ß/g, 'ss').normalize('NFKD').replace(/\p{M}/gu, '').split(/[^a-z0-9]+/).filter(Boolean);
/** „Boden. Klima“: Punkt = genau dieses Wort, sonst Wortanfang. Bis drei Zeichen immer genau. Teile mit Bindestrich stehen direkt hintereinander. */
export const zerlege = (b: string): Teil[] => b.split(/\s+/).map(w => { const t = worte(w), genau = w.endsWith('.'); return t.map((x, i): [string, boolean] => [x, genau || x.length <= 3 || i < t.length - 1]); }).filter(t => t.length);
export const trifft = (b: Teil[], wo: string[]): boolean => b.length > 0 && b.every(t => wo.some((_, i) => t.every(([x, genau], j) => i + j < wo.length && (genau ? wo[i + j] === x : wo[i + j].startsWith(x)))));
const folge = (was: string[], wo: string[]) => was.length > 0 && wo.some((_, i) => was.every((w, j) => wo[i + j] === w));
/** Gleicher Schlüssel: gleicher Film in anderer Verpackung. */
export const schluessel = (titel: string): string => { const w = worte(titel.replace(/\([^)]*\)|\[[^\]]*\]/g, ' ').split(/\s[·|]\s/)[0]); return (w.length > 3 && w[0] === 'folge' ? w.slice(2) : w).join(' '); };
export const stufe = (nr: string): number => { const k = nr.split('-')[0]; return k === 'J1' ? 12 : k === 'J2' ? 13 : +k; };

export function baueFilter(m: Muster, nr: string, fach: string, l: Listen) {
  const k = stufe(nr), z = (x?: string[]) => (x ?? []).map(zerlege), b = z(m.b), aus = z(m.aus), muss = z(m.muss), nein = new Set(m.nein), nie = [...l.nie, ...(fach === 'englisch' ? [] : l.fremd)].map(worte);
  const arten = m.w === 'L' ? ['lehr'] : ['lehr', 'wissen', 'kinder'], reihen: { n: string[]; name: string; rang: number }[] = [...l.reihen.filter(r => arten.includes(r[1]) && r[3] <= k && k <= r[4]).map(r => ({ n: worte(r[0]), name: r[0], rang: r[2] })), ...(m.auch ?? []).map(n => ({ n: worte(n), name: n, rang: 20 }))];
  const reihe = (thema: string) => { const t = worte(thema); return reihen.filter(r => r.n.every((w, i) => t[i] === w)).reduce<(typeof reihen)[0] | null>((a, r) => !a || r.name.length > a.name.length ? r : a, null); };
  /** Punkte oder null */
  const pruefe = (v: Video): number | null => {
    const d = (v.duration || 0) / 60; if (d < m.min || d > m.max || l.fremdeSender.includes(v.channel) || nein.has(schluessel(v.title))) return null;
    const r = reihe(v.topic); if (!r && m.w !== 'A') return null;
    const t = worte(v.title), beide = [...t, ...worte(v.topic)]; if (nie.some(n => folge(n, beide)) || aus.some(a => trifft(a, beide))) return null;
    const wo = m.text ? [...t, ...worte(v.description ?? '')] : t; if (muss.length && !muss.some(x => trifft(x, wo))) return null;
    const kopf = worte(v.title.split(/\s[·∙⋅]\s/)[0]); let i = b.findIndex(x => trifft(x, kopf)), ab = 0;
    if (i < 0) { i = b.findIndex(x => trifft(x, t)); ab = 6; }
    if (i < 0) { if (!m.text || !b.some(x => trifft(x, wo))) return null; i = b.length + 2; ab = 0; }
    return Math.round(((r ? r.rang : 4) + 14 - 2.4 * Math.min(i, 7) - ab + (t.length <= 6 ? 4 : 0) + (d <= 20 ? 4 : 0)) * 10) / 10;
  };
  return { pruefe, namen: reihen.map(r => r.name),
    /** Beste zuerst, jeder Film nur einmal */
    waehle: <T extends Video>(videos: T[], anzahl: number): T[] => { const gesehen = new Set<string>(); return videos.map(v => [pruefe(v), v] as const).filter((x): x is [number, T] => x[0] !== null).sort((a, c) => c[0] - a[0] || (c[1].timestamp ?? 0) - (a[1].timestamp ?? 0)).filter(([, v]) => { const s = schluessel(v.title); return !gesehen.has(s) && !!gesehen.add(s); }).slice(0, anzahl).map(x => x[1]); } };
}
/** Artikel: nur der Titel zählt, nur die sechs wichtigsten Begriffe und die eigens für Artikel. */
export function artikelPasst(m: Muster): (titel: string) => boolean {
  const b = [...m.b.slice(0, 6), ...(m.art ?? [])].map(zerlege), aus = (m.aus ?? []).map(zerlege), muss = (m.muss ?? []).map(zerlege);
  return titel => { const t = worte(titel); return b.some(x => trifft(x, t)) && !aus.some(x => trifft(x, t)) && (!muss.length || muss.some(x => trifft(x, t))); };
}
