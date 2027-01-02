# Erklärvideos

Kurze Videos zu den Lektionen: Animation mit Manim, Sprecher mit Qwen3-TTS, Untertitel aus demselben Text.

- `rahmen.py`: Vorspann mit dem Blattwerk-Zeichen, Sprecher, Untertitel, LaTeX-Satz, Merkkasten, Waage, Abspann
- `geometrie.py`: Punkte, Winkel, Dreiecke und ein Zirkel, der Bögen zeichnet (`zirkel`), dazu Körper im Schrägbild (`Zylinder`, `Kegel`, `Kugel`, `rumpf` für Wasser). Seite a und α blau, b und β violett, c und γ ocker. Andere Buchstabenfarben für ein Video: `rolle(a=X_, …)` am Anfang von `inhalt`
- `neu.py`: legt ein neues Video mit Mediencode in `vorbereitet/` an (`neu`), auch in Kurzschrift mit `T`, `SAG`, `HEFT`, `PAUSE`, `K` (`video`) oder als zweite Nummer für dasselbe Video (`wieder`)
- `graphen.py`: Koordinatensystem (`Netz`), Formeln mit Hochzahlen und Brüchen (`formel`), Tabellen mit Rechenpfeilen (`Tafel`)
- `bausteine.py`: sammelt alles für neue Videos (`from bausteine import *`). Dazu Flächen unter Kurven (`flaeche`), Koordinaten an Punkten (`koord`), Achsen mit Funktionsnamen (`fnamen`, `fz`), Glockenkurve (`Glocke`)
- `zufall.py`: Baumdiagramme, Säulen und anderes für Daten und Zufall · `raum.py`: Koordinatensystem im Raum, Achsen in den Farben der Koordinaten · `worte.py`: macht aus „7 · 6“ den gesprochenen Satz
- `m7_2_1.py` …: je Video eine Klasse mit `nummer`, `titel`, `kurz`, `code` und `inhalt()`. `sag("Satz", Animation, …)` spricht den Satz und verteilt die Animationen auf seine Dauer.
- `sprecher.py`: schreibt für jeden Satz einen Auftrag nach `blattwerk-inhalt/sprache/stuecke` und meldet, welcher Ton fehlt oder angehört werden sollte. Gesprochen wird dort mit `sprechen.py`, siehe `blattwerk-inhalt/sprache/LIESMICH.md`. `bauen.py` baut nur Videos, deren Sätze alle da sind.
- `bauen.py [schnell] [nach ORDNER] [M7_2_1 …]`: baut nur Geändertes nach `lager/fertig/`. „schnell“ rendert klein zum Ansehen, „stumm“ ebenso, aber ohne dass schon Ton da sein muss.
- `vorbereitet/`: fertig geschriebene Videos, deren Ton noch fehlt. Sie werden nicht veröffentlicht und haben noch keinen vergebenen Mediencode.
- `pruefe.py [bilder] [M7_3_1 …]`: läuft in Sekunden durch die Szenen und meldet Fehler, Überdeckungen und was aus dem Bild ragt. Mit `bilder` legt es nach jedem Satz ein Standbild auf Kontaktbögen in `lager/boegen/` ab. Immer auch ansehen, der Prüfer findet nicht alles.

Gerendert wird nur auf dem eigenen Rechner: `make erklaervideos` baut Geändertes und legt MP4, Untertitel, Titelbild und `liste.json` nach `blattwerk-material/erklaervideos/`, offen und unverschlüsselt. Auf GitHub wird nichts gerendert. Zum Veröffentlichen `material.sh videos` im Inhalte-Repo aufrufen: Es baut und hält den Stand fest, danach `repos/push.sh`. So bleiben Website und Image klein.

Erst mit „schnell“ fertig machen und dann einmal in voller Größe bauen. Das Materialrepo hat immer nur einen Commit, alte Fassungen bleiben dort nicht liegen.

## Neues Video

1. Datei in `vorbereitet/` schreiben, Name wie die Lektion (`m7_2_1.py`, Klasse `M7_2_1`). `pruefe.py` aufrufen, dann `bauen.py stumm` und ansehen (`lager/fertig/<Name>_stumm.mp4`).
2. Gleich danach `python3 hier/auftraege.py` in `blattwerk-vertonung` und dort committen, damit der schnelle Rechner die neuen Sätze beim nächsten `./start.sh` mitnimmt. Das ruft `sprecher.py` auf, der die Sprechaufträge schreibt, auch für `vorbereitet/`. Gesprochen wird auf einem schnellen Rechner mit dem Repo `blattwerk-vertonung` (Ablauf in dessen `LIESMICH.md`), einzelne Sätze auch hier mit `sprechen.py` im Inhalte-Repo.
3. Sind alle Sätze gesprochen, erledigt `blattwerk-vertonung/hier/einsortieren.py videos` diesen Schritt für alle fertigen Videos. Von Hand: Datei aus `vorbereitet/` hierher verschieben. Titel in `blattwerk-inhalt/medien/erklaervideos.json` eintragen, dort in `werkzeuge/medien` `codes.py vergeben` und `auswahl.py` aufrufen. Der Code steht in der Datei schon so, wie `codes.py` ihn berechnet. Der Test `tests/erklaervideos.test.ts` prüft, ob alles zusammenpasst.
4. Mit `bauen.py schnell` ansehen und anhören, dann `material.sh videos`. Quellen und Töne committen. Die Medienseite, die Lektion und der Code finden das Video von selbst.

## Regeln

- Formeln im gesprochenen Satz ausschreiben („drei x plus zwei“), im Untertitel als Formel (`unter=`).
- In Mathematik und Physik steht alles in LaTeX-Schrift: `gl()` für Gleichungen, `text()` für Text mit `$…$`. Nur der Schriftzug „Blattwerk“ hat seine Hausschrift.
- Teile einer Gleichung kommen sichtbar von dort, wo sie herstammen: aus der Skizze, dem Text oder der Zeile darüber. `schick(Dinge, Ziel)` lässt Dinge in die Gleichung fliegen, `flug(Zeichen, Zeichen)` ein einzelnes Zeichen, `wird(Zeile, Zeile)` macht aus einer Zeile die nächste, `teil(text, "26")` findet Zeichen im Text. Nie zwei Bewegungen für dasselbe Zeichen in einem Schritt (`ohne`).
- **Feste Farben, in Bild und Formel gleich:** x blau (`X_`), y und Ergebniswerte violett (`Y_`), Steigung oder Faktor rot (`M_`), c, Startwert oder Grundwert ocker (`C_`), zweiter Graph petrol und gestrichelt (`ZWEI`), erster Graph dunkel. Das meiste färbt das Gerüst selbst (`rollen`, `MUSTER`, `Netz`, `Tafel`), den Rest mit `male(text, ("4 €", C_))`. Achtung: in `male` ohne Leerzeichen suchen. Grün und Rot mit ✓ und ✗ stehen nur für richtig und falsch. Hervorheben mit `hebe`, nie mit Farbwechsel.
- Der Vorspann bleibt stumm („Blattwerk erklärt“ wird geschrieben, nicht gesprochen). Der erste Satz ist der Titel, ohne Klammern. Der Schlusssatz duzt, in der Kursstufe (`MJ…`) siezt er.
- Alles muss ohne Ton und ohne Farbe verständlich sein. Unten rechts ist Platz für das Maskottchen frei.
- Nach dem Rendern Standbilder ansehen und den Ton anhören.

## Umgebung und Lizenzen

`umgebung.yml` beschreibt die Umgebung (conda-forge): `micromamba create -p werkzeuge/erklaervideos/lager/umgebung -f werkzeuge/erklaervideos/umgebung.yml`. Dazu LaTeX (pdflatex, lmodern, siunitx) und pdftocairo aus poppler-utils. Den Sprecher braucht es hier nicht, nur seine fertigen Töne.

- Manim Community: MIT. Qwen3-TTS: Apache 2.0. Beide sind nur Werkzeug, nicht Teil der Website.
- Stimme: nachgebildet nach zwei Aufnahmen aus Thorsten-Voice (TV-44kHz-Full, 2022.10 Neutral, CC0). Andere Stimme für alle Videos: `stimme.py` in `blattwerk-inhalt/sprache`. Nie die Stimme einer Person nachbilden, die das nicht ausdrücklich erlaubt hat. Jede Seite mit Video sagt, dass ein Computer spricht, und der Vorspann nennt unten links Modell, Vorlage und Lizenzen (`nachweis` in `stimmen.json`).
- Schrift Atkinson Hyperlegible: SIL OFL.
- Die Videos selbst: CC BY-NC-SA 4.0. Die Zeichen dafür stehen das ganze Video über klein unten links (`lizenzzeichen` in `rahmen.py`, kommt von selbst). Diese Ecke bleibt frei, `pruefe.py` meldet, was darauf liegt.

## Physikvideos

Bausteine und Farben stehen in `physik.py`. `groessen(F=KRAFT, v=GRUEN)` legt je Video die Farbe jeder Größe fest, sie gilt in Bild, Formel und Einheit. In `$…$` gehen Einheiten hinter Zahlen (`$5 m/s$`), Hochzahlen als `²`, `³` oder `^{n}` und Kerne als `\kern{226}{88}{Ra}`. Brüche brauchen mehr Zeilenabstand (`d` ab 1,2) oder den Doppelpunkt. Das kleine Vorschaubild in Blattwerk macht `vorschau.py`.

Zu einer neuen Lektion gehört eine Zeile in `src/medien/vorwissen.ts`: welche früheren Videos man dafür braucht („Kannst du das noch?“).
