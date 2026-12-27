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

## Zusammenleben

`training/zusammenleben.yaml` gehört zu keinem Blatt. Unter `#/ueben/zusammenleben` stehen dort Aufgaben zu Regeln, Eigentum, Streit, Demokratie, Rechten und Netz. Dieselben Aufgaben bekommt, wer im Treffpunkt eine Auszeit vom Spiel Luanti hat (`docs/luanti/README.md`). Antworten mit Komma in einfache Anführungszeichen setzen, sonst zerteilt YAML sie. Ein Test achtet darauf.

## Zeichnungen in Aufgaben

`![Beschreibung](skizze:art?angabe=wert&angabe=wert)` zeichnet ein Bild aus den gezogenen Zahlen. Es geht in Fragen, Antworten, Aussagen und Erklärungen, also auch „Welcher Graph passt?“ mit Bildern als Antworten. Die Beschreibung liest der Bildschirmleser vor. Sie sagt, was zu sehen ist, aber nicht die Lösung. Bei einem Fehler in den Angaben erscheint statt des Bildes nur die Beschreibung, und `tests/skizze.test.ts` schlägt an.

Listen trennt `;`, ein Leerzeichen schreibt man als `_`. `{a}` und `{=2*a}` gehen überall.

| Art | Angaben |
|---|---|
| `strahl` | `x=von;bis`, `s` Zahlenschritt, `t` Teilstriche, `n` beschriftete Zahlen, `p=Name:Stelle`, `i=von:bis:Enden` gefärbter Bereich (`o` offen, `z` geschlossen) |
| `saeulen` | `d=Name:Wert;…`, `y` Achsenname, `von` unterer Rand, `s` Schritt, `werte=1` Zahlen über den Säulen |
| `kreis` | `n` Teile und `k` gefärbte Teile oder `d=Name:Anteil;…` |
| `raster` | `b` Spalten, `h` Zeilen, `k` gefärbte Felder |
| `graph` | `x=von;bis`, `y=von;bis`, `f=Term;Term`, `n` Namen, `z=x:y;…` Linienzug, `p=Name:x:y;…`, `xn`, `yn` Achsennamen, `sx`, `sy` Schritte |
| `dreieck` | `w=Winkel A;Winkel B`, `wt` Winkelnamen, `st` Seiten AB;BC;CA, `e` Ecken |
| `rechteck`, `lform`, `hoehe` | Maße `b`, `h` (dazu `c`, `d`; `g`, `v`, `o`), Beschriftung `st`, Höhe `ht` |
| `geraden` | `w` Winkel, `t=Platz:Name;…`, `p=1` zweite Parallele |
| `strahlensatz` | `a`, `b` Längen, `t` vier Beschriftungen |
| `box` | `x=von;bis`, `d=Name:min:q1:median:q3:max;…` |
| `urne` | `d=blau:3;orange:5` Kugeln in einem Gefäß (blau, orange, grün, lila, grau, gelb) |
| `feld` | Vierfeldertafel: `z=Zeile;Zeile`, `s=Spalte;Spalte`, `d=a;b\|c;d`, `summe=1` mit Summen |
| `noten` | `n` Noten wie in kaforge (`c'4 d'8`, Leerzeichen als `_`, Taktstrich `!`, Akkord `[c' e']4`), `takt`, `t` Tonart (`G-Dur`), `s=bass` oder `rhythmus`, `tempo`, `namen=1`, `stumm=1` ohne Abspielknopf, `q` Quelle (bei jedem fremden Stück Pflicht, Klammern als `%28` und `%29`) |
| `hoer` | wie `noten`, zeigt aber nur den Abspielknopf |
| `baum` | `a=Name:Zahl;…`, `b=Äste zum ersten Ausgang\|Äste zum zweiten` |

Einen kurzen Lesetext mit mehreren unabhängigen Fragen schreibt man als `aussagen` mit dem Text als Auftrag. Gezogen werden vier Aussagen, jede hat ihre eigene Begründung.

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

## „Einfach loslegen“, Test und Klassenbild

Es gibt sie je Fach getrennt, mit eigenem Stand, eigenem Code und eigenem Klassenbild:

| Adresse | Zweck |
|---|---|
| `#/los/mathe`, `#/los/deutsch` | endlos üben, Klasse und Niveau findet das Lernmodell selbst |
| `#/los/9`, `#/los/deutsch/9` | Test für Klasse 9, ohne Zwischenseiten |
| `#/los/0`, `#/los/deutsch/0` | Test, vor der ersten Aufgabe tippt jedes Kind seine Klasse an |
| `#/stand/mathe`, `#/stand/mathe/9` | eigener Bericht zu jeder Frage, auch zum Drucken |
| `#/klassenbild/mathe`, `#/klassenbild/deutsch` | Testlink zeigen, Codes scannen, auswerten |
| `#/fachbericht/mathe`, `#/fachbericht/deutsch` | Fachvorsitz: Klassenberichte und Einzelblätter zusammenführen |

Ein Fach erscheint, sobald es `src/lernmodell/<fach>.wasm` gibt. Diese Dateien liegen nur übersetzt vor, ihr Quelltext gehört nicht zu diesem Projekt, und sie laufen nur auf freigegebenen Adressen, nicht auf `localhost`. Sie wählen jede einzelne Aufgabe aus. Ohne sie gibt es die Seiten nicht.

**Klasse.** Die Angabe ist der Ausgangspunkt, kein fester Rahmen. Passen die Antworten nicht dazu, verschiebt das Lernmodell die Höhe, nach oben leichter als nach unten. Der Link für eine bestimmte Klasse fragt nicht nach.

**Immer andere Aufgaben.** Der Test läuft offen im Klassenzimmer. Zahlen werden gewürfelt, Aussagen und Paare aus einem Vorrat gezogen, und das Lernmodell stellt nicht allen dieselben Fragen. `tests/vielfalt.test.ts` prüft, dass zwölf Kinder mindestens vier verschiedene Fassungen sehen.

**Flagge.** Jede ernsthafte Antwort zieht eine Flagge höher, egal ob richtig oder falsch. „Weiß ich nicht“ zählt auch, solange es nicht die Regel ist. Passen Antworten nicht zusammen oder sieht es nach wahllosem Klicken aus, sinkt sie wieder. Oben (nach etwa 40 Aufgaben) ist das Bild vom Lernstand genau genug, und alle wichtigen Kompetenzbereiche kamen vor. Einen Code gibt es schon ab 5 Aufgaben als Zwischenstand. Gibt dieselbe Person später noch einmal ab, ersetzt der neue Stand den alten. Das erkennt Blattwerk an der zufälligen ID des Durchgangs.

**Daten.** Stand, Zeiten und Eingaben bleiben im Browser. Der QR-Code enthält die letzten 60 Aufgaben mit Antwort und Ergebnis, ohne Namen und Bearbeitungszeiten, dazu die ID und den Zeitpunkt des Codes. Das PDF enthält bis zu 300 (`Keywords`). `#/klassenbild` liest Codes mit der Kamera und Dateien (Original-PDFs, Scans, Fotos), ebenfalls nur im Browser. Ein Bild entsteht ab fünf Berichten.

**Auswertung.** Prozessbezogene Bereiche: wie gut mittelschwere Aufgaben gelingen, wenn der Stoff darin verstanden ist, deshalb unabhängig von der Klassenstufe. Inhaltsbereiche, inhaltsbezogene Kompetenzen und Themen: welcher Anteil der Klasse sie wahrscheinlich verstanden hat. Überall steht dabei, wie unsicher die Schätzung ist.

Im PDF steckt außerdem der Aufgabenverlauf als Anlage `verlauf.csv` (`src/los/verlauf.ts`): je Aufgabe Kennung, Prüfsumme der Vorlage, Zufallszahl, Ergebnis, Antwort, Zeiten und Fassung des Lernmodells. Aus Kennung und Zufallszahl entsteht genau dieselbe Aufgabe noch einmal. Der Tag zählt ab der ersten Aufgabe, Name, Datum und Uhrzeit fehlen im Verlauf, getippte Wörter bleiben nur, wenn sie zur Aufgabe gehören, sonst werden die Buchstaben ersetzt. Gespeichert werden höchstens die letzten 5000 Aufgaben. Das Klassenbild schreibt alle Verläufe mit Aufgabentext in eine Tabelle. Der QR-Code ist dafür zu klein und enthält nur den Datensatz.

Die kurzen Aufgaben dafür stehen in `training/diagnose/<klasse>.yaml` (Mathe) und `training/diagnose-<fach>/<klasse>.yaml`. Diese Dateien werden erzeugt und nicht von Hand geändert. Prüfen: `make generator NUR=diagnose`.
