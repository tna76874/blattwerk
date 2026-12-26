import type { Posten, Urteil } from './einzel';
/** Namen der Einordnung und die Rückmeldung ans Kind zu einer Antwort */
export const URTEILE: Record<Urteil, { zeichen: string; name: string }> = { richtig: { zeichen: '✓', name: 'richtig' }, teilweise: { zeichen: '◐', name: 'teilweise richtig' }, falsch: { zeichen: '✗', name: 'noch nicht richtig' }, uebersprungen: { zeichen: '?', name: 'Weiß ich nicht' }, fluechtig: { zeichen: '»', name: 'zählt nicht mit' } };
const LOB = ['Stark, das kannst du.', 'Genau so geht es.', 'Das sitzt.', 'Gut gemacht.'];
/** Kurzer Hinweis fürs Kind, als einzelne Sätze */
export function hinweisText(p: Posten): string[] {
  const gut = p.zeilen.filter(z => z.ok).length, weg = p.weg ? [`So geht es: ${p.weg}`] : [];
  switch (p.urteil) {
    case 'richtig': return [LOB[p.nr % LOB.length]];
    case 'teilweise': return [p.zeilen.length > 1 ? `${gut} von ${p.zeilen.length} Teilen stimmen schon. Schau dir nur den Rest noch einmal an.` : 'Ein Teil stimmt schon.', ...(p.fehler ? [p.fehler.satz, p.fehler.hilfe] : []), ...weg];
    case 'falsch': return p.fehler ? [p.fehler.satz, p.fehler.hilfe, ...weg] : [...weg, 'Das kommt noch. Probiere eine ähnliche Aufgabe, dann klappt es leichter.'];
    case 'uebersprungen': return ['Ehrlich ist besser als geraten. Jetzt weißt du, was du dir anschauen kannst.', ...weg];
    case 'fluechtig': return ['Hier war nicht klar, ob du die Aufgabe in Ruhe gelesen hast. Deshalb zählt diese Antwort nicht mit. Lies sie noch einmal, du hast Zeit.', ...weg];
  }
}
