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
- Mit Anmeldung und Treffpunkt: fertiges Beispiel für beides zusammen, siehe unten.

## Mit Treffpunkt und Arbeitsblättern

Im Ordner [`compose/`](compose/) liegt ein fertiges Beispiel. Es startet Blattwerk und den Treffpunkt zusammen, verknüpft beide und benutzt für die Anmeldung einen Dienst, den es schon gibt (Keycloak, Authentik, Nextcloud, IServ oder ein anderer mit OpenID Connect).

| Datei | wofür |
|---|---|
| [`.env.beispiel`](compose/.env.beispiel) | alle Einstellungen, nach `.env` kopieren und ausfüllen |
| [`compose.yaml`](compose/compose.yaml) mit [`Caddyfile`](compose/Caddyfile) | Server ohne eigenen Proxy. Caddy holt die Zertifikate selbst |
| [`compose.traefik.yaml`](compose/compose.traefik.yaml) | Server, auf dem schon Traefik läuft. Braucht `compose.yaml` im selben Ordner |

**1. Zwei Namen anlegen**, zum Beispiel `blattwerk.example.org` und `treff.example.org`. Beide zeigen auf den Server, Port 80 und 443 sind offen.

**2. Beim Anmeldedienst einen Client anlegen:** OpenID Connect, Ablauf „Authorization Code“ mit PKCE, Rückkehradresse `https://treff.example.org/rueckkehr`, Scopes `openid profile email`.

**3. Starten:**

```sh
cd docs/compose
cp .env.beispiel .env                              # ausfüllen
docker compose up -d                               # mit Caddy
docker compose -f compose.traefik.yaml up -d       # oder hinter Traefik
```

**4. Prüfen:** `https://blattwerk.example.org` zeigt oben rechts **Anmelden**. Lehrkräfte melden sich an und kommen auf dieselbe Seite zurück.

So hängt es zusammen. Beide Richtungen setzt das Beispiel aus denselben zwei Namen in der `.env`:

| Einstellung | bei | bewirkt |
|---|---|---|
| `BLATTWERK_TREFFPUNKT` = `TREFF_HOST` | Blattwerk | Die Website kennt ihren Treffpunkt. Beim Beitreten steht er schon ausgewählt da |
| `TREFF_WEBSEITEN` = `https://BLATT_HOST` | Treffpunkt | Nur diese Website darf ihn benutzen |
| `TREFF_LUANTI` | Treffpunkt | Gewöhnliche Luanti-Server, auf denen Gruppen spielen dürfen. Fehlt er, geht nur die eigene Welt |
| `TREFF_OIDC_…` | Treffpunkt | Anmeldung. Die Website selbst spricht nicht mit dem Anmeldedienst |

**Arbeitsblätter mit Lösungen** sehen Lehrkräfte erst, wenn `material.json` neben der `compose.yaml` liegt und dort die drei Zeilen dazu eingeschaltet sind. Woher die Datei kommt und wer sie lesen darf, steht in [SERVER.md](https://github.com/tna76874/blattwerk-treffpunkt/blob/main/docs/SERVER.md#arbeitsblätter-für-lehrkräfte). Im Image selbst sind keine Blätter. Was auf der Website erscheint, zeigt [TREFFPUNKT.md](TREFFPUNKT.md#arbeitsblätter-für-lehrkräfte).

**Wenn es nicht klappt:** `docker compose logs treffpunkt blattwerk` nennt den Grund.

| Meldung oder Verhalten | Ursache |
|---|---|
| „Der Anmeldedienst antwortet nicht“ | `OIDC_ISSUER` stimmt nicht genau mit `issuer` des Dienstes überein, oder der Server erreicht ihn nicht |
| Der Anmeldedienst lehnt die Rückkehradresse ab | Dort fehlt `https://TREFF_HOST/rueckkehr` |
| „Mit diesem Konto kannst du hier keine Gruppen öffnen“ | Adresse fehlt in `TREFF_LEITUNG`, oder der Dienst meldet sie als ungeprüft |
| Kein Knopf „Anmelden“ | `TREFF_HOST` leer oder die Seite noch im Zwischenspeicher, neu laden |

## Selbst bauen

```sh
./dmake bau
docker build -t blattwerk .
```

Ohne Zugang zum Lernmodell entsteht ein Image ohne „Wo stehe ich?“.

Das Spiel Luanti für den Treffpunkt kommt dazu, wenn vor dem Bau `werkzeuge/luanti/bauen.sh /tmp/luanti public/luanti/bau` gelaufen ist, siehe [Luanti: Technik](luanti/TECHNIK.md). Im fertigen Image ist es dabei. Das Spiel braucht die Kopfzeilen `Cross-Origin-Opener-Policy: same-origin` und `Cross-Origin-Embedder-Policy: require-corp`, aber nur unter `/luanti/`. Das Image setzt sie. Ein Webserver davor muss sie durchreichen. Setz sie nicht für die ganze Website, sonst laden andere Teile nicht mehr. Der Treffpunkt-Server muss die Fassung mit Marken sein.
