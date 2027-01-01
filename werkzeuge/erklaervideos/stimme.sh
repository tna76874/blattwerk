#!/bin/sh
# Stimme „Thorsten (high)“ für Piper, CC0. Aufruf: stimme.sh ORDNER
set -eu
mkdir -p "$1"; cd "$1"; U=https://huggingface.co/rhasspy/piper-voices/resolve/main/de/de_DE/thorsten/high
for f in de_DE-thorsten-high.onnx de_DE-thorsten-high.onnx.json; do [ -s "$f" ] || curl -fsSL --retry 4 -o "$f" "$U/$f"; done
sha256sum -c <<'P'
9df1c43c61149ef9b39e618e2b861fbe41e1fcea9390b2dac62e8761573ea4f1  de_DE-thorsten-high.onnx
6de734444e4c3f9e33b7ebe2746dbc19b71e85f613e79c65acf623200b99a76a  de_DE-thorsten-high.onnx.json
P
