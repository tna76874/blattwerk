"""M5-6.3 Rauminhalt und Oberfläche"""
from bausteine import *


class M5_6_3(Video):
    nummer, titel = "M5-6.3", "Rauminhalt und Oberfläche"
    kurz, code = "Schicht für Schicht zum Volumen", "EPH4F"

    def inhalt(self):
        self.teil("Würfel stapeln")
        W = wuerfelbau((-6.1, -1.6), 5, 3, 3, .68); r = zl(("eine Schicht:  $5 · 3 = 15$ Würfel", ("5", X_), ("3", C_)), ("3 Schichten:  $15 · 3 = 45$ Würfel", ("3", Y_), ("3", Y_, 1)), ("$V = a · b · c$"), x=-.9, y=1.6, d=1.1, g=38); rolle(a=X_, b=C_, c=Y_); r[2] = satz("$V = a · b · c$", -.9, -.6, g=46)
        self.sag("Wie viel passt in einen Quader? Wir füllen ihn mit Würfeln von einem Zentimeter Kantenlänge.", FadeIn(W[0], shift=DOWN * .3), unter="Wie viel passt in einen Quader? Wir füllen ihn mit Würfeln von 1 Zentimeter Kantenlänge.")
        self.sag("In die unterste Schicht passen fünf mal drei, also fünfzehn Würfel.", hebe(W[0], 1.03), r[0], unter="In die unterste Schicht passen 5 · 3, also 15 Würfel.")
        self.sag("Drei Schichten übereinander sind drei mal fünfzehn, also fünfundvierzig Würfel. Das Volumen ist fünfundvierzig Kubikzentimeter.", FadeIn(W[1], shift=DOWN * .3), FadeIn(W[2], shift=DOWN * .3), r[1], unter="3 Schichten übereinander sind 3 · 15, also 45 Würfel. Das Volumen ist 45 Kubikzentimeter.")
        self.sag("Darum gilt: Länge mal Breite mal Höhe.", r[2])
        self.teil("Umwandeln mit 1000")
        Q = quader((-5.2, -1.5), 2.5, 2.5, 2.5, ("10 cm", "10 cm", "10 cm")); r = zl("$10 · 10 · 10 = 1000$", ("1 dm³ = 1000 cm³", ("1000", M_)), ("1 Liter = 1 dm³", ("1Liter", X_)), ("1 ml = 1 cm³", ("1ml", X_)), x=-.6, y=1.7, d=1, g=42)
        self.sag("Ein Würfel mit einem Dezimeter Kantenlänge ist zehn Zentimeter breit, tief und hoch.", Q, unter="Ein Würfel mit 1 Dezimeter Kantenlänge ist 10 Zentimeter breit, tief und hoch.")
        self.sag("Es passen also zehn mal zehn mal zehn, das sind eintausend kleine Würfel hinein. Die Umwandlungszahl ist eintausend.", r[0], r[1], unter="Es passen also 10 · 10 · 10, das sind 1000 kleine Würfel hinein. Die Umwandlungszahl ist 1000.")
        self.sag("In genau so einen Würfel passt ein Liter. Und ein Milliliter ist ein Kubikzentimeter.", r[2], r[3], unter="In genau so einen Würfel passt 1 Liter. Und 1 Milliliter ist 1 Kubikzentimeter.")
        self.teil("Die Oberfläche: das Netz zählt")
        e = .5; x, y = -5.5, -1; F = [feld((x + a * e, y + b * e), w * e, h * e, f) for a, b, w, h, f in ((2.5, 1.5, 5, 3, BLAUFELD), (2.5, 6.5, 5, 3, BLAUFELD), (2.5, 4, 5, 2, OCKERHELL), (2.5, -1, 5, 2, OCKERHELL), (-1, 1.5, 2, 3, LILAHELL), (6, 1.5, 2, 3, LILAHELL))]; VGroup(*F).shift(DOWN * .55 + RIGHT * .4); r = zl("5 cm lang, 3 cm breit, 2 cm hoch", ("$2 · 5 · 3 = 30$", ("2·5·3", X_)), ("$2 · 5 · 2 = 20$", ("2·5·2", C_)), ("$2 · 3 · 2 = 12$", ("2·3·2", Y_)), "$O = 30 + 20 + 12 = 62$ (cm²)", x=-.3, y=1.9, d=.9, g=38)
        self.sag("Wie viel Papier braucht man für eine Schachtel? Dafür zählt die Oberfläche, also alle sechs Flächen im Netz.", F, r[0], unter="Wie viel Papier braucht man für eine Schachtel? Dafür zählt die Oberfläche, also alle 6 Flächen im Netz.")
        self.sag("Immer zwei Flächen sind gleich groß: Boden und Deckel, vorn und hinten, links und rechts.", [hebe(VGroup(F[0], F[1]), 1.05), r[1]], [hebe(VGroup(F[2], F[3]), 1.05), r[2]], [hebe(VGroup(F[4], F[5]), 1.05), r[3]])
        self.sag("Zusammen sind das zweiundsechzig Quadratzentimeter.", r[4], unter="Zusammen sind das 62 Quadratzentimeter.")
        self.teil("Wie viel Wasser im Aquarium?")
        A = quader((-5.5, -1.6), 3.9, 1.8, 2.6, farbe=WHITE); w = quader((-5.5, -1.6), 3.9, 1.8, 1.9, ("8 dm", "3 dm", "4 dm")); r = zl("in Dezimeter rechnen:", "$V = 8 · 3 · 4 = 96$ (dm³)", "96 dm³ = 96 Liter", x=.2, y=1.6, d=1.05, g=40)
        self.sag("Ein Aquarium ist achtzig Zentimeter lang und dreißig breit. Das Wasser steht vierzig Zentimeter hoch.", A, w, unter="Ein Aquarium ist 80 Zentimeter lang und 30 breit. Das Wasser steht 40 Zentimeter hoch.")
        self.sag("Ein Trick: Rechne gleich in Dezimetern. Dann ist das Ergebnis schon in Litern.", r[0], r[1])
        self.sag("Es sind sechsundneunzig Liter Wasser.", r[2], unter="Es sind 96 Liter Wasser.")
        self.heft("Ein Paket ist 30 cm lang, 20 cm breit", "und 10 cm hoch.", "Berechne Volumen und Oberflächeninhalt.")
        self.sag("Jetzt du: Berechne das Volumen und die Oberfläche des Pakets. Halte das Video dafür an.")
        self.denkpause()
        L = gut("$V = 30 · 20 · 10 = 6000$ (cm³)", "$O = 2 · 600 + 2 · 300 + 2 · 200 = 2200$ (cm²)", y=-.1, d=1.15)
        self.sag("Das Volumen ist sechstausend Kubikzentimeter, also sechs Liter.", L[0], unter="Das Volumen ist 6000 Kubikzentimeter, also 6 Liter.")
        self.sag("Die Oberfläche besteht aus drei Paaren gleicher Flächen. Zusammen sind es zweitausendzweihundert Quadratzentimeter.", L[1], unter="Die Oberfläche besteht aus drei Paaren gleicher Flächen. Zusammen sind es 2200 Quadratzentimeter.")
        k, m = self.kasten("Quader", "Volumen:  $V = a · b · c$", "Oberfläche: alle sechs Flächen addieren", "1 dm³ = 1000 cm³ = 1 Liter")
        self.sag("Merke: Das Volumen ist Länge mal Breite mal Höhe.", k, m[0])
        self.sag("Die Oberfläche ist die Summe aller Flächen. Und ein Kubikdezimeter ist ein Liter.", m[1], m[2], pause=.8, unter="Die Oberfläche ist die Summe aller Flächen. Und 1 Kubikdezimeter ist 1 Liter.")
