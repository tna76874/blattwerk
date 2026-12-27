/** Bild der Topologie: Geräte im Kreis (Stern: Leitung in der Mitte, Linie: in Reihen) und eine Kugel, die den Weg einer Nachricht läuft. */
import type { Raum } from './netz';
const NS = 'http://www.w3.org/2000/svg', B = 640;
const s = (tag: string, a: Record<string, string | number>, ...k: (Node | string)[]) => { const e = document.createElementNS(NS, tag); for (const [n, w] of Object.entries(a)) e.setAttribute(n, String(w)); e.append(...k); return e; };
export function orte(r: Pick<Raum, 'topologie' | 'mitglieder'>): { hoehe: number; punkt: Map<string, [number, number]> } {
  const m = r.mitglieder.map(x => x.name), n = m.length, punkt = new Map<string, [number, number]>();
  if (r.topologie === 'linie') { const je = 5; m.forEach((x, i) => { const z = Math.floor(i / je), sp = z % 2 ? je - 1 - i % je : i % je; punkt.set(x, [70 + sp * (B - 140) / (je - 1), 45 + z * 85]); }); return { hoehe: 90 + Math.floor((n - 1) / je) * 85, punkt }; }
  const kreis = r.topologie === 'stern' ? m.slice(1) : m, hoehe = n > 12 ? 460 : 340; if (r.topologie === 'stern') punkt.set(m[0], [B / 2, hoehe / 2]);
  kreis.forEach((x, i) => { const w = -Math.PI / 2 + 2 * Math.PI * i / kreis.length; punkt.set(x, [B / 2 + (B / 2 - 70) * Math.cos(w), hoehe / 2 + (hoehe / 2 - 40) * Math.sin(w)]); }); return { hoehe, punkt };
}
export function netzbild(klick?: (name: string) => void) {
  const el = document.createElement('div'); el.className = 'netzbild'; let punkt = new Map<string, [number, number]>(), oben: SVGElement | null = null, zuletzt = '';
  return {
    el,
    male(r: Raum, ich: string) {
      const neu = JSON.stringify([r.topologie, r.mitglieder.map(m => [m.name, m.aus]), ich, r.leitname, r.namen]); if (neu === zuletzt) return; zuletzt = neu; const o = orte(r); punkt = o.punkt; const weg = new Set(r.mitglieder.filter(m => m.aus).map(m => m.name));
      oben = s('g', {}); el.replaceChildren(s('svg', { viewBox: `0 0 ${B} ${o.hoehe}`, role: 'img', 'aria-label': `Netz aus ${r.mitglieder.length} Geräten` },
        ...(r.kanten ?? []).flatMap(([a, b]) => { const p = punkt.get(a), q = punkt.get(b); return p && q ? [s('line', { x1: p[0], y1: p[1], x2: q[0], y2: q[1], class: weg.has(a) || weg.has(b) ? 'kante tot' : 'kante' })] : []; }),
        oben, ...r.mitglieder.map(m => { const [x, y] = punkt.get(m.name)!, nn = m.leitung && r.leitname || r.namen?.[m.name] || m.name, t = nn.length > 11 ? nn.slice(0, 10) + '…' : nn, br = Math.max(54, t.length * 9 + 18), g = s('g', { class: 'geraet' + (m.aus ? ' aus' : '') + (m.name === ich ? ' ich' : ''), transform: `translate(${x} ${y})` }, s('rect', { x: -br / 2, y: -16, width: br, height: 32, rx: 9 }), s('text', { 'text-anchor': 'middle', y: 5 }, t), s('title', {}, nn + (m.aus ? ' (ausgefallen)' : ''))); if (klick) { g.setAttribute('role', 'button'); g.setAttribute('tabindex', '0'); g.addEventListener('click', () => klick(m.name)); g.addEventListener('keydown', e => { if ((e as KeyboardEvent).key === 'Enter') klick(m.name); }); } return g; })));
    },
    /** Zeigt den Weg und lässt eine Kugel darauf laufen. */
    zeigeWeg(weg: string[] | undefined, geheim = false) {
      const p = (weg ?? []).map(n => punkt.get(n)).filter(x => !!x); if (!oben || p.length < 2) return; const d = 'M' + p.map(x => x!.map(Math.round).join(' ')).join('L'), dauer = 0.5 * (p.length - 1) + 0.3;
      const linie = s('path', { d, class: 'lauf' + (geheim ? ' geheim' : '') }), k = s('circle', { r: 9, class: 'kugel' + (geheim ? ' geheim' : '') }); oben.replaceChildren(linie, k);
      if (matchMedia('(prefers-reduced-motion: reduce)').matches) { k.remove(); } else { const a = s('animateMotion', { path: d, dur: `${dauer}s`, fill: 'freeze', begin: 'indefinite' }); k.append(a); (a as unknown as { beginElement(): void }).beginElement(); }
      const meins = linie; setTimeout(() => { if (meins.isConnected) oben?.replaceChildren(); }, dauer * 1000 + 1500);
    },
  };
}
