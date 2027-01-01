# Alles läuft auch ohne Node auf dem Rechner: ./dmake <ziel> startet dasselbe im Container.
PORT ?= 5173
QUELLEN ?= ../blattwerk-inhalt/katalog
export QUELLEN
.DEFAULT_GOAL := hilfe
.PHONY: hilfe erklaervideos simulatoren simulatoren-neu dev test bau vorschau katalog generator neu sauber

hilfe: ## diese Übersicht
	@grep -hE '^[a-z]+:.*##' $(MAKEFILE_LIST) | sed -E 's/^([a-z]+):.*## (.*)/  \1\t\2/' | expand -t 14
	@echo "Im Container: ./dmake dev"

# npm install statt npm ci: ci löscht den Ordner node_modules, der im Container aber eingehängt ist.
node_modules/.fertig: package-lock.json
	npm install --no-save --no-audit --no-fund --no-update-notifier
	@touch $@

simulatoren: node_modules/.fertig ## Schaltungs- und Optiksimulator aus den Submodulen bauen (nur wenn etwas neu ist)
	node werkzeuge/simulatoren/bauen.mjs

simulatoren-neu: node_modules/.fertig ## neueste Fassung beider Simulatoren holen, bauen und prüfen (braucht Git und Netz)
	git submodule update --init --remote werkzeuge/simulatoren/circuitjs1 werkzeuge/simulatoren/ray-optics
	node werkzeuge/simulatoren/bauen.mjs
	npx vitest run tests/simulatoren.test.ts
	@echo "Passt alles im Browser? Dann: git add werkzeuge/simulatoren && git commit"

erklaervideos: ## Erklärvideos bauen, nur geänderte (werkzeuge/erklaervideos/LIESMICH.md)
	werkzeuge/erklaervideos/lager/umgebung/bin/python werkzeuge/erklaervideos/bauen.py nach ../blattwerk-material/erklaervideos

dev: simulatoren ## Entwicklungsserver, lädt bei jeder Änderung neu (PORT=5173)
	npx vite --host --port $(PORT) --strictPort

test: simulatoren ## Typen prüfen, alle Lektionen und Musterlösungen ausführen
	npx tsc --noEmit
	npx vitest run

bau: test ## fertige Website nach dist/
	npx vite build

vorschau: bau ## fertige Website lokal ansehen
	npx vite preview --host --port $(PORT) --strictPort

katalog: node_modules/.fertig ## Katalog aus den Lehrkraftfassungen erzeugen (ohne Lösungen)
	node werkzeuge/katalog.mjs "$(QUELLEN)"

N ?= 1000
generator: node_modules/.fertig ## Zufallsaufgaben gründlich prüfen (N=1000 Ziehungen je Vorlage, NUR=mathe/8)
	node werkzeuge/generator.mjs $(N) $(NUR)

neu: ## neue Lektion: make neu F=mathe K=8 NR=3.4 T="Mein Titel"
	@test -n "$(F)" && test -n "$(K)" && test -n "$(NR)" && test -n "$(T)" || { echo 'Aufruf: make neu F=mathe K=8 NR=3.4 T="Mein Titel"'; exit 1; }
	@test ! -e "$(QUELLEN)/$(F)/$(K)/$(NR).md" || { echo "Diese Lektion gibt es schon."; exit 1; }
	@mkdir -p "$(QUELLEN)/$(F)/$(K)"; printf -- '---\ntitel: "%s"\neinheit: "Neue Einheit"\nziele: ["Du ..."]\n---\n\nText\n\n```uebung\ntyp: auswahl\npapier: Notiere zuerst deine Vermutung.\ntext: Frage\noptionen: [A, B]\nrichtig: 0\n```\n' "$(T)" > "$(QUELLEN)/$(F)/$(K)/$(NR).md"; echo "$(QUELLEN)/$(F)/$(K)/$(NR).md angelegt."

sauber: ## erzeugte Dateien löschen
	rm -rf dist node_modules
