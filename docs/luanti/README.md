# Luanti im Treffpunkt

[Luanti](https://www.luanti.org) (früher Minetest) ist ein freies Spiel, in dem man in einer Welt aus Blöcken baut. Eine Gruppe kann darin zusammen bauen, ohne Installation, ohne Konto und ohne eigenen Spielserver. Die Welt läuft im Browser einer Person, alle anderen spielen dort mit. Gespeichert ist sie verschlüsselt bei mehreren Mitgliedern.

![Eine Stadt aus Blöcken mit Marktständen, Rathaus und vielen Spielfiguren, für das Foto gestellt](../bilder/luanti-welt.webp)

## In drei Schritten

- **Aus, bis du es einschaltest.** Unter **Regeln** steht der Schalter „Luanti“. Auch in Gruppen, die es schon länger gibt, ist er aus.
- Danach erscheint der Reiter **Luanti**. Dort legst du die Welt an: eine freie Welt oder eine von 16 [Themenwelten](WELTEN.md) für den Unterricht, und ob sie bei allen laufen darf oder nur bei dir.
- Die Klasse klickt auf **Mitspielen**. Der Name im Spiel ist der Name in der Gruppe. Du änderst ihn unter **Klasse** mit „Name ändern“, er steht dann sofort überall anders, auch über der Figur.
- **Ausschalten geht jederzeit** und wirkt sofort: Laufende Spiele enden, der Stand wird vorher noch gesichert. „Pause“ hält das Spiel genauso an.
- Du kannst Stände aufheben, zu ihnen zurückkehren, die Welt als Datei speichern und laden oder löschen.

Schaltest du aus, während du selbst nicht verbunden bist, erfahren es die anderen erst, wenn dein Browser wieder verbunden ist. Bist du offline, gilt, was du zuletzt eingestellt hast.

Statt der eigenen Welt kann die Gruppe auch [auf einem richtigen Luanti-Server](SERVER.md) spielen, wenn der Treffpunkt einen freigibt. Dort lassen sich [Spielzeiten und Lernpausen](SERVER.md#spielzeiten) einstellen. Einen fertigen Schulserver mit Werkzeugen für den Unterricht gibt es [zum Mitstarten](../DOCKER.md#mit-eigenem-luanti-server).

## Ein Chat für beides

Im Spiel und im Treffpunkt läuft **derselbe Chat**. Wer im Spiel mit T schreibt, schreibt an die Gruppe. Wer gerade nicht spielt, liest es im Reiter **Chat** und kann antworten, die Antwort steht dann auch im Spiel.

- Beim Hineingehen erscheinen die letzten Nachrichten der vergangenen Viertelstunde.
- „Nur an dich“ sieht im Spiel auch nur die gemeinte Person. Geschrieben wird so etwas im Treffpunkt.
- Es gibt einen Schalter: „Chat“ unter **Regeln** und bei „Welt verwalten“ ist derselbe. Aus heißt überall aus.
- **Stumm** gilt ebenfalls an beiden Stellen. An dich kann die Person weiter schreiben.
- Hältst du alle an, kann im Spiel niemand außer dir schreiben.

## Welt verwalten

![Im Spiel öffnet „Verwalten“ eine Tafel mit Schaltern für alle und einer Liste der Personen](../bilder/luanti-verwalten.webp)

Im Reiter **Luanti** steht „Welt verwalten“. Es geht auch, wenn du nicht mitspielst. Im Spiel öffnet der Knopf **Verwalten** oder die Taste F10 dasselbe.

Von außen sieht es genauso aus:

![Dieselbe Verwaltung im Reiter Luanti des Treffpunkts: ada heißt für alle „Adlerauge“ und spielt mit, ben ist nicht in der Welt](../bilder/luanti-reiter.webp)

| Wofür | Was du tun kannst |
|---|---|
| Alle | anhalten („Schau bitte zu deiner Lehrkraft“), Bauen, Fliegen, Chat, Wasser und Lava erlauben oder verbieten, im Abenteuer auch Kämpfen, Nachricht auf jeden Bildschirm, alle zu dir, zum Startpunkt oder an einen gemerkten Ort bringen, heilen, alles aus den letzten Minuten zurücknehmen |
| Tageszeit | Morgen, Mittag, Abend, Nacht oder eine genaue Uhrzeit, Uhr anhalten oder laufen lassen, Länge eines Tages |
| Einzelne | Auszeit mit Übungen geben, holen, hingehen, zu einer anderen Person oder an einen Ort bringen, anhalten, Nachricht auf den Bildschirm, fliegen lassen, Rucksack ansehen, stumm schalten, Bauen verbieten, rauswerfen, sperren, Gegenstände geben, Rucksack leeren, heilen |
| Kaputtgemachtes | bei der Person unter „Mehr“ alles aus den letzten 5 bis 90 Minuten zurücknehmen; was andere dort inzwischen gebaut haben, bleibt |
| Du selbst | unsichtbar zuschauen |
| Welt | Startpunkt, gemerkte Orte, Weltgrenze, Begrüßung, Schutzgebiete und Grundstücke für Teams, herumliegende Gegenstände entfernen |
| Nachsehen | wer wann wo was gebaut oder abgebaut hat, auch rund um dich; den Chat lesen |
| Befehle | alle sinnvollen Befehle von Luanti, etwa `time 6000` oder `teleport ada 0,30,0` |

**Alle anhalten** ist der schnellste Weg zur Aufmerksamkeit: Niemand kann mehr gehen oder bauen, und alle sehen denselben Satz.

![Auf dem Bildschirm einer Schülerin steht „Pause: Schau bitte zu deiner Lehrkraft.“](../bilder/luanti-pause.webp)

**Grundstücke für Teams:** Stell dich in die Mitte, gib dem Gebiet einen Namen und trage ein, wer dort bauen darf.

![Tageszeit, Startpunkt und ein Schutzgebiet um das Rathaus](../bilder/luanti-gebiete.webp)

- **Was bleibt:** Schalter, Tageslänge, Orte, Weltgrenze, Sperren, stumm, Bauverbot, Schutzgebiete und Startpunkt gelten, bis du sie änderst, auch wenn du nicht da bist. Legst du eine neue Welt an, fallen Gebiete, Startpunkt und Anhalten weg, Sperren bleiben.
- **Was die Welt braucht:** Holen, Geben, Zurücknehmen und Befehle gehen nur, solange die Welt läuft. „Zu mir“, „Hingehen“ und „Hier schützen“ gehen nur, wenn du selbst darin bist.
- **Rauswerfen** beendet das Spiel der Person, sie kann aber wieder hinein. **Gesperrt** gilt, bis du es aufhebst.
- **Zurücknehmen** kennt die letzten 10 000 Änderungen. Texte auf Schildern, Inhalte von Truhen und ausgeschüttetes Wasser gehören nicht dazu. Dafür gibt es die gesicherten Stände.

## Auszeit mit Übungen

Hat jemand Bauten anderer zerstört oder andere beschimpft, gibst du unter dem Namen eine **Auszeit mit Übungen**. Du schreibst den Grund dazu und wählst Themen, Klassenstufe und Umfang. Die Person kommt sofort aus der Welt und sieht im Reiter Luanti, was zu tun ist:

1. aufschreiben, was passiert ist und wie es wieder gut wird,
2. Übungen zum Zusammenleben lösen (Regeln, Eigentum, Streit, Demokratie, Rechte, Netz). Von den letzten Aufgaben müssen 80 Prozent stimmen. Wer rät, kommt damit nicht weiter, denn es zählen immer nur die letzten.

Danach spielt sie von selbst wieder mit, oder du lässt sie hinein. Das stellst du vorher ein, und du kannst die Auszeit jederzeit beenden. Grund, Texte und Ergebnisse sehen nur du und die Person. Dein Browser rechnet alle Antworten selbst nach, auf eine Meldung „fertig“ verlässt er sich nicht. Die Übungen gibt es auch ohne Anlass unter **Üben**, „Zusammenleben“.

## Ein Staat zum Ausprobieren

Die Themenwelt **Unser Staat** hat ein Rathaus. Wer dort einen Schalter anklickt oder den Rucksack öffnet (Taste I), sieht Konto, Laden, Markt, Aufträge, Land, Wahlen, Gesetze, Gericht und Chronik.

![Das Rathaus im Spiel: links die Bereiche, rechts Konto, Kasse, Ämter und Grundrechte](../bilder/luanti-rathaus.webp)

| Was | Wie es funktioniert |
|---|---|
| Geld | Alle beginnen mit gleich vielen Talern, zahlen einander, handeln und nehmen Aufträge an. Ein Teil jeder Zahlung geht als Steuer in die Kasse. Echtes Geld kommt nirgends vor. |
| Geld von dir | Du kannst Taler ausschütten oder einziehen: bei allen, einer Person oder der Staatskasse, als festen Betrag oder in Prozent vom Kontostand. Auf Wunsch kommt das Geld aus der Kasse oder fließt dorthin. |
| Wahlen | Kandidieren, geheim wählen, Stichwahl, bei erneutem Gleichstand das Los. Gespeichert wird nur, wer gewählt hat, nie wen. |
| Ämter | Der Rat beschließt, die Regierung führt aus und bezahlt Aufträge, das Gericht urteilt. Niemand urteilt in eigener Sache. |
| Gesetze | Steuer, Grundbetrag, Gehälter und Landpreis lassen sich ändern, dazu kommen eigene Gesetze als Text. Mit genug Unterschriften stimmen alle ab. |
| Gericht | Hört erst beide Seiten, begründet dann. Es kann zahlen lassen, aber niemanden ausschließen. |
| Staatsform | Du stellst um: Demokratie, Losverfahren, direkte Demokratie, Alleinherrschaft. Fünf Grundrechte gelten immer. |

Unter „Staat“ in der Verwaltung kannst du eine Wahl ansetzen oder abbrechen, Ämter neu besetzen, Geld ausgleichen oder neu beginnen. Eingeschaltet lässt sich der Staat auch in jeder anderen Welt, ein Rathaus steht dort aber nicht, es geht dann über den Rucksack.

## Der Bauroboter

In der Welt „Bauroboter“ steht auf jedem Bauplatz ein Roboter, den das Team programmiert. Ein Klick mit der rechten Maustaste auf die Figur, der Knopf „Roboter“ oder die Taste F9 öffnet den Editor neben der Welt. Das Spiel läuft links weiter, Esc schließt den Editor wieder.

![Links baut der Roboter eine gelbe Wand mit drei Fenstern, rechts steht das Programm als Struktogramm](../bilder/luanti-roboter-editor.webp)

- **Blöcke, Python oder Struktogramm:** Es ist derselbe Editor wie auf der Programmierseite. Alle drei Ansichten zeigen dasselbe Programm.
- **Start, Schritt, Zurück:** Der Roboter beginnt immer an derselben Ecke seines Platzes und baut mit, während das Programm läuft. „Zurück“ stellt ihn an den Anfang, Gebautes bleibt stehen. „Platz leeren“ räumt ab.
- **Befehle:** `vor()`, `zurueck()`, `hoch()`, `runter()`, `links()`, `rechts()`, `setze('rot')`, `entferne()`, dazu die Fragen `vorne_frei()` und `block_unten()`. Gesetzt wird immer unter dem Roboter. Es gibt 15 Blöcke, zum Beispiel rot, glas und licht.
- **Ein Programm je Team:** Alle im Team sehen dieselbe Fassung. Laufen lassen kann ihn immer nur eine Person zur Zeit. Schreiben zwei gleichzeitig, gilt, was zuletzt geändert wurde.
- **Grenzen:** Der Roboter verlässt seinen Platz nie und kommt höchstens 20 Schichten hoch. Nach 4000 Schritten ist Schluss, falls eine Wiederholung nicht aufhört.
- **Du als Lehrkraft** kannst jeden Roboter öffnen und weiter von Hand bauen. „Anhalten“ hält auch die Roboter an, und zurücknehmen lässt sich ihr Bauen wie jedes andere.

## Was höchstens verloren geht

Der Stand wird etwa alle 30 Sekunden gesichert. Stürzt der Browser ab, in dem die Welt läuft, fehlt das seitdem Gebaute, also meist unter einer Minute. Spielt jemand ganz allein und ist sonst niemand online, liegt der neue Stand nur in diesem Browser. Er gilt, solange inzwischen niemand anderes weiterspielt.

Leeren alle ihre Browser, ist die Welt weg. Hebe deshalb ab und zu eine Datei auf.

## Was das Gerät können muss

- **Computer:** Chrome oder Edge ab Version 137 oder Firefox ab 153, dazu 4 GB Arbeitsspeicher, besser 8.
- **Handy und Tablet mit Android:** Chrome ab 137, Firefox ab 153 oder Samsung Internet ab 30.
- **iPad und iPhone:** ab iPadOS 27 und iOS 27. Älteren fehlt eine Technik (JSPI), die das Spiel braucht.

Fehlt etwas, sagt die Seite es, statt abzustürzen. Lass die Welt auf dem stärksten Computer laufen: Wer dort zuerst hineingeht, führt sie.

## Mit Handy oder Tablet spielen

![Dorf mit Zukunft auf einem Handy im Querformat: Das Budgetfenster füllt den Bildschirm, Team Rot hat noch 850 von 1000 Talern](../bilder/luanti-handy.webp)

Am besten geht es quer und im Vollbild.

| Finger | Wirkung |
|---|---|
| linker Daumen | gehen, der Steuerkreis erscheint unter dem Daumen |
| wischen | umschauen |
| kurz tippen | Block setzen, Truhe oder Schild öffnen |
| gedrückt halten | abbauen |
| Pfeil hoch, Pfeil runter | springen, beim Fliegen steigen und sinken |

- **Schreiben:** „Chat“ oben in der Leiste schreibt an die Gruppe. Tippt man im Spiel ein Textfeld an, erscheint oben eine Zeile für die Bildschirmtastatur.
- **Roboter und Verwalten** sind dieselben Knöpfe wie am Computer. Auf kleinen Bildschirmen füllt der Editor das ganze Fenster.
- **Die Welt führt immer ein Computer.** Ein Handy wartet, bis jemand am Computer hineingeht, denn geht sein Bildschirm aus, stünden sonst alle. Sind nur Tablets da, startet „Trotzdem hier starten“ die Welt auf einem davon.
- **Den Tab mit dem Treffpunkt offen lassen:** Über ihn läuft die Verbindung.

## Mehr

- [Auf einem richtigen Luanti-Server spielen](SERVER.md)
- [Galerie: die 16 Themenwelten](WELTEN.md)
- [Technik, Sicherheit, Lizenzen und Bauen](TECHNIK.md)
