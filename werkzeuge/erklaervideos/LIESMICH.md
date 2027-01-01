# Erklärvideos

Kurze Videos zu den Lektionen: Animation mit Manim, Sprecher mit Piper, Untertitel aus demselben Text.

- `rahmen.py`: Vorspann mit dem Blattwerk-Zeichen, Sprecher, Untertitel, LaTeX-Satz, Merkkasten, Waage, Abspann
- `m7_2_1.py` …: je Video eine Klasse mit `nummer`, `titel`, `kurz`, `code` und `inhalt()`. `sag("Satz", Animation, …)` spricht den Satz und verteilt die Animationen auf seine Dauer.
- `bauen.py [schnell] [nach ORDNER] [M7_2_1 …]`: baut nur Geändertes nach `lager/fertig/`. „schnell“ rendert klein zum Ansehen.

Gerendert wird nur auf dem eigenen Rechner: `make erklaervideos` baut Geändertes und legt MP4, Untertitel, Titelbild und `liste.json` nach `public/erklaervideos/`. Diese fertigen Dateien werden committet, auf GitHub wird nichts gerendert.

Jede neue Fassung bleibt in der Git-Geschichte liegen (einige MB je Video). Deshalb erst mit „schnell“ fertig machen und dann einmal in voller Größe bauen.

## Neues Video

1. Datei schreiben, Name wie die Lektion (`m7_2_1.py`, Klasse `M7_2_1`).
2. Mediencode: Titel in `blattwerk-inhalt/medien/erklaervideos.json` eintragen, dort in `werkzeuge/medien` `codes.py vergeben` und `auswahl.py` aufrufen, Code in die Datei schreiben. Der Test `tests/erklaervideos.test.ts` prüft, ob alles zusammenpasst.
3. Mit `bauen.py schnell` ansehen und anhören, dann `make erklaervideos` und alles committen. Die Medienseite, die Lektion und der Code finden das Video von selbst.

## Regeln

- Formeln im gesprochenen Satz ausschreiben („drei x plus zwei“), im Untertitel als Formel (`unter=`).
- In Mathematik und Physik steht alles in LaTeX-Schrift: `gl()` für Gleichungen, `text()` für Text mit `$…$`. Nur der Schriftzug „Blattwerk“ hat seine Hausschrift.
- Alles muss ohne Ton und ohne Farbe verständlich sein. Unten rechts ist Platz für das Maskottchen frei.
- Nach dem Rendern Standbilder ansehen und den Ton anhören.

## Umgebung und Lizenzen

`umgebung.yml` beschreibt die Umgebung (conda-forge): `micromamba create -p werkzeuge/erklaervideos/lager/umgebung -f werkzeuge/erklaervideos/umgebung.yml`. Dazu LaTeX (pdflatex, lmodern, siunitx) und pdftocairo aus poppler-utils. Die Stimme holt `stimme.sh lager/stimmen` und vergleicht ihre Prüfsumme.

- Manim Community: MIT. Piper: GPL 3 (nur Werkzeug, nicht Teil der Website).
- Stimme „Thorsten (high)“: CC0, gesprochen von einem deutschen Muttersprachler. Jede Seite mit Video sagt, dass ein Computer spricht.
- Schrift Atkinson Hyperlegible: SIL OFL.
