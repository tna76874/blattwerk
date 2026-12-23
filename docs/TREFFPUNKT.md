# Treffpunkt

Eine Person, meist die Lehrkraft, macht einen Treffpunkt auf. Alle anderen brauchen nur den Browser. Das Gegenstück zu dieser Seite ist das Repo [blattwerk-treffpunkt](https://github.com/tna76874/blattwerk-treffpunkt): ein Programm für den eigenen Rechner und ein Server mit OIDC-Anmeldung, beide aus demselben Quelltext. Verwaltet wird beides hier auf der Seite.

## Ablauf

1. **Treffpunkt → Treffpunkt aufmachen**, Programm laden und starten (oder bei einem Server anmelden).
2. Raum anlegen. Die Klasse kommt per Link, QR-Code oder mit Adresse und PIN herein. Beides kann ablaufen.
3. Beim ersten Mal legt jede Person ein Konto mit Name und Passwort an und schreibt den Rettungscode auf.
4. **Wer ist da?** zeigt alle Konten. „Prüfen“ oder ein ausgedruckter Zettel klärt, wer dahintersteckt.
5. Die Leitung ist in jedem offenen Raum selbst dabei, als `lehrkraft`. Sie schreibt unter **Chat** und **E-Mail**, mit „Selbst mitmachen“ kommt sie an alles andere. Wer den Browser wechselt, braucht dafür den Code der Leitung (unter „Regeln“).

## Was die Leitung sieht

| sichtbar | nicht sichtbar |
|---|---|
| Kontoname, eingetragener Name, Adresse des Geräts, wann jemand da ist, welche Seite offen ist | Passwort und Rettungscode |
| wer wem wann mit welchem Dienst schreibt | Inhalt von Nachrichten zwischen anderen |
| Nachrichten an alle und an sie selbst | Spiele und Webseiten der anderen |
| Punkte in gemeinsamen Runden | Übungen, Programme, Notizbuch, Dateien |

Ein Passwort kann niemand zurücksetzen. Ohne Passwort und Rettungscode ist der Arbeitsstand verloren.

## Zusammen üben

**Live-Runde** (alle zugleich), **Battle** (über Tage) und **Duell** (zwei Personen). Alle bekommen dieselben Aufgaben: Der Treffpunkt verteilt nur eine Zufallszahl, die Aufgaben entstehen daraus in jedem Browser. Ob eine Antwort stimmt, prüft der Browser der Person. Wer programmieren kann, kann also schummeln. Für Noten sind Runden nicht gedacht.

## Weg ins Internet

`git clone` und Ähnliches darf ein Browser nicht direkt. Das übernimmt das Programm auf dem eigenen Rechner oder der Treffpunkt, wenn die Leitung es unter „Regeln“ einschaltet. Einstellungen für den Proxy der Schule stehen unter **Treffpunkt → Weg ins Internet**.

## Technik

- `src/treff/leitung.ts`: Verbindung. Zum Programm im selben Netz WebRTC, abgesichert mit dem Fingerabdruck aus der Einladung oder über die PIN (PAKE). Zum Server WebSocket über TLS.
- `src/treff/krypto.ts`: Schlüssel. Das Passwort verlässt den Browser nicht. Stand und Nachrichten verschlüsselt der Browser selbst, Nachrichten Ende zu Ende. Prüfzeichen zum Vergleichen stehen unter „Geräte“.
- `src/treff/treff.ts`: Anmeldung, Nachrichten, Abgleich des Arbeitsstands. Solange man angemeldet ist, liegt alles nur im `sessionStorage` dieses Tabs.
- `src/treff/dabei.ts`: Die Leitung als Mitglied. Ihre Schlüssel liegen verschlossen im Treffpunkt, der Code dazu nur in ihrem Browser. Ihr eigener Arbeitsstand bleibt, wo er ist.
- `src/treff/verwaltung.ts`, `leiten.ts`: Verwaltung, gleich für Programm und Server.
- `src/treff/runde.ts`: Aufgaben und Punkte. `src/netz/`: Chat, Post, Spiel, Webserver, Befehle, Python-Modul.

Grenze: Wer den Quelltext der Website verändert, kann Passwörter abfangen. Die Verschlüsselung schützt vor dem Treffpunkt, nicht vor dem Betreiber der Website.
