# Luanti im Treffpunkt: Technik

Wie die gemeinsame Welt gebaut, gespeichert und geschützt ist. Die Anleitung für Lehrkräfte steht in [README.md](README.md).

## Aufbau

```
Tab mit dem Treffpunkt                               Tab mit dem Spiel (/luanti/)
  src/luanti/dienst.ts   wer führt, wer spielt mit     public/luanti/spiel.js   laden, prüfen, starten
  src/luanti/welt.ts     welcher Stand gilt      <-->  luanti.wasm              Luanti, Server und Spiel
  Gruppe (verschlüsselt) Kanäle luanti, luanti-welt    BroadcastChannel: Pakete, Dateien der Welt
```

Das Spiel läuft in einem eigenen Tab und kennt weder Gruppe noch Schlüssel. Luantis UDP-Pakete gehen nicht ins Netz, sondern über einen BroadcastChannel an den Treffpunkt, der sie Ende zu Ende verschlüsselt über den Gruppenkanal schickt. Nach draußen gibt es keinen Weg: keine Serverliste, keine ContentDB, kein Proxy, das Programm ist ohne curl gebaut, und die Seite verbietet Verbindungen zu anderen Servern (Content Security Policy).

Mehrere Rechenkerne (`SharedArrayBuffer`) gibt der Browser nur auf Seiten frei, die sich abschotten (COOP und COEP). Das gilt nur für den Ordner `/luanti/`: Das Docker-Image setzt die Kopfzeilen dort selbst (`werkzeuge/docker/nginx.conf`), auf GitHub Pages übernimmt es ein kleiner Service Worker, der ebenfalls nur für diesen Ordner gilt (`public/luanti/sw.js`). Pyodide, Lernmodell und eingebettete Seiten merken davon nichts.

Geladen wird erst nach dem Klick, geprüft wird gegen die Prüfsummen in `bau/liste.json`, danach liegt das Programm im Cache des Browsers.

## Ein gültiger Stand, nie zwei

### Das Problem

Die Welt gehört allen, aber niemand ist immer da. Browser stürzen ab, Laptops gehen zu, das Netz teilt sich, Uhren gehen falsch, alte Stände tauchen wieder auf. Trotzdem darf es nie zwei Fassungen geben, die beide als richtig gelten, und nie eine Mischung aus zweien.

### Die Lösung

1. **Eine Marke beim Server.** Zu jeder Welt gehört ein kleiner versiegelter Zettel mit fortlaufender Nummer. Darin steht, wer die Welt führt und welcher Stand gilt. Der Server kann ihn nicht lesen. Er ersetzt ihn nur, wenn jemand die jetzige Nummer nennt („vergleichen und setzen“). Wollen zwei zugleich, gewinnt genau einer.
2. **Unveränderliche Teile bei den Mitgliedern.** Der Stand wird in Stücke zu 32 kB zerlegt, gepackt und mit dem Gruppenschlüssel verschlossen. Jedes Teil heißt nach der Prüfsumme seines Inhalts, ein Verzeichnis nennt alle Teile eines Stands. Teile verschiedener Stände lassen sich so nicht verwechseln, und nur Geändertes wandert.
3. **Erst aufheben, dann gelten.** Wer führt, legt alle Teile dauerhaft ab, wartet, bis ein zweites Gerät dasselbe bestätigt, und setzt erst dann die Marke. Bricht es irgendwo ab, gilt der vorige Stand, und der ist vollständig.
4. **Lieber warten als raten.** Fehlt ein Teil des gültigen Stands bei allen, die da sind, startet die Welt nicht. Sie sagt, warum, und wartet. Widerspruchsfreiheit geht vor Verfügbarkeit.

| Was passiert | Was gilt |
|---|---|
| Browser stürzt beim Sichern ab | Der vorige Stand, bis die Marke gesetzt ist, danach der neue. Nie etwas dazwischen. |
| Netz teilt sich | Weiterspielen kann nur die Seite, die den Server erreicht. Wer ihn 14 Sekunden nicht erreicht, hört auf; andere dürfen erst nach 20 Sekunden übernehmen. |
| Laptop war zu und wacht wieder auf | Seine Nummer ist überholt, der Server weist ihn ab, Mitspielende nehmen seine Pakete nicht mehr an. |
| Zwei wollen führen | Der Server nimmt die Marke von genau einem an. Der andere spielt bei ihm mit. |
| Ein alter Stand kommt zurück | Er hat eine kleinere Nummer. Jeder Browser merkt sich die höchste, die er gesehen hat. |
| Uhren gehen falsch | Egal. Gezählt wird mit Nummern. Zeiten bestimmen nur, wie schnell jemand übernehmen darf, nie, was gilt. |
| Zu wenige online | Allein bleibt der neue Stand ein Entwurf im eigenen Browser. Er gilt nur, wenn die Marke noch dieselbe Nummer hat. Die Leitung darf allein sichern. |
| Der Server nennt einen alten Stand oder hat alles vergessen | Jeder Browser kennt seine letzte Nummer und nimmt keine kleinere an. Die Welt hält an, und die Leitung entscheidet, welcher Stand gilt. |
| Der Server zeigt zwei Hälften der Gruppe verschiedene Fortsetzungen | Jede Marke nennt die Prüfsumme der vorigen. Wer Marken verpasst hat, kann das nicht selbst nachrechnen. Darum nennen sich die Mitglieder ihre Marken gegenseitig, verschlüsselt über die Gruppe. Gibt es zu einer Nummer zwei, hält die Welt an, sobald sich jemand aus beiden Hälften begegnet. |
| Jemand verändert sein Programm | Er kann nur führen, wenn gerade niemand führt, und nur, was jedes Mitglied beim Führen kann: die Welt umbauen. Die Leitung kann zurück zu einem früheren Stand. Mit „Die Welt läuft nur bei dir“ geht auch das nicht. |
| Die Leitung schaltet aus | Die Regel ist unterschrieben, jeder Browser setzt sie selbst durch. Danach verschließt die Leitung die Marke: Was jemand trotzdem schreibt, erkennen alle als ungültig. |

Geprüft wird das in `tests/luanti-welt.test.ts`, ohne das Spiel: Abstürze nach jedem Schritt, Teilungen, verlorene Antworten, mehrere, die führen wollen, dazu zufällige Abläufe, die sich an einer Zahl wiederholen lassen (`LAEUFE=500 npx vitest run tests/luanti-welt.test.ts`).

### Was sonst möglich gewesen wäre

- **Gemeinsame Datenbank der Gruppe** (`gruppe/datenbank.ts`): Dort gilt das Neuere nach Uhrzeit. Für Zettel an der Pinnwand reicht das, für eine Welt aus vielen Dateien gäbe es Mischungen.
- **Zusammenführen ohne Führung** (CRDT): Luantis Welt ist eine Datenbank mit Spielregeln. Zwei Fassungen lassen sich nicht sinnvoll mischen: Ein Gegenstand läge doppelt im Rucksack.
- **Abstimmung unter den Browsern** (Raft, Paxos): braucht immer eine Mehrheit. In einer Klasse sind mal drei, mal dreißig da, und am Nachmittag vielleicht zwei. Einen Server gibt es ohnehin, und zum Zählen braucht er nichts zu lesen.
- **Führung nur mit Zeitlimit**: Ein eingefrorener Tab glaubt nach dem Aufwachen, noch zu führen. Deshalb entscheidet die Nummer, nicht die Zeit.

## Grenzen

| | |
|---|---|
| Welt | 512 × 512 × 512 Blöcke, höchstens 64 MB. Danach wird nichts Neues mehr gesichert, das Spiel sagt es. |
| Aufbewahrt | bei der Leitung, bei der Person, die führt, und bei bis zu sechs weiteren, die gerade da sind. Je Browser höchstens rund 9000 Teile, dazu 16 frühere Stände, soweit Platz ist, und sechs von der Leitung aufgehobene |
| Kanal `luanti` | 80 Pakete je Sekunde und Person, zu je höchstens 120 000 Zeichen, zusammen 2 Millionen Zeichen je Sekunde |
| Kanal `luanti-welt` | 60 Pakete je Sekunde. Ist Luanti aus, geht er nur noch zur Leitung, damit der letzte Stand ankommt. |

Gemessen in einer kleinen Probe mit zwei bis drei Personen im selben Rechner:

| | |
|---|---|
| Laden beim ersten Mal | 14,2 MB, mit gepackter Übertragung rund 7 MB |
| Beitreten | rund 0,7 MB über den Treffpunkt |
| Spielen zu zweit | rund 0,15 MB je Minute, mit viel Bewegung mehr |
| Welt nach zehn Minuten | rund 0,3 MB je Browser, mit allen früheren Ständen |
| Führungswechsel nach einem Absturz | rund 25 Sekunden, dann ging es mit dem letzten gesicherten Stand weiter |

Eine ganze Klasse in einer Welt ist noch nicht erprobt.

Beide Kanäle haben eigene Grenzen. Das Spiel nimmt anderen Anwendungen also nichts weg.

**Was sich nicht verhindern lässt**

- Ein bösartiger Server kann die Marke verweigern. Dann spielt niemand.
- Er kann zwei Hälften der Gruppe dauerhaft voneinander trennen und jeder eine eigene Fortsetzung geben. Das fällt erst auf, wenn sich beide wieder begegnen. Kommt jemand nach einer Pause zurück und ist sonst niemand da, geht es trotzdem weiter, der Vergleich wird nachgeholt. Verglichen werden die letzten 2000 Marken, das sind rund 16 Stunden Spielzeit.
- Er sieht, welche zufällige Kennung gerade führt und wann gesichert wird, also wann ungefähr gespielt wird. Den Inhalt sieht er nicht.
- Ein Mitglied mit verändertem Programm kann eine zweite Marke erfinden und die Welt damit anhalten. Die Meldung nennt, von wem sie stammt. Die Leitung kann die Person sperren und den Stand neu bestimmen.

## Sicherheit

- **Kein fremder Programmtext.** Luanti-Mods sind Lua-Programme. Es laufen nur die mitgelieferten. Zum Spielstand gehören nur sieben bekannte Dateinamen, ohne Pfade, mit geprüfter Größe und Form. `world.mt` und die Einstellungen schreibt immer die eigene Seite.
- **Wer führt, kann Mitspielenden nichts unterschieben.** Bilder und Klänge nimmt das Spiel nur, wenn ihre Prüfsumme im mitgelieferten Paket steht. Lua für Mitspielende (CSM) ist aus.
- **Namen** kommen von der Verschlüsselung der Gruppe, nicht aus dem Paket. Das Spiel lässt jeden Namen nur unter der Adresse herein, die der Treffpunkt ihm gegeben hat. Passwörter gibt es deshalb nicht.
- **Leitungsrechte hängen an der Rolle, nicht am Namen.** Wer leitet, steht unterschrieben auf der Karte in der Gruppe (`Gruppe.leitende()`). Der Browser, in dem die Welt läuft, gibt diese Kennungen als `blattwerk_leitung` ans Spiel, Änderungen kommen mit der Ordnung. Mod und Patch fragen nur danach (`bw_leitet`). Umbenennen ändert nichts an den Rechten, und wer sich nur so nennt, bekommt keine.
- **Verwalten kann nur die Lehrkraft.** Was dauerhaft gilt (`src/luanti/ordnung.ts`), liegt mit ihrer Unterschrift in der Datenbank der Gruppe, und jeder Browser prüft sie. Einmalige Aufträge gehen über den verschlüsselten Kanal an den Browser, in dem die Welt läuft. Er nimmt sie nur von `lehrkraft` an. Antworten zählen nur von dort und sind immer bloß Text zum Anzeigen.
- **Sperren und Rauswerfen** setzt auch der Browser der betroffenen Person durch, und wer führt, nimmt ihre Pakete nicht mehr an. Wer sein Programm verändert und gerade selbst die Welt führt, könnte Regeln missachten. Dagegen hilft „Die Welt läuft nur bei dir“ oder der Ausschluss aus der Gruppe.
- **Auszeit** (`src/luanti/auszeit.ts`): Sie liegt mit Unterschrift der Lehrkraft in der Datenbank der Gruppe, zusammen mit der Sperre. Der Browser der Person schickt nur ihre Antworten. Welche Aufgaben kommen, folgt aus der Nummer der Auszeit, also rechnet der Browser der Lehrkraft alles selbst nach und hebt die Sperre auf. Dafür muss sie einmal online sein.
- **Spielstaat** (`mod/staat.lua`): Jede Handlung wird in der Welt geprüft, nie nur in der Anzeige. Bei Wahlen wird gespeichert, wer gewählt hat und wie viele Stimmen es gibt, nie die Verbindung. Wer die Welt führt und das Programm verändert, könnte sie beobachten.
- In das Spiel kommen Aufträge über eine eigene Funktion des Programms (`bw_auftrag`), nie über den Chat. Eigenen Lua-Text ausführen, wie es Verwaltungen für öffentliche Server können, geht absichtlich nicht.
- **Der Chat läuft nie über die Welt.** Das Programm gibt Getipptes an die eigene Seite (`bw_gesprochen`), der Tab mit dem Treffpunkt unterschreibt es und verschickt es wie jede Nachricht. Angezeigt wird, was dort mit gültiger Unterschrift ankommt (`bw_zeige_chat`). Wer die Welt führt, kann also niemandem Worte in den Mund legen. „Stumm“ steht unterschrieben in den Regeln der Gruppe, und jeder Browser verwirft, was trotzdem kommt.
- `/ban`, `/grant`, `/revoke`, `/msg` und `/me` gibt es nicht: Adressen wechseln hier, Rechte stehen in der Ordnung, und am Chat der Gruppe soll nichts vorbeigehen.
- Wer die Welt führt, sieht technisch alles in ihr. Geheimes gehört nicht hinein.

## Gewöhnlicher Luanti-Server

Bedienung: [SERVER.md](SERVER.md). Hier führt niemand aus der Gruppe. Die Pakete gehen aus dem Spielfenster über den Tab mit dem Treffpunkt an den Treffpunkt, der sie prüft und per UDP weiterreicht. **Pakettabelle, Grenzen und was offen bleibt** stehen beim Treffpunkt: [LUANTI.md](https://github.com/tna76874/blattwerk-treffpunkt/blob/main/docs/LUANTI.md).

| Eintrag in `luanti` | wer ihn liest | Inhalt |
|---|---|---|
| `lehrkraft/fern` | alle | Treffpunkt, Kennung und Name des Luanti-Servers, eingeschaltet, offene Registrierung. Nie eine Adresse |
| `lehrkraft/konten-…` | nur die Leitung | die eingefügte Liste |
| `lehrkraft/konto-…/NAME` | Leitung und diese Person | ihr Benutzername und Passwort |
| `NAME/konto-…` | nur diese Person | selbst Eingetipptes. Es gilt, was neuer ist |

- `src/luanti/fern.ts` liest Listen, schlägt Zuordnungen vor, erfindet Konten (`crypto.getRandomValues`, 28 Zeichen, rund 160 Bit) und hält die Sitzung. `fernseite.ts` ist die Oberfläche der Leitung.
- Der Browser der Leitung schickt dem Treffpunkt bei jeder Änderung den ganzen Stand mit Unterschrift der Gruppe: Server, wer draußen bleibt, welcher Benutzername zu welcher zufälligen Kennung gehört.
- **Fremde Medien:** Mit `bw_fremd` nimmt das Programm Bilder, Klänge und Modelle an, deren Prüfsumme zur Ankündigung des Servers passt. Der Schalter kommt nur beim Start als Rolle `fern` und lässt sich danach nicht ändern. In der Welt der Gruppe gilt weiter nur das mitgelieferte Paket. Sie kommen über UDP, einen Medienserver kann das Programm nicht fragen, es ist ohne curl gebaut. Aufgehoben werden sie im Cache `blattwerk-luanti-fern`, getrennt je Luanti-Server, höchstens 200 MB.
- **Aus in dieser Rolle:** Lua im Browser, Passwort ändern (Knopf und Weg), Adressen öffnen, Text aus dem Chat des Servers, außer Antworten auf Befehle bei der Leitung. Der Chat der Gruppe kommt wie sonst über `bw_zeige_chat`.
- Das Passwort liegt im Spielfenster kurz in einer Datei im Arbeitsspeicher (`--password-file`), nie in der Adresse oder in Einstellungen.

## Bauroboter

Der Editor (`luanti/editor.html`, `src/luanti/editor.ts`) ist die Umgebung der Programmierseite in einem Rahmen im Spielfenster. So landen seine Tasten nicht im Spiel. Das Programm läuft dort und nirgends sonst: In die Welt gehen nur einzelne Schritte, je ein Zeichen (`src/luanti/bauwelt.ts`).

- Der Weg: Editor, Spielfenster, Treffpunkt-Tab, verschlüsselt zum Browser, in dem die Welt läuft, dort `roboter.lua`. Den Namen setzt der Treffpunkt aus der Verschlüsselung, nie der Editor.
- Der Editor rechnet mit, damit Bedingungen sofort antworten und Fehler bei der richtigen Zeile stehen. Es entscheidet aber immer die Welt: Sie prüft Platz, Rechte und Pause bei jedem Schritt noch einmal. Wer an seinem Editor dreht, kann also nicht mehr als mit den Knöpfen.
- `schlange.ts` bündelt die Schritte und schickt immer nur ein Paket zur Zeit.

## Handy und Tablet

- Die Knöpfe zeichnet Luanti selbst. Ihre Lage steht in `spiel.js` (`KNOEPFE`), damit sie nicht auf der Blockleiste liegen.
- **Größe:** Luanti misst Knöpfe, Blockleiste und Schrift an `devicePixelRatio`. Unser Bild ist gröber (`dichte()`), damit einfache Handys mitkommen. `display_density_factor` rechnet das um. Setzt man dort `dichte()` selbst ein, wird alles bis zu dreimal so groß wie gewollt.
- **Berührungen** nimmt `CIrrDeviceSDL.cpp` selbst entgegen, nicht SDL. SDL fragt bei jeder Berührung im Hauptfenster nach der Größe der Fläche und verarbeitet beim Warten schon das nächste Ereignis. So könnte das letzte „Bewegen“ nach dem „Loslassen“ ankommen, und die Figur liefe weiter.
- **Tippen:** Im Spiel gibt es keine Bildschirmtastatur. Luanti meldet über `bw_tippen`, wo das Textfeld liegt. Tippt jemand darauf, erscheint oben eine Schreibzeile, deren Änderungen als Tasten ins Spiel gehen.
- **Wer führt:** Handys und Tablets übernehmen die Welt nie von selbst (`mobil` in `dienst.ts`). Ohne Computer gibt es den Knopf „Trotzdem hier starten“.

## Bauen

Fertige Programme liegen nicht im Repo. `werkzeuge/luanti/bauen.sh ARBEITSORDNER public/luanti/bau` holt die Quellen in festen Fassungen und baut sie. Das dauert je nach Rechner 20 Minuten bis zwei Stunden und braucht rund 6 GB Platz. In der Pipeline macht das ein eigener Schritt, und nur, wenn sich `werkzeuge/luanti/` geändert hat. Fehlen die Dateien, sagt der Reiter „Luanti“ das, der Rest der Website geht.

| Datei | wozu |
|---|---|
| `bauen.sh` | Quellen holen, Bibliotheken und Luanti bauen |
| `luanti.patch` | Änderungen an Luanti: Spielstand auf Zuruf, Namen, Aufträge der Lehrkraft, Medien nur aus dem Paket (außer auf einem gewöhnlichen Luanti-Server), Lage des Textfelds für die Bildschirmtastatur, Berührungen in richtiger Reihenfolge |
| `bruecke.js` | ersetzt den Netzteil: UDP über BroadcastChannel |
| `mod/` | `init.lua`: Regeln und Verwaltung, `aussehen.lua`: Figuren, Fenster, Himmel, `welten.lua`: Themenwelten, `staat.lua`: Regeln des Spielstaats (geprüft mit `staat_test.py`), `rathaus.lua`: seine Fenster, `budget.lua`: die Kasse im „Dorf mit Zukunft“ (Budget, Flächenzähler und Wald geprüft mit `welten_test.py`), `roboter.lua`: der Bauroboter (geprüft mit `roboter_test.py`) |
| `aussehen/` | Bilder und Schrift im Stil von Blattwerk. `gestalt.py` zeichnet sie neu, die Ergebnisse liegen im Repo. |
| `packen.sh` | stellt Spiel, Schriften und Lizenzen zusammen, schreibt `liste.json` |

## Herkunft und Lizenzen

Für diese Teile gelten ihre eigenen Lizenzen, nicht die von Blattwerk. Die Website zeigt sie unter `/luanti/lizenzen.html`, die vollständigen Texte liegen daneben.

| Teil | Fassung | Lizenz |
|---|---|---|
| [Luanti](https://github.com/luanti-org/luanti), Browserfassung [paradust7/luanti](https://github.com/paradust7/luanti) | 5.18.0, `27e23e4` | LGPL 2.1 oder neuer, Bilder CC BY-SA 3.0 und 4.0, einzelne CC BY 4.0 und Apache 2.0 |
| [luanti-wasm](https://github.com/paradust7/luanti-wasm) (Bauanleitung) | `9d33f63` | MIT |
| [webshims](https://github.com/paradust7/webshims) | `10e51e9` | MIT |
| [Minetest Game](https://github.com/luanti-org/minetest_game) ohne `tnt` | `2617ea9` | LGPL 2.1 oder neuer und MIT, Medien CC BY-SA 3.0 und 4.0, CC BY 3.0, CC0, je Mod mit Urheber angegeben |
| [Emscripten](https://emscripten.org) und Bibliotheken | 7.0.1 | MIT und andere freie Lizenzen, siehe `bau/lizenzen/bibliotheken.txt` |
| Schriften Arimo und Cousine | aus Luanti | Apache 2.0 |

Nichts davon verbietet kommerzielle Nutzung oder Bearbeitung. Der Patch steht wie Luanti unter LGPL 2.1 oder neuer, die Mod und die Brücke unter MIT.
