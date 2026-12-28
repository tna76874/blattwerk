#!/bin/sh
# Holt das Spiel und die Werkzeuge für den eigenen Luanti-Server, jeweils in einer festen, erprobten Fassung. Noch einmal aufrufen schadet nicht.
# Der Server selbst hat keinen Weg ins Internet. Deshalb geschieht das hier, auf dem Rechner mit Docker.
set -e
cd "$(dirname "$0")"
hol() { # Ordner, Adresse, Fassung
	[ -d "$1/.git" ] || git init -q "$1"
	git -C "$1" fetch -q --depth 1 "$2" "$3"
	git -C "$1" -c advice.detachedHead=false checkout -q --force FETCH_HEAD
	echo "ok: $1"
}
mkdir -p mods
hol spiel          https://github.com/luanti-org/minetest_game      2617ea9081882955f16a98bb0298fab656e351eb
hol mods/worldedit https://github.com/Uberi/Minetest-WorldEdit      048658e87a42f2514d26532fd26e1877660f22e9
hol mods/areas     https://github.com/minetest-mods/areas           377ad685d171f85905567fa028a048c653aa9eee
hol mods/mesecons  https://github.com/minetest-mods/mesecons        0b4c48203233e115efe7599849c94bcfd768d305
chmod -R a+rX spiel mods
