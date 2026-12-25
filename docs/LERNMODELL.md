# Das Lernmodell und wie es auf die Website kommt

Die Datei `src/lernmodell/lernmodell.wasm` (alle Fächer in einer) ist ein eigenes Werk mit eigener Lizenz
(`src/lernmodell/LIZENZ.md`). Sie liegen **nicht** in diesem Repo und nicht in seiner
Versionsgeschichte. Quelltext und Bau: privates Repo `blattwerk-lernmodell`.

## Ablauf

1. Im privaten Repo bauen: `sh werkzeug/bauen.sh ../blattwerk` baut alle Fächer in eine Datei
   und legt `lernmodell.wasm` hier in `src/lernmodell/` ab (lokal, von `.gitignore` ausgenommen).
2. Die fertigen `*.wasm` als **Release-Asset** ins private Repo laden, z. B.:
   `gh release create modell-JJJJ-MM-TT src/lernmodell/lernmodell.wasm --repo tna76874/blattwerk-lernmodell`
   (oder ein bestehendes Release mit `gh release upload … --clobber` aktualisieren).
3. Beim nächsten Push auf `main` holt die CI die neueste Fassung aus diesem Release und
   baut sie in die Seite (`.github/workflows/seite.yml`).

## Einmalig auf GitHub einrichten

- Im öffentlichen Repo `blattwerk` ein **Secret** `LERNMODELL_TOKEN` anlegen
  (Settings → Secrets and variables → Actions).
- Inhalt: ein fein abgestimmter Token mit **Lesezugriff auf den Inhalt** des privaten
  Repos `blattwerk-lernmodell` (für Release-Assets). Nur lesen, nichts schreiben.

Ohne das Secret oder ohne Release baut die Seite weiter, dann fehlen nur „Einfach loslegen“,
Test und Klassenbild (die Startseite zeigt sie gar nicht erst). Pull Requests bauen immer
ohne das Lernmodell.
