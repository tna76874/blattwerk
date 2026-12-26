# Blattwerk selbst betreiben

Bei jeder Änderung am Hauptzweig baut die Pipeline ein Image für Intel/AMD und ARM (auch Raspberry Pi) und legt es unter `ghcr.io/tna76874/blattwerk` ab.

```sh
docker run -d --name blattwerk --restart unless-stopped -p 8080:8080 ghcr.io/tna76874/blattwerk
```

Danach läuft Blattwerk unter `http://localhost:8080`. Mit Podman geht derselbe Befehl. Oder als `compose.yaml`:

```yaml
services:
  blattwerk:
    image: ghcr.io/tna76874/blattwerk:latest
    restart: unless-stopped
    read_only: true
    tmpfs: [/tmp]
    ports: ["8080:8080"]
```

In der Registry liegt immer nur das neueste Image, ältere löscht die Pipeline. Ein laufender Container bleibt davon unberührt, bis du ihn mit `docker pull` und einem Neustart aktualisierst. Aus welchem Commit ein Image stammt, zeigt `docker inspect` unter `org.opencontainers.image.revision`.

## Was anders ist als auf s.hilberg.eu

| | localhost | eigene, nicht freigegebene Adresse |
|---|---|---|
| Lösungen, Üben, Labore, Programmieren | ja | ja |
| „Wo stehe ich?“, Klassenbild | **nein, nicht zu sehen** | **nein, nicht zu sehen** |
| Kamera (QR-Code scannen), Lösungen entschlüsseln, Treffpunkt | ja | nur mit HTTPS |

- Das Lernmodell hinter „Wo stehe ich?“ ist nicht frei lizenziert und startet nur auf freigegebenen Adressen, siehe [LIZENZ](../src/lernmodell/LIZENZ.md).
- Browser erlauben Kamera und Verschlüsselung nur über HTTPS oder auf `localhost`. Im Netz gehört deshalb ein Proxy mit Zertifikat davor, zum Beispiel Caddy oder Traefik.
- Der Server speichert nichts und führt kein Zugriffsprotokoll. Alles, was Lernende tun, bleibt in ihrem Browser.
- Für einen Treffpunkt braucht es zusätzlich einen Server, siehe unten.

## Mit Treffpunkt und Arbeitsblättern

```yaml
services:
  blattwerk:
    image: ghcr.io/tna76874/blattwerk:latest
    restart: unless-stopped
    read_only: true
    tmpfs: [/tmp]
    environment:
      BLATTWERK_TREFFPUNKT: treff.example.org
```

Dann steht oben rechts **Anmelden**. Lehrkräfte melden sich beim Treffpunkt an, kommen auf dieselbe Seite zurück und sehen dort die Arbeitsblätter mit Lösungen, siehe [TREFFPUNKT.md](TREFFPUNKT.md#arbeitsblätter-für-lehrkräfte). Im Image selbst sind keine Blätter.

Der Treffpunkt ist ein eigener Container. Bei ihm muss `TREFF_WEBSEITEN` die Adresse dieser Website enthalten: [SERVER.md](https://github.com/tna76874/blattwerk-treffpunkt/blob/main/docs/SERVER.md). Beide brauchen HTTPS. Ist der Name falsch geschrieben, startet der Container nicht und nennt den Grund.

## Selbst bauen

```sh
./dmake bau
docker build -t blattwerk .
```

Ohne Zugang zum Lernmodell entsteht ein Image ohne „Wo stehe ich?“.
