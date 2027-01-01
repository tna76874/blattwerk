# Simulatoren: Schaltungen und Optik

| Labor | Programm | Urheber | Lizenz |
|---|---|---|---|
| `#/labor/schaltung` | [CircuitJS1](https://github.com/pfalstad/circuitjs1) | Paul Falstad, Iain Sharp | GPL 2 oder später |
| `#/labor/optik` | [Ray Optics Simulation](https://github.com/ricktu288/ray-optics) | Yi-Ting Tu (ricktu288) und weitere | Apache 2.0 |

Beide sind **Submodule** und bleiben unverändert. `bauen.mjs` arbeitet in einer Kopie, wendet die Anpassungen an und legt das Ergebnis nach `public/simulatoren/` (nicht in Git). Nach dem Klonen einmal: `git submodule update --init`. `make dev`, `make test` und `make bau` bauen die Simulatoren bei Bedarf mit. Fehlt ein Submodul, sagt das Labor das, der Rest der Seite läuft.

Die Optik wird mit ihren eigenen npm-Paketen und Webpack gebaut. Das braucht `make`, `git` und beim ersten Mal Netz. Die Pakete liegen danach in `node_modules/.cache/simulatoren-optik` und werden nur neu geholt, wenn sich ihre Liste ändert.

## Neue Fassung übernehmen

```
make simulatoren-neu
```

Das holt den neuesten Commit, baut und prüft. Danach kurz im Browser ansehen, `git add werkzeuge/simulatoren` und committen. Passt eine Anpassung nicht mehr, nennt der Bau Datei und Stelle; dann `aenderungen.mjs` nachziehen. Zurück zur alten Fassung: `git submodule update`. Ein laufendes `make dev` nach jedem Neubau neu starten, Vite kennt die neuen Dateien sonst nicht.

## Adressen

Jeder Aufbau hat eine feste Adresse wie `#/labor/schaltung/reihe`. Die Kürzel (`AUFBAUTEN` in `src/labor/simulatoren.ts`) stehen hinter Mediencodes auf gedruckten Blättern: nie umbenennen, nur ergänzen.

## Was angepasst wird

- **Startoptionen** (`src/labor/simulatoren.ts`): Deutsch, Widerstand als Rechteck, Gatter nach IEC, heller Grund, Farben.
- **Aussehen**: `schaltung/blattwerk.css`, `optik/blattwerk.css`. Deutsche Texte der Optik: `optik/de.json` (ergänzt und ersetzt die des Originals). Verbindung zu Blattwerk und Farben der Optik: `optik/blattwerk.js`.
- **Quelltext** (`aenderungen.mjs`): Lampe als Kreis mit Kreuz, Leuchtdiode als Diode mit Pfeilen, neue Lampen für 6 V, deutsche Knöpfe, kein Werbefeld, kein Kurzlink-Dienst, kein eigener Zwischenspeicher. Aus der Optik fliegt der KI-Assistent ganz heraus, denn er schickt Aufbau und Text an einen fremden Dienst.
- **Keine fremden Server**: Die Originale laden Skripte von Dropbox, Google Analytics, jQuery, Bootstrap und Cloudflare. Der Bau nimmt sie heraus, die nötigen Bibliotheken (jQuery, Bootstrap, Knockout, lz-string, alle MIT) kommen aus `node_modules`. Zusätzlich verbietet eine Regel in der Seite jede Verbindung nach außen.

## Lizenzen einhalten

Der Lizenztext liegt jeweils als `LIZENZ.txt` neben dem gebauten Programm. Unter jedem Simulator stehen Urheber, Lizenz, ein Link auf genau den Commit, aus dem gebaut wurde, und einer auf die Anpassungen hier. Diese Anpassungen an CircuitJS1 stehen unter der GPL 2 oder später, die an der Ray Optics Simulation unter Apache 2.0.
