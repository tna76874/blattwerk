# Medien und Mediencodes

`#/medien` zeigt ausgesuchte Beiträge nach Fach, Klasse und Thema. Dazu kommen Schlagzeilen und Videos, die der Browser frisch beim Anbieter holt.

## Woher die Daten kommen

`public/medien/` erzeugt `werkzeuge/medien/auswahl.py` im privaten Inhalte-Repo. Hier nichts von Hand ändern.

| Datei | Inhalt |
|---|---|
| `beitraege.json` | je Beitrag Code, Art, Titel, Quelle, Adresse, Datum, Lizenz, Themen und ein eigener Satz, bei Bedarf Länge, Ende der Verfügbarkeit und Hinweis |
| `codes.json` | jeder je vergebene Mediencode |
| `quellen.json` | Quellen der Blätter: Medienart, Titel, Urheber, Adresse, Lizenz, Prüftage, Blattnummern. Nie der Originaltext |
| `muster/<fach>.json` | je Thema Titel und Suchmuster |
| `allgemein.json` | freigegebene Hosts, Nachrichtenlisten, Reihen, Aussortierliste |

Texte, Beschreibungen und Bilder der Sender sind nicht dabei. Quelle ist immer der Sender, nie die Suche, die das Video gefunden hat.

## Versuche bei LEIFIphysik

`#/medien/leifi` zeigt 106 Versuche nach Klasse und Einheit, auf Wunsch nur die mit Film. Jeder hat einen Mediencode und steht auch bei seinem Thema. Blattwerk verlinkt nur, Bilder und Filme liegen nicht hier. Die Fotos tragen auf LEIFIphysik fast alle CC BY-NC 4.0 (Urheber: FWU), die Filme keine Lizenz. Ein Datum nennt die Seite nicht, deshalb fehlt es auf den Karten.

## Mediencodes

Vier Zeichen und ein Prüfzeichen aus `3479ACDEFHJKMNPRTWX`, auf dem Blatt mit dem Medien-Zeichen davor (Bildschirm mit Abspielpfeil, wie in der Navigation). `#/med/R73WP` öffnet ihn.

| Art | Ziel |
|---|---|
| Beitrag | ein fester Artikel, Film, Ton oder ein Lernspiel |
| Suche | ein Thema; die Seite sucht beim Öffnen Aktuelles |
| Medium | eine Nachrichtenliste oder ein Angebot |
| Quelle | woher ein Text, Gesetz, Bild, Datensatz, eine Karte oder Noten auf einem Blatt stammen; mit Link zum Original, Lizenz, Prüftag und Blattnummern (`quellen.json`) |

- Das Prüfzeichen erkennt jeden einzelnen Tippfehler und jedes Vertauschen zweier Zeichen.
- Ein Code wird nie neu vergeben. Fehlt sein Beitrag, sagt die Seite das und bietet die Themen dazu an. Ist er überholt, nennt sie den Ersatz (`e` in `codes.json`) oder das Thema (`v`). Was überholt ist, entscheidet die Medienwartung im Inhalte-Repo, `werkzeuge/medien/wartung.py`. `auswahl.py` bricht ab, wenn ein veröffentlichter Code fehlt.
- Es gibt keine automatische Weiterleitung: Die Seite zeigt erst Quelle und Ziel. Verweise gehen nur an `https`-Adressen freigegebener Hosts (`sichereAdresse` in `src/medien/daten.ts`).

Der Code steht beim Stöbern überall dabei: auf jeder Themenkachel, jeder Themenseite, jeder Karte und jeder Nachrichtenliste. Frisch gefundene Videos hat niemand ausgesucht. Auf ihnen steht deshalb „Suche“ und der Code der Suche, die sie gefunden hat, und bei der freien Suche „ohne Code“. Ausgesuchtes steht in der freien Suche immer oben.

## Abrufe bei fremden Anbietern

Vor dem ersten Abruf fragt `src/medien/einwilligung.ts`. Die Antwort liegt im Browser unter `iw:medien-ok`. Ohne sie wirft schon die Abruffunktion einen Fehler, nicht erst die Seite.

| Anbieter | Was hinausgeht | Grenzen |
|---|---|---|
| mediathekviewweb.de | Suchwörter des Themas und Namen von Reihen | eine Anfrage je Suche, höchstens 60 Treffer |
| tagesschau.de, swr.de, planet-schule.de | Abruf der RSS-Liste | höchstens sechs Listen je Suche |

- Alle Abrufe gehen direkt vom Browser zum Anbieter, ohne Cookies und ohne Verweis auf Blattwerk. Die Anbieter erlauben das (CORS, im Browser geprüft am 27.12.2026). Ein Umweg über den Treffpunkt ist nicht nötig.
- Antworten gelten 15 Minuten, danach wird neu gefragt. Grenze: 12 Sekunden und 3 MB.
- Fremde Titel werden als Text eingesetzt, nie als HTML.
- Videos öffnen beim Sender. Blattwerk bettet nichts ein.

## Was die Suche kann und was nicht

- Suche nach Titel und Reihe, sortiert von `src/medien/filter.ts`. Dieselben Regeln stehen im Inhalte-Repo in Python; `tests/medien-proben.json` prüft beide.
- In einer Stichprobe von 209 Videotreffern passten 79 %, bei aktuellen Artikeln 43 von 60 (72 %). Deshalb steht dabei, dass automatisch gesucht wurde.
- Manche Videos sind beim Sender schon gelöscht. Bei der Auswahl war das bei 25 von 357 Seiten so.

## Nutzungsbedingungen (abgerufen am 27.12.2026)

- [tagesschau RSS](https://www.tagesschau.de/infoservices/rssfeeds): Nutzung nur privat und nicht kommerziell, keine Veröffentlichung der Inhalte, außer bei Creative Commons. Die Seite nennt aber auch den Nachrichten-Block auf der eigenen Homepage als Zweck. Ob eine Schulplattform darunter fällt, ist nicht geklärt.
- [MediathekViewWeb](https://github.com/mediathekview/mediathekviewweb/issues/417): Die Entwickler erlauben die Nutzung der API und bitten darum, unnötige Anfragen zu vermeiden.
- SWR und Planet Schule: keine Bedingungen für die RSS-Listen gefunden.
