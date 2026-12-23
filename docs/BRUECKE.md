# Blattwerk-Brücke: vom Browser ins Internet

Manches darf ein Browser nicht direkt abrufen. Dafür gibt es ein kleines Programm auf dem eigenen Rechner, die Blattwerk-Brücke. Sie kennt einzelne **Dienste**; der erste ist `git`.

Im Terminal des Programmierlabors holt `git clone ADRESSE` öffentliche Projekte von jedem Git-Server (GitHub, GitLab, Codeberg, Server der Schule …). Browser dürfen diese Server nicht direkt ansprechen. Das übernimmt die Brücke.

## Benutzen

1. Auf der Website *Programmieren → Internet-Brücke* öffnen (oder im Terminal `git clone https://…` eingeben, dann erscheint dasselbe Feld darunter) und das Programm laden.
2. Programm starten und das Fenster offen lassen. Mehr ist dort nicht zu tun, installiert wird nichts.
3. Alles Weitere steht auf der Website: Zustand, Weg ins Internet, Anmeldung am Schul-Proxy, Verbindungstest. Wartet dort niemand, öffnet das Programm die Seite selbst (`-still` schaltet das ab).

Das Programm ist nicht signiert, deshalb warnen Windows und Mac beim ersten Start. Windows: „Weitere Informationen“ → „Trotzdem ausführen“. Mac: Systemeinstellungen → Datenschutz & Sicherheit → „Dennoch öffnen“. Auf verwalteten Schulrechnern muss es eventuell die Administration freigeben.

## Schul-Proxy

Unter „Weg ins Internet“ gibt es drei Möglichkeiten: **Automatisch** (Voreinstellung), **Direkt** und **Proxy der Schule** mit eigener Adresse. „Automatisch“ erkennt:

| System | wird erkannt |
|---|---|
| Windows | fester Proxy, Proxy-Skript (PAC), automatische Suche (WPAD) |
| Mac | fester Proxy; aus einem Proxy-Skript der erste genannte Proxy |
| Linux | GNOME-Einstellungen; aus einem Proxy-Skript der erste genannte Proxy |

Die Umgebungsvariable `HTTPS_PROXY` hat auf allen Systemen Vorrang. Verlangt der Proxy eine Anmeldung, fragt die Website nach Name und Passwort. Beides geht nur an das Programm auf demselben Rechner und ist vergessen, sobald es beendet wird; gemerkt wird nur der gewählte Weg. Es geht die einfache Anmeldung (Basic), nicht NTLM oder Kerberos. Prüft die Schule verschlüsselte Verbindungen mit eigenem Zertifikat, gilt das im System hinterlegte.

## Sicherheit

Nur vom eigenen Rechner erreichbar, antwortet nur `https://s.hilberg.eu` (andere Adresse: `-webseite https://…`), nur Lesen (`clone`, `fetch`, `pull`), nur https, nur öffentliche Rechnernamen, höchstens 40 MB je Abruf. Private Projekte und `push` gehen nicht. Auf Tablets und Handys gibt es die Brücke nicht.

## Weitere Dienste

Ein Dienst ist ein Eintrag in `werkzeuge/bruecke/programm/dienste.go` (und für `./dmake dev` in `bruecke.mjs`). Er legt fest, welche Aufrufe erlaubt sind und wie die Antwort aussehen muss. Prüfung der Adressen, Proxy, Anmeldung und Größe gelten für alle. Die Website fragt mit `bereit('name')`, ob die laufende Brücke den Dienst kennt, und bietet sonst den Download an. Ein Dienst, der alles durchlässt, ist nicht vorgesehen: Er wäre ein offener Weg am Browserschutz vorbei.

## Bauen

`make bruecke` (Go und Python) legt die Programme nach `public/bruecke/`. Auf GitHub passiert das bei jedem Push; dort laufen die Tests der Brücke auch unter Windows und macOS. `./dmake dev` hat eine eigene Brücke eingebaut (`werkzeuge/bruecke/*.mjs`).
