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
| [`compose.luanti.yaml`](compose/compose.luanti.yaml) mit [`luanti/`](compose/luanti/) | dazu ein eigener Luanti-Server, siehe [unten](#mit-eigenem-luanti-server) |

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

**Arbeitsblätter mit Lösungen** sehen Lehrkräfte erst, wenn der Server sie hat. Am einfachsten trägst du in der `.env` bei `TREFF_MATERIAL_SCHLUESSEL` den Schlüssel ein, der für deine Schule ausgestellt ist. Der Server holt sich dann alles selbst, passend zur Fassung der Website. Ohne Schlüssel gibt es zwei andere Wege: Entweder liegt `material.json` neben der `compose.yaml` und dort sind die zwei Zeilen dazu eingeschaltet. Oder du trägst dich in `TREFF_PFLEGE` ein und überträgst sie mit dem kleinen Programm `blattwerk-pflege`, auch später jede Änderung, ohne Neustart. Woher die Datei kommt und wer sie lesen darf, steht in [SERVER.md](https://github.com/tna76874/blattwerk-treffpunkt/blob/main/docs/SERVER.md#arbeitsblätter-für-lehrkräfte). Im Image selbst sind keine Blätter. Was auf der Website erscheint, zeigt [TREFFPUNKT.md](TREFFPUNKT.md#arbeitsblätter-für-lehrkräfte).

**Wenn es nicht klappt:** `docker compose logs treffpunkt blattwerk` nennt den Grund.

| Meldung oder Verhalten | Ursache |
|---|---|
| „Der Anmeldedienst antwortet nicht“ | `OIDC_ISSUER` stimmt nicht genau mit `issuer` des Dienstes überein, oder der Server erreicht ihn nicht |
| Der Anmeldedienst lehnt die Rückkehradresse ab | Dort fehlt `https://TREFF_HOST/rueckkehr` |
| „Mit diesem Konto kannst du hier keine Gruppen öffnen“ | Adresse fehlt in `TREFF_LEITUNG`, oder der Dienst meldet sie als ungeprüft |
| Kein Knopf „Anmelden“ | `TREFF_HOST` leer oder die Seite noch im Zwischenspeicher, neu laden |

## Mit eigenem Luanti-Server

Zusätzlich zu Blattwerk und Treffpunkt läuft ein gewöhnlicher Luanti-Server mit. Aus dem Internet ist er nicht erreichbar, nur über eine Gruppe im Treffpunkt.

```sh
cd docs/compose                                    # .env wie oben ausgefüllt
sh luanti/holen.sh                                  # Spiel und Werkzeuge, einmal
docker compose -f compose.yaml -f compose.luanti.yaml up -d
docker compose -f compose.traefik.yaml -f compose.luanti.yaml up -d       # oder hinter Traefik
```

Mehr ist nicht nötig. Die Lehrkraft öffnet ihre Gruppe, tippt im Reiter **Luanti** auf **Luanti-Server** und bei „Luanti der Schule“ auf **Hier spielen**. Wer in der Gruppe ist, klickt auf **Mitspielen** und ist drin. **Niemand tippt einen Benutzernamen oder ein Passwort ein.**

| | |
|---|---|
| Konten | Jedes Mitglied bekommt von selbst ein Konto, zum Beispiel „Otter-k3m9xpa“. Dahinter liegt ein langes Zufallspasswort, das nur die Lehrkraft und das Kind verschlüsselt in der Gruppe haben. Leere Passwörter gibt es nicht. Kommt jemand neu dazu, muss die Lehrkraft einmal verbunden sein. |
| Lehrkraft | Jede Lehrkraft, die eine Gruppe leitet, hat auf dem Server von selbst alle Rechte zum Verwalten. Ihr Konto beginnt mit „Leitung-“, solche Namen lässt der Treffpunkt nur für die Leitung zu. Den Server beenden, Passwörter ändern und Rechte verteilen kann auch sie nicht. Befehle, die mit einem Schrägstrich beginnen, lässt der Treffpunkt nur bei ihr durch, Schilder dürfen alle beschriften. |
| Spielzeiten | Zeitfenster, Minuten am Tag und Lernpausen stellt die Lehrkraft im Reiter ein: [SERVER.md](luanti/SERVER.md#spielzeiten) |
| Gruppen | Alle Gruppen dieses Treffpunkts spielen in derselben Welt, und jede Lehrkraft kann dort alle anhalten oder trennen, auch Kinder anderer Gruppen. Für getrennte Welten den Dienst `luanti` unter anderem Namen und mit eigenem Volume wiederholen und in `TREFF_LUANTI` eine Zeile ergänzen. |
| Anderes Spiel, Mods | Anderes Spiel nach `luanti/spiel` legen, weitere Mods nach `luanti/mods`, dann `docker compose … restart luanti`. Der Server hat kein Internet und lädt nichts selbst nach. Einstellungen stehen in `luanti/luanti.conf`. |
| Sichern | Die Welt liegt im Volume `luanti`. |

**Werkzeuge für den Unterricht**

Das **Klassenbuch** liegt bei der Lehrkraft von Anfang an in der Leiste. Linksklick damit oder `/klasse` öffnet es. Links wählt man alle oder ein Kind, rechts, was geschehen soll:

- anhalten und weiter, Bauen sperren und erlauben
- herholen, hingehen, zum Startpunkt schicken
- den Gegenstand in der Hand an alle austeilen
- eine Nachricht groß auf den Bildschirm schreiben
- einen Namen über die Figur setzen, sonst steht dort nur „Otter-…“
- zurücknehmen, was ein Kind in den letzten 5, 15, 45 oder 90 Minuten gebaut und zerstört hat
- Tageszeit einstellen und die Uhr anhalten, Startpunkt festlegen

Dazu holt `holen.sh` drei bewährte freie Mods in erprobten Fassungen:

| | wofür | Einstieg für die Lehrkraft |
|---|---|---|
| [WorldEdit](https://github.com/Uberi/Minetest-WorldEdit) | große Flächen und Körper bauen, kopieren, speichern | `/worldedit` |
| [Areas](https://github.com/minetest-mods/areas) | Bauplätze schützen und Kindern zuteilen | `/area_pos set`, dann `/set_owner Kontoname Bauplatz` |
| [Mesecons](https://github.com/minetest-mods/mesecons) | Schaltungen bauen: Schalter, Lampen, UND, ODER, Zähler. Für Informatik und Physik | Blöcke im Inventar unter „mesecons“ |

**So ist er abgeschottet**

- Der Dienst `luanti` hat keine `ports`. Weder im Internet noch im Schulnetz antwortet er.
- Er hängt nur im Netz `spiel`. Das ist `internal`: Kein Weg führt hinaus oder herein. Außer ihm ist nur der Treffpunkt darin, nicht die Website und nicht der Proxy.
- Durch den Treffpunkt kommt nur, wer in einer Gruppe ist, deren Leitung diesen Server eingeschaltet hat. Schaltet sie ihn aus oder sperrt jemanden, ist die Verbindung sofort weg.
- Wer Zugang zum Docker-Rechner selbst hat, kommt dort an alles. Das lässt sich nicht verhindern.

Prüfen, ob es so ist:

```sh
docker compose -f compose.yaml -f compose.luanti.yaml port --protocol udp luanti 30000      # keine Adresse
docker network inspect blattwerk_spiel --format '{{.Internal}} {{range .Containers}}{{.Name}} {{end}}'   # true, nur luanti und treffpunkt
```

## Selbst bauen

```sh
./dmake bau
docker build -t blattwerk .
```

Ohne Zugang zum Lernmodell entsteht ein Image ohne „Wo stehe ich?“.

**Erklärvideos** stecken nicht im Image. Der Webserver holt sie beim ersten Ansehen aus dem öffentlichen Repo `blattwerk-material` und hebt sie in `/tmp` auf (höchstens 200 MB, liegt `/tmp` im Arbeitsspeicher, zählen sie dort mit). Der Container braucht dafür eine Verbindung zu `raw.githubusercontent.com`. Ob er dabei auch IPv6 benutzt, entscheidet er beim Start danach, ob er dafür eine Route nach draußen hat. Wer ein Video ansieht, hat nur mit der eigenen Seite zu tun. Auf einem anderen Webserver, auch auf GitHub Pages, holt sie der Browser selbst von GitHub; dort reicht eine Weiterleitung von `/erklaervideos/` wie in `werkzeuge/docker/videos.conf`, damit das wieder der Server macht.

Das Spiel Luanti für den Treffpunkt kommt dazu, wenn vor dem Bau `werkzeuge/luanti/bauen.sh /tmp/luanti public/luanti/bau` gelaufen ist, siehe [Luanti: Technik](luanti/TECHNIK.md). Im fertigen Image ist es dabei. Das Spiel braucht die Kopfzeilen `Cross-Origin-Opener-Policy: same-origin` und `Cross-Origin-Embedder-Policy: require-corp`, aber nur unter `/luanti/`. Das Image setzt sie. Ein Webserver davor muss sie durchreichen. Setz sie nicht für die ganze Website, sonst laden andere Teile nicht mehr. Der Treffpunkt-Server muss die Fassung mit Marken sein.
