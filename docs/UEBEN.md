# „Mehr üben“: Zusatzaufgaben schreiben

Zu jeder Nummer gibt es unter `#/ueben/<Nummer>` immer neue Aufgaben in drei Stufen. Sie sind zusätzlich zu den Arbeitsblättern. Ihre Lösungen stehen offen in diesem Projekt, gehören also nicht in Tests.

Die Vorlagen liegen in `training/<fach>/<klasse>.yaml`, nach Nummern geordnet. Eine neue Vorlage ist eine neue Zeile. `npx vitest run tests/ueben.test.ts` würfelt jede 30-mal aus und prüft sie.

| Angabe | Bedeutung |
|---|---|
| `s`, `t` | Stufe (1 bis 3) und Titel. Je Nummer braucht jede Stufe mindestens zwei Vorlagen. |
| `text`, `tipp`, `weg` | Aufgabe (oder Liste mit mehreren Fassungen), Tipp, Lösungsweg |
| `zahlen`, `dazu`, `wenn`, `loesung`, `felder`, `einheit`, `toleranz` | Rechenaufgabe, wie bei `rechnen` in `MATERIAL.md` |
| `fragen` | `[Frage, richtig, falsch, falsch, '!Erklärung']`, eine wird gezogen |
| `aussagen` | `'+ stimmt \| Begründung'` oder `'- stimmt nicht \| Begründung'`, vier werden gezogen |
| `paare` | `[links, rechts]`, bis zu vier werden gezogen |
| `karten` | `[Frage, Antwort/andere Antwort, '!Erklärung']`, eine wird gezogen |
| `reihen` | `[Auftrag, Schritt 1, Schritt 2, …]` in der richtigen Reihenfolge |
| `code` | Python-Programm, gefragt ist die Ausgabe. `ansicht: struktogramm` zeigt ein Struktogramm. |
| `programm` | Musterlösung, gefragt ist das Programm. `eingaben` wie in `MATERIAL.md` |
| `gitter` | neues Roboterfeld mit so vielen geraden Strecken |
| `macher`, `woerter`, `schluessel` | `caesar-ver`, `caesar-ent`, `caesar-knacken`, `morse-lesen`, `ascii-lesen`, `ascii-bits`, `tabelle`, `zeilen` |
| `extra` | weitere Angaben des Übungstyps, zum Beispiel `{muss: [for]}` |

In Texten: `{a}` Zahl, `{a:+}` mit Rechenzeichen, `{a:k}` mit Klammer bei negativen Zahlen, `{=a*2}` ausgerechnet, `{a:b}` als Bitfolge, `{a:z}` als ASCII-Zeichen, `{a:x}` ohne Tausenderpunkt.
