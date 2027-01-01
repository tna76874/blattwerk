"""M6-3.2 Dezimalzahlen addieren und runden"""
from bausteine import *


class M6_3_2(Video):
    nummer, titel = "M6-3.2", "Dezimalzahlen addieren und runden"
    kurz, code = "Komma unter Komma", "HA97E"

    def inhalt(self):
        self.teil("Komma unter Komma")
        Z, S = schriftlich([" 46,80", "+ 7,35", " 11   ", " 54,15"], (-2.9, 1.7), (2,), klein=(2,)); Z[0][-1].set_color(ROT); r = zl("$46,8 + 7,35$", "Überschlag:  $47 + 7 = 54$", y=1.7, x=-.8, d=1, g=40)
        self.sag("Sechsundvierzig Komma acht plus sieben Komma drei fünf. Schreibe Komma unter Komma. So stehen Zehntel unter Zehnteln.", r[0], [VGroup(*Z[0][:-1]), Z[1]], unter="46,8 + 7,35. Schreibe Komma unter Komma. So stehen Zehntel unter Zehnteln.")
        self.sag("Die freie Stelle füllst du mit einer Null auf.", Z[0][-1])
        self.sag("Jetzt rechnest du wie gewohnt von rechts nach links, mit Übertrag.", S[0], Z[2], Z[3])
        self.sag("Der Überschlag passt: ungefähr vierundfünfzig.", r[1], unter="Der Überschlag passt: ungefähr 54.")
        self.teil("Abziehen von einer ganzen Zahl")
        Z, S = schriftlich([" 12,00", "− 4,65", " 11 1 ", "  7,35"], (-2.9, 1.7), (2,), klein=(2,)); [Z[0][-i].set_color(ROT) for i in (1, 2, 3)]; r = zl("$12 - 4,65$", "$12 = 12,00$", "Probe:  $7,35 + 4,65 = 12$", y=1.7, x=-.8, d=1, g=40)
        self.sag("Zwölf minus vier Komma sechs fünf. Bei zwölf steht kein Komma. Denk dir eins dazu: zwölf Komma null null.", r[0], [r[1], Z[0], Z[1]], unter="12 − 4,65. Bei 12 steht kein Komma. Denk dir eins dazu: 12,00.")
        self.sag("Nun ziehst du Stelle für Stelle ab. Das Ergebnis ist sieben Komma drei fünf.", [S[0], Z[2], Z[3]], unter="Nun ziehst du Stelle für Stelle ab. Das Ergebnis ist 7,35.")
        self.sag("Mit der Umkehraufgabe kannst du prüfen.", r[2])
        self.teil("Runden")
        Z = Strahl(3.2, 3.3, .1, (-5.4, 1.1), 9.5, klein=.01); q = Z.marke(3.264, "3,264", ROT); q2 = Z.marke(3.25, "Mitte", DUNKEL, DOWN); r = zl("auf Zehntel:", ("$3,264 \\approx 3,3$", ("3,3", Y_)), "0 bis 4: abrunden     5 bis 9: aufrunden", y=-.7, d=.9, g=40, bis=5)
        self.sag("Drei Komma zwei sechs vier soll auf Zehntel gerundet werden. Die Nachbarn sind drei Komma zwei und drei Komma drei.", [Z, r[0]], q, unter="3,264 soll auf Zehntel gerundet werden. Die Nachbarn sind 3,2 und 3,3.")
        self.sag("Die Zahl liegt rechts von der Mitte, also näher an drei Komma drei.", q2, r[1], unter="Die Zahl liegt rechts von der Mitte, also näher an 3,3.")
        self.sag("Kurz: Schau auf die nächste Ziffer. Bei null bis vier rundest du ab, ab fünf rundest du auf.", r[2], unter="Kurz: Schau auf die nächste Ziffer. Bei 0 bis 4 rundest du ab, ab 5 rundest du auf.")
        self.teil("Welche Zahlen passen?")
        Z = Strahl(5.3, 5.5, .1, (-5.4, 1.2), 9.5, klein=.01); F = Rectangle(width=.09 * Z.e, height=.4, stroke_width=0, fill_color=GELB, fill_opacity=.9).move_to((Z.p(5.35) + Z.p(5.44)) / 2).set_z_index(-1); q = [Z.marke(5.35, "5,35", GRUEN), Z.marke(5.44, "5,44", GRUEN)]; r = zl("gerundet auf Zehntel:  5,4", "kleinste Zahl:  5,35", "größte mit zwei Nachkommastellen:  5,44", y=-.6, d=.9, g=38, bis=5)
        self.sag("Umgekehrt gefragt: Eine Zahl mit zwei Nachkommastellen ergibt gerundet fünf Komma vier. Welche kann es sein?", [Z, r[0]], unter="Umgekehrt gefragt: Eine Zahl mit zwei Nachkommastellen ergibt gerundet 5,4. Welche kann es sein?")
        self.sag("Ab fünf Komma drei fünf wird aufgerundet. Bis fünf Komma vier vier wird abgerundet.", [q[0], r[1]], [q[1], r[2]], unter="Ab 5,35 wird aufgerundet. Bis 5,44 wird abgerundet.")
        self.sag("Alle Zahlen dazwischen passen auch.", FadeIn(F))
        self.heft("Überschlage zuerst, dann berechne.", "(1)  $8,7 + 15,46$     (2)  $20 - 3,28$", "(3)  Runde 7,849 auf Zehntel.")
        self.sag("Jetzt du: Berechne die ersten beiden und runde die dritte Zahl. Halte das Video dafür an.")
        self.denkpause()
        L = gut("$24,16$", "$16,72$", "$7,8$,   denn die nächste Ziffer ist 4", y=0, d=1)
        self.sag("Die erste ergibt vierundzwanzig Komma eins sechs. Die zweite sechzehn Komma sieben zwei.", L[0], L[1], unter="Die erste ergibt 24,16. Die zweite 16,72.")
        self.sag("Beim Runden zählt nur die Ziffer direkt dahinter. Das ist die vier, also sieben Komma acht.", L[2], unter="Beim Runden zählt nur die Ziffer direkt dahinter. Das ist die 4, also 7,8.")
        k, m = self.kasten("Dezimalzahlen addieren und runden", "Komma unter Komma, Lücken mit Nullen füllen", "Überschlag mit gerundeten Zahlen", "Runden: nur die nächste Ziffer entscheidet")
        self.sag("Merke: Schreibe Komma unter Komma und fülle mit Nullen auf.", k, m[0], m[1])
        self.sag("Beim Runden entscheidet allein die nächste Ziffer.", m[2], pause=.8)
