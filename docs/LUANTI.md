# Luanti im Treffpunkt

[Luanti](https://www.luanti.org) (früher Minetest) ist ein freies Spiel, in dem man in einer Welt aus Blöcken baut. Eine Gruppe kann darin zusammen bauen, ohne Installation, ohne Konto und ohne eigenen Spielserver. Die Welt läuft im Browser einer Person, alle anderen spielen dort mit. Gespeichert ist sie verschlüsselt bei mehreren Mitgliedern.

## Für Lehrkräfte

- **Aus, bis du es einschaltest.** Unter **Regeln** steht der Schalter „Luanti“. Auch in Gruppen, die es schon länger gibt, ist er aus.
- Danach erscheint der Reiter **Luanti**. Dort legst du die Welt an: Bauen oder Abenteuer, Hügel oder flache Wiese, mit oder ohne Chat, und ob sie bei allen laufen darf oder nur bei dir.
- Die Klasse klickt auf **Mitspielen**. Der Name im Spiel ist der Name in der Gruppe.
- **Ausschalten geht jederzeit** und wirkt sofort: Laufende Spiele enden, der Stand wird vorher noch gesichert. „Pause“ hält das Spiel genauso an.
- Du kannst Stände aufheben, zu ihnen zurückkehren, die Welt als Datei speichern und laden oder löschen.

Schaltest du aus, während du selbst nicht verbunden bist, erfahren es die anderen erst, wenn dein Browser wieder verbunden ist. Bist du offline, gilt, was du zuletzt eingestellt hast.

### Welt verwalten

Im Reiter **Luanti** steht „Welt verwalten“. Es geht auch, wenn du nicht mitspielst. Im Spiel öffnet der Knopf **Verwalten** oder die Taste F10 dasselbe.

| Wofür | Was du tun kannst |
|---|---|
| Alle | anhalten („Schau bitte zu deiner Lehrkraft“), Bauen, Fliegen und Chat erlauben oder verbieten, Nachricht auf jeden Bildschirm, alle zu dir oder zum Startpunkt holen, heilen |
| Einzelne | holen, hingehen, stumm schalten, Bauen verbieten, rauswerfen, sperren, Gegenstände geben, Rucksack leeren, heilen |
| Kaputtgemachtes | bei der Person unter „Mehr“ alles aus den letzten 5 bis 90 Minuten zurücknehmen; was andere dort inzwischen gebaut haben, bleibt |
| Welt | Tageszeit, Startpunkt, Begrüßung, Schutzgebiete und Grundstücke für Teams, herumliegende Gegenstände entfernen |
| Nachsehen | wer wann wo was gebaut oder abgebaut hat, auch rund um dich; Chat mitlesen |
| Befehle | alle sinnvollen Befehle von Luanti, etwa `time 6000` oder `teleport ada 0,30,0` |

- **Was bleibt:** Schalter, Sperren, stumm, Bauverbot, Schutzgebiete und Startpunkt gelten, bis du sie änderst, auch wenn du nicht da bist. Legst du eine neue Welt an, fallen Gebiete, Startpunkt und Anhalten weg, Sperren bleiben.
- **Was die Welt braucht:** Holen, Geben, Zurücknehmen und Befehle gehen nur, solange die Welt läuft. „Zu mir“, „Hingehen“ und „Hier schützen“ gehen nur, wenn du selbst darin bist.
- **Rauswerfen** beendet das Spiel der Person, sie kann aber wieder hinein. **Gesperrt** gilt, bis du es aufhebst.
- **Zurücknehmen** kennt die letzten 10 000 Änderungen. Texte auf Schildern, Inhalte von Truhen und ausgeschüttetes Wasser gehören nicht dazu. Dafür gibt es die gesicherten Stände.

### Was höchstens verloren geht

Der Stand wird etwa alle 30 Sekunden gesichert. Stürzt der Browser ab, in dem die Welt läuft, fehlt das seitdem Gebaute, also meist unter einer Minute. Spielt jemand ganz allein und ist sonst niemand online, liegt der neue Stand nur in diesem Browser. Er gilt, solange inzwischen niemand anderes weiterspielt.

Leeren alle ihre Browser, ist die Welt weg. Hebe deshalb ab und zu eine Datei auf.

### Was das Gerät können muss

Ein Computer mit Tastatur und Maus oder Touchpad, ein aktueller Chrome oder Edge, 4 GB Arbeitsspeicher, besser 8. Firefox und Safari fehlt eine Technik (JSPI), Tablets und Handys gehen nicht. Fehlt etwas, sagt die Seite es, statt abzustürzen. Lass die Welt auf dem stärksten Gerät laufen: Wer zuerst hineingeht, führt sie.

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
- **Verwalten kann nur die Lehrkraft.** Was dauerhaft gilt (`src/luanti/ordnung.ts`), liegt mit ihrer Unterschrift in der Datenbank der Gruppe, und jeder Browser prüft sie. Einmalige Aufträge gehen über den verschlüsselten Kanal an den Browser, in dem die Welt läuft. Er nimmt sie nur von `lehrkraft` an. Antworten zählen nur von dort und sind immer bloß Text zum Anzeigen.
- **Sperren und Rauswerfen** setzt auch der Browser der betroffenen Person durch, und wer führt, nimmt ihre Pakete nicht mehr an. Wer sein Programm verändert und gerade selbst die Welt führt, könnte Regeln missachten. Dagegen hilft „Die Welt läuft nur bei dir“ oder der Ausschluss aus der Gruppe.
- In das Spiel kommen Aufträge über eine eigene Funktion des Programms (`bw_auftrag`), nie über den Chat. Eigenen Lua-Text ausführen, wie es Verwaltungen für öffentliche Server können, geht absichtlich nicht.
- `/ban`, `/grant`, `/revoke`, `/msg` und `/me` gibt es nicht: Adressen wechseln hier, Rechte stehen in der Ordnung, und der ausgeschaltete Chat soll keine Lücke haben.
- Wer die Welt führt, sieht technisch alles in ihr. Geheimes gehört nicht hinein.

## Bauen

Fertige Programme liegen nicht im Repo. `werkzeuge/luanti/bauen.sh ARBEITSORDNER public/luanti/bau` holt die Quellen in festen Fassungen und baut sie. Das dauert je nach Rechner 20 Minuten bis zwei Stunden und braucht rund 6 GB Platz. In der Pipeline macht das ein eigener Schritt, und nur, wenn sich `werkzeuge/luanti/` geändert hat. Fehlen die Dateien, sagt der Reiter „Luanti“ das, der Rest der Website geht.

| Datei | wozu |
|---|---|
| `bauen.sh` | Quellen holen, Bibliotheken und Luanti bauen |
| `luanti.patch` | Änderungen an Luanti: Spielstand auf Zuruf, Namen, Aufträge der Lehrkraft, Medien nur aus dem Paket |
| `bruecke.js` | ersetzt den Netzteil: UDP über BroadcastChannel |
| `mod/` | Regeln und Verwaltung im Spiel |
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
