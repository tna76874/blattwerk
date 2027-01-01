"""PJ2-3.4 Realität, Lokalität, Verschränkung"""
from physik import *


class PJ2_3_4(Physik):
    nummer, titel = "PJ2-3.4", "Realität, Lokalität, Verschränkung"
    kurz, code = "Was Einstein spukhaft fand", "X7FEN"

    def inhalt(self):
        groessen(A=FELD, B=STROM, δ=LAENGE)
        self.teil("Zwei Annahmen des Alltags")
        w = pz("Realität:  Eine Eigenschaft steht schon", "vor der Messung fest.", "Lokalität:  Was hier geschieht,", "beeinflusst Entferntes nicht sofort.", "In der klassischen Physik gilt beides.", x=-5.6, y=1.9, d=.95, g=40)
        self.sag("Ein Apfel hat eine Masse, auch wenn ihn niemand wiegt. Diese Annahme heißt Realität.", [w[0], w[1]])
        self.sag("Eine Messung in Ulm ändert nichts an einer Kugel in Kiel. Das heißt Lokalität.", [w[2], w[3]])
        self.sag("Beides erscheint selbstverständlich. In der Quantenphysik ist es das nicht.", w[4])
        self.teil("Ein Paar, ein Zustand")
        qu = VGroup(Circle(.5, color=DUNKEL, stroke_width=4, fill_color=GELB, fill_opacity=1).move_to(pt(0, 1.6)), text("Quelle", 26).move_to(pt(0, .8))); ar = [pfeil((-.6, 1.6), (-3.6, 1.6), FELD, 5), pfeil((.6, 1.6), (3.6, 1.6), STROM, 5)]; fi = [VGroup(Rectangle(width=.3, height=1.4, color=DUNKEL, stroke_width=4, fill_color=HELL, fill_opacity=1).move_to(pt(x, 1.6)), ph(t, 32).move_to(pt(x, .55))) for x, t in ((-3.9, "Filter $A$"), (3.9, "Filter $B$"))]
        R = [["$A$", "+", "−", "−", "+", "−", "+", "+", "−"], ["$B$", "+", "−", "−", "+", "−", "+", "+", "−"]]; G, Z = tabelle([[""] * 9] * 2, (0, -.75), (1,), .75, 34, False); Z = [[ph(t if j == 0 else f"$<{'B' if i else 'A'}|{t}>$", 34).move_to(G[i * 9 + j]) for j, t in enumerate(r)] for i, r in enumerate(R)]; w = pz("jede Seite allein:  reiner Zufall.   Zusammen:  immer gleich", x=-5.6, y=-2.1, g=34)
        self.sag("Eine Quelle sendet Paare von Photonen aus, die zusammen erzeugt wurden. Sie fliegen in verschiedene Richtungen.", qu, [*ar, *fi])
        self.sag("Beide Filter stehen parallel. Plus heißt, das Photon kommt durch, minus heißt, es kommt nicht durch.", [G, *Z[0]])
        self.sag("Auf jeder Seite ist das Ergebnis reiner Zufall. Trotzdem stimmen beide immer überein, auch über viele Kilometer.", [*Z[1]], w[0])
        self.sag("Solche Paare heißen verschränkt. Sie haben nur gemeinsam einen Zustand.")
        self.teil("Alles vorher festgelegt?")
        w = pz("Socken-Bild:  links rosa, also rechts nicht rosa", "Die Farben lagen vorher fest. Kein Geheimnis.", "Ist es bei Photonen genauso?", "John Bell, 1964:  Das lässt sich nachmessen,", "mit verdrehten Filtern.", x=-5.6, y=1.9, d=.95, g=40)
        self.sag("Ein Mensch trägt stets zwei verschiedene Socken. Sehen Sie links Rosa, wissen Sie etwas über rechts. Daran ist nichts Rätselhaftes.", w[0], w[1])
        self.sag("Vielleicht ist bei den Photonen auch alles schon beim Start festgelegt?", w[2])
        self.sag("John Bell fand eintausendneunhundertvierundsechzig einen Weg, das zu prüfen: Man verdreht die Filter gegeneinander.", [w[3], w[4]], unter="John Bell fand 1964 einen Weg, das zu prüfen: Man verdreht die Filter gegeneinander.")
        self.teil("Der entscheidende Versuch")
        R = [["Filter verdreht um", "Ergebnisse verschieden"], ["$<δ|30°>$", "25 %"], ["$<δ|60°>$, falls vorher festgelegt", "höchstens 50 %"], ["$<δ|60°>$, gemessen", "75 %"]]; G, Z = tabelle([[""] * 2] * 4, (-.4, .9), (6.2, 4.6), .85, 34); Z = [[ph(t, 34, fett=i == 0).move_to(G[i * 2 + j]) for j, t in enumerate(r)] for i, r in enumerate(R)]; w = pz("Realität und Lokalität können nicht beide gelten.", x=-5.6, y=-1.7, g=38)
        self.sag("Verdreht man um dreißig Grad, sind ein Viertel der Paare verschieden.", [G, *Z[0]], [*Z[1]], unter="Verdreht man um 30 Grad, sind ein Viertel der Paare verschieden.")
        self.sag("Wäre alles vorher festgelegt, könnte die zweite Drehung um dreißig Grad höchstens noch einmal ein Viertel hinzufügen, zusammen höchstens die Hälfte.", [*Z[2]], unter="Wäre alles vorher festgelegt, könnte die zweite Drehung um 30 Grad höchstens noch einmal ein Viertel hinzufügen, zusammen höchstens die Hälfte.")
        self.sag("Gemessen werden aber drei Viertel. Die Annahme ist widerlegt.", [*Z[3]])
        self.sag("Realität und Lokalität können also nicht beide gelten. Für diese Versuche gab es zweitausendzweiundzwanzig den Nobelpreis.", w[0], unter="Realität und Lokalität können also nicht beide gelten. Für diese Versuche gab es 2022 den Nobelpreis.")
        self.teil("Schneller als Licht?")
        w = pz("Jede Seite sieht nur Zufall.", "Niemand kann sein Ergebnis bestimmen.", "Also keine Nachricht schneller als Licht", "Erst der Vergleich zeigt die Übereinstimmung.", "Nutzen:  abhörsichere Schlüssel", x=-5.6, y=1.9, d=.95, g=40)
        self.sag("Kann man damit Nachrichten schneller als Licht senden? Nein.", w[0], w[1])
        self.sag("Jede Seite sieht nur eine zufällige Folge. Erst wenn beide ihre Listen vergleichen, fällt die Übereinstimmung auf.", w[2], w[3])
        self.sag("Genutzt wird Verschränkung zum Beispiel für abhörsichere Schlüssel.", w[4])
        self.heft("Parallele Filter, $A$ misst  $+ \\; - \\; - \\; +$", "(1)  Geben Sie die Ergebnisse von $B$ an.", "(2)  Ordnen Sie zu:  „Der Mond ist da, auch wenn niemand hinsieht.“", "(3)  Begründen Sie, dass $A$ keine Nachricht senden kann.")
        self.sag("Jetzt Sie: Realität oder Lokalität, das ist die zweite Frage. Halten Sie das Video dafür an.")
        self.denkpause()
        L = pgut("$+ \\; - \\; - \\; +$", "Realität", "$A$ kann das Ergebnis nicht wählen.", y=-.95, d=.9, g=36)
        self.sag("Bei parallelen Filtern stimmen die Ergebnisse überein.", L[0])
        self.sag("Der Satz über den Mond beschreibt Realität.", L[1])
        self.sag("Und wer sein Ergebnis nicht wählen kann, kann damit auch nichts mitteilen.", L[2])
        k, m = self.kasten("Verschränkung", "gemeinsamer Zustand, einzeln nur Zufall", "Realität und Lokalität gelten nicht beide.", "keine Nachricht schneller als Licht")
        self.sag("Merke: Verschränkte Photonen bilden ein gemeinsames System.", k, m[0], m[1])
        self.sag("Nachrichten lassen sich damit nicht senden.", m[2], pause=.8)
