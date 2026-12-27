#!/bin/bash
# Baut Luanti als WebAssembly samt Spiel. Aufruf: bauen.sh ARBEITSORDNER ZIELORDNER
# Braucht git, make, cmake, patch, perl, python3, xz, zstd, gettext und rund 6 GB Platz. Dauer: 20 bis 90 Minuten.
# Alles kommt aus den Quellen der Projekte, jede Fassung steht hier fest. git prüft die Prüfsumme jedes Commits selbst,
# Emscripten lädt seine Bausteine (SDL2, zlib, libpng, libjpeg, freetype, ogg, vorbis, sqlite3) mit eigenen Prüfsummen.
set -euo pipefail
HIER=$(cd "$(dirname "$0")" && pwd); mkdir -p "$1" "$2"; A=$(cd "$1" && pwd); ZIEL=$(cd "$2" && pwd); J=${JOBS:-$(nproc)}
hole() { # Ordner, Adresse, Commit
  if [ "$(git -C "$A/$1" rev-parse HEAD 2>/dev/null || true)" != "$3" ]; then
    rm -rf "${A:?}/$1"; git init -q "$A/$1"; git -C "$A/$1" fetch -q --depth 1 "$2" "$3"; git -C "$A/$1" checkout -q FETCH_HEAD; rm -f "$A/$1.fertig"
  fi
}
hole port     https://github.com/paradust7/luanti-wasm.git      9d33f63176aa4d46c069274610b148a13b03c00f
hole webshims https://github.com/paradust7/webshims.git         10e51e9432d7f28fd0c446042536122c7eef88e5
hole luanti   https://github.com/paradust7/luanti.git           27e23e447ba6e0d0c67bd9e63aac19c703d1f3c0
hole zstd     https://github.com/facebook/zstd.git              f8745da6ff1ad1e7bab384bd1f9d742439278e99
hole spiel    https://github.com/luanti-org/minetest_game.git   2617ea9081882955f16a98bb0298fab656e351eb
hole emsdk    https://github.com/emscripten-core/emsdk.git      8a318c8b9a41a21936328f0fdff3498d46b7b518
einmal() { [ -e "$A/$1.fertig" ] && return 1; echo "== $1"; }; fertig() { touch "$A/$1.fertig"; }

if einmal emsdk; then
  cd "$A/emsdk"; ./emsdk install 7.0.1; ./emsdk activate 7.0.1
  for p in dirperms openat libegl jspi; do patch -N -p1 < "$A/port/emsdk_$p.patch"; done
  fertig emsdk
fi
# shellcheck disable=SC1091
source "$A/emsdk/emsdk_env.sh" >/dev/null 2>&1
I=$A/fertig; mkdir -p "$I"; export MAKEFLAGS="-j$J" EMCC_CORES=$J
export CFLAGS="-O2 -pthread -fwasm-exceptions -sJSPI" CXXFLAGS="-O2 -pthread -fwasm-exceptions -sJSPI" LDFLAGS="-pthread -fwasm-exceptions -sJSPI"
export CPPFLAGS="-I$I/include"
# BUILD_SHARED_LIBS=OFF steht überall ausdrücklich: Ob Emscripten dynamische Bibliotheken baut, hängt sonst von der Fassung von cmake ab.
bau() { rm -rf "$A/bau-$1"; mkdir "$A/bau-$1"; cd "$A/bau-$1"; }

if einmal zstd-bau; then bau zstd
  CFLAGS="$CFLAGS -D_POSIX_SOURCE=1" emcmake cmake -DCMAKE_INSTALL_PREFIX="$I" -DZSTD_BUILD_PROGRAMS=OFF -DZSTD_BUILD_SHARED=OFF "$A/zstd/build/cmake"
  make; make install; fertig zstd-bau; fi
if einmal libarchive; then bau libarchive; (cd "$A/port/sources"; echo "5a411aceb978f43e626f0c2d1812ddd8807b645ed892453acabd532376c148e6  libarchive-3.6.1.tar.xz" | sha256sum -c)
  tar xf "$A/port/sources/libarchive-3.6.1.tar.xz" --strip-components 1
  CPPFLAGS="$CPPFLAGS --use-port=zlib" CFLAGS="$CFLAGS --use-port=zlib" LDFLAGS="$LDFLAGS -L$I/lib --use-port=zlib" emconfigure ./configure --enable-static --disable-shared \
    --disable-bsdtar --disable-bsdcat --disable-bsdcpio --enable-posix-regex-lib=libc --disable-xattr --disable-acl --without-nettle --without-lzo2 --without-cng \
    --without-lz4 --without-xml2 --without-expat --without-openssl --without-bz2lib --without-lzma --with-zstd --prefix="$I"
  make; make install; fertig libarchive; fi
if einmal libzip; then bau libzip; (cd "$A/port/sources"; echo "8a247f57d1e3e6f6d11413b12a6f28a9d388de110adc0ec608d893180ed7097b  libzip-1.11.4.tar.xz" | sha256sum -c)
  tar xf "$A/port/sources/libzip-1.11.4.tar.xz" --strip-components 1; mkdir b; cd b
  CFLAGS="$CFLAGS --use-port=zlib" LDFLAGS="$LDFLAGS --use-port=zlib" emcmake cmake -DBUILD_SHARED_LIBS=OFF -DCMAKE_INSTALL_PREFIX="$I" -DBUILD_TOOLS=OFF -DBUILD_REGRESS=OFF -DBUILD_OSSFUZZ=OFF \
    -DBUILD_EXAMPLES=OFF -DBUILD_DOC=OFF -DENABLE_OPENSSL=OFF -DENABLE_GNUTLS=OFF -DENABLE_MBEDTLS=OFF -DENABLE_BZIP2=OFF -DENABLE_LZMA=OFF -DENABLE_ZSTD=OFF ..
  make; make install; fertig libzip; fi
if einmal webshims-bau || [ "$HIER/bruecke.js" -nt "$A/webshims-bau.fertig" ]; then
  cp "$HIER/bruecke.js" "$A/webshims/src/emsocket/proxy.js"; bau webshims
  emcmake cmake -DBUILD_SHARED_LIBS=OFF -DCMAKE_INSTALL_PREFIX="$I" "$A/webshims"; make; make install; fertig webshims-bau; fi

cd "$A/luanti"
if ! git apply --reverse --check "$HIER/luanti.patch" 2>/dev/null; then git checkout -q .; git apply "$HIER/luanti.patch"; fi
P="--use-port=zlib --use-port=libjpeg --use-port=libpng --use-port=freetype --use-port=ogg --use-port=vorbis --use-port=sqlite3"
E="-sUSE_SDL=2 $P -sPROXY_TO_PTHREAD=1 -sOFFSCREENCANVAS_SUPPORT=1 -sJSPI -sINCOMING_MODULE_JS_API=mainScriptUrlOrBlob,canvas,monitorRunDependencies,preRun,postRun,print,printErr,setStatus,onFullScreen,locateFile,onAbort"
export CFLAGS="$CFLAGS $E" CXXFLAGS="$CXXFLAGS $E"
export LDFLAGS="$LDFLAGS $E -sPTHREAD_POOL_SIZE=20 -sEXPORTED_RUNTIME_METHODS=ccall,cwrap,stringToNewUTF8,HEAPU8 -sINITIAL_MEMORY=1073741824 -sMIN_WEBGL_VERSION=2 -sUSE_WEBGL2 -sWASMFS=1 -L$I/lib -larchive -lemsocket"
mkdir -p "$A/bau-luanti/leer"; cd "$A/bau-luanti"; echo > leer.c; emcc -c leer.c -o leer.o; L=$PWD/leer.o; D=$PWD/leer
[ -e Makefile ] || emcmake cmake -DBUILD_SHARED_LIBS=OFF -DENABLE_CURL=OFF -DENABLE_OPENSSL=OFF -DENABLE_SYSTEM_GMP=OFF -DENABLE_GETTEXT=TRUE -DRUN_IN_PLACE=TRUE -DENABLE_GLES=TRUE -DENABLE_UPDATE_CHECKER=0 \
  -DBUILD_UNITTESTS=OFF -DBUILD_BENCHMARKS=OFF -DBUILD_DOCUMENTATION=OFF -DCMAKE_BUILD_TYPE=Release -DFREETYPE_LIBRARY="$L" -DPNG_LIBRARY="$L" -DVORBISFILE_LIBRARY="$L" -DSQLITE3_LIBRARY="$L" \
  -DOPENGLES2_INCLUDE_DIR="$D" -DOPENGLES2_LIBRARY="$L" -DEGL_LIBRARY="$L" -DEGL_INCLUDE_DIR="$D" -DZSTD_LIBRARY="$I/lib/libzstd.a" -DZSTD_INCLUDE_DIR="$I/include" \
  -DLIBZIP_LIBRARY="$I/lib/libzip.a" -DLIBZIP_INCLUDE_DIR="$I/include" -DCMAKE_INSTALL_PREFIX="$A/luanti-fertig" -G "Unix Makefiles" "$A/luanti"
make; rm -rf "$A/luanti-fertig"; make install
"$HIER/packen.sh" "$A" "$ZIEL"
