"""M5-4.1 Rechenausdrücke mit Klammern"""
from bausteine import *


class M5_4_1(Video):
    nummer, titel = "M5-4.1", "Rechenausdrücke mit Klammern"
    kurz, code = "Wer zuerst rechnet, und warum", "9TC79"

    def inhalt(self):
        self.teil("Zwei Kinder, zwei Ergebnisse")
        z = zl("$5 + 3 · 4$", y=2, g=52) + zl("Mia:  $5 + 3 = 8$,  $8 · 4 = 32$", "Ben:  $3 · 4 = 12$,  $5 + 12 = 17$", y=.5, d=1.1, g=40); k_ = [text("✗", 44, ROT).next_to(z[1], RIGHT, buff=.4), text("✓", 44, GRUEN).next_to(z[2], RIGHT, buff=.4)]
        self.sag("Mia und Ben rechnen dieselbe Aufgabe und bekommen verschiedene Ergebnisse. Wer hat recht?", z[0], z[1], z[2])
        self.sag("Damit alle dasselbe herausbekommen, gibt es eine Regel: Punkt vor Strich. Ben hat recht.", k_[1], k_[0])
        p = zl("5 € Eintritt und 3 Fahrten zu je 4 €:  17 €", y=-2, g=38)
        self.sag("Das passt auch im Alltag: fünf Euro Eintritt und drei Fahrten zu je vier Euro kosten siebzehn Euro.", p, unter="Das passt auch im Alltag: 5 € Eintritt und 3 Fahrten zu je 4 € kosten 17 €.")
        self.teil("Die Reihenfolge")
        St = [VGroup(feld((-3.9, 1.9 - i * 1.15), 5, .9, f), text(t, 34).move_to(pt(-3.9, 1.9 - i * 1.15))) for i, (t, f) in enumerate((("1.  Klammern", OCKERHELL), ("2.  Punkt  $·$  und  $:$", LILAHELL), ("3.  Strich  $+$  und  $-$", BLAUFELD)))]; r = zl("innere vor äußeren", "", "sonst von links", "nach rechts", x=-.8, y=1.9, d=.77, g=36)
        self.sag("Ganz zuerst kommen Klammern. Liegt eine Klammer in einer anderen, beginnst du innen.", [St[0], r[0]])
        self.sag("Dann kommen Mal und Geteilt, und am Schluss Plus und Minus.", St[1], St[2])
        self.sag("Ist beides gleich wichtig, rechnest du von links nach rechts.", [r[2], r[3]])
        self.teil("Schritt für Schritt")
        z = zl("$30 - 2 · (4 + 7)$", "$= 30 - 2 · 11$", "$= 30 - 22$", "$= 8$", y=1.9, d=1.05, g=50); z[0].shift(RIGHT * (z[1][1].get_left()[0] - z[0].get_left()[0])); n = [text(t, 34, f).move_to(pt(2.6, 1.9 - i * 1.05), aligned_edge=LEFT) for i, t, f in ((1, "Klammer", C_), (2, "Punkt", Y_), (3, "Strich", X_))]; farbig(z[0], C_, *range(5, 10)); farbig(z[1], C_, -2, -1); farbig(z[1], Y_, 4, 5); farbig(z[2], Y_, -2, -1)
        self.sag("In dieser Aufgabe kommt alles vor. Zuerst die Klammer: vier plus sieben ist elf.", z[0], hebe(VGroup(*z[0][5:10]), 1.2), [z[1], n[0]], unter="In dieser Aufgabe kommt alles vor. Zuerst die Klammer: 4 + 7 = 11.")
        self.sag("Dann Punkt: zwei mal elf ist zweiundzwanzig. Erst jetzt ziehst du ab.", [z[2], n[1]], [z[3], n[2]], unter="Dann Punkt: 2 · 11 = 22. Erst jetzt ziehst du ab.")
        self.sag("Schreibe immer den ganzen Ausdruck neu auf. So geht nichts verloren.", hebe(z[1], 1.05), hebe(z[2], 1.05))
        self.teil("Aus Worten wird ein Term")
        z = zl("Multipliziere die Summe von 6 und 9 mit 4.", "$(6 + 9) · 4 = 15 · 4 = 60$", "Addiere 6 zum Produkt von 9 und 4.", "$6 + 9 · 4 = 6 + 36 = 42$", y=1.9, d=1.05, g=40)
        self.sag("Jetzt von Worten zum Term. Multipliziert wird die ganze Summe, also braucht sie eine Klammer.", z[0], z[1])
        self.sag("Hier wird nur zum Produkt addiert. Wegen Punkt vor Strich ist keine Klammer nötig.", z[2], z[3])
        self.heft("Berechne Schritt für Schritt.", "(1)  $50 - (8 + 6) · 3$", "(2)  $48 : [20 - (5 + 7)]$")
        self.sag("Jetzt du: Berechne beide Ausdrücke Schritt für Schritt. Halte das Video dafür an.")
        self.denkpause()
        L = gut("$50 - 14 · 3 = 50 - 42 = 8$", "$48 : [20 - 12] = 48 : 8 = 6$", y=-.1, d=1.15)
        self.sag("Zuerst die Klammer, das sind vierzehn. Dann vierzehn mal drei ist zweiundvierzig, und fünfzig minus zweiundvierzig ist acht.", L[0], unter="Zuerst die Klammer, das sind 14. Dann 14 · 3 = 42, und 50 − 42 = 8.")
        self.sag("Hier die innere Klammer zuerst: zwölf. Dann zwanzig minus zwölf ist acht, und achtundvierzig geteilt durch acht ist sechs.", L[1], unter="Hier die innere Klammer zuerst: 12. Dann 20 − 12 = 8, und 48 : 8 = 6.")
        k, m = self.kasten("Reihenfolge beim Rechnen", "1.  Klammern, innere vor äußeren", "2.  Punkt vor Strich", "3.  sonst von links nach rechts")
        self.sag("Merke: Klammern zuerst, dann Punkt vor Strich.", k, m[0], m[1])
        self.sag("Und wenn nichts Vorrang hat, von links nach rechts.", m[2], pause=.8)
