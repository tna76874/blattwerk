# Blattwerk-Brücke: vom Browser ins Internet

Manches darf ein Browser nicht direkt abrufen. Dafür gibt es ein kleines Programm auf dem eigenen Rechner, die Blattwerk-Brücke. Sie kennt einzelne **Dienste**; der erste ist `git`.

Im Terminal des Programmierlabors holt `git clone ADRESSE` öffentliche Projekte von jedem Git-Server (GitHub, GitLab, Codeberg, Server der Schule …). Browser dürfen diese Server nicht direkt ansprechen. Das übernimmt die Brücke.

## Benutzen

1. Im Terminal `git clone https://…` eingeben. Läuft die Brücke nicht, erscheint ein Kasten mit dem passenden Download.
2. Programm starten und das Fenster offen lassen. Installieren muss man nichts.
3. Die Website merkt das und klont von selbst weiter.

Das Programm ist nicht kostenpflichtig signiert, deshalb warnen Windows und Mac beim ersten Start. Windows: „Weitere Informationen“ → „Trotzdem ausführen“. Mac: Systemeinstellungen → Datenschutz & Sicherheit → „Dennoch öffnen“. Auf verwalteten Schulrechnern muss es eventuell die Administration freigeben.

## Schul-Proxy

Die Brücke nimmt der Reihe nach: Eingabe von Hand, `HTTPS_PROXY`, Einstellung des Systems. Beim Start steht im Fenster, welcher Weg gilt.

| System | wird erkannt |
|---|---|
| Windows | fester Proxy, Proxy-Skript (PAC), automatische Suche (WPAD) |
| Mac | fester Proxy; aus einem Proxy-Skript der erste genannte Proxy |
| Linux | `HTTPS_PROXY` und GNOME-Einstellungen; aus einem Proxy-Skript der erste genannte Proxy |

- Von Hand im Fenster: `proxy 10.1.1.1:8080` oder `proxy aus`; beim Start: `blattwerk-bruecke -proxy 10.1.1.1:8080`.
- Verlangt der Proxy eine Anmeldung, fragt das Fenster nach Name und Passwort. Beides bleibt nur im Speicher, bis das Fenster zu ist. Es geht die einfache Anmeldung (Basic), nicht NTLM oder Kerberos.
- Prüft die Schule verschlüsselte Verbindungen mit eigenem Zertifikat, gilt das im System hinterlegte Zertifikat.

## Sicherheit

Nur vom eigenen Rechner erreichbar, antwortet nur `https://s.hilberg.eu` (andere Adresse: `-webseite https://…`), nur Lesen (`clone`, `fetch`, `pull`), nur https, nur öffentliche Rechnernamen, höchstens 40 MB je Abruf. Private Projekte und `push` gehen nicht. Auf Tablets und Handys gibt es die Brücke nicht.

## Weitere Dienste

Ein Dienst ist ein Eintrag in `werkzeuge/bruecke/programm/dienste.go` (und für `./dmake dev` in `bruecke.mjs`). Er legt fest, welche Aufrufe erlaubt sind und wie die Antwort aussehen muss. Prüfung der Adressen, Proxy, Anmeldung und Größe gelten für alle. Die Website fragt mit `bereit('name')`, ob die laufende Brücke den Dienst kennt, und bietet sonst den Download an. Ein Dienst, der alles durchlässt, ist nicht vorgesehen: Er wäre ein offener Weg am Browserschutz vorbei.

## Bauen

`make bruecke` (Go und Python) legt die Programme nach `public/bruecke/`. Auf GitHub passiert das bei jedem Push; dort laufen die Tests der Brücke auch unter Windows und macOS. `./dmake dev` hat eine eigene Brücke eingebaut (`werkzeuge/bruecke/*.mjs`).
