# Treffpunkt

Eine Gruppe ist eine verteilte Datenbank: Jeder Browser hält alles verschlüsselt und gleicht sich mit den anderen ab. Ein Server bringt die Browser nur zusammen und kann nichts lesen. Ob er auf dem Rechner der Lehrkraft im Schulnetz oder im Internet läuft, macht keinen Unterschied, es ist dasselbe Programm: [blattwerk-treffpunkt](https://github.com/tna76874/blattwerk-treffpunkt). Verschlüsselung, Grenzen und Protokoll stehen dort in [TECHNIK.md](https://github.com/tna76874/blattwerk-treffpunkt/blob/main/docs/TECHNIK.md).

## Ablauf

1. **Treffpunkt → Treffpunkt aufmachen**: „Auf diesem Computer“ (Programm laden, Server starten) oder „Im Internet“ (beim Server anmelden).
2. Gruppe anlegen, unter **Klasse** die Klassenliste laden. Jede Person bekommt einen eigenen Link als QR-Zettel, Tabelle oder zum Kopieren. Er gilt auch, wenn die Lehrkraft nicht da ist, solange der Server läuft.
3. Ohne Zettel geht es mit **Adresse und PIN**, aber nur, solange die Lehrkraft die Seite offen hat. Die Person bekommt dabei ihren eigenen Schlüssel und kommt später ohne PIN wieder herein. Einen Code für alle gibt es nicht.
4. „Name ändern“ legt fest, wie eine Person bei allen heißt: im Chat, in Runden, im Netz und im Spiel. Das hilft, wenn sich jemand mit PIN einen unpassenden Namen gegeben hat. Doppelte Namen und der Name der Leitung gehen nicht. Der Kurzname in Adressen und Dateien bleibt.
5. „Prüfen“ klärt, wer an einem Gerät sitzt. Wer mit PIN kommt, hat seinen Namen selbst eingegeben.
6. Unter **Regeln** den **Leitungsschlüssel** sichern. Ohne ihn lässt sich die Gruppe nach dem Verlust des Browsers nicht mehr leiten.
6. Dieselbe Gruppe kann sich an mehreren Servern treffen, im Unterricht auf deinem Computer, zu Hause im Internet: oben den anderen Server auswählen, dann in der Gruppe auf **„Auch … öffnen“** klicken. Personen, Links und Inhalte bleiben. Wer dabei nicht online ist, erfährt es am bisherigen Server oder über einen neuen Link. Unter **Server** siehst du alle und nimmst einen wieder heraus.

Die Leitung ist selbst Mitglied. Wie sie heißt, legt sie beim Anlegen oder später unter **Klasse** fest, zum Beispiel „Frau Muster“. Nach einer Anmeldung mit dem Schulkonto steht der Name von dort schon da, eine Mailadresse wird nie übernommen. Hinter dem Namen steht immer „(Leitung)“, damit sich niemand als sie ausgeben kann. In Programmen, Adressen und Unterschriften bleibt ihre Kennung `lehrkraft`. Mit „Selbst mitmachen“ kommt sie an alles, was die Klasse sieht.

## Was die Leitung sieht

| sichtbar | nicht sichtbar |
|---|---|
| Name, ob jemand da ist, welche Seite offen ist | Inhalt von Nachrichten zwischen anderen |
| Nachrichten an alle und an sie selbst | Übungen, Programme, Notizbuch, Dateien |
| Punkte in gemeinsamen Runden | |
| Wer im virtuellen Netzwerk steckt, Name und Adresse der Geräte an der Dose | Was dort zwischen anderen läuft |

Das gilt für die Oberfläche. Die Leitung hat alle Schlüssel ausgegeben und könnte technisch alles lesen.

## Zusammen üben

**Live-Runde** (alle zugleich), **Battle** (über Tage) und **Duell** (eine Person fordert eine andere oder alle heraus). Alle bekommen dieselben Aufgaben: Verteilt wird nur eine Zufallszahl, die Aufgaben entstehen daraus in jedem Browser. Es zählt der erste Versuch. Die Lösung lässt sich erst öffnen, wenn er gewertet ist, „Weiß ich nicht“ zählt als falsch. Ob eine Antwort stimmt, prüft der Browser der Person. Wer programmieren kann, kann also schummeln. Für Noten sind Runden nicht gedacht.

## Beitreten

Kennt die Website ihren Treffpunkt (`BLATTWERK_TREFFPUNKT`, siehe [DOCKER.md](DOCKER.md)), steht er unter „In eine Gruppe einwählen“ schon ausgewählt da. Die Klasse tippt nur PIN und Namen. Mit × verschwindet er, dann lässt sich eine andere Adresse eintragen, zum Beispiel die eines Treffpunkts im Schulnetz. „Wieder … nehmen“ holt ihn zurück.

## Gerät wechseln

Unten auf jeder Seite steht **Gerät wechseln**. Damit nimmt man seine Arbeit vom Schulcomputer aufs Handy mit und wieder zurück:

1. Am alten Gerät **Mitnehmen**: Es zeigt einen QR-Code und einen Einmalcode wie `9UY7-JAEY`.
2. Am neuen Gerät den QR-Code mit der Kamera scannen oder unter **Hierher holen** den Einmalcode eintippen.
3. Beide zeigen dieselbe Zahl. Am alten Gerät auf **Ja, schicken** tippen.
4. Danach bietet das alte Gerät **Hier löschen** oder **Hier abmelden** an, für Computer, die auch andere benutzen.

| | |
|---|---|
| Ohne Gruppe | gelöste Aufgaben, „Wo stehe ich?“, Programme und Dateien. Liegt am neuen Gerät schon Arbeit, wird beides zusammengeführt |
| In einer Gruppe | der eigene Platz. Das alte Gerät meldet erst „angekommen“, wenn die Arbeit am neuen da ist |
| Bleibt da | laufende Tests, Klassenberichte, Material, die Leitung einer Gruppe |

**Sicherheit:** Der Code gilt einmal, höchstens sechs Minuten und drei Versuche. Beide Geräte beweisen einander das Geheimnis, ohne es zu verraten (wie bei der PIN), alles Weitere ist Ende zu Ende verschlüsselt. Der Treffpunkt kennt nur die ersten vier Zeichen, hebt nichts auf und schreibt nichts mit. Wer den Code abfotografiert, bekommt trotzdem nichts, solange niemand die falsche Zahl bestätigt.

**Voraussetzung** ist ein Treffpunkt: der zur Website eingetragene oder der der eigenen Gruppe. Ein Treffpunkt im Schulnetz geht nur mit QR-Code und im selben WLAN. Ohne Treffpunkt steckt wenig Arbeit direkt im QR-Code, mehr davon geht als Datei. Diese beiden Wege kennen keine Rückfrage: Wer Code oder Datei hat, hat eine Kopie.

Quelltext: `src/treff/umzug.ts`, `src/seiten/umzug.ts`, beim Treffpunkt `gruppen/umzug.go`. Der Treffpunkt muss dafür auf dem neuesten Stand sein.

## E-Mail

Jede Person hat eine Adresse, die zum Server der Gruppe passt: aus „Anna Müller“ wird `anna.mueller@treff.example.org`. Im Schulnetz hat der Server keinen Namen, dann endet sie auf `blattwerk.internal`. Gleich klingende Namen bekommen eine Zahl. **Die Adressen gelten nur in der Gruppe, ins echte Internet geht keine Post.**

- Mehrere Empfänger, Kopie, Blindkopie und `alle@…`. Eine Blindkopie erfährt nur, wer den Brief schrieb.
- Antworten, allen antworten, weiterleiten, Unterhaltung, Anhänge bis 500 kB, Priorität, Lesebestätigung, Signatur
- Entwürfe sichern sich selbst. Ordner, Archiv, Spam, Papierkorb, Markierung, Suche und Sortierung
- Falsche oder fremde Adressen kommen als „Unzustellbar“ zurück. „Kopfzeilen ansehen“ zeigt den Brief, wie er unterwegs aussieht.

Entwürfe, Ordner und Markierungen kann nur die Person selbst lesen. Von jeder Person bleiben die letzten 200 Nachrichten, Briefe an mehrere Einzelne zählen je Empfänger.

## Netzwerk

Unter **Netzwerk** baut jede Person ein eigenes virtuelles Netz und steckt es in die Gruppendose. Dann können sich alle anpingen, Webseiten besuchen und Dienste füreinander anbieten. Unter **Gemeinsames Netz** sehen alle denselben Plan und bauen zusammen an einem Netz. Bedienung, Aufbau und Grenzen: [NETZWERK.md](NETZWERK.md).

## Luanti

Gemeinsam in einer Welt aus Blöcken bauen. **Das ist aus, bis die Leitung es unter „Regeln“ einschaltet**, auch in bestehenden Gruppen, und lässt sich jederzeit wieder ausschalten: Laufende Spiele enden dann sofort. Die Welt läuft bei einem Mitglied und liegt verschlüsselt bei mehreren. Welcher Stand gilt, ist immer eindeutig. Wie das geht, was höchstens verloren geht und welche Geräte passen: [Luanti im Treffpunkt](luanti/README.md). Gibt der Treffpunkt einen gewöhnlichen Luanti-Server frei, kann die Gruppe auch dort spielen: [Luanti-Server](luanti/SERVER.md).

## Arbeitsblätter für Lehrkräfte

Arbeitsblätter, Lösungen, Lösungscodes, Sammelbände und Arbeitshefte liegen als PDF **nur beim Treffpunkt-Server**, nie in dieser Website. Meldet sich eine Lehrkraft an, holt Blattwerk sie von dort und zeigt sie an Ort und Stelle:

| Seite | dazu nach der Anmeldung |
|---|---|
| Startseite | ein Suchfeld über alles („Mathe 7 Terme“, „M7-2.3“, „Wetter“), die zuletzt benutzten Klassen, Wege zu Querbeet, Luanti, Praktikum, Heften und Bänden |
| Fach | je Nummer eine Zeile mit Blatt und Lösung (Basis und Vertiefung), Üben, Medien und Quiz, darüber die Planung der Einheit, oben Arbeitsheft, Sammelband und Jahresübersicht. Darunter Querbeet- und Luanti-Einheiten mit diesem Fach |
| Lektion | die passenden Blätter mit Lösung und der Weg zur ganzen Einheit |
| Lösungen vergleichen | dazu bei jeder Aufgabe **Lösung anzeigen**: öffnet sie ohne Eintippen und zeigt den Code groß an, zum Besprechen und Abschreiben |
| Blätter (Hauptmenü) | das Regal: nach Fach und Klasse, **Querbeet** (Einheiten für mehrere Fächer, jede einmal, nach Klasse und Fach wählbar), **Luanti**, **Hefte und Bände** |

Jede Ansicht im Regal hat eine eigene Adresse, zum Beispiel `#/blaetter/Mathematik/7/2` für die zweite Einheit, `#/blaetter/querbeet/5` oder `#/blaetter/suche/Terme`. So lässt sie sich als Lesezeichen ablegen. Mehrere Dateien auf einmal gibt es als ZIP je Einheit, je Klasse oder für ein ganzes Fach.

**Dein Name steht im PDF.** Der Server trägt in jedes PDF ein, für welche Schule es ausgestellt ist, wer es geladen hat und wann. Die Angaben stehen in den Dokumenteigenschaften, nicht auf der Seite.

Die Blätter öffnen sich direkt auf der Seite, von dort kann man sie drucken und herunterladen. Wer nicht angemeldet ist, sieht davon nichts, der Server prüft jeden Abruf.

Zu vielen Blättern gibt es vier kurze Quizrunden für [Drehmoment](https://tna76874.github.io/drehmoment/), die Abstimmung mit Karten von A bis D: Einstieg, Übungsphase, Stundenabschluss und Wiederholung in der nächsten Stunde, dazu je Lerneinheit ein Quiz zum Abschluss. Ein Klick öffnet das Quiz in einem neuen Tab. Nach der Abstimmung steht in der Erklärung, welcher Denkfehler hinter jeder falschen Antwort steckt. Die Seite, die sich öffnet, zeigt schon die Lösungen: erst projizieren, wenn das Quiz gestartet ist.

**Was erscheint, bestimmt der Server.** Seine Datei `material.json` nennt alle Dateien, ihre Arten, deren Namen und Reihenfolge. Kommt dort etwas Neues dazu, steht es hier ohne eine Änderung an der Website.

**Zum Ansehen nur einmal laden.** Was man öffnet, hebt der Browser auf und zeigt es danach ohne neuen Abruf, auch nach dem nächsten Anmelden. Es liegt verschlüsselt da, den Schlüssel gibt es nur nach der Anmeldung. Ändert sich ein Blatt auf dem Server, lädt der Browser es neu. Unter „Blätter“ steht, wie viel aufgehoben ist, dort kann man es leeren. Jede Person hat ihren eigenen Vorrat. „Herunterladen“ und ZIP kommen immer frisch vom Server, damit Name und Uhrzeit stimmen.

**Anmeldeknopf.** Ist ein Treffpunkt eingetragen, steht oben rechts „Anmelden“. Danach geht es zurück auf die Seite, von der man kam. Eintragen: im Docker-Image mit `BLATTWERK_TREFFPUNKT` ([DOCKER.md](DOCKER.md)), sonst in `public/einstellungen.json`: `{"treffpunkt":"treff.example.org"}`. Ohne Eintrag meldet man sich unter **Treffpunkt → Im Internet** an. Die Anmeldung gilt in diesem Tab, höchstens zwölf Stunden.

**Passender Stand.** Bei jeder Anfrage nach Material nennt die Website den Commit, aus dem sie gebaut ist (`seite=…`). Holt der Server sein Material aus dem Repo `blattwerk-material`, gibt er den Stand heraus, der dazu gehört.

Beim Server gehören dazu `TREFF_WEBSEITEN` (Adresse dieser Website) und `TREFF_MATERIAL_SCHLUESSEL` oder `TREFF_MATERIAL`, siehe [SERVER.md](https://github.com/tna76874/blattwerk-treffpunkt/blob/main/docs/SERVER.md).

## Weg ins Internet

`git clone` und Ähnliches darf ein Browser nicht direkt. Das übernimmt das Programm auf dem eigenen Rechner oder das der Lehrkraft, wenn sie es unter „Regeln“ einschaltet und ihre Seite offen ist. Einstellungen für den Proxy der Schule stehen unter **Treffpunkt → Weg ins Internet**.

## Eine Anwendung einklinken

Eine Datei in `src/treff/anwendungen/` und eine Zeile in `index.ts`. Damit hat die Anwendung einen Reiter in jeder Gruppe und einen Schalter unter „Regeln“. Um Schlüssel, Server und Abgleich kümmert sie sich nicht:

```ts
const db = treff.db<{ text: string }>('pinnwand');
await db.setze('gruss', { text: 'Hallo' });                    // für alle
await db.setze('entwurf', { text: '…' }, 'ich');               // nur für mich, an all meinen Geräten
await db.setze('hilfe', { text: '…' }, ['anna', 'lehrkraft']); // nur für diese Personen
await db.setze(db.eigen('notiz'), { text: '…' });              // lesen alle, ändern nur ich und die Leitung
db.alle(); db.lies('gruss'); db.jede('gruss'); await db.loesche('gruss');
const aus = db.hoere(() => male());                            // bei jeder Änderung
```

Schreiben zwei denselben Schlüssel, gilt überall das Neuere. Ein Eintrag fasst 900 000 Zeichen, je Person sind es insgesamt etwa 10 MB. Kleinstes Beispiel: `pinnwand.ts`.

Für Flüchtiges, das niemand aufheben soll, gibt es einen Kanal. Er ist genauso verschlüsselt und folgt denselben Regeln, speichert aber nichts und darf bei Stau etwas verlieren:

```ts
const k = treff.kanal('netzwerk');
k.an('alle', daten);                    // an alle, die da sind; sonst ein Name wie 'anna'
const aus = k.hoere((von, daten) => …); // fremde Daten: immer prüfen
```

Ein Paket fasst 8000 Zeichen, von jeder Person kommen höchstens 200 je Sekunde an (kurz bis 600).

## Technik

- `src/treff/adresse.ts`: wo ein Server steht. `leitung.ts`: Verbindung, WebRTC im selben Netz oder WebSocket ins Internet.
- `src/treff/gruppe/`: `gruppe.ts` (Abgleich über alle Server, Regeln, Leitung), `datenbank.ts` (Fächer der Anwendungen), `schluessel.ts` (Schlüssel, Einladungen, versiegelte Einträge), `einwahl.ts` (PIN), `lager.ts` (IndexedDB), `funk.ts` (Protokoll des Servers), `aufraeumen.ts` (löscht beim Start, was inzwischen gelöscht wurde).
- `src/treff/treff.ts`: der eigene Platz für die Oberfläche. Solange man in einer Gruppe ist, liegt der Arbeitsstand unverschlüsselt nur im `sessionStorage` dieses Tabs.
- `src/treff/seite.ts`, `leiten.ts`, `verwaltung.ts`: Seiten für Klasse und Leitung, Zugang zum Server. `anmeldung.ts`: wer angemeldet ist, eingetragener Server. `blaetter.ts`: Material vom Server laden, einzelnes PDF zeigen. `regal.ts`: das Regal, `ordnen.ts`: was zu einer Nummer und Einheit gehört. `vorrat.ts`: verschlüsselter Vorrat im Browser.
- `src/treff/runde.ts`: Aufgaben und Punkte. `src/netz/`: Chat, E-Mail (`mail.ts`, `postfach.ts`), Spiel, Webserver, Befehle, Python-Modul. `src/netzwerk/`: virtuelles Netzwerk.

Wer den Quelltext der Website verändert, kann Schlüssel abfangen. Die Verschlüsselung schützt vor dem Server und seinem Betreiber, nicht vor dem Betreiber der Website.
