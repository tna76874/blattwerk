#!/bin/sh
# Baut die Blattwerk-Brücke für alle Systeme nach public/bruecke/. Mac und Linux als ZIP, damit die Datei ausführbar bleibt.
set -eu
cd "$(dirname "$0")"; Z=../../../public/bruecke; T=$(mktemp -d); trap 'rm -rf "$T"' EXIT; mkdir -p "$Z"
export CGO_ENABLED=0
for s in windows/amd64 darwin/amd64 darwin/arm64 linux/amd64 linux/arm64; do GOOS=${s%/*} GOARCH=${s#*/} go build -trimpath -ldflags "-s -w" -o "$T/${s%/*}-${s#*/}" .; done
cp "$T/windows-amd64" "$Z/blattwerk-bruecke.exe"
python3 - "$T" "$Z" <<'P'
import struct, sys, zipfile
T, Z = sys.argv[1:]
def packe(name, daten):
    i = zipfile.ZipInfo('blattwerk-bruecke', (2026, 1, 1, 0, 0, 0)); i.create_system = 3; i.external_attr = 0o100755 << 16; i.compress_type = zipfile.ZIP_DEFLATED
    with zipfile.ZipFile(f'{Z}/{name}', 'w') as z: z.writestr(i, daten)
lies = lambda n: open(f'{T}/{n}', 'rb').read()
# eine Datei für Macs mit Intel- und mit Apple-Prozessor („fat binary“)
teile, kopf, inhalt, ort = [(0x01000007, 3, lies('darwin-amd64')), (0x0100000C, 0, lies('darwin-arm64'))], struct.pack('>II', 0xCAFEBABE, 2), b'', 1 << 14
for cpu, sub, d in teile: kopf += struct.pack('>5I', cpu, sub, ort + len(inhalt), len(d), 14); inhalt += d + b'\0' * (-len(d) % (1 << 14))
packe('blattwerk-bruecke-mac.zip', kopf.ljust(ort, b'\0') + inhalt); packe('blattwerk-bruecke-linux.zip', lies('linux-amd64')); packe('blattwerk-bruecke-linux-arm.zip', lies('linux-arm64'))
P
# Lizenztexte der eingebauten Bausteine
{ echo "Go"; cat "$(go env GOROOT)/LICENSE"; go list -m -f '{{if not .Main}}{{.Path}} {{.Dir}}{{end}}' all | while read -r n d; do [ -n "$d" ] && [ -f "$d/LICENSE" ] || continue; printf '\n\n%s\n' "$n"; cat "$d/LICENSE"; done; } > "$Z/lizenzen.txt"
ls -l "$Z"
