# Das Lernmodell und wie es auf die Website kommt

Die Datei `src/lernmodell/lernmodell.wasm` (alle Fächer in einer) ist ein eigenes Werk mit eigener Lizenz
(`src/lernmodell/LIZENZ.md`). Sie liegt **nicht** in diesem Repo und nicht in seiner Versionsgeschichte.
Quelltext und Bau: privates Repo `blattwerk-lernmodell`.

## Ablauf, ganz von selbst

Beide Repos dürfen in beliebiger Reihenfolge oder gleichzeitig gepusht werden. `werkzeuge/modell-schluessel.sh` berechnet aus
`training/` und `src/lernmodell/kern.ts` einen Schlüssel. Er steht im Namen jedes Releases, und die Website nimmt nur ein
Release mit genau ihrem Schlüssel.

1. **Push im privaten Repo:** Es baut und testet das Modell und legt es als Release ab. Sind die Aufgaben dazu schon hier
   auf `main`, startet es danach den Bau der Website.
2. **Push hier:** Gibt es ein passendes Release, geht die Website damit online. Gibt es keins, bestellt sie es im privaten
   Repo. Bis es fertig ist, bleibt die bisherige Website unverändert stehen.

Bleibt die Website auf dem alten Stand, ist der Lauf im privaten Repo rot oder dort fehlt ein Push.

## Der Bericht zu jeder Frage

- Kinder: `#/stand` → „Mein Bericht“ (`#/stand/mathe`, zu einem Test `#/stand/mathe/7`). Lehrkraft: `#/klassenbild/mathe` mit den Reitern
  „Fragen und Kompetenzen“, „Einzelne Berichte“ und „Für den Fachvorsitz“. Fachvorsitz: `#/fachbericht/mathe`.
- Der Code im QR-Bild beginnt mit `*` und enthält das Ergebnis und die letzten 60 Antworten (`src/los/kodierung.ts`): Platznummern, Zahlen und
  nur solche Wörter, die zur Aufgabe gehören. Die Aufgaben selbst entstehen bei der Lehrkraft aus dem Startwert neu. Ältere Codes ohne Antworten
  bleiben lesbar.
- **Bestehende Vorlagen nie umsortieren, neue immer hinten anhängen.** Eine geänderte Vorlage erkennt der Bericht an der Prüfsumme und zeigt dann
  keine Antworten dazu.
- **Weitergabe:** Lehrkraft → Fachvorsitz → Schulleitung. Der Fachvorsitz bekommt entweder die Einzelblätter oder den Klassenbericht mit QR-Codes
  (`src/los/gruppe.ts`), auch gemischt. Der gedruckte `#/fachbericht` ist der Bericht für die Schulleitung.
- **ID und Zeit:** Jeder Durchgang hat eine zufällige ID (`src/los/sitzung.ts`). Sie steht mit der Zeit auf dem Blatt und im Code. Jede ID zählt nur
  einmal, mit dem neuesten Stand. Wer innerhalb von 90 Minuten nach der letzten Antwort neu anfängt, behält seine ID, auch bei einer anderen Klassenstufe
  oder nach geschlossenem Tab. Außer nach der Klasse wird das Kind dabei nichts gefragt. Beim Einsammeln zählt der letzte brauchbare Durchgang (ab 300 von 1000 Punkten,
  sonst der mit den meisten ernsthaften Antworten). Das Klassenbild meldet solche Fälle mit der ID. Haben zwei Personen kurz nacheinander am selben
  Rechner gearbeitet, trennt die Lehrkraft sie dort mit einem Knopf. **Grenze:** Ein anderer Browser, ein anderes Gerät oder ein privates Fenster ergibt
  immer eine neue ID. Das lässt sich ohne Anmeldung nicht erkennen.
- **Klasse festlegen:** Kinder tippen ihre Klasse auch falsch an. Was die Lehrkraft im Klassenbild oben wählt, geht deshalb vor: im Klassenbild, in
  jedem Einzelbericht, bei „Andere Stufe als die Klasse“ und im Bericht für den Fachvorsitz. Wer etwas anderes angegeben hatte, steht mit ID dabei. Solange
  nichts gewählt ist, rechnet das Klassenbild mit der Angabe der meisten und bietet an, sie festzulegen. Einzelne Blätter, die direkt an den Fachvorsitz
  gehen, tragen nur die Angabe des Kindes.
- **Andere Stufe als die Klasse:** Passt der Test die Fragen nach unten an und gelingt dort das meiste, steht das im Einzelbericht der Lehrkraft, mit
  den gezählten Aufgaben („Arbeitet sicher auf Stoff bis Klasse 6, etwa ein Jahr zurück“), und als Liste mit IDs im Klassenbild. Die Zuordnung bleibt
  immer die Klasse. Das Kind liest nur, worauf es aufbauen kann. Gedruckt
  wird der Kasten der Lehrkraft nicht. Fachvorsitz und Schulleitung bekommen es nicht.
- **Fragenpflege:** Ab fünf Berichten sichert „Fragen und Kompetenzen“ eine JSON-Datei mit Summen je Frage (gestellt, gelöst, übersprungen, geraten), ohne
  Person, ID, Datum und Antworttexte. Damit lassen sich im privaten Repo schlechte Fragen finden.
- **Lesecheck:** In jedem Fach kommen zwei kurze Proben, bei Auffälligkeiten mehr. Sie zählen nicht für das Fach. Einen starken Hinweis
  sehen das Kind und die Lehrkraft, nicht aber Fachvorsitz und Schulleitung. Was geprüft wird, mit Quellen: [LESECHECK.md](LESECHECK.md).
- **Sprache:** Mathe und Physik sind auf eine andere Sprache umstellbar, mit Gegenprobe auf Deutsch, siehe [SPRACHEN.md](SPRACHEN.md).
- **Maus und Pausen:** `src/los/signale.ts` zählt Umwege, Kehrtwenden, Klicks ins Leere und Leerlauf. Der Weg selbst wird nicht gespeichert.
- **Dateien:** `src/los/einlesen.ts` liest Original-PDFs, eingescannte Stapel und Fotos. Scans brauchen etwa 2 Sekunden je Seite und mindestens 150 dpi.
- Bericht für die Schulleitung: Werte erst ab 5 Ergebnissen, auf Fünfer gerundet (`src/los/statistik.ts`), ohne IDs und ohne einzelne Klassen.

## Einmalig auf GitHub einrichten

Ein fein abgestimmter Token mit Zugriff nur auf diese beiden Repos reicht für alles: *Contents: read* und *Actions: read and write*.
Unter Settings → Secrets and variables → Actions eintragen:

| Repo | Secret | wofür |
|---|---|---|
| `blattwerk` | `LERNMODELL_TOKEN` | Release aus dem privaten Repo holen, fehlendes dort bestellen |
| `blattwerk-lernmodell` | `BLATTWERK_TOKEN` | Website nach einem neuen Release neu bauen |

Fehlt `BLATTWERK_TOKEN`, kommt ein neues Modell erst beim nächsten Push hierher auf die Seite.
Fehlt `LERNMODELL_TOKEN`, baut die Seite trotzdem, nur ohne „Einfach loslegen“, Test und
Klassenbild. Pull Requests bauen immer ohne das Lernmodell.

## Ein Netz über alle Fächer

Die Fächer liegen einzeln in der Datei, hängen aber zusammen: Wer in Mathe nur an langen Textaufgaben scheitert, bekommt
einen Hinweis auf das Lesen in Deutsch, und Deutsch schätzt das Lesen von Anfang an vorsichtiger ein. `src/lernmodell/verbund.ts`
reicht dafür die gesicherten Stände der anderen Fächer weiter. Das passiert nur in diesem Browser.

- **Einfach üben** (`#/los/<fach>`) und **Wo stehe ich?** (`#/stand`) nutzen das Wissen aus allen Fächern.
- **Tests** (`#/los/<fach>/<stufe>`) und das Klassenbild rechnen immer nur mit den Antworten aus diesem Test.

Die veröffentlichte Datei öffnet nicht auf `localhost`, das prüft die CI. Zum Entwickeln baut `sh werkzeug/bauen.sh` im privaten Repo daneben `lernmodell.lokal.wasm`. Sie läuft auch auf `localhost`. Nur `npm run dev` lädt sie, ein Bau der Website nie, und in der CI entsteht sie nicht.
