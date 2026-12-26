import { ZEICHEN } from './notenzeichen';
/**
 * Noten in Aufgaben: ![Beschreibung](skizze:noten?n=c'4_d'_e'_f'!g'2_g'&takt=4/4) und nur zum Hören: skizze:hoer?n=…
 * Schreibweise wie in kaforge (deutsche Notennamen): c' fis'' b h A · Dauer 1 2 4 8 16 32 mit Punkten, gilt weiter · r Pause, x Schlag · „_“ Leerzeichen, „!“ Taktstrich
 * [c'_e'_g']2 Akkord · 3-[c'8_d'_e'] Triole · Zusätze ~ Haltebogen, ( ) Bogen, * kurz, > Akzent. Angaben: takt, t Tonart (G-Dur), s violin|bass|rhythmus, tempo Viertel je Minute, namen=1, stumm=1, q Quelle (steht darunter, bei jedem fremden Stück Pflicht)
 */
export interface Note { toene: { hoehe: number; alter: number; midi: number }[]; pause: boolean; schlag: boolean; wert: number; punkte: number; dauer: number; zusatz: string; triole: number; name: string }
const STUFE: Record<string, number> = { c: 0, d: 1, e: 2, f: 3, g: 4, a: 5, h: 6, b: 6 }, HALB = [0, 2, 4, 5, 7, 9, 11];
function ton(s: string) { const m = s.match(/^([A-Ha-h])(is|es|s)?([',]*)$/); if (!m) throw new Error(`Noten: „${s}“ ist kein Ton.`); const k = m[1].toLowerCase(), okt = (m[1] === k ? 3 : 2) + [...m[3]].reduce((n, c) => n + (c === "'" ? 1 : -1), 0), alter = (k === 'b' ? -1 : 0) + (m[2] === 'is' ? 1 : m[2] ? -1 : 0); return { hoehe: okt * 7 + STUFE[k], alter, midi: 12 * (okt + 1) + HALB[STUFE[k]] + alter }; }
export function liesNoten(n: string): Note[][] {
  let wert = 4, punkte = 0, triole = 0; const takte: Note[][] = [[]];
  for (let w of n.replace(/\[([^\]]*)\]/g, x => x.replace(/_/g, '+')).split(/_|(!)/).filter(Boolean)) {
    if (w === '!') { takte.push([]); continue; }
    if (w.startsWith('3-[')) { for (const x of w.slice(3, -1).split('+')) eins(x, 3); continue; } eins(w, 0);
  }
  function eins(w: string, tr: number) {
    const m = w.match(/^(\[[^\]]+\]|[A-Ha-h](?:is|es|s)?[',]*|x|r|R)(\d+)?(\.*)([~()*>^]*)$/); if (!m) throw new Error(`Noten: „${w}“ ist unbekannt.`); if (m[2]) { wert = Number(m[2]); punkte = m[3].length; } if (![1, 2, 4, 8, 16, 32].includes(wert)) throw new Error('Noten: Notenwert?');
    const t = m[1][0] === '[' ? m[1].slice(1, -1).split('+').map(ton) : /^[xrR]$/.test(m[1]) ? [] : [ton(m[1])]; if (m[1] === 'R') { takte[takte.length - 1].push({ toene: [], pause: true, schlag: false, wert: 1, punkte: 0, dauer: 4, zusatz: '', triole: 0, name: '' }); return; }
    takte[takte.length - 1].push({ toene: t, pause: m[1] === 'r', schlag: m[1] === 'x', wert, punkte, dauer: 4 / wert * (2 - .5 ** punkte) * (tr ? 2 / 3 : 1), zusatz: m[4], triole: tr ? ++triole : 0, name: m[1].replace(/[\[\]',]/g, '').toUpperCase() });
  } return takte.filter(t => t.length);
}
/** Klang als Text „Beginn:Dauer:Tonhöhe“ in Sekunden, Tonhöhe 0 = Schlag ohne Ton */
export function klangfolge(T: Note[][], tempo = 96): string { let t = 0; const o: [number, number, number][] = [], offen = new Map<number, number>(); for (const e of T.flat()) { const d = e.dauer * 60 / tempo; if (!e.pause) for (const m of e.toene.length ? e.toene.map(x => x.midi) : [0]) { const alt = offen.get(m); if (alt !== undefined && m) o[alt][1] += d; else o.push([t, e.zusatz.includes('*') ? d * .5 : d, m]); if (e.zusatz.includes('~')) offen.set(m, alt ?? o.length - 1); else offen.delete(m); } t += d; } return o.map(x => `${+x[0].toFixed(3)}:${+x[1].toFixed(3)}:${x[2]}`).join(' '); }
const VORZ: Record<string, number> = { C: 0, G: 1, D: 2, A: 3, E: 4, H: 5, Fis: 6, F: -1, B: -2, Es: -3, As: -4, Des: -5, Ges: -6 };
export function vorzeichen(t = 'C-Dur') { const [g, art] = t.split('-'), k = g[0].toUpperCase() + g.slice(1); if (!(k in VORZ) && art !== 'Moll') throw new Error('Noten: Tonart?'); if (art !== 'Moll') return VORZ[k]; const moll: Record<string, number> = { A: 0, E: 1, H: 2, Fis: 3, Cis: 4, Gis: 5, D: -1, G: -2, C: -3, F: -4, B: -5, Es: -6 }; if (!(k in moll)) throw new Error('Noten: Tonart?'); return moll[k]; }
const A = 7, DK = '#17324d', r1 = (x: number) => Math.round(x * 10) / 10, z = (n: string, x: number, y: number, k = 1) => `<path d="${ZEICHEN[n]}" transform="translate(${r1(x)} ${r1(y)}) scale(${r1(A / 250 * k * 1000) / 1000} ${-r1(A / 250 * k * 1000) / 1000})" fill="${DK}"/>`;
const strich = (x1: number, y1: number, x2: number, y2: number, d = 1) => `<path d="M${r1(x1)} ${r1(y1)}L${r1(x2)} ${r1(y2)}" stroke="${DK}" stroke-width="${d}"/>`;
export const knopf = (x: number, y: number, klang: string, was = '') => `<g class="klang" role="button" tabindex="0" aria-label="${was || 'Noten anhören'}" data-klang="${klang}"><circle cx="${x}" cy="${y}" r="13" fill="#1f5fc4"/><path d="M${x - 4} ${y - 7}l11 7l-11 7z" fill="#fff"/>${was ? `<text x="${x + 22}" y="${y + 5}" font-weight="700">${was}</text>` : ''}</g>`;
type Q = Record<string, string>;
/** Quellenzeile unter fremden Stücken, umgebrochen */
function quelle(q: Q, y: number): [string, number] { if (!q.q) return ['', y]; const Z = ['']; for (const w of q.q.replace(/_/g, ' ').replace(/%28/g, '(').replace(/%29/g, ')').split(' ')) { if (Z[Z.length - 1].length + w.length > 62) Z.push(''); Z[Z.length - 1] += (Z[Z.length - 1] ? ' ' : '') + w; } return [Z.map((t, i) => `<text x="4" y="${r1(y + 9 + 12 * i)}" style="font-size:9.5px" fill="#4a5b6b">${t.replace(/[&<>"]/g, c => `&#${c.charCodeAt(0)};`)}</text>`).join(''), y + 12 * Z.length + 3]; }
export function hoerbild(q: Q): [string, number] { const [t, h] = quelle(q, 36); return [knopf(16, 18, klangfolge(liesNoten(q.n ?? ''), Number(q.tempo ?? 96)), 'Anhören') + t, h]; }
export function notenbild(q: Q, B: number): [string, number] {
  const T = liesNoten(q.n ?? ''); if (!T.length) throw new Error('Noten fehlen.'); const s = q.s ?? 'violin', rh = s === 'rhythmus', unten = { violin: 30, bass: 18, rhythmus: 0 }[s]; if (unten === undefined) throw new Error('Noten: Schlüssel?');
  const vz = rh ? 0 : vorzeichen(q.t), laut = !q.stumm, X0 = laut ? 34 : 4, tk = (q.takt ?? '').match(/^(\d)\/(\d)$/), schlag = tk && tk[2] === '8' ? 1.5 : 1, folge = vz > 0 ? [3, 0, 4, 1, 5, 2, 6] : [6, 2, 5, 1, 4, 0, 3], grund = (st: number) => folge.slice(0, Math.abs(vz)).includes(st) ? Math.sign(vz) : 0;
  const alle = T.flat().flatMap(e => e.toene.map(t => t.hoehe - unten)), hoch = rh ? 0 : Math.max(8, ...alle), tief = rh ? 0 : Math.min(0, ...alle), H = rh ? 46 : (hoch - 8) * A / 2 + 28 + -tief * A / 2 + (q.namen ? 50 : 34), Yu = (zeile: number) => zeile * H + (rh ? 30 : (hoch - 8) * A / 2 + 17 + 28), Y = (h: number, zeile: number) => rh ? Yu(zeile) : Yu(zeile) - (h - unten) * A / 2;
  const breite = (e: Note) => 13 + 9 * Math.sqrt(e.dauer * 2) + (e.punkte ? 5 : 0), kopf = (erste: boolean) => (rh ? tk ? 14 : 0 : 24) + Math.abs(vz) * 6.5 + (tk && erste ? 18 : 0) + 6;
  // Zeilen füllen: ein Takt bleibt zusammen, wenn er in eine Zeile passt
  const Z: Note[][][] = [[]]; let x = X0 + kopf(true); for (const t of T) { const b = t.reduce((n, e) => n + breite(e), 8); if (x + b > B - 4 && Z[Z.length - 1].length) { Z.push([]); x = X0 + kopf(false); } Z[Z.length - 1].push(t); x += b; }
  let o = '';
  Z.forEach((takte, zi) => {
    const u = Yu(zi); let x = X0, inhalt = ''; if (!rh) { inhalt += z(s, x + 3, s === 'violin' ? u - 7 : u - 21); x += 24; } else if (tk && zi === 0) { inhalt += z('rhythmus', x + 2, u); x += 14; }
    if (vz) { const lage = s === 'violin' ? (vz > 0 ? [8, 5, 9, 6, 3, 7] : [4, 7, 3, 6, 2, 5]) : vz > 0 ? [6, 3, 7, 4, 1, 5] : [2, 5, 1, 4, 0, 3]; for (let i = 0; i < Math.abs(vz); i++) { inhalt += z(vz > 0 ? 'kreuz' : 'b', x, u - lage[i] * A / 2); x += 6.5; } }
    if (tk && zi === 0) { const m = rh ? u : u - 14; for (const [t, y] of [[tk[1], m - 7], [tk[2], m + 7]] as const) { if (!ZEICHEN[t]) throw new Error('Noten: Taktart?'); inhalt += z(t, x + 3, y); } x += 18; } x += 6;
    const rest = B - 4 - x - takte.flat().reduce((n, e) => n + breite(e), 8 * takte.length), dehn = Z.length > 1 && zi < Z.length - 1 ? 1 + Math.max(0, rest) / takte.flat().reduce((n, e) => n + breite(e), 0) : 1; let bogen: [number, number] | null = null;
    takte.forEach((t, ti) => {
      const gesetzt = new Map<number, number>(), P: { x: number; y: number[]; e: Note; t: number }[] = []; let zeit = 0;
      for (const e of t) {
        const w = breite(e) * dehn, y = e.toene.map(n => Y(n.hoehe, zi)).sort((a, b) => a - b); if (e.schlag) y.push(u);
        if (e.pause) { const g = { 1: 'p1', 2: 'p2', 4: 'p4', 8: 'p8', 16: 'p16', 32: 'p32' }[e.wert]!, m = rh ? u : u - 14; inhalt += z(g, x, e.wert === 1 ? m - (rh ? 0 : 7) : m); if (e.punkte) inhalt += `<circle cx="${r1(x + 12)}" cy="${r1(m - 3.5)}" r="1.4" fill="${DK}"/>`; }
        else {
          for (const n of e.toene) { const g = gesetzt.get(n.hoehe) ?? grund(((n.hoehe % 7) + 7) % 7); if (g !== n.alter) { inhalt += z(n.alter > 0 ? 'kreuz' : n.alter < 0 ? 'b' : 'aufl', x - 8, Y(n.hoehe, zi)); gesetzt.set(n.hoehe, n.alter); } for (let h = -2; h >= n.hoehe - unten; h -= 2) inhalt += strich(x - 3, u - h * A / 2, x + 11, u - h * A / 2); for (let h = 10; h <= n.hoehe - unten; h += 2) inhalt += strich(x - 3, u - h * A / 2, x + 11, u - h * A / 2); }
          for (const v of y) { inhalt += z(e.wert === 1 ? 'ganze' : e.wert === 2 ? 'halbe' : 'viertel', x, v); for (let i = 0; i < e.punkte; i++) inhalt += `<circle cx="${r1(x + 13 + 4 * i)}" cy="${r1(v - (Math.round((u - v) / 3.5) % 2 ? 0 : 3.5))}" r="1.4" fill="${DK}"/>`; }
          if (q.namen && e.name) inhalt += `<text x="${r1(x + 4)}" y="${r1((zi + 1) * H - 3)}" text-anchor="middle">${e.name}</text>`;
        } P.push({ x, y, e, t: zeit }); zeit += e.dauer; x += w;
      }
      // Hälse, Fähnchen, Balken
      for (let i = 0; i < P.length;) {
        const p = P[i]; if (p.e.pause || p.e.wert === 1) { i++; continue; } let j = i + 1; if (p.e.wert >= 8) while (j < P.length && !P[j].e.pause && P[j].e.wert >= 8 && Math.floor(P[j].t / schlag + 1e-6) === Math.floor(p.t / schlag + 1e-6)) j++;
        const G = P.slice(i, j), ys = G.flatMap(g => g.y), auf = rh || Math.max(...ys.map(v => v - (u - 14))) + Math.min(...ys.map(v => v - (u - 14))) > 0, ende = auf ? Math.min(...ys) - 23 : Math.max(...ys) + 23, hx = (g: typeof p) => g.x + (auf ? 7.7 : .5);
        for (const g of G) inhalt += strich(hx(g), auf ? Math.max(...g.y) - 1 : Math.min(...g.y) + 1, hx(g), G.length > 1 ? ende : auf ? Math.min(...g.y) - 24 : Math.max(...g.y) + 24, 1.2);
        if (G.length === 1 && p.e.wert >= 8) inhalt += z(`fahne${p.e.wert === 8 ? 8 : 16}${auf ? 'o' : 'u'}`, hx(p) - .5, auf ? Math.min(...p.y) - 24 : Math.max(...p.y) + 24);
        if (G.length > 1) for (const [stufe, ab] of [[0, 8], [1, 16], [2, 32]]) { const by = ende + (auf ? 1 : -1) * stufe * 5; for (let a = 0; a < G.length;) { if (G[a].e.wert < ab) { a++; continue; } let b = a; while (b + 1 < G.length && G[b + 1].e.wert >= ab) b++; const xa = hx(G[a]), xb = b > a ? hx(G[b]) : a ? xa - 7 : xa + 7; inhalt += strich(Math.min(xa, xb) - .5, by + (auf ? 1.5 : -1.5), Math.max(xa, xb) + .5, by + (auf ? 1.5 : -1.5), 3.4); a = b + 1; } }
        i = j;
      }
      for (let i = 0; i < P.length; i++) if (P[i].e.triole % 3 === 1 && P[i + 2]) { const m = (P[i].x + P[i + 2].x) / 2 + 4, y = Math.min(...P.slice(i, i + 3).flatMap(p => p.y)) - 28; inhalt += `<text x="${r1(m)}" y="${r1(Math.max(zi * H + 10, y))}" text-anchor="middle" font-style="italic" style="font-size:11px">3</text>`; }
      for (const p of P) { const uy = Math.max(...p.y, u - 28) + 8; if (p.e.zusatz.includes('*')) inhalt += `<circle cx="${r1(p.x + 4)}" cy="${r1(p.e.wert > 1 && Math.max(...p.y) + Math.min(...p.y) <= 2 * (u - 14) && !rh ? Math.min(...p.y) - 7 : Math.max(...p.y) + 7)}" r="1.5" fill="${DK}"/>`; if (p.e.zusatz.includes('>')) inhalt += `<path d="M${r1(p.x)} ${r1(uy)}l8 2.5l-8 2.5" fill="none" stroke="${DK}" stroke-width="1.1"/>`; if (/[()~]/.test(p.e.zusatz) || bogen && !p.e.pause && P[P.indexOf(p) - 1]?.e.zusatz.includes('~')) { if (bogen) { const [bx, by] = bogen, ey = Math.max(...p.y) + 6, m = Math.max(by, ey) + 7; inhalt += `<path d="M${r1(bx)} ${r1(by)}Q${r1((bx + p.x + 4) / 2)} ${r1(m)} ${r1(p.x + 3)} ${r1(ey)}" fill="none" stroke="${DK}" stroke-width="1.3"/>`; bogen = null; } if (/[(~]/.test(p.e.zusatz)) bogen = [p.x + 5, Math.max(...p.y) + 6]; } }
      const letzt = zi === Z.length - 1 && ti === takte.length - 1; if (tk || !letzt) { const [a, b] = rh ? [u - 14, u + 14] : [u - 28, u]; inhalt += strich(x, a, x, b, 1.2); } x += 8;
    });
    const xe = x - 8; for (const l of rh ? [0] : [0, 1, 2, 3, 4]) o += `<path d="M${X0} ${r1(u - l * 7)}H${r1(xe)}" stroke="#6b7f91" stroke-width="1"/>`; o += inhalt;
  });
  const [t, h] = quelle(q, Z.length * H + 4); return [o + (laut ? knopf(15, rh ? Yu(0) : Yu(0) - 14, klangfolge(T, Number(q.tempo ?? 96))) : '') + t, h];
}
