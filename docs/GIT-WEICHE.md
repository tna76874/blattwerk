# Git-Weiche: Projekte aus dem Internet klonen

Im Terminal des Programmierlabors holt `git clone ADRESSE` öffentliche Projekte von jedem Git-Server (GitHub, GitLab, Codeberg, eigener Server der Schule …). Browser dürfen diese Server nicht direkt ansprechen, deshalb läuft der Zugriff über eine kleine Zwischenstation, die Git-Weiche (`werkzeuge/git-weiche/`).

**Was sie zulässt:** nur Lesen (`clone`, `fetch`, `pull`), nur https, nur öffentliche Rechnernamen, höchstens 40 MB je Abruf, nur Aufrufe von der eigenen Website. Anmeldedaten gibt sie nie weiter, private Projekte und `push` gehen darum nicht. Sie speichert nichts.

## Beim Entwickeln

Nichts zu tun: `./dmake dev` bringt die Weiche mit.

## Für die veröffentlichte Website (einmalig)

GitHub Pages liefert nur fertige Dateien aus, die Weiche braucht deshalb einen eigenen Platz. Zwei Wege:

**A) Cloudflare Worker** (kostenloses Konto genügt)

```sh
cd werkzeuge/git-weiche
npx wrangler login
npx wrangler deploy
```

Am Ende steht die Adresse da, zum Beispiel `https://blattwerk-git.NAME.workers.dev`.

**B) Eigener Server** mit Node 22, dahinter ein Webserver mit HTTPS:

```sh
HERKUNFT=https://s.hilberg.eu PORT=8080 node werkzeuge/git-weiche/server.mjs
```

**Danach** die Adresse in GitHub eintragen: *Settings → Secrets and variables → Actions → Variables → New repository variable*, Name `GIT_WEICHE`, Wert die Adresse. Beim nächsten Push ist sie eingebaut. Ohne diese Variable sagt das Terminal, dass das Klonen noch nicht eingerichtet ist; alles andere läuft weiter.

Läuft die Website unter einer anderen Adresse, gehört diese in `HERKUNFT` (`wrangler.toml` bzw. Umgebungsvariable).
