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
