<img src="src/logo/logo.svg" alt="Blattwerk" width="320">

# Blattwerk

**https://s.hilberg.eu**

Digitale Begleitung für den Unterricht in Mathe, Informatik, Physik, Biologie, Chemie, Deutsch und Englisch. **Papier & Pixel, zwei gleichwertige Lernmittel:** Auf dem Arbeitsblatt steht eine Nummer, zum Beispiel **M7-3.2**. Sie öffnet hier die passenden Übungen und Labore. Übungen können mit einem Auftrag „Erst auf Papier“ beginnen.

**Was Blattwerk alles kann, mit Bildern: [docs/FUNKTIONEN.md](docs/FUNKTIONEN.md)**

[![Startseite von Blattwerk](docs/bilder/start.webp)](docs/FUNKTIONEN.md)

- **Katalog:** alle Übungen und Labore durchsuchen, sammeln und als Link teilen. Jede hat eine eigene Nummer, zum Beispiel `M7-3.2-2`.
- **Labore:** 25 für Mathe, 26 für Physik, 26 für Informatik, 12 für Biologie, 12 für Chemie, 6 für Deutsch und 6 für Englisch. Die Lernenden bearbeiten darin die Aufgaben von ihrem Blatt selbst; das Labor prüft und hilft. Jedes Labor hat eine eigene Seite mit Forscheraufträgen und Übungen.
- **Rechnen mit wechselnden Zahlen, Zeichnen im Koordinatensystem**, Auswahl, Lücken, Zuordnen und mehr.
- **Programmieren** mit Blöcken, Python und Struktogramm nebeneinander, dazu ein Notizbuch (`.ipynb`) für Python, Java und SQL.
- **Eigenes Material und Tests** im Browser schreiben, über Moodle verteilen, auswerten.

- **Treffpunkt:** Eine Klasse verbindet sich zum gemeinsamen Üben, für Duelle, Chat und Netzwerk-Versuche, siehe [docs/TREFFPUNKT.md](docs/TREFFPUNKT.md).

Alles läuft im Browser, ohne Anmeldung und ohne eigenen Server. Nur ein Treffpunkt braucht einen Server: ein kleines Programm auf dem Rechner der Lehrkraft oder denselben Server im Internet.

## Lokal starten

Du brauchst nur Docker oder Podman:

```sh
./dmake dev        # http://localhost:5173, lädt bei jeder Änderung neu
./dmake test       # Typen, Musterlösungen und Katalog prüfen
./dmake bau        # fertige Website in dist/
./dmake vorschau   # fertige Website ansehen
```

Beenden mit Strg + C, anderer Port mit `PORT=8080`. Mit Node ab Version 22 geht dasselbe mit `make`.

## Selbst betreiben

```sh
docker run -d -p 8080:8080 ghcr.io/tna76874/blattwerk    # http://localhost:8080
```

„Wo stehe ich?“ läuft nur auf freigegebenen Adressen, nicht auf localhost. Auf anderen Adressen ist der Abschnitt nicht zu sehen, alles andere geht. Mehr: [docs/DOCKER.md](docs/DOCKER.md). Blattwerk und Treffpunkt zusammen, mit Anmeldung über einen vorhandenen Dienst (OIDC): [docs/compose/](docs/compose/)

## Was öffentlich ist und was nicht

| Ordner | Inhalt | auf GitHub |
|---|---|---|
| `../blattwerk-inhalt/katalog/` | deine Lehrkraftfassungen **mit Lösungen** | **nein**, liegt außerhalb |
| `katalog/` | daraus erzeugt, **ohne Lösungen** | ja |
| `loesungen/` | Aufgaben mit Lösungen der Arbeitsblätter, **verschlüsselt** | ja |
| Arbeitsblätter, Lösungsblätter, Schlüssel | bleiben in einem privaten Repo oder auf deinem Rechner | nein |

Du änderst nur die Quellen. `dmake dev` erneuert den Katalog sofort, sonst `./dmake katalog`. Ein anderer Ordner geht mit `QUELLEN=/pfad ./dmake dev`.

**So prüft sich eine Übung ohne Lösung:** Der Katalog enthält Prüfwerte (Hashes). Erklärungen sind verschlüsselt und werden erst mit der richtigen Antwort lesbar. Das verhindert Nachschlagen, aber kein gezieltes Durchprobieren. Bei „Gib die Ausgabe an“ ergibt sich die Lösung immer aus dem gezeigten Programm. `make test` bricht ab, wenn eine Lösung im Klartext in den Katalog gerät.

## Lösungen mit Code

Zu jedem Blatt gibt es einen Code fürs ganze Blatt und einen je Aufgabe, zum Beispiel `K7XM-42R9`. Sie stehen nur auf dem Codeblatt der Lehrkraft, nicht auf den Lösungsblättern. Unter **Lösungen vergleichen** öffnet ein Code genau das, wofür er gilt.

- **Echt verschlüsselt:** Jede Aufgabe liegt mit AES-256-GCM verschlüsselt in `loesungen/`. Ihr Schlüssel ist mit dem Code eingepackt (PBKDF2-SHA-256, 2 Millionen Runden). Im Repository steht kein Code und kein Klartext, auch GitHub kennt beides nicht. Deshalb braucht die Pipeline kein Secret.
- **Echter Inhalt statt Bild:** Entschlüsselt werden Text, Formeln (KaTeX), Tabellen, Programme und Zeichnungen (SVG). Das passt sich jedem Bildschirm an und lässt sich vorlesen und kopieren.
- **Grenze:** Die Codes sind kurz, damit man sie abtippen kann. Alle durchzuprobieren dauert mit einer sehr schnellen Grafikkarte Wochen. Für Hausaufgaben reicht das, für Prüfungen nicht.
- **Weitergabe:** Wer einen Code hat, kann ihn weitersagen. Zurücknehmen lässt er sich nicht.
- **Erzeugen:** `BLATTWERK_SCHLUESSEL=… node werkzeuge/tresor.mjs auftrag.json`, nur auf dem Rechner der Lehrkraft. Das Format steht oben in der Datei.

## Neue Lektion, neues Fach

```sh
./dmake neu F=mathe K=8 NR=1.1 T=Terme
```

Das legt `../blattwerk-inhalt/katalog/mathe/8/1.1.md` an. Das Format steht in [docs/MATERIAL.md](docs/MATERIAL.md).

- **Fach:** ein Eintrag in `src/faecher.ts` und eine Farbe in `src/stil.css`.
- **Labor:** eine Funktion in `src/labor/`, eine Zeile in `src/labor/liste.ts` und ein Eintrag in `training/labore.yaml` (Aufträge und Übungen, siehe [docs/UEBEN.md](docs/UEBEN.md)). Gezeichnete Szenen (Verläufe, Kugeln, Messgeräte, Griffe, Abspielleiste) baut man mit `Szene` aus `src/labor/szene.ts`; `kasten` ordnet Bild und Steuerpult. Die Kachel in der Übersicht zeigt das erste Bild des Labors; Labore ohne Bild bekommen eines in `src/labor/kachelbilder.ts`.
- **Befehl beim Programmieren:** `src/umgebung/befehle.ts`.
- **Übungstyp:** `typen.ts`, `lektion.ts`, `pruefen.ts` und `anzeige.ts` in `src/uebungen/`.
- **Name der Plattform:** `src/marke.ts`, dazu der Titel in `index.html`.

## Tests mit Moodle

1. Unter **Für Lehrkräfte → Material und Tests erstellen** schreiben, `modus: test` setzen.
2. **Schülerfassung speichern** und in Moodle einstellen. Die Lehrkraftfassung behältst du.
3. Die Lernenden geben ihre Abgabedatei in Moodle ab.
4. Unter **Tests auswerten** Lehrkraftfassung und Abgaben laden.

Eine Website ohne Server kann andere Fenster oder veränderte Dateien nicht verhindern. Benotete Tests brauchen Aufsicht oder einen abgesicherten Browser. Lade Tests nie in dieses Repository.

## Veröffentlichen auf GitHub Pages

- Jeder Push auf `main` prüft alles und veröffentlicht die Seite (`.github/workflows/seite.yml`). Pull Requests werden nur geprüft.
- Einmalig: *Settings → Pages*, Quelle *GitHub Actions*, Domain `s.hilberg.eu`, *Enforce HTTPS*. Für eine eigene Adresse `public/CNAME` ändern und beim Treffpunkt-Programm `-webseite https://…` angeben. Ohne HTTPS lassen sich Lösungen nicht öffnen.

## Datenschutz

Eingaben bleiben im Browser. Wer in einer Gruppe im Treffpunkt ist, bewahrt seinen Stand verschlüsselt in den Browsern der Gruppe auf. Unter „Medien“ spricht der Browser nach einmaliger Zustimmung mediathekviewweb.de, tagesschau, SWR und Planet Schule an, siehe [docs/MEDIEN.md](docs/MEDIEN.md). Sonst lädt nur das Notizbuch Zusatzpakete wie `matplotlib` von jsDelivr, und zwar erst, wenn ein Programm sie importiert.

## Lizenz

- **Programm** (alles außer den Inhalten und dem Lernmodell): [AGPL 3.0 oder später](LICENSE). Jede und jeder darf die Seite selbst betreiben und verändern, muss den geänderten Quelltext aber offenlegen.
- **Aufgaben und Inhalte** (`katalog/`, `training/`, `loesungen/`): [CC BY-NC-SA 4.0](LICENSE-INHALTE), Namen nennen, nicht kommerziell, Weitergabe unter gleichen Bedingungen. Namensnennung: „Blattwerk“.
- **Lernmodell** (`src/lernmodell/*.wasm`): [alle Rechte vorbehalten](src/lernmodell/LIZENZ.md). Diese Dateien dürfen nicht weitergegeben, anderswo eingesetzt oder entschlüsselt werden.

Die Erklärvideos entstehen mit [Manim](https://www.manim.community) (MIT). Den Text spricht [Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS) (Apache 2.0) nach freien Aufnahmen von [Thorsten-Voice](https://www.thorsten-voice.de) (CC0) oder nach einer anderen freigegebenen Aufnahme; der Vorspann nennt sie. Beide Werkzeuge laufen nur beim Bauen.

Zwei Labore sind eigenständige Programme in einem eigenen Rahmen: der Schaltungssimulator [CircuitJS1](https://github.com/pfalstad/circuitjs1) (GPL 2 oder später) und die [Ray Optics Simulation](https://github.com/ricktu288/ray-optics) (Apache 2.0). Herkunft, Anpassungen und neue Fassungen: [werkzeuge/simulatoren](werkzeuge/simulatoren/LIESMICH.md).

Mitgelieferte Bibliotheken behalten ihre eigenen Lizenzen, unter anderem Blockly und pdf.js (Apache 2.0), Pyodide (MPL 2.0), Peewee und SQLAlchemy (MIT), CodeMirror und KaTeX (MIT), der Java-Übersetzer aus TeaVM (Apache 2.0) und OpenJDK (GPL 2 mit Classpath Exception, siehe [public/java](public/java/LIESMICH.md)) und die Schrift Atkinson Hyperlegible (OFL).

- `git clone` von beliebigen Git-Servern und die Netzwerk-Befehle laufen über das Treffpunkt-Programm auf dem eigenen Rechner oder auf dem der Lehrkraft, siehe [docs/TREFFPUNKT.md](docs/TREFFPUNKT.md).
- Notizbuch und Terminal teilen sich eine Dateiablage (`src/notizbuch/ablage.ts`), sie liegt nur im Browser. Das Terminal nutzt [just-bash](https://github.com/vercel-labs/just-bash) (Apache-2.0), ohne Netzzugriff außer über den Treffpunkt. Weitere Befehle (`bc`, `cal`, `shuf`, `factor`, `xxd`, `man` …) stehen in `src/notizbuch/befehle.ts`, der Editor `nano` in `src/notizbuch/nano.ts`.

## Mehr üben

Zu jeder Nummer gibt es unter `#/ueben/<Nummer>` immer neue Zusatzaufgaben in drei Stufen, mit offener Lösung und Lösungsweg. Die Vorlagen stehen in `training/`, die Schreibweise in `docs/UEBEN.md`.
