## Aufbau einer Datei

Eine Lektion ist eine Textdatei mit der Endung `.md`. Oben steht der Kopf zwischen zwei Zeilen `---`, darunter normaler Text in Markdown. Übungen stehen in Blöcken, die mit ` ```uebung ` beginnen und mit ` ``` ` enden.

| Kopf | Bedeutung |
|---|---|
| `titel` | Überschrift (Pflicht) |
| `modus` | `uebung` (mit Rückmeldung) oder `test` (ohne Rückmeldung, mit Abgabedatei) |
| `minuten` | Zeit für einen Test |
| `einheit`, `ziele`, `kompetenzen` | Angaben für die Übersicht |

Ein Absatz mit `>` am Anfang wird zum Merkkasten. Bilder gehen als Internetadresse oder als eingebettete Daten.

## Angaben, die jede Übung haben kann

`titel`, `text` (Aufgabentext), `punkte`, `stufe` (1 bis 3 Sterne), `hilfe` (Liste mit Tipps), `papier` (Auftrag, der zuerst auf Papier erledigt wird), `blatt` (zugehörige Aufgabe auf dem Arbeitsblatt, zum Beispiel `Aufgabe 2`)

Formeln stehen zwischen Dollarzeichen: `$y = \frac{1}{2}x$`.

## Übungstypen

| `typ` | Angaben |
|---|---|
| `programm` | `welt: turtle`, `gitter` oder `konsole`, dazu `start` und `loesung` als Python |
| `ausgabe` | `code`, `ansicht: text`, `bloecke` oder `struktogramm`; das Ergebnis berechnet die Werkstatt |
| `auswahl` | `optionen`, `richtig` (Nummer ab 0, bei mehreren eine Liste), `erklaerung` |
| `wahrfalsch` | `aussagen` mit `a` (Aussage), `w` (true oder false), `b` (Begründung) |
| `luecken` | `inhalt` mit `[[Lösung]]` oder `[[Lösung/andere Lösung]]`, `woerter` (falsche Wörter, macht daraus eine Auswahl) |
| `eingabe` | `loesung` (Zahl, Text oder Liste möglicher Antworten), `einheit`, `toleranz`, `gross: true` (Großschreibung zählt) |
| `zuordnen` | `paare` als `[links, rechts]`, `rechts` (zusätzliche falsche Antworten) |
| `reihenfolge` | `zeilen` in der richtigen Reihenfolge |
| `rechnen` | `zahlen`, `loesung` (Term) oder `felder`, `einheit`; siehe unten |
| `punkte` | `x`, `y` (Bereiche), dazu `gerade: [m, c]` oder `loesung: [[1, 2]]`; `graphen` zeigt Kurven |
| `offen` | `muster` (Musterlösung), `zeilen` (Größe des Feldes) |
| `labor` | `name`, zum Beispiel `caesar`, `pixel`, `ascii`, `netz`; `inhalt` ist der vorgegebene Text im Labor |

## Rechnen mit wechselnden Zahlen

```
typ: rechnen
papier: Schreibe die Rechnung zuerst ins Heft.
text: 'Berechne den y-Wert von $y = {m}x {c:+}$ für $x = {x}$.'
zahlen: {m: 2..5, c: -6..6, x: [1, 2, 4]}
wenn: c != 0
loesung: m*x + c
```

- `zahlen`: `2..9`, mit Schritt `0..4/0.5` oder eine Liste. `dazu` berechnet weitere Zahlen, `wenn` schließt ungünstige aus.
- Im Text: `{m}` Zahl, `{c:+}` mit Rechenzeichen, `{c:k}` mit Klammer bei negativen Zahlen.
- Mehrere Ergebnisse: `felder: [{name: '$m =$', loesung: m}, {name: '$c =$', loesung: c}]`
- `toleranz`: erlaubte Abweichung, ohne Angabe 0,005. Mit 0 zählt nur der genaue Wert.
- Terme kennen `+ - * / ^ %`, `sqrt sin cos tan ln lg log(a,b) abs round median ggt`, `phi(z)` und `invphi(p)` (Standardnormalverteilung), `binsum(n,p,k)` für $P(X \le k)$ und `pi`.

## Programmieraufgaben

- **Prüfung:** Die Werkstatt führt `loesung` und das Schülerprogramm aus und vergleicht. Bei `turtle` zählt das Bild, bei `konsole` die Ausgabe, bei `gitter` müssen alle Sterne eingesammelt und das Ziel erreicht sein.
- `eingaben`: Liste von Eingabereihen, mit denen geprüft wird, zum Beispiel `- ['4']`.
- `karten`: Felder für den Roboter. `#` Wand, `*` Stern, `Z` Ziel, `o` anzumalendes Feld, `>` `<` `^` `v` Start mit Blickrichtung. Mehrere Karten: Das Programm muss alle schaffen.
- `ansicht`: Liste aus `bloecke`, `text`, `struktogramm`. Ohne Angabe wählen die Lernenden selbst. Mit `[struktogramm]` fragst du nur Struktogramme ab.
- `bausteine`: erlaubte Blöcke, zum Beispiel `[turtle.forward, turtle.left, mal]`. Bausteine der Steuerung: `mal`, `zaehle`, `solange`, `wenn`, `wennsonst`; außerdem `rechne`, `vergleich`, `logik`, `variablen`, `funktionen`, `frei`.
- `muss`, `verboten`: `for`, `while`, `if`, `def` oder ein beliebiger Textteil. `max`: höchste Zahl an Anweisungen.
- `frei: true`: Es zählt nur, dass das Programm ohne Fehler läuft.

## Verteilen, zum Beispiel über Moodle

1. **Schülerfassung speichern** und als Datei in Moodle einstellen. Die Lernenden öffnen sie in der Werkstatt unter „Öffnen“. Oder **Link kopieren** und in Moodle einfügen.
2. Bei `modus: test` gibt es keine Rückmeldung. Die Lernenden speichern am Ende eine Abgabedatei und laden sie in einer Moodle-Aufgabe hoch.
3. Unter „Tests auswerten“ lädst du deine Lehrkraftfassung und alle Abgaben.

**Grenzen:** Die Werkstatt läuft ganz im Browser. Sie kann nicht verhindern, dass jemand andere Fenster öffnet, die Uhr verstellt oder eine Abgabedatei verändert. Für benotete Tests brauchst du Aufsicht oder einen abgesicherten Browser. Die Schülerfassung enthält keine Lösungen im Klartext, sondern Prüfwerte. Wer programmieren kann, könnte kurze Antworten damit durchprobieren.

## Labore zum Selbstarbeiten

In den meisten Laboren geben die Lernenden die Zahlen oder Wörter von ihrem Blatt ein und lösen die Aufgabe selbst. Das Labor prüft, gibt Tipps und zeigt ein berechnetes Ergebnis erst nach drei Versuchen. Soll ein Labor nur zum Beobachten dienen, zeigt `zeigen: true` die Werte sofort. Das gilt für `prozent`, `zins`, `winkel`, `kennwerte`, `zehnerpotenz`, `koerper`, `sekante`, `datenmenge`, `leiter`, `bewegung`, `stromkreis` und die Labore der Kursstufe Physik (`kondensator`, `entladung`, `lorentzkraft`, `induktion`, `federpendel`, `schwingkreis`, `stehend`, `doppelspalt`, `fotoeffekt`, `niveaus`).
