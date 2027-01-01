#!/bin/sh
# Läuft beim Start des Containers: Aus BLATTWERK_TREFFPUNKT wird einstellungen.json, die Website liest daraus ihren Treffpunkt-Server.
# Ohne die Variable bleibt die leere Datei aus dem Image. Der Container darf schreibgeschützt laufen, nur /tmp muss beschreibbar sein.
set -eu
T="${BLATTWERK_TREFFPUNKT:-}"; Z="${ZIEL:-/tmp/blattwerk}"; rm -f "$Z/einstellungen.json"
# nginx kennt den Namensdienst des Containers nicht von selbst. Er braucht ihn, um die Erklärvideos zu holen (nginx.conf).
N=$(awk '$1=="nameserver"{n=$2; sub(/%.*/,"",n); if(n~/:/)n="["n"]"; printf "%s ",n}' "${RESOLV:-/etc/resolv.conf}" 2>/dev/null || true)
mkdir -p "$Z"; if [ -n "$N" ]; then echo "resolver ${N}valid=300s;" > "$Z/namensdienst.conf"; else rm -f "$Z/namensdienst.conf"; fi
[ -n "$T" ] || exit 0
T="${T#https://}"; T="${T%/}"; T=$(printf %s "$T" | tr 'A-Z' 'a-z')
if printf %s "$T" | tr '\n' ' ' | grep -Eqv '^(localhost|([a-z0-9-]+\.)+[a-z][a-z0-9-]+)(:[0-9]{1,5})?$'; then echo "BLATTWERK_TREFFPUNKT versteht nur einen Namen wie treff.example.org, nicht: $T" >&2; exit 1; fi
mkdir -p "$Z"; printf '{"treffpunkt":"%s"}\n' "$T" > "$Z/einstellungen.json"; echo "Treffpunkt: $T"
