/** Hilfsbausteine fürs Notizbuch: fertige Codestücke zum Anklicken. ‹…› ist die Stelle, die danach markiert ist, damit man gleich weitertippt. */
export interface Baustein { name: string; code: string; modul?: string }
export const GRUPPEN: { name: string; satz: string; teile: Baustein[] }[] = [
  { name: 'Ausgabe', satz: 'Etwas anzeigen oder nachfragen', teile: [
    { name: 'Text anzeigen', code: "print('‹Hallo›')" }, { name: 'Text und Wert', code: "alter = ‹12›\nprint('Du bist', alter, 'Jahre alt.')" },
    { name: 'Nach Text fragen', code: "name = input('‹Wie heißt du?› ')\nprint('Hallo', name)" }, { name: 'Nach Zahl fragen', code: "zahl = int(input('‹Welche Zahl?› '))\nprint('Das Doppelte ist', zahl * 2)" } ] },
  { name: 'Rechnen', satz: 'Werte merken und verändern', teile: [
    { name: 'Wert merken', code: 'punkte = ‹0›' }, { name: 'Hochzählen', code: 'punkte = 0\npunkte = punkte + ‹1›\nprint(punkte)' },
    { name: 'Geteilt mit Rest', code: "print(‹17› // 5, 'Rest', 17 % 5)" }, { name: 'Zufallszahl', code: "wurf = random.randint(1, ‹6›)\nprint('Gewürfelt:', wurf)", modul: 'random' } ] },
  { name: 'Wiederholen', satz: 'Etwas mehrmals tun', teile: [
    { name: 'Feste Anzahl', code: "for i in range(‹5›):\n    print('Runde', i)" }, { name: 'Von … bis …', code: 'for zahl in range(1, ‹11›):\n    print(zahl)' },
    { name: 'Solange …', code: 'zahl = ‹10›\nwhile zahl > 0:\n    print(zahl)\n    zahl = zahl - 1' }, { name: 'Buchstabe für Buchstabe', code: "for zeichen in '‹Python›':\n    print(zeichen)" } ] },
  { name: 'Entscheiden', satz: 'Nur manchmal etwas tun', teile: [
    { name: 'Wenn', code: "zahl = ‹7›\nif zahl > 5:\n    print('größer als 5')" }, { name: 'Wenn, sonst', code: "zahl = ‹7›\nif zahl % 2 == 0:\n    print('gerade')\nelse:\n    print('ungerade')" },
    { name: 'Mehrere Fälle', code: "punkte = ‹60›\nif punkte >= 80:\n    print('super')\nelif punkte >= 50:\n    print('gut')\nelse:\n    print('weiter üben')" } ] },
  { name: 'Listen', satz: 'Viele Werte auf einmal', teile: [
    { name: 'Liste anlegen', code: "tiere = ['‹Hund›', 'Katze', 'Maus']\nprint(tiere[0], len(tiere))" }, { name: 'Durch die Liste gehen', code: "for tier in ['‹Hund›', 'Katze', 'Maus']:\n    print(tier)" },
    { name: 'Etwas anhängen', code: 'zahlen = []\nzahlen.append(‹5›)\nprint(zahlen)' }, { name: 'Etwas auslosen', code: "print(random.choice(['‹Ja›', 'Nein', 'Vielleicht']))", modul: 'random' },
    { name: 'Balken aus Zeichen', code: "for wert in [‹3›, 7, 5]:\n    print('#' * wert, wert)" } ] },
  { name: 'Funktionen', satz: 'Eigene Befehle bauen', teile: [
    { name: 'Eigener Befehl', code: "def begruesse(name):\n    print('Hallo', name)\n\nbegruesse('‹Mia›')" }, { name: 'Funktion mit Ergebnis', code: 'def flaeche(a, b):\n    return a * b\n\nprint(flaeche(‹4›, 5))' } ] },
  { name: 'Turtle', satz: 'Zeichnen', teile: [
    { name: 'Vorwärts', code: 'turtle.forward(‹50›)', modul: 'turtle' }, { name: 'Links drehen', code: 'turtle.left(‹90›)', modul: 'turtle' }, { name: 'Farbe', code: "turtle.pencolor('‹blue›')", modul: 'turtle' }, { name: 'Dicker Stift', code: 'turtle.pensize(‹4›)', modul: 'turtle' },
    { name: 'Quadrat', code: 'for i in range(4):\n    turtle.forward(‹80›)\n    turtle.left(90)', modul: 'turtle' }, { name: 'Kreis', code: 'turtle.circle(‹40›)', modul: 'turtle' }, { name: 'Springen', code: 'turtle.penup()\nturtle.goto(‹60›, 40)\nturtle.pendown()', modul: 'turtle' } ] },
];
export const ohneMarke = (c: string) => c.replace(/[‹›]/g, '');
/** Setzt den Baustein als eigene Zeilen an die Schreibmarke: nach einer Zeile mit Doppelpunkt eingerückt, sonst wie die aktuelle Zeile. Liefert Text und Markierung. */
export function fuegeEin(text: string, pos: number, b: Baustein, importiert = false): { text: string; von: number; bis: number } {
  const a = text.lastIndexOf('\n', pos - 1) + 1, e0 = text.indexOf('\n', pos), e = e0 < 0 ? text.length : e0, zeile = text.slice(a, e), leer = !zeile.trim();
  let ein = zeile.match(/^\s*/)![0]; if (!leer && /:\s*(#.*)?$/.test(zeile)) ein += '    ';
  if (leer && !ein) { const v = text.slice(0, a).trimEnd().split('\n').pop()!; if (text.slice(0, a).endsWith(v + '\n') && /:\s*(#.*)?$/.test(v)) ein = v.match(/^\s*/)![0] + '    '; }
  const stueck = b.code.split('\n').map(z => z ? ein + z : z).join('\n'), vor = leer ? text.slice(0, a) : text.slice(0, e) + '\n';
  const kopf = b.modul && !importiert && !new RegExp(`^\\s*(import|from) ${b.modul}\\b`, 'm').test(text) ? `import ${b.modul}\n` : '', roh = kopf + vor + stueck, von = roh.indexOf('‹'), bis = roh.indexOf('›') - 1;
  return { text: ohneMarke(roh) + text.slice(e), von, bis };
}
