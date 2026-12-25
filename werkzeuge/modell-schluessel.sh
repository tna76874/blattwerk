#!/bin/sh
# Schlüssel, an dem Website und Lernmodell erkennen, dass sie zusammenpassen: sh werkzeuge/modell-schluessel.sh
# Er ändert sich mit den Aufgaben (training/) und mit der Anbindung (kern.ts) und gilt für die Dateien, wie sie gerade daliegen.
set -e; cd "$(git rev-parse --show-toplevel)"; t=$(mktemp -d); trap 'rm -rf "$t"' EXIT
export GIT_INDEX_FILE="$t/index"   # eigener Index, der echte bleibt unberührt
git read-tree HEAD; git add -A training src/lernmodell/kern.ts
a=$(git write-tree --prefix=training/); k=$(git rev-parse :src/lernmodell/kern.ts)
printf '%s %s' "$a" "$k" | sha256sum | cut -c1-16
