# Erklärvideos

Kurze Videos zu den Lektionen: Animation mit Manim, Sprecher mit Qwen3-TTS, Untertitel aus demselben Text.

- `rahmen.py`: Vorspann mit dem Blattwerk-Zeichen, Sprecher, Untertitel, LaTeX-Satz, Merkkasten, Waage, Abspann
- `m7_2_1.py` …: je Video eine Klasse mit `nummer`, `titel`, `kurz`, `code` und `inhalt()`. `sag("Satz", Animation, …)` spricht den Satz und verteilt die Animationen auf seine Dauer.
- `sprecher.py`: schreibt für jeden Satz einen Auftrag nach `blattwerk-inhalt/sprache/stuecke` und meldet, welcher Ton fehlt oder angehört werden sollte. Gesprochen wird dort mit `sprechen.py`, siehe `blattwerk-inhalt/sprache/LIESMICH.md`. `bauen.py` baut nur Videos, deren Sätze alle da sind.
- `bauen.py [schnell] [nach ORDNER] [M7_2_1 …]`: baut nur Geändertes nach `lager/fertig/`. „schnell“ rendert klein zum Ansehen.

Gerendert wird nur auf dem eigenen Rechner: `make erklaervideos` baut Geändertes und legt MP4, Untertitel, Titelbild und `liste.json` nach `blattwerk-material/erklaervideos/`, offen und unverschlüsselt. Auf GitHub wird nichts gerendert. Zum Veröffentlichen `material.sh videos` im Inhalte-Repo aufrufen: Es baut und hält den Stand fest, danach `repos/push.sh`. So bleiben Website und Image klein.

Erst mit „schnell“ fertig machen und dann einmal in voller Größe bauen. Das Materialrepo hat immer nur einen Commit, alte Fassungen bleiben dort nicht liegen.

## Neues Video

1. Datei schreiben, Name wie die Lektion (`m7_2_1.py`, Klasse `M7_2_1`).
2. Mediencode: Titel in `blattwerk-inhalt/medien/erklaervideos.json` eintragen, dort in `werkzeuge/medien` `codes.py vergeben` und `auswahl.py` aufrufen, Code in die Datei schreiben. Der Test `tests/erklaervideos.test.ts` prüft, ob alles zusammenpasst.
3. `sprecher.py` aufrufen, dann `sprechen.py` im Inhalte-Repo.
4. Mit `bauen.py schnell` ansehen und anhören, dann `material.sh videos`. Quellen und Töne committen. Die Medienseite, die Lektion und der Code finden das Video von selbst.

## Regeln

- Formeln im gesprochenen Satz ausschreiben („drei x plus zwei“), im Untertitel als Formel (`unter=`).
- In Mathematik und Physik steht alles in LaTeX-Schrift: `gl()` für Gleichungen, `text()` für Text mit `$…$`. Nur der Schriftzug „Blattwerk“ hat seine Hausschrift.
- Teile einer Gleichung kommen sichtbar von dort, wo sie herstammen: aus der Skizze, dem Text oder der Zeile darüber. `schick(Dinge, Ziel)` lässt Dinge in die Gleichung fliegen, `flug(Zeichen, Zeichen)` ein einzelnes Zeichen, `wird(Zeile, Zeile)` macht aus einer Zeile die nächste, `teil(text, "26")` findet Zeichen im Text. Nie zwei Bewegungen für dasselbe Zeichen in einem Schritt (`ohne`).
- Der Vorspann bleibt stumm („Blattwerk erklärt“ wird geschrieben, nicht gesprochen). Der erste Satz ist der Titel.
- Alles muss ohne Ton und ohne Farbe verständlich sein. Unten rechts ist Platz für das Maskottchen frei.
- Nach dem Rendern Standbilder ansehen und den Ton anhören.

## Umgebung und Lizenzen

`umgebung.yml` beschreibt die Umgebung (conda-forge): `micromamba create -p werkzeuge/erklaervideos/lager/umgebung -f werkzeuge/erklaervideos/umgebung.yml`. Dazu LaTeX (pdflatex, lmodern, siunitx) und pdftocairo aus poppler-utils. Den Sprecher braucht es hier nicht, nur seine fertigen Töne.

- Manim Community: MIT. Qwen3-TTS: Apache 2.0. Beide sind nur Werkzeug, nicht Teil der Website.
- Stimme: nachgebildet nach zwei Aufnahmen aus Thorsten-Voice (TV-44kHz-Full, 2022.10 Neutral, CC0). Andere Stimme für alle Videos: `stimme.py` in `blattwerk-inhalt/sprache`. Nie die Stimme einer Person nachbilden, die das nicht ausdrücklich erlaubt hat. Jede Seite mit Video sagt, dass ein Computer spricht, und der Vorspann nennt unten links Modell, Vorlage und Lizenzen (`nachweis` in `stimmen.json`).
- Schrift Atkinson Hyperlegible: SIL OFL.
