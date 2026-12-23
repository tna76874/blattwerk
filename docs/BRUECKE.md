# Blattwerk-Brücke: vom Browser ins Internet

Manches darf ein Browser nicht direkt abrufen. Dafür gibt es ein kleines Programm auf dem eigenen Rechner, die Blattwerk-Brücke. Sie kennt einzelne **Dienste**: `git` holt Projekte aus dem Internet, `netz` verbindet die Computer einer Klasse ([Klassennetz](#klassennetz)).

Im Terminal des Programmierlabors holt `git clone ADRESSE` öffentliche Projekte von jedem Git-Server (GitHub, GitLab, Codeberg, Server der Schule …). Browser dürfen diese Server nicht direkt ansprechen. Das übernimmt die Brücke.

## Benutzen

1. Auf der Website *Programmieren → Internet-Brücke* öffnen (oder im Terminal `git clone https://…` eingeben, dann erscheint dasselbe Feld darunter) und das Programm laden.
2. Programm starten. Ein Fenster „Blattwerk-Brücke“ zeigt, dass es läuft. Schließt man es, ist die Brücke aus; auf der Website geht das mit *Brücke beenden*. Installiert wird nichts.
   Windows zeigt ein Konsolenfenster, der Mac sein Terminal, Linux ein kleines Dialogfenster (zenity, yad, kdialog oder xmessage) oder ein Terminal.
3. Alles Weitere steht auf der Website: Zustand, Weg ins Internet, Anmeldung am Schul-Proxy, Verbindungstest. Wartet dort niemand, öffnet das Programm die Seite selbst (`-still` schaltet das ab).

Das Programm ist nicht signiert, deshalb warnen Windows und Mac beim ersten Start. Windows: „Weitere Informationen“ → „Trotzdem ausführen“. Mac: Systemeinstellungen → Datenschutz & Sicherheit → „Dennoch öffnen“. Auf verwalteten Schulrechnern muss es eventuell die Administration freigeben.

## Schul-Proxy

Unter „Weg ins Internet“ gibt es drei Möglichkeiten: **Automatisch** (Voreinstellung), **Direkt** und **Proxy der Schule** mit eigener Adresse. „Automatisch“ erkennt:

| System | wird erkannt |
|---|---|
| Windows | fester Proxy, Proxy-Skript (PAC), automatische Suche (WPAD) |
| Mac | fester Proxy; aus einem Proxy-Skript der erste genannte Proxy |
| Linux | GNOME-Einstellungen; aus einem Proxy-Skript der erste genannte Proxy |

Die Umgebungsvariable `HTTPS_PROXY` hat auf allen Systemen Vorrang. Ist nichts eingetragen und kommt der Computer auch nicht direkt ins Internet, **sucht die Brücke selbst**, in dieser Reihenfolge:

1. ein Proxy-Programm auf demselben Computer (Ports 3128, 8080, 3129, 8888), wie es in Schulnetzen, zum Beispiel mit paedML, vorkommt. Hat sich dieses Programm schon am Schulnetz angemeldet, braucht es hier keine Anmeldung mehr, auch bei NTLM oder Kerberos.
2. ein Proxy-Skript unter `http://wpad/wpad.dat`
3. `proxy` oder `firewall` im Schulnetz, Port 3128 oder 8080

Die Seite zeigt den gefundenen Proxy an. Liegt er woanders, trägt man ihn unter „Proxy der Schule“ ein (Liste ändern: `programm/suche.go`).

 Verlangt der Proxy eine Anmeldung, fragt die Website nach Name und Passwort. Beides geht nur an das Programm auf demselben Rechner und bleibt dort im Arbeitsspeicher: Nach einem Neustart gibt man es wieder ein. Gemerkt wird nur der gewählte Weg. Ein abgelehntes Passwort wird nicht noch einmal gesendet, damit kein Konto gesperrt wird. Es geht die einfache Anmeldung (Basic), nicht NTLM oder Kerberos. Prüft die Schule verschlüsselte Verbindungen mit eigenem Zertifikat, gilt das im System hinterlegte.

## Sicherheit

Nur vom eigenen Rechner erreichbar (Ausnahme: ein offener Raum im Klassennetz, siehe unten), antwortet nur `https://s.hilberg.eu` und dem Entwicklungsserver auf demselben Rechner (`http://localhost:5173`; andere Adresse: `-webseite https://…`), bei `git` nur Lesen (`clone`, `fetch`, `pull`), nur https, nur öffentliche Rechnernamen, höchstens 40 MB je Abruf. Private Projekte und `push` gehen nicht. Auf Tablets und Handys gibt es die Brücke nicht.

## Klassennetz

*Programmieren → Klassennetz* verbindet Computer im selben lokalen Netz. Auf jedem läuft die Brücke. Eine Person, meist die Lehrkraft, öffnet einen Raum und zeigt den **Einladungscode**; die anderen wählen den gefundenen Raum aus und geben Code und Spitznamen ein. Findet die Suche nichts (manche Schulnetze blockieren Rundrufe), trägt man die angezeigte Adresse von Hand ein.

| Bereich | Inhalt |
|---|---|
| Raumleitung | Aufbau wählen (Stern, Ring, Linie, Mesh), Geräte ausfallen lassen, Pause, Ende zu Ende, Mitglieder entfernen |
| Chat, E-Mail, Spiel | Nachrichten an alle oder einzelne, Postfach, Vier gewinnt |
| Was reist durchs Netz? | Pakete mit Weg, Umschlag und Inhalt, wie er unterwegs zu lesen ist |
| Webseiten | eigener kleiner Webserver für den Ordner „website“ der Dateiablage, Seiten der anderen besuchen |
| Terminal | `ping`, `traceroute`, `nslookup`, `ip`, `hostname`, `curl`, `webserver`, `sende`, `empfange` |
| Python | `import klassennetz as netz`, dann `netz.sende(name, text)`, `netz.empfange(sekunden)`, `netz.mitglieder()`, `netz.ping(name)` |

**Technik.** Alle verbinden sich mit dem PC der Raumleitung (TCP 8766, Suche über UDP 8766). Nur dort muss die Firewall eingehende Verbindungen im privaten Netz erlauben. Das Netz mit Umwegen und Ausfällen ist darüber simuliert. Sperrt das WLAN Verbindungen zwischen Geräten („Client Isolation“), geht es nicht.

**Sicherheit.**

- Der Port ist nur offen, solange ein Raum offen ist: bis zum Verlassen, bis die Brücke endet, zehn Minuten nach dem Schließen der Website, höchstens vier Stunden. Angenommen werden nur Adressen aus dem lokalen Netz.
- Jede Strecke läuft über TLS 1.3 mit einem frischen Zertifikat je Raum. Beide Seiten weisen den Code nach, gebunden an genau diese Verbindung (Exporter, PBKDF2, HMAC). Nach fünf falschen Codes ist für diese Adresse eine Minute Pause.
- Übertragen werden nur Nachrichten der fünf Dienste `chat`, `mail`, `spiel`, `text`, `web`, höchstens 64 kB, höchstens 10 je Sekunde auf Dauer, höchstens 40 Mitglieder. Es gibt keinen Weg zu Dateien des Rechners, zu Befehlen oder zu anderen Rechnern. Den Absender setzt die Raumleitung.
- Alles steht nur im Arbeitsspeicher. Die Raumleitung kann mitlesen, das steht bei allen oben auf der Seite.
- **Ende zu Ende** (Voreinstellung: aus): Jede Brücke hat ein eigenes Schlüsselpaar je Raum (X25519, AES-256-GCM). Raumleitung und Zwischenstationen sehen dann nur Geheimtext und Metadaten. Die öffentlichen Schlüssel verteilt die Raumleitung; wer sichergehen will, vergleicht mündlich das Prüfzeichen unter „Dieser PC“.
- `ping` zu echten Adressen und die Anzeige der eigenen Adressen gehen erst nach dem Einschalten unter „Dieser PC“, nur im eigenen Netz und höchstens zehn verschiedene Adressen je Minute.
- Fremde Webseiten erscheinen ohne Skripte, Formulare und Nachladen in einem abgeschotteten Rahmen.

Quellen: `werkzeuge/bruecke/programm/raum.go` (Verschlüsselung), `leitung.go`, `gast.go`, `netz.go` und `src/netz/`.

## Weitere Dienste

Ein Dienst ist ein Eintrag in `werkzeuge/bruecke/programm/dienste.go`. Er legt fest, welche Aufrufe erlaubt sind und wie die Antwort aussehen muss. Prüfung der Adressen, Proxy, Anmeldung und Größe gelten für alle. Die Website fragt mit `bereit('name')`, ob die laufende Brücke den Dienst kennt, und bietet sonst den Download an. Ein Dienst, der alles durchlässt, ist nicht vorgesehen: Er wäre ein offener Weg am Browserschutz vorbei.

## Bauen

`make bruecke` (Go und Python) legt die Programme nach `public/bruecke/`. Auf GitHub passiert das bei jedem Push; dort laufen die Tests der Brücke auch unter Windows und macOS. `./dmake dev` benutzt dasselbe Programm wie die Website: starten, fertig. Damit der Download dort klappt, muss `make bruecke` einmal gelaufen sein.
