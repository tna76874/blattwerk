// @vitest-environment jsdom
import { expect, it } from 'vitest'; import { serverwahl } from '../src/treff/serverwahl';
const o = { gemerkt: '', beispiel: 'x', titel: 'Adresse' };
it('hat den Treffpunkt der Website schon ausgewählt, × macht Platz für einen anderen', () => {
  const w = serverwahl({ ...o, eigen: 'treff.example.org', gemerkt: '10.1.2.3' }); expect(w.wert()).toBe('treff.example.org'); expect(w.fest()).toBe(true); expect(w.el.querySelector('input')).toBeNull();
  w.el.querySelector<HTMLButtonElement>('.sweg')!.click(); const i = w.el.querySelector('input')!; expect(w.fest()).toBe(false); expect(i.value).toBe('10.1.2.3'); i.value = ' 10.9.9.9 '; expect(w.wert()).toBe('10.9.9.9');
  w.el.querySelector<HTMLButtonElement>('button')!.click(); expect(w.wert()).toBe('treff.example.org');
});
it('ohne eigenen Treffpunkt gibt es nur das Feld', () => { const w = serverwahl({ ...o, eigen: '' }); expect(w.el.querySelector('input')!.required).toBe(true); expect(w.el.querySelector('button')).toBeNull(); });
