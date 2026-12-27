# Virtuelles Netzwerk

Rechner, Switches und Router aufstellen, verkabeln und benutzen. Die Pakete laufen Schritt für Schritt durch das gebaute Netz: Ethernet, ARP, IP, ICMP, UDP, TCP, darüber DHCP, DNS, HTTP, E-Mail und Text. In einer Gruppe hängen die Netze aller Personen zusammen.

## Aufrufen

- **Allein:** Programmieren → „Netzwerk bauen“ oder `#/netzwerk`.
- **Mit der Klasse:** Treffpunkt → Reiter **Netzwerk** → „Meinen Rechner ans Gruppennetz stecken“. Der Rechner bekommt eine freie Adresse aus 192.168.100.0. Ein Klick auf die Gruppendose zeigt, wer noch eingesteckt ist.
- **Als Leitung:** Unter **Regeln** ein- und ausschalten. Unter **Netz** steht, wer mit welcher Adresse eingesteckt ist. Zum Mitmachen „Selbst mitmachen“.

## Gemeinsames Netz

In einer Gruppe stehen über der Fläche zwei Knöpfe: **Mein Netz** (jede Person baut für sich, verbunden über die Gruppendose) und **Gemeinsames Netz**. Im gemeinsamen Netz sehen alle denselben Plan mit allen Geräten, Kabeln und Adressen und bauen gleichzeitig daran.

- Über jedem Gerät steht, in wessen Browser es läuft. Kabel gehen auch zu Geräten der anderen, Pakete laufen dann über deren Browser.
- Einstellen und verschieben dürfen alle alles. Terminal, Browser und Server eines Geräts bedient, bei wem es läuft. „Zu mir holen“ wechselt das, das Gerät startet dabei neu.
- Geht jemand, laufen die Geräte bei einer anderen Person weiter. Der Plan bleibt in der Gruppe gespeichert.
- „Speichern und einfügen“ stellt das eigene Netz dazu oder sichert eine Kopie. Alles auf einmal entfernen kann nur die Leitung.
- Höchstens 150 Geräte.

## Bedienen

- **Bauen:** Geräte auf die Fläche ziehen oder antippen. „Kabel“ wählen und zwei Geräte antippen. Ein angetipptes Gerät lässt sich rechts einstellen. Mit der Tastatur: Tab, Enter, Pfeiltasten.
- **Benutzen:** Gerät antippen. Rechner haben Terminal, Browser, Text, E-Mail und Server, Router ihre Tabellen, Switches die Adresstabelle.
- **Terminal:** `ping`, `traceroute`, `ipconfig`, `arp`, `route`, `nslookup`, `netstat`, `curl`, `hostname`. `hilfe` erklärt sie.
- **Mitschnitt:** alle Pakete oder nur die an einem Gerät, mit ihren Schichten.
- **Tempo:** von Zeitlupe bis schnell. Die Zeiten beim Ping hängen davon ab, sie sind keine Messwerte des echten Netzes.
- **Übungsnetze:** zum Kennenlernen und zur Fehlersuche. Tipps kommen einzeln, „Prüfen“ sagt nur, ob es klappt.
- **Speichern und laden:** Das aktuelle Netz merkt sich Blattwerk. Bis zu 20 weitere lassen sich benennen, jedes auch als Datei weitergeben.

Fehler haben Folgen wie im echten Netz: doppelte Adressen, falsche Masken, fehlende Gateways, zwei DHCP-Server. Das betrifft auch die anderen in der Gruppe.

## Grenzen

- Nichts führt ins Schulnetz oder ins Internet. Es gibt keine Verbindung zwischen virtuellen und echten Adressen.
- Ein Netz läuft nur, solange die Seite offen ist. Postfächer und Tabellen sind nach dem Neuladen leer.
- Vereinfacht: nur IPv4, keine Zerlegung großer Pakete, einfaches TCP ohne Staukontrolle, Kreise fängt der Switch selbst ab statt mit STP.
- Alles im virtuellen Netz ist lesbar wie in einem unverschlüsselten Netz. Deshalb nie echte Passwörter eintragen.
- Höchstens 60 Geräte je Person, 12 Webseiten je Server mit 20 000 Zeichen.

## Aufbau

`src/netzwerk/`, ohne Oberfläche und mit künstlicher Uhr testbar (`tests/netzwerk.test.ts`):

- `adressen.ts`, `pakete.ts`: Rechnen mit Adressen, Rahmen prüfen und beschreiben. `liesRahmen` nimmt nur gültige, kleine Rahmen an.
- `netz.ts`: Kabel, Switches, Mitschnitt. `rechner.ts`, `tcp.ts`, `dienste.ts`, `befehle.ts`: was in einem Rechner oder Router läuft.
- `plan.ts`: das gespeicherte Netz. `liesPlan` säubert fremde Dateien. `beispiele.ts`: Übungsnetze.
- `gemeinsam.ts`: Das gemeinsame Netz. Jedes Gerät und jedes Kabel ist ein Eintrag in der Datenbank der Gruppe. Wo ein Gerät läuft, rechnen alle gleich aus: bei der eingetragenen Person, sonst bei der ersten, die da ist. Rahmen zu Geräten in anderen Browsern gehen über den Kanal der Gruppe und zählen nur, wenn sie von dort kommen, wo das Nachbargerät läuft. Belegen zwei zugleich denselben Anschluss, steckt ein Kabel von selbst um.
- `gruppe.ts`: Die Gruppendosen bilden zusammen einen Switch. Jeder Browser lernt, bei welcher Person eine MAC-Adresse steckt, und schickt ihr Pakete direkt. Nur Rundrufe und Unbekanntes gehen an alle.
- `betrieb.ts`: das laufende Netz dieses Tabs. `seite.ts`, `flaeche.ts`, `einstellung.ts`, `fenster.ts`, `mitschnitt.ts`: Oberfläche, wird erst beim Öffnen geladen.

Gegen Überlastung: TTL höchstens 64, jeder Switch leitet einen Rahmen nur einmal weiter, höchstens 400 Pakete sind gleichzeitig unterwegs, und die Gruppe begrenzt die Pakete je Person. Fremde Webseiten erscheinen gesäubert in einem Rahmen ohne Skripte und ohne Zugriff nach außen.
