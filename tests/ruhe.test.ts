// @vitest-environment jsdom
import { afterEach, beforeEach, expect, it, vi } from 'vitest';
import { RUHE, RUHE_WEISS, ruhe } from '../src/los/ruhe';
let n = 0, w = 0, karte: HTMLElement, wahl: HTMLButtonElement, weiss: HTMLButtonElement;
beforeEach(() => { vi.useFakeTimers(); n = w = 0; karte = document.createElement('section'); wahl = document.createElement('button'); weiss = document.createElement('button'); weiss.className = 'losweiss'; wahl.onclick = () => { n++; }; weiss.onclick = () => { w++; }; karte.append(wahl, weiss); document.body.replaceChildren(ruhe(karte)); });
afterEach(() => vi.useRealTimers());
it('nimmt auf einer frischen Karte keine Antwort an, danach schon', () => { wahl.click(); expect(n).toBe(0); vi.advanceTimersByTime(RUHE + 1); wahl.click(); expect(n).toBe(1); });
it('lässt schnelles Mehrfachtippen nie durch', () => { for (let i = 0; i < 20; i++) { wahl.click(); vi.advanceTimersByTime(250); } expect(n).toBe(0); vi.advanceTimersByTime(500); wahl.click(); expect(n).toBe(1); });
it('„Weiß ich nicht“ ruht länger, weil dort eben noch „Weiter“ war', () => { vi.advanceTimersByTime(RUHE + 50); weiss.click(); expect(w).toBe(0); expect(karte.classList.contains('ruht')).toBe(false); vi.advanceTimersByTime(RUHE_WEISS); weiss.click(); expect(w).toBe(1); expect(karte.classList.contains('ruhtweiss')).toBe(false); });
it('hält auch die Eingabetaste auf, aber nie das Tippen', () => { const f = document.createElement('input'); let ab = 0; f.onkeydown = e => { if (e.key === 'Enter') ab++; else n++; }; karte.append(f); const t = (key: string, repeat = false) => f.dispatchEvent(new KeyboardEvent('keydown', { key, repeat, bubbles: true, cancelable: true })); t('5'); t('Enter'); expect([n, ab]).toEqual([1, 0]); vi.advanceTimersByTime(RUHE + 500); t('Enter', true); expect(ab).toBe(0); t('Enter'); expect(ab).toBe(1); });
