# „Mehr üben“: Zusatzaufgaben schreiben

Zu jeder Nummer gibt es unter `#/ueben/<Nummer>` immer neue Aufgaben in drei Stufen. Sie sind zusätzlich zu den Arbeitsblättern. Ihre Lösungen stehen offen in diesem Projekt, gehören also nicht in Tests.

Die Vorlagen liegen in `training/<fach>/<klasse>.yaml`, nach Nummern geordnet. Eine neue Vorlage ist eine neue Zeile. Danach `make generator NUR=mathe/8` aufrufen.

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
| `sorten` | `{Gruppe: [Begriff, Begriff], …}`, gezogene Begriffe werden den Gruppen zugeordnet |
| `ordne` | `[[Text, Term], …]`, die Texte werden nach dem Wert des Terms geordnet, der kleinste oben. Gleiche Werte werden nicht gezogen. |
| `fehler`, `falsch` | `fehler` ist der richtige Rechenweg, Zeile für Zeile. `falsch` enthält Fassungen `[Nummer der ersten falschen Zeile, neue Zeile, Folgezeile, …, '!Erklärung']`. Gefragt ist die erste falsche Zeile. Die Folgezeilen müssen mit dem Fehler weiterrechnen. |
| `code` | Python-Programm, gefragt ist die Ausgabe. `ansicht: struktogramm` zeigt ein Struktogramm. |
| `programm` | Musterlösung, gefragt ist das Programm. `eingaben` wie in `MATERIAL.md` |
| `gitter` | neues Roboterfeld mit so vielen geraden Strecken |
| `macher`, `woerter`, `schluessel` | `caesar-ver`, `caesar-ent`, `caesar-knacken`, `morse-lesen`, `ascii-lesen`, `ascii-bits`, `tabelle`, `zeilen` |
| `extra` | weitere Angaben des Übungstyps, zum Beispiel `{muss: [for]}` |

In Texten: `{a}` Zahl, `{a:+}` mit Rechenzeichen, `{a:k}` mit Klammer bei negativen Zahlen, `{=a*2}` ausgerechnet, `{a:b}` als Bitfolge, `{a:z}` als ASCII-Zeichen, `{a:x}` ohne Tausenderpunkt.

In Formeln ersetzt `{a}` auch dann eine Zahl, wenn LaTeX gemeint ist. Heißt eine Zahl `a`, schreibe deshalb `\vec a` statt `\vec{a}` und `\frac U I` statt `\frac{U}{I}`.

## Aufträge und Übungen zu den Laboren

`training/labore.yaml` hat zu jedem Labor einen Eintrag. Er erscheint auf der Seite `#/labor/<Name>`.

| Angabe | Bedeutung |
|---|---|
| `probiere` | Forscheraufträge als `[Auftrag, Erklärung zum Aufklappen]` |
| `aus` | passende Nummern, zum Beispiel `mathe/7:3.2`. Ihre Vorlagen werden mitgezogen und die Themen verlinkt. |
| `aufgaben` | eigene Vorlagen wie oben |

Prüfen: `make generator NUR=labore`.

## Zufallsgenerator und Prüfung

Der Generator würfelt Zahlen aus `zahlen`, rechnet die Lösung mit denselben Zahlen aus und füllt Text, Tipp und Lösungsweg. Er läuft als normales TypeScript im Browser, WebAssembly ist dafür nicht nötig. Geprüft wird dreimal (`src/ueben/pruefer.ts`):

1. **Beim Schreiben:** `make generator` zieht jede Vorlage 1000-mal. Fehler (✗) müssen behoben werden, Hinweise (?) sind zum Nachsehen.
2. **Vor jeder Veröffentlichung:** `make test` zieht jede Vorlage 40-mal. Bei einem Fehler geht die Website nicht online.
3. **Beim Üben:** Jede gezogene Aufgabe wird kurz geprüft, bevor sie erscheint. Eine fehlerhafte wird verworfen und neu gezogen.

| Regel | Fehler, wenn … |
|---|---|
| Text | ein Platzhalter offen bleibt, eine Formel nicht darstellbar ist oder zwei Vorzeichen aufeinandertreffen |
| Lösung | sie keine endliche Zahl ist oder die richtige Antwort abgelehnt wird |
| Runden | die wie verlangt gerundete Antwort abgelehnt wird oder eine Angabe zum Runden fehlt |
| Toleranz | eine um 20 % falsche Antwort angenommen wird |
| Auswahl | zwei Antworten gleich sind |
| Vielfalt | es weniger als 8 Zahlenvarianten gibt |
| Hinweis: Lösungsweg | das Ergebnis nicht im Lösungsweg steht, zum Beispiel weil dort eine andere Zahl herauskommt |
