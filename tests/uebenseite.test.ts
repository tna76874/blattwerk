// @vitest-environment jsdom
import { describe, expect, it } from 'vitest';
import { FAECHER } from '../src/faecher'; import { klassenMitHeft, uebenSeite } from '../src/seiten/ueben';
import type { Eintrag } from '../src/main';
describe('Mehr üben', () => {
  const eintrag = (fach: string, klasse: string, nr: string, einheit: string) => ({ fach, klasse, nr, kopf: { titel: 'Titel ' + nr, einheit, nummern: [] } }) as unknown as Eintrag;
  it('zeigt zuerst nur die Fächer', async () => { const s = await uebenSeite('', []), l = [...s.querySelectorAll('.fachkarte')].map(a => a.getAttribute('href')); expect(l).toEqual(FAECHER.filter(f => klassenMitHeft().some(x => x[0] === f.id)).map(f => '#/ueben/' + f.id)); });
  it('dann Klassen und Themen nach Lerneinheiten', async () => {
    const s = await uebenSeite('deutsch', [eintrag('deutsch', '5', '1.1', 'LE1 Reden'), eintrag('deutsch', '5', '2.1', 'LE2 Wörter'), eintrag('mathe', '5', '1.1', 'LE1 Zahlen')]);
    expect([...s.querySelectorAll('.reiter')].map(b => b.textContent)).toContain('Klasse 5'); expect([...s.querySelectorAll('h2')].map(b => b.textContent)).toEqual(['Reden', 'Wörter']); expect(s.querySelector('a[href="#/ueben/deutsch-5"]')).toBeTruthy(); expect(s.querySelector('a[href*="M5"]')).toBeNull();
  });
});
