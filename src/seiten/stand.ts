import { h, speicher } from '../dom'; import { robo, symbol } from '../bilder'; import { FAECHER, fach } from '../faecher'; import { fahne } from '../los/fahne'; import { MODELLE } from '../lernmodell/kern'; import { ort, ueberblick } from '../lernmodell/verbund'; import { kindText } from './los';
/** #/stand „Wo stehe ich?“: je Fach der Selbsttest und das Ergebnis, dazu, was ein Fach gerade aus einem anderen braucht. */
export async function standSeite(): Promise<HTMLElement> {
  const el = h('div', { class: 'wostehe' }, h('div', { class: 'standkopf' }, robo('froh'), h('div', {}, h('h1', {}, 'Wo stehe ich?'), h('p', { class: 'vorspann' }, 'Such dir ein Fach aus und löse ein paar Aufgaben. Danach siehst du, was schon klappt und was du als Nächstes üben kannst. Es gibt keine Note, und alles bleibt in diesem Browser.'))));
  if (!MODELLE.length) { el.append(h('p', { class: 'meldung info' }, 'Die Selbsttests gibt es nur auf der Originalseite von Blattwerk.'), h('a', { class: 'knopf haupt', href: '#/ueben' }, 'Zu „Mehr üben“')); return el; }
  const da = await Promise.all(FAECHER.filter(f => MODELLE.includes(f.id)).map(async f => ({ f, u: await ueberblick(f.id) })));
  const quer = da.flatMap(({ f, u }) => (u?.stand.anderswo ?? []).filter(a => MODELLE.includes(a.fach)).map(a => ({ f, a })));
  el.append(h('div', { class: 'standkarten' }, ...da.map(({ f, u }) => {
    const n = speicher.lies<{ n: number }>(ort(f.id, true), { n: 0 }).n, s = u && kindText(u.kern), F = u && fahne(u.stand.karte, f.id); if (F) { F.setze(u!.stand.punkte); F.el.setAttribute('aria-hidden', 'true'); }
    const punkt = (t: string, l: { name: string }[]) => l.length ? h('p', {}, h('b', {}, t + ' '), l.slice(0, 2).map(x => x.name).join(', ')) : null;
    return h('section', { class: 'standkarte f-' + f.id }, h('header', {}, symbol(f.id), h('h2', {}, f.name), F?.el ?? null),
      s && (s.kann.length || s.naechstes.length) ? h('div', {}, punkt('Klappt schon:', s.kann), punkt('Als Nächstes:', s.naechstes)) : h('p', {}, u ? 'Noch ein paar Aufgaben, dann kann ich dir etwas sagen.' : 'Noch nicht angefangen. Etwa 15 Minuten, du kannst jederzeit Pause machen.'),
      h('div', { class: 'leiste' }, h('a', { class: 'knopf haupt', href: `#/los/${f.id}/0`, 'aria-label': `${f.name}: Selbsttest ${n ? 'fortsetzen' : 'starten'}` }, n ? 'Test fortsetzen' : 'Test starten'), h('a', { class: 'knopf', href: '#/los/' + f.id, 'aria-label': f.name + ': Einfach üben' }, 'Einfach üben')));
  })));
  if (quer.length) el.append(h('section', { class: 'standquer' }, h('h2', {}, 'Das hängt zusammen'), ...quer.map(({ f, a }) => h('p', { class: 'f-' + a.fach }, `Für ${f.name} hilft dir gerade etwas aus ${fach(a.fach)!.name}: `, h('b', {}, a.name), '. ', h('a', { href: '#/los/' + a.fach }, `${fach(a.fach)!.name} üben`)))));
  return el;
}
