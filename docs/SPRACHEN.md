# „Wo stehe ich?“ in anderen Sprachen

Kinder wählen im Test oben mit der Weltkugel eine Sprache: Englisch, Türkisch, Ukrainisch, Arabisch, Russisch oder Rumänisch. Deutsch als Fach bleibt deutsch. Zwischendurch kommen Aufgaben auf Deutsch, damit die Lehrkraft sieht, ob die Sprache die Hürde ist (Grenzwerte: [LESECHECK.md](LESECHECK.md)).

**Alle Übersetzungen sind maschinell entstanden und nicht von Muttersprachlern geprüft.** Verbesserungen sind willkommen, siehe unten. Wie viel fertig ist, zeigt `node werkzeuge/sprachen.mjs pruefe`. Fehlt etwas, erscheint die Aufgabe auf Deutsch mit einem Hinweis.

## Aufbau

- `training/sprachen/<kürzel>/<fach>.txt`: je Zeile `kennung<Tab>Übersetzung`. Die Kennung ist die Prüfsumme des deutschen Textes. Ändert sich der, gilt die Übersetzung nicht mehr, statt falsch zu werden.
- `<1>`, `<2>` stehen für Zahlen, Formeln und Zeichnungen. Jede Marke muss genauso oft vorkommen wie im Deutschen, die Reihenfolge ist frei.
- `training/sprachen/oberflaeche-de.txt`: feste Texte der Testseite, Übersetzungen in `<kürzel>/oberflaeche.txt`.
- Rechenzeichen, Dezimalkomma und Einheiten bleiben wie auf dem deutschen Blatt. Rechnungen im Arabischen behalten ihre Richtung.
- Zahlen, Fragen und Reihenfolge der Antworten sind in jeder Sprache dieselben. `tests/sprachen.test.ts` prüft das für jede übersetzte Aufgabe.

## Übersetzen und verbessern

```sh
node werkzeuge/sprachen.mjs offen tr mathe              # was noch fehlt
node werkzeuge/sprachen.mjs rein tr mathe datei.txt     # Zeilen prüfen und aufnehmen
npx vitest run tests/sprachen.test.ts
```

Einzelne Zeilen kannst du auch direkt in der Datei ändern. Eine neue Sprache kommt hinten in `src/lernmodell/sprachen.ts` dazu. Nummern nie ändern, sie stehen in alten Codes.
