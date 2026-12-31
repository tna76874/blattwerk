/** Eine frische Karte nimmt erst Antworten an, wenn man sie sehen konnte. Sonst trifft, wer doppelt auf „Weiter“ tippt oder beim Wechsel gerade tippt, schon die nächste Aufgabe.
 *  Ein Tipp zählt nur, wenn er nach der Ruhezeit auf dieser Karte beginnt und auf derselben Stelle endet. Jeder Tipp während der Ruhe verlängert sie, auch schnelles Mehrfachtippen kommt also nicht durch.
 *  „Weiß ich nicht“ liegt dort, wo eben noch „Weiter“ war, und ruht deshalb länger. */
export const RUHE = 700, RUHE_WEISS = 1500, NACHRUHE = 450, WEG = 24;
export function ruhe<T extends HTMLElement>(karte: T): T {
  const da = Date.now(); let offen = da + RUHE, druck: { zu: boolean; x: number; y: number; rolle: number } | null = null; const nah = karte.classList, weiss = (t: EventTarget | null) => !!(t as Element | null)?.closest?.('.losweiss');
  const zu = (t: EventTarget | null) => Date.now() < (weiss(t) ? Math.max(offen, da + RUHE_WEISS) : offen), halt = (e: Event) => { e.preventDefault(); e.stopImmediatePropagation(); }, laenger = () => { offen = Math.max(offen, Date.now() + NACHRUHE); };
  const zeig = () => { const n = Date.now(); nah.toggle('ruht', n < offen); nah.toggle('ruhtweiss', n < Math.max(offen, da + RUHE_WEISS)); if (n < Math.max(offen, da + RUHE_WEISS)) setTimeout(zeig, Math.max(20, (n < offen ? offen : da + RUHE_WEISS) - n)); }; zeig();
  karte.addEventListener('pointerdown', e => { druck = { zu: zu(e.target), x: e.clientX, y: e.clientY, rolle: karte.scrollTop }; if (Date.now() < offen) laenger(); }, true);
  karte.addEventListener('click', e => {
    const finger = e.isTrusted && e.detail > 0, d = druck; druck = null;   // detail 0: Taste oder Skript. Ohne druck: Vorleseprogramm oder Klick, den ein Etikett an sein Feld weitergibt
    if (zu(e.target)) { laenger(); halt(e); return; }
    if (finger && d && (d.zu || Math.hypot(e.clientX - d.x, e.clientY - d.y) > WEG || Math.abs(karte.scrollTop - d.rolle) > WEG)) halt(e);
  }, true);
  karte.addEventListener('keydown', e => { if (e.key !== 'Enter' && e.key !== ' ') return; const t = e.target as HTMLElement, tippt = e.key === ' ' && /^(INPUT|TEXTAREA)$/.test(t.tagName) || t.tagName === 'TEXTAREA' || t.isContentEditable; if (!tippt && (e.repeat || zu(t))) { if (!e.repeat) laenger(); halt(e); } }, true);
  return karte;
}
