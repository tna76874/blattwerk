# Das Lernmodell und wie es auf die Website kommt

Die Datei `src/lernmodell/lernmodell.wasm` (alle Fächer in einer) ist ein eigenes Werk mit eigener Lizenz
(`src/lernmodell/LIZENZ.md`). Sie liegt **nicht** in diesem Repo und nicht in seiner Versionsgeschichte.
Quelltext und Bau: privates Repo `blattwerk-lernmodell`.

## Ablauf, ganz von selbst

1. Ein Push auf `main` im privaten Repo baut alle Fächer, testet sie gegen die Aufgaben in diesem Repo und legt
   `lernmodell.wasm` als neuestes Release dort ab.
2. Danach stößt es hier den Bau der Website an.
3. Jeder Bau von `main` holt die Datei aus dem neuesten Release (`.github/workflows/seite.yml`).

Ändern sich Diagnoseaufgaben und Modell gemeinsam, muss dieses Repo zuerst gepusht sein.

## Einmalig auf GitHub einrichten

Ein fein abgestimmter Token mit Zugriff nur auf diese beiden Repos reicht für alles: *Contents: read* und *Actions: read and write*.
Unter Settings → Secrets and variables → Actions eintragen:

| Repo | Secret | wofür |
|---|---|---|
| `blattwerk` | `LERNMODELL_TOKEN` | Release aus dem privaten Repo holen |
| `blattwerk-lernmodell` | `BLATTWERK_TOKEN` | Website nach einem neuen Release neu bauen |

Fehlt `BLATTWERK_TOKEN`, kommt ein neues Modell erst beim nächsten Push hierher auf die Seite.
Fehlt `LERNMODELL_TOKEN` oder ein Release, baut die Seite trotzdem, nur ohne „Einfach loslegen“, Test und
Klassenbild. Pull Requests bauen immer ohne das Lernmodell.

## Ein Netz über alle Fächer

Die Fächer liegen einzeln in der Datei, hängen aber zusammen: Wer in Mathe nur an langen Textaufgaben scheitert, bekommt
einen Hinweis auf das Lesen in Deutsch, und Deutsch schätzt das Lesen von Anfang an vorsichtiger ein. `src/lernmodell/verbund.ts`
reicht dafür die gesicherten Stände der anderen Fächer weiter. Das passiert nur in diesem Browser.

- **Einfach üben** (`#/los/<fach>`) und **Wo stehe ich?** (`#/stand`) nutzen das Wissen aus allen Fächern.
- **Tests** (`#/los/<fach>/<stufe>`) und das Klassenbild rechnen immer nur mit den Antworten aus diesem Test.
