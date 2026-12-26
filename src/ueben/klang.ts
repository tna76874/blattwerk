/** Abspielen der Noten mit Web Audio, ohne Tondateien und ohne fremde Server. Knöpfe tragen data-klang („Beginn:Dauer:Tonhöhe …“, siehe noten.ts). */
let ctx: AudioContext | null = null, laeuft: { knopf: Element; aus: GainNode; ende: number } | null = null;
const stopp = () => { if (!laeuft) return; laeuft.aus.gain.setTargetAtTime(0, ctx!.currentTime, .02); laeuft.knopf.classList.remove('spielt'); clearTimeout(laeuft.ende); laeuft = null; };
export function spiele(knopf: Element) {
  const war = laeuft?.knopf === knopf; stopp(); if (war) return; ctx ??= new AudioContext(); void ctx.resume(); const c = ctx, aus = c.createGain(), t0 = c.currentTime + .08; aus.gain.value = .32; aus.connect(c.destination); let schluss = 0;
  for (const x of (knopf.getAttribute('data-klang') ?? '').split(' ')) {
    const [t, d, m] = x.split(':').map(Number); if (!Number.isFinite(m)) continue; const a = t0 + t, g = c.createGain(); g.connect(aus); schluss = Math.max(schluss, t + d);
    if (!m) { const o = c.createOscillator(); o.type = 'triangle'; o.frequency.setValueAtTime(1100, a); o.frequency.exponentialRampToValueAtTime(420, a + .05); g.gain.setValueAtTime(.9, a); g.gain.exponentialRampToValueAtTime(.001, a + .11); o.connect(g); o.start(a); o.stop(a + .13); continue; }
    const f = 440 * 2 ** ((m - 69) / 12), laenge = Math.max(.08, d * .96); g.gain.setValueAtTime(0, a); g.gain.linearRampToValueAtTime(.7, a + .012); g.gain.setTargetAtTime(.32, a + .012, .18); g.gain.setTargetAtTime(0, a + laenge, .03);
    for (const [n, v] of [[1, 1], [2, .35], [3, .16], [4, .07]]) { const o = c.createOscillator(), h = c.createGain(); o.frequency.value = f * n; h.gain.value = v * .5; o.connect(h).connect(g); o.start(a); o.stop(a + laenge + .2); }
  }
  knopf.classList.add('spielt'); laeuft = { knopf, aus, ende: window.setTimeout(stopp, (schluss + .3) * 1000) };
}
if (typeof document !== 'undefined') {
  const suche = (e: Event) => e.target instanceof Element ? e.target.closest('.klang[data-klang]') : null;
  document.addEventListener('click', e => { const k = suche(e); if (k) { e.preventDefault(); e.stopPropagation(); spiele(k); } }, true);
  document.addEventListener('keydown', e => { const k = (e.key === 'Enter' || e.key === ' ') && suche(e); if (k) { e.preventDefault(); e.stopPropagation(); spiele(k); } }, true);
}
