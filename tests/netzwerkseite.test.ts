// @vitest-environment jsdom
import { beforeAll, describe, expect, it } from 'vitest';
import { speicher } from '../src/dom'; import { betrieb } from '../src/netzwerk/betrieb'; import { laufend } from '../src/netzwerk/laufend'; import { netzwerk } from '../src/netzwerk/seite';
describe('Oberfläche des virtuellen Netzwerks', () => {
  let el: HTMLElement; const knopf = (t: string) => [...el.querySelectorAll('button')].find(b => b.textContent === t)!;
  beforeAll(() => { globalThis.confirm = () => true; globalThis.matchMedia ??= (() => ({ matches: false })) as unknown as typeof matchMedia; el = netzwerk(); document.body.append(el); });
  it('beginnt ohne Gruppe mit Übung oder leerer Fläche', () => { expect(el.textContent).toContain('Dein eigenes Netzwerk'); expect(betrieb().gesperrt).toBeTruthy(); });
  it('Gerät antippen legt es auf die Fläche, falsche Adressen werden erklärt', () => {
    knopf('Selbst bauen').click(); knopf('Rechner').click(); expect(el.querySelectorAll('.nwgeraet').length).toBe(1);
    const ip = [...el.querySelectorAll<HTMLInputElement>('.nwtafel input')].find(i => i.placeholder === '192.168.0.10')!; ip.value = '1.2.3'; ip.dispatchEvent(new Event('change')); expect(ip.getAttribute('aria-invalid')).toBe('true'); expect(betrieb().netz.plan.geraete[0].karten[0].ip).toBe('');
    ip.value = '192.168.0.10'; ip.dispatchEvent(new Event('change')); expect(betrieb().netz.plan.geraete[0].karten[0].ip).toBe('192.168.0.10');
  });
  it('merkt sich das Netz und gibt Befehle von außen hinein', async () => { betrieb().sichere(); expect(speicher.lies<{ geraete: unknown[] } | null>('netzwerk', null)!.geraete.length).toBe(1); expect(laufend.zugang()!.name).toBe('Rechner 1'); expect(await laufend.zugang()!.fuehre('ipconfig')).toContain('192.168.0.10'); });
});
