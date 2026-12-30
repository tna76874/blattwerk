import { describe, expect, it } from 'vitest'; import { artenVon, blattnummer, type Datei, groesse, type Quiz, quizLink, quizReihe, quizzeZu, waehle, zeilen, zuNummer } from '../src/treff/blaetter';
const d = (fach: string, klasse: string, einheit: string, blatt: string, art: string): Datei => ({ pfad: [fach, klasse, einheit, blatt, art].join('/'), fach, klasse, einheit, blatt, art, titel: 'T', groesse: 1000, summe: 's' });
const D = [d('Deutsch', '9', '1 A', '1.1a', 'blatt'), d('Deutsch', '9', '1 A', '1.1a', 'loesung'), d('Deutsch', '9', '1 A', '', 'codes'), d('Deutsch', '9', '', '', 'sammelband'), d('Deutsch', '10', '1 A', '1.1a', 'blatt'), d('Physik', 'J1', '1 A', '1.1a', 'blatt')];
describe('Materialkatalog', () => {
  it('wählt aus', () => { expect(waehle(D, { fach: '', klasse: '', einheit: '', ohne: [] })).toHaveLength(6); expect(waehle(D, { fach: 'Deutsch', klasse: '9', einheit: '', ohne: [] })).toHaveLength(4); expect(waehle(D, { fach: 'Deutsch', klasse: '9', einheit: '1 A', ohne: [] })).toHaveLength(3); expect(waehle(D, { fach: 'Deutsch', klasse: '9', einheit: '', ohne: ['loesung', 'codes', 'sammelband'] }).map(x => x.art)).toEqual(['blatt']); expect(waehle(D, { fach: '', klasse: '', einheit: '', ohne: ['blatt', 'loesung', 'codes', 'sammelband'] })).toEqual([]); });
  it('nimmt Arten und Reihenfolge vom Server, auch unbekannte', () => { const a = (id: string) => ({ id, name: id, mehrzahl: id }); expect(artenVon({ format: 1, stand: '', arten: [a('sammelband'), a('gibtsnicht'), a('blatt')], dateien: [...D, d('Deutsch', '9', '', '', 'film')] }).map(x => x.id)).toEqual(['sammelband', 'blatt', 'loesung', 'codes', 'film']); });
  it('stellt Blatt und Lösung zusammen', () => { expect(zeilen(D.slice(0, 4)).map(z => [z.titel, z.dateien.length])).toEqual([['1.1a T', 2], ['T', 1], ['T', 1]]); });
  it('findet Blätter zur Nummer auf dem Papier', () => {
    const M = [d('Mathematik', '7', '2 G', '2.3a', 'blatt'), d('Mathematik', '7', '2 G', '2.3b', 'loesung'), d('Mathematik', '7', '2 G', '', 'codes'), d('Informatik', '8', '2 N', '2.3', 'blatt'), d('Physik', 'J1', '2 M', '2.3a', 'blatt'), d('Unbekannt', '7', '2 G', '2.3a', 'blatt')];
    expect(M.map(blattnummer)).toEqual(['M7-2.3a', 'M7-2.3b', '', '8-2.3', 'PJ1-2.3a', '']); expect(zuNummer(M, 'M7-2.3')).toHaveLength(2); expect(zuNummer(M, 'M7-2.3a')).toEqual([M[0]]); expect(zuNummer(M, '8-2.3')).toEqual([M[3]]); expect(zuNummer(M, 'M7-2')).toEqual([]);
  });
  it('findet die Quizrunden zu Blatt und Einheit', () => {
    const q = (klasse: string, einheit: string, blatt: string, runde: string): Quiz => ({ id: [klasse, einheit, blatt, runde].join('/'), fach: 'Deutsch', klasse, einheit, blatt, runde, name: runde, titel: 'T', fragen: 4 }), Q = [q('9', '1 A', '1.1a', 'einstieg'), q('9', '1 A', '1.1a', 'abschluss'), q('9', '1 A', '1.1b', 'einstieg'), q('9', '1 A', '', 'einheit'), q('10', '1 A', '1.1a', 'einstieg')];
    expect(quizzeZu(Q, D[0]).map(x => x.id)).toEqual(['9/1 A/1.1a/einstieg', '9/1 A/1.1a/abschluss']); expect(quizzeZu(Q, { ...D[0], blatt: '' }).map(x => x.runde)).toEqual(['einheit']); expect(quizzeZu(Q, D[5])).toEqual([]); expect(quizReihe([], 'x')).toBeNull();
  });
  it('baut nur Links zu Drehmoment', () => { expect(quizLink('Ab-_9')).toBe('https://tna76874.github.io/drehmoment/#/import?z=Ab-_9'); for (const x of ['', 'a&start=1', 'a b', 'a"', undefined, 7]) expect(() => quizLink(x)).toThrow(); });
  it('schreibt Größen lesbar', () => { expect([groesse(100), groesse(52_000), groesse(2_340_000), groesse(520_400_000)]).toEqual(['1 kB', '52 kB', '2,3 MB', '520 MB']); });
});
