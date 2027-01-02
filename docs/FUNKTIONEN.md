# Was Blattwerk kann

Ein Rundgang mit Bildern. Alle Kinder und Ergebnisse darauf sind erfunden. `node werkzeuge/bilder.mjs` nimmt die Bilder neu auf.

**Inhalt:** [Start](#start) · [Üben](#üben) · [Labore](#labore) · [Medien](#medien) · [Programmieren](#programmieren-und-netzwerke) · [Treffpunkt](#treffpunkt) · [Wo stehe ich?](#wo-stehe-ich) · [Für Lehrkräfte](#für-lehrkräfte) · [Datenschutz](#datenschutz)

## Start

Auf jedem Arbeitsblatt steht eine Nummer, zum Beispiel **M7-2.3a**. Hier eingetippt, öffnet sie die Lösungen oder weitere Übungen dazu. Die Lösungen brauchen einen Code von der Lehrkraft.

![Startseite mit Eingabefeld für die Blattnummer](bilder/start.webp)

Das Feld nimmt die Nummer vom Blatt oder ein Thema: Bei „Brüche 6“ stehen die passenden Lektionen sofort darunter. Wer einmal **Meine Klasse** antippt, landet in jedem Fach gleich bei der eigenen Klasse.

Jedes Fach hat eine eigene Farbe und eine Übersicht nach Klassen und Themen.

![Übersicht der Mathe-Themen für Klasse 5 mit Fortschrittskreisen](bilder/fach.webp)

## Üben

- Auswahl: erst das Fach, dann die Klasse, dann das Thema oder „Bunt gemischt“. Mit der Nummer vom Blatt geht es direkt.
- Drei Stufen: Einstieg, Training, Knobelei. Die Zahlen wechseln bei jeder Runde.
- Tipps, Lösungsweg und sofortige Rückmeldung.
- Unter **Wo stehe ich?** stellt „Einfach loslegen“ eine Aufgabe nach der anderen, passend zum eigenen Stand.

![Übungsaufgabe mit Eingabefeld, Tipp und Lösung](bilder/ueben.webp)

Der Katalog durchsucht alle Übungen und Labore. Eine Auswahl lässt sich als Link teilen.

![Katalog mit Suche und Filtern](bilder/katalog.webp)

## Labore

Gezeichnete Versuche zum Ausprobieren, mit Forscheraufträgen und Übungen: Regler ziehen, vermuten, nachprüfen.

![Übersicht der Labore](bilder/labore.webp)

Zwei große Simulatoren sind dabei: **Schaltungen bauen** und die **Optische Bank**. Sie stehen auf der Startseite, in der Laborübersicht und auf der Physikseite vorn und lassen sich auch als „Falstad“ oder „Ray Optics“ suchen. Beide haben fertige Aufbauten, eine leere Fläche und ein Vollbild. Jeder Aufbau hat eine eigene Adresse und einen Mediencode, so öffnet ein Code auf dem Arbeitsblatt genau den passenden Versuch.

![Schaltungslabor mit Spannungsteiler](bilder/schaltungslabor.webp)

| Mathe: Gleichungswaage | Physik: Stromkreis |
|---|---|
| ![Balkenwaage mit x-Blöcken und Gewichten](bilder/labor-waage.webp) | ![Reihenschaltung mit zwei Lampen und Batterie](bilder/labor-stromkreis.webp) |

## Medien

Ausgesuchte Filme, Artikel, Töne und Lernspiele aus öffentlich-rechtlichen Angeboten, geordnet nach Fach, Klasse und Thema. Immer dabei: Quelle, Datum, Lizenz und wohin der Verweis führt.

![Medien nach Fächern mit Eingabefeld für den Mediencode](bilder/medien.webp)

- **Erklärvideos:** eigene kurze Videos mit Sprecher und Untertiteln, in der Medien-Rubrik „Erklärvideos“, beim Fach und in der passenden Lektion. Jedes hat einen Mediencode. Gemacht mit Manim, die fertigen Dateien liegen offen in `blattwerk-material` (`werkzeuge/erklaervideos/LIESMICH.md`). Unter Übungen und Lösungen steht „Kannst du das noch?“ mit den Videos zum nötigen Vorwissen (`src/medien/vorwissen.ts`), sobald es sie gibt. In der Fußzeile jeder Seite führt ein Filmzeichen zum Video der offenen Lektion, sonst zu allen.
- **Mediencode:** fünf Zeichen vom Arbeitsblatt, zum Beispiel `R73WP`, auf dem Blatt mit dem Medien-Zeichen davor. Er führt zu einem Beitrag, zu einer Suche oder zu einer Nachrichtenliste. Das Feld auf der Startseite versteht ihn auch.
- **Aktuelles:** Schlagzeilen und Videos zum Thema, frisch vom Anbieter. Blattwerk fragt vorher einmal, die Erlaubnis lässt sich zurücknehmen.
- Mehr dazu: [MEDIEN.md](MEDIEN.md).

![Ein Thema mit ausgesuchten Beiträgen und der Frage vor dem ersten Abruf](bilder/medien-thema.webp)

## Programmieren und Netzwerke

- **Turtle:** Blöcke, Python und Struktogramm nebeneinander.
- **Notizbuch:** echtes Python im Browser, speichert `.ipynb`. Jede Zelle lässt sich auf Java oder SQL umstellen.
  - **Java:** der Übersetzer aus dem OpenJDK, ohne Server. Erlaubt sind ganze Programme, Klassen, Methoden oder einzelne Anweisungen. Klassen aus früheren Zellen bleiben bekannt, Variablen nicht. Die erste Java-Zelle lädt etwa 8 MB.
  - **SQL:** SQLite. Die Datenbank liegt als `datenbank.db` bei den Dateien, Python kann sie mit `sqlite3` öffnen.
  - **ORM:** In Python gehen auch Peewee und SQLAlchemy. Tabellen sind dann Klassen, Datensätze Objekte. Beide liegen bei Blattwerk selbst und brauchen kein Internet von außen. Fertige Beispiele stehen in den Hilfsbausteinen.
- **Terminal:** Bash ausprobieren, mit denselben Dateien.
- **Netzwerk:** Rechner, Switches und Router verbinden. Die Pakete laufen wirklich durch das gebaute Netz.

| Turtle | Notizbuch |
|---|---|
| ![Turtle mit Blöcken und Python](bilder/turtle.webp) | ![Notizbuch mit Codezellen](bilder/notizbuch.webp) |
| **Terminal** | **Netzwerk** |
| ![Terminal im Browser](bilder/terminal.webp) | ![Netzwerk aus verbundenen Geräten](bilder/netzwerk.webp) |

![Drei Zellen im Notizbuch: Java meldet einen Zugriff auf ein privates Attribut, SQL zählt Kunden je Stadt, Python liest dieselbe Datenbank](bilder/notizbuch-sprachen.webp)

## Treffpunkt

Eine Klasse verbindet sich zum gemeinsamen Üben, für Duelle, Chat und Pinnwand. Alles liegt verschlüsselt bei der Gruppe selbst. Mehr dazu: [TREFFPUNKT.md](TREFFPUNKT.md).

![Treffpunkt mit Anmeldung über Adresse und PIN](bilder/treffpunkt.webp)

## Wo stehe ich?

Ein Selbsttest in Mathe, Deutsch, Englisch, Informatik, Physik, Chemie, Biologie, Geografie, Gemeinschaftskunde, Musik, Geschichte und WBS. Jede Antwort bestimmt, welche Frage als Nächstes am meisten hilft. Es gibt keine Note.

![Übersicht der Fächer mit Stand und nächsten Schritten](bilder/stand.webp)

- Jede ernsthafte Antwort zieht die Flagge höher, egal ob richtig oder falsch. Nur schnelles Klicken bringt nichts.
- Nach einer falschen Antwort bleiben die richtige Lösung und die Erklärung stehen, bis man „Weiter“ drückt.
- Zwischendurch kommt absichtlich etwas Schwereres, damit niemand auf einer Stufe festhängt.
- Unter der Flagge steht, wie weit sie ist: bei Regen und grau am Anfang, immer fröhlicher nach oben, bei 100 % mit Party.
- Ein kurzer Lesecheck prüft, ob das Lesen selbst die Hürde ist. Er zählt nicht für das Fach. [Was genau geprüft wird, mit Quellen](LESECHECK.md), steht auch in Blattwerk selbst.
- Blattwerk merkt, wenn jemand wahllos klickt, unsicher ist oder gerade weg ist.
- „Passend üben“ nutzt das Ergebnis für die nächsten Aufgaben.
- Ein alter Bericht (PDF oder Foto) lässt sich laden. Dann startet der nächste Test mit diesem Vorwissen, auch in einem anderen Fach.

| Frage mit Zeichnung | Lesecheck | Geschafft |
|---|---|---|
| ![Frage mit Zahlengerade und Zahlenfeld](bilder/test-frage.webp) | ![Kurze Sätze: stimmt oder stimmt nicht](bilder/test-lesecheck.webp) | ![Flagge oben, darunter der QR-Code](bilder/test-code.webp) |

### In einer anderen Sprache

Wer noch wenig Deutsch kann, wählt mit der Weltkugel eine von sechs Sprachen. Zwischendurch kommen Aufgaben auf Deutsch. Gelingt Mathe nur in der anderen Sprache, erfährt das die Lehrkraft. Die Übersetzungen sind maschinell und noch nicht vollständig, siehe [SPRACHEN.md](SPRACHEN.md).

| Sprache wählen | Dieselbe Aufgabe auf Arabisch |
|---|---|
| ![Liste mit sieben Sprachen, jede in ihrer eigenen Schrift](bilder/test-sprache.webp) | ![Zahlengerade mit arabischer Frage](bilder/test-arabisch.webp) |

### Der eigene Bericht

![Kopf des Berichts mit QR-Code und nächsten Schritten](bilder/bericht.webp)

Der Verlauf zeigt jede Frage nach Schwierigkeit und Ergebnis.

![Verlauf der Fragen, nach leicht, mittel und schwer sortiert](bilder/bericht-weg.webp)

**Jede Zahl lässt sich zurückverfolgen.** „Woher kommt diese Zahl?“ nennt alle Fragen dahinter. Ein Klick führt zur Frage mit Antwort, Rückmeldung und Kompetenzen des Bildungsplans. Alles gibt es auch als Tabelle (CSV).

| Kompetenzbereiche | Einzelne Fragen |
|---|---|
| ![Balken je Kompetenzbereich mit aufgeklappter Fragenliste](bilder/bericht-herkunft.webp) | ![Frage mit Antwort, Rückmeldung und Kompetenzen](bilder/bericht-frage.webp) |

Gibt es starke Hinweise auf Schwierigkeiten beim Lesen oder Schreiben, rät der Bericht, das von einer Fachperson prüfen zu lassen. Das ist **keine Diagnose**.

![Tipp zum Lesen im Bericht](bilder/bericht-lesetipp.webp)

Wie geprüft wird und worauf es sich stützt, ist offen erklärt.

![Seite „Was hier geprüft wird“](bilder/pruefungen.webp)

## Für Lehrkräfte

![Übersicht der Werkzeuge für Lehrkräfte](bilder/lehrkraft.webp)

Gehört zu dieser Website ein Treffpunkt-Server, steht oben rechts **Anmelden**. Danach findet ein Suchfeld auf der Startseite jedes Blatt, und je Nummer stehen Blatt, Lösung, Übungen, Medien und Quiz in einer Zeile. Querbeet, Luanti, Hefte und Bände haben eigene Seiten. Mehr dazu: [TREFFPUNKT.md](TREFFPUNKT.md#arbeitsblätter-für-lehrkräfte).

### Klassenbild

Codes mit der Kamera scannen oder PDFs, Scans und Fotos laden. Wer zweimal abgibt oder neu anfängt, zählt nur einmal. Eine Sammlung lässt sich mit allen Einzelantworten sichern und wieder laden.

![Klassenbild mit Schätzung und Unsicherheit je Kompetenz](bilder/klassenbild.webp)

Liegt es vielleicht am Lesen, am Schreiben oder an der Sprache, steht das mit der ID über dem Klassenbild. Es wird nicht mitgedruckt und nicht weitergegeben.

![Hinweis mit ID über dem Klassenbild](bilder/klasse-hinweis.webp)

| Alle Berichte im Überblick | Kompetenzbereiche der Klasse |
|---|---|
| ![Tabelle: Berichte und Kompetenzbereiche](bilder/klasse-ueberblick.webp) | ![Balken je Kompetenzbereich](bilder/klasse-kompetenzen.webp) |
| **Einzelner Bericht** | **Für den Fachvorsitz** |
| ![Bericht eines Kindes ohne Namen](bilder/klasse-einzeln.webp) | ![Klassenbericht mit QR-Code](bilder/fachvorsitz.webp) |

Der Fachvorsitz führt die Berichte mehrerer Klassen zusammen und druckt daraus den Bericht für die Schulleitung. Dort stehen Werte erst ab 5 Ergebnissen.

**Grenze:** Die Schwierigkeit der Aufgaben ist nicht an echten Lernenden geeicht. Die Ergebnisse taugen für Gespräche und zum Planen, nicht für Noten oder Vergleiche.

### Eigenes Material und Tests

Übungen und Tests im Browser schreiben, über Moodle verteilen und auswerten. Schreibweise: [MATERIAL.md](MATERIAL.md).

![Editor mit Vorschau](bilder/material.webp)

## Datenschutz

- Unter „Medien“ fragt der Browser erst nach einem Ja bei fremden Anbietern an: Suchwörter gehen an mediathekviewweb.de, Schlagzeilen kommen von tagesschau, SWR und Planet Schule. Sie sehen dabei die IP-Adresse.
- Keine Anmeldung. Stand und Antworten bleiben im Browser, bis jemand den Code oder die Datei weitergibt.
- Im Code stehen eine zufällige ID, die Zeit und die Antworten, aber kein Name.
- Mehr zu Bericht und Code: [LERNMODELL.md](LERNMODELL.md).

## Selbst betreiben

Blattwerk gibt es als Docker-Image, siehe [DOCKER.md](DOCKER.md). „Wo stehe ich?“ ist nur auf freigegebenen Adressen zu sehen, nicht auf localhost.
