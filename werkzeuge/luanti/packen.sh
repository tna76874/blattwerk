#!/bin/bash
# Stellt aus dem fertigen Bau die Dateien für die Website zusammen. Aufruf: packen.sh ARBEITSORDNER ZIELORDNER
# Ziel: luanti.js, luanti.wasm, welt.pack (Spiel, Schriften, Bilder) und liste.json mit Größen und Prüfsummen.
set -euo pipefail
HIER=$(cd "$(dirname "$0")" && pwd); A=$(cd "$1" && pwd); ZIEL=$(cd "$2" && pwd); W=$A/paket; L=$W/luanti
rm -rf "$W"; mkdir -p "$W"; cp -a "$A/luanti-fertig" "$L"
rm -rf "$L"/{bin,unix,doc,client/serverlist,clientmods,mods,worlds,games/devtest}; mkdir -p "$L/bin" "$L/cache/media" "$L/games" "$L/worlds" "$L/lizenzen"; echo "Der Ordner muss da sein." > "$L/bin/liesmich.txt"
# Nur Deutsch, und keine Schrift für ostasiatische Zeichen: Sie wäre größer als alles andere.
find "$L/locale" -mindepth 1 -maxdepth 1 -type d ! -name de -exec rm -rf {} +; rm -f "$L"/fonts/DroidSansFallback*
cp -a "$A/spiel" "$L/games/minetest_game"; G=$L/games/minetest_game; rm -rf "$G"/{.git,.github,.luacheckrc,.gitignore,.cdb.json,utils,screenshot.png,mods/tnt}
cp -a "$HIER/mod" "$G/mods/blattwerk"; find "$G" "$L/builtin" -name '*.tr' ! -name '*.de.tr' -delete; find "$G" "$L/builtin" -name '*.po' ! -name '*de.po' -delete; find "$G" -name '*.blend' -delete
# Das Aussehen von Blattwerk: gleichnamige Bilder ersetzen die des Spiels, die übrigen gehören zur eigenen Mod.
mkdir -p "$G/mods/blattwerk/textures"; for f in "$HIER"/aussehen/texturen/*.png; do n=$(basename "$f"); z=$(find "$G/mods" -path '*/textures/*' -name "$n" | head -1); cp "$f" "${z:-$G/mods/blattwerk/textures/$n}"; done
cp "$HIER"/aussehen/programm/*.png "$L/textures/base/pack/"; cp "$HIER"/aussehen/schrift/*.ttf "$L/fonts/"; cp "$HIER/aussehen/schrift/AtkinsonHyperlegible-LIZENZ.txt" "$L/fonts/AtkinsonHyperlegible-LICENSE.txt"
cp "$HIER/aussehen/schrift/AtkinsonHyperlegible-LIZENZ.txt" "$L/lizenzen/atkinson.txt"; cp "$HIER/aussehen/LIZENZ.txt" "$L/lizenzen/aussehen.txt"
# Mitspielende laden Bilder und Klänge nicht voneinander, sondern haben sie schon: Sie liegen unter ihrer Prüfsumme im Zwischenspeicher.
find "$G/mods" "$L/builtin" -type f \( -path '*/textures/*' -o -path '*/sounds/*' -o -path '*/media/*' -o -path '*/models/*' -o -path '*/locale/*' \) -print0 | while IFS= read -r -d '' f; do s=$(sha1sum "$f" | cut -d' ' -f1); [ -e "$L/cache/media/$s" ] || cp "$f" "$L/cache/media/$s"; done
cp "$A/luanti/LICENSE.txt" "$L/lizenzen/luanti.txt"; cp "$A/luanti/COPYING.LESSER" "$L/lizenzen/LGPL-2.1.txt"; cp "$A/port/LICENSE" "$L/lizenzen/luanti-wasm.txt"; cp "$A/webshims/LICENSE" "$L/lizenzen/webshims.txt" 2>/dev/null || true
# Immer dieselbe Reihenfolge und Zeit, damit derselbe Bau dieselbe Prüfsumme ergibt.
tar -C "$W" --sort=name --mtime=@0 --owner=0 --group=0 --numeric-owner -cf "$A/welt.tar" .; zstd -q -f --ultra -20 --long=23 "$A/welt.tar" -o "$ZIEL/welt.pack"
cp "$A/bau-luanti/bin/luanti.js" "$A/bau-luanti/bin/luanti.wasm" "$ZIEL/" 2>/dev/null || cp "$A/luanti/bin/luanti.js" "$A/luanti/bin/luanti.wasm" "$ZIEL/"
# Die Lizenztexte liegen auch einzeln auf der Website.
mkdir -p "$ZIEL/lizenzen"; cp "$L"/lizenzen/* "$ZIEL/lizenzen/"; cp "$G/LICENSE.txt" "$ZIEL/lizenzen/minetest_game.txt"; for m in "$G"/mods/*/license.txt; do printf '\n==== %s\n' "$(basename "$(dirname "$m")")"; cat "$m"; done > "$ZIEL/lizenzen/minetest_game-mods.txt"; cat "$L"/fonts/*LICENSE.txt > "$ZIEL/lizenzen/schriften.txt"
E=$A/emsdk/upstream/emscripten; { find "$E/cache/ports" -mindepth 2 -maxdepth 4 -type f \( -path '*/docs/FTL.TXT' -o -path '*/jpeg-*/README' -o -regex '.*/ports/[^/]*/[^/]*/\(LICENSE\|COPYING\)[^/]*' \) -print; ls "$A/zstd/LICENSE" "$A/bau-libarchive/COPYING" "$A/bau-libzip/LICENSE" "$E/LICENSE" "$A"/luanti/lib/*/{LICENSE*,COPYRIGHT*,COPYING*} 2>/dev/null || true; } | sort -u | while read -r f; do printf '\n==== %s\n' "${f#"$A"/}"; cat "$f"; done | sed 's|emsdk/upstream/emscripten/cache/ports/||' > "$ZIEL/lizenzen/bibliotheken.txt"
printf '\n==== GMP (mini-gmp)\nCopyright 1991-1997, 1999-2022 Free Software Foundation, Inc. LGPL 3 oder neuer oder GPL 2 oder neuer.\n\n==== jsoncpp\nCopyright 2007-2011 Baptiste Lepilleur and The JsonCpp Authors. MIT oder gemeinfrei.\n\n==== SQLite\nGemeinfrei.\n' >> "$ZIEL/lizenzen/bibliotheken.txt"
cd "$ZIEL"; { echo '{'; n=0; for f in luanti.js luanti.wasm welt.pack; do [ $n = 0 ] || echo ','; n=1; printf '  "%s": { "groesse": %s, "sha256": "%s" }' "$f" "$(stat -c %s "$f")" "$(sha256sum "$f" | cut -d' ' -f1)"; done; echo; echo '}'; } > liste.json; cat liste.json
