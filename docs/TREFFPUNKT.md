# Treffpunkt

Eine Gruppe ist eine verteilte Datenbank: Jeder Browser hält alles verschlüsselt und gleicht sich mit den anderen ab. Ein Server bringt die Browser nur zusammen und kann nichts lesen. Ob er auf dem Rechner der Lehrkraft im Schulnetz oder im Internet läuft, macht keinen Unterschied, es ist dasselbe Programm: [blattwerk-treffpunkt](https://github.com/tna76874/blattwerk-treffpunkt). Verschlüsselung, Grenzen und Protokoll stehen dort in [TECHNIK.md](https://github.com/tna76874/blattwerk-treffpunkt/blob/main/docs/TECHNIK.md).

## Ablauf

1. **Treffpunkt → Treffpunkt aufmachen**: „Auf diesem Computer“ (Programm laden, Server starten) oder „Im Internet“ (beim Server anmelden).
2. Gruppe anlegen, unter **Klasse** die Klassenliste laden. Jede Person bekommt einen eigenen Link als QR-Zettel, Tabelle oder zum Kopieren. Er gilt auch, wenn die Lehrkraft nicht da ist, solange der Server läuft.
3. Ohne Zettel geht es mit **Adresse und PIN**, aber nur, solange die Lehrkraft die Seite offen hat. Die Person bekommt dabei ihren eigenen Schlüssel und kommt später ohne PIN wieder herein. Einen Code für alle gibt es nicht.
4. „Prüfen“ klärt, wer an einem Gerät sitzt. Wer mit PIN kommt, hat seinen Namen selbst eingegeben.
5. Unter **Regeln** den **Leitungsschlüssel** sichern. Ohne ihn lässt sich die Gruppe nach dem Verlust des Browsers nicht mehr leiten.
6. Unter **Server** lässt sich ein zweiter eintragen, zum Beispiel einer im Internet für zu Hause.

Die Leitung ist selbst Mitglied, als `lehrkraft`. Mit „Selbst mitmachen“ kommt sie an alles, was die Klasse sieht.

## Was die Leitung sieht

| sichtbar | nicht sichtbar |
|---|---|
| Name, ob jemand da ist, welche Seite offen ist | Inhalt von Nachrichten zwischen anderen |
| Nachrichten an alle und an sie selbst | Übungen, Programme, Notizbuch, Dateien |
| Punkte in gemeinsamen Runden | |

Das gilt für die Oberfläche. Die Leitung hat alle Schlüssel ausgegeben und könnte technisch alles lesen.

## Zusammen üben

**Live-Runde** (alle zugleich), **Battle** (über Tage) und **Duell** (zwei Personen). Alle bekommen dieselben Aufgaben: Verteilt wird nur eine Zufallszahl, die Aufgaben entstehen daraus in jedem Browser. Ob eine Antwort stimmt, prüft der Browser der Person. Wer programmieren kann, kann also schummeln. Für Noten sind Runden nicht gedacht.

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

## Technik

- `src/treff/adresse.ts`: wo ein Server steht. `leitung.ts`: Verbindung, WebRTC im selben Netz oder WebSocket ins Internet.
- `src/treff/gruppe/`: `gruppe.ts` (Abgleich über alle Server, Regeln, Leitung), `datenbank.ts` (Fächer der Anwendungen), `schluessel.ts` (Schlüssel, Einladungen, versiegelte Einträge), `einwahl.ts` (PIN), `lager.ts` (IndexedDB), `funk.ts` (Protokoll des Servers), `aufraeumen.ts` (löscht beim Start, was inzwischen gelöscht wurde).
- `src/treff/treff.ts`: der eigene Platz für die Oberfläche. Solange man in einer Gruppe ist, liegt der Arbeitsstand unverschlüsselt nur im `sessionStorage` dieses Tabs.
- `src/treff/seite.ts`, `leiten.ts`, `verwaltung.ts`: Seiten für Klasse und Leitung, Zugang zum Server.
- `src/treff/runde.ts`: Aufgaben und Punkte. `src/netz/`: Chat, E-Mail, Spiel, Webserver, Befehle, Python-Modul.

Wer den Quelltext der Website verändert, kann Schlüssel abfangen. Die Verschlüsselung schützt vor dem Server und seinem Betreiber, nicht vor dem Betreiber der Website.
