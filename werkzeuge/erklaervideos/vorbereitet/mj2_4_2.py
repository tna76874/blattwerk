"""MJ2-4.2 Abi-Training: mit Hilfsmitteln"""
from bausteine import *


class MJ2_4_2(Video):
    nummer, titel = "MJ2-4.2", "Abi-Training: mit Hilfsmitteln"
    kurz, code = "Drei Gebiete, ein Vorgehen", "AJC7F"

    def inhalt(self):
        rolle(μ=X_, σ=ZWEI, p=M_, n=C_)
        self.teil("Analysis: Ein Medikament")
        N = Netz((0, 10), (0, 8), .48, .42, ort=(-4.1, -.1), schritt=(2, 2), namen=("$t$", "$f$")); g = lambda t: 10 * t * np.exp(-.5 * t); K1 = N.kurve(g, 0, 10, Y_); h, w_ = N.punkt(2, g(2), GRUEN), N.punkt(4, g(4), M_); r = zl("$f(t) = 10t · e^{-0,5t}$   (in mg/l)", "$f'(t) = (10 - 5t) · e^{-0,5t}$", "$t = 2$:   Maximum  $f(2) \\approx 7,4$", "$t = 4$:   stärkste Abnahme", x=-1, y=1.8, d=1, g=36)
        self.sag("Ein Medikament im Blut: Die Konzentration steigt und fällt dann wieder. t ist die Zeit in Stunden.", [N, K1], r[0])
        self.sag("Die Ableitung ist null nach zwei Stunden. Dann sind es etwa sieben Komma vier Milligramm pro Liter.", r[1], [r[2], h], unter="Die Ableitung ist 0 nach 2 Stunden. Dann sind es etwa 7,4 Milligramm pro Liter.")
        self.sag("Am stärksten nimmt sie an der Wendestelle ab, nach vier Stunden.", [r[3], w_], unter="Am stärksten nimmt sie an der Wendestelle ab, nach 4 Stunden.")
        self.teil("Die Stammfunktion prüfen")
        z = zl("$F(t) = -20 · (t + 2) · e^{-0,5t}$", "$F'(t) = (-20 + 10t + 20) · e^{-0,5t} = 10t · e^{-0,5t}$  ✓", "$F(4) - F(0) \\approx -16,2 + 40 = 23,8$", "Mittelwert:   $23,8 : 4 \\approx 5,9$  (mg/l)", y=1.7, d=1, g=38)
        self.sag("Oft ist eine Stammfunktion gegeben. Leiten Sie sie ab, dann ist der Nachweis fertig.", z[0], z[1])
        self.sag("Den Mittelwert der ersten vier Stunden bekommen Sie mit dem Integral, geteilt durch vier.", z[2], z[3], unter="Den Mittelwert der ersten 4 Stunden bekommen Sie mit dem Integral, geteilt durch 4.")
        self.teil("Geometrie: Ein Sonnensegel")
        R = Raum((4, 4, 4), ort=(-4.8, -.7), e=.66, zahlen=False); P = R.p; PP, Q_, R_ = P(4, 0, 2), P(0, 4, 2), P(0, 0, 4); se = Polygon(PP, Q_, R_, color=DUNKEL, stroke_width=5, fill_color=OCKERHELL, fill_opacity=.85); st = [DashedLine(P(4, 0, 0), PP, color=GRAU, stroke_width=4), DashedLine(P(0, 4, 0), Q_, color=GRAU, stroke_width=4)]; n = [text(t, 30).move_to(u) for t, u in (("$P$", PP + LEFT * .32), ("$Q$", Q_ + RIGHT * .32), ("$R$", R_ + RIGHT * .35 + UP * .1))]; r = koord("$P(4|0|2)$,  $Q(0|4|2)$,  $R(0|0|4)$", "$\\overrightarrow{PQ} \\times \\overrightarrow{PR} = (8|8|16)$", "Fläche:  $\\frac{1}{2} · \\sqrt{384} \\approx 9,8$  (m²)", "Ebene:  $x_{1} + x_{2} + 2x_{3} = 8$", "zum Boden:  $\\cos(α) = \\frac{2}{\\sqrt{6}}$,  $35,3°$", x=-.8, y=1.9, d=.93, g=35)
        self.sag("Ein dreieckiges Sonnensegel hängt an drei Punkten.", [R, *st, se, *n], r[0])
        self.sag("Ein einziges Vektorprodukt liefert fast alles: Die halbe Länge ist die Fläche.", r[1], r[2])
        self.sag("Gekürzt ist es der Normalenvektor der Ebene.", r[3])
        self.sag("Damit berechnen Sie auch die Neigung zum Boden, etwa fünfunddreißig Komma drei Grad.", r[4], unter="Damit berechnen Sie auch die Neigung zum Boden, etwa 35,3°.")
        self.teil("Stochastik: Brötchen")
        K1 = Glocke(60, 4, marken=(52, 55, 60, 68)); F = K1.flaeche(None, 55, ROTHELL); r = zl("Masse in g:   $μ = 60$,   $σ = 4$", "$P(X < 55) \\approx 0,106$", "20 Brötchen,  höchstens 2 zu leicht:", "binomial:  $P(Y \\leq 2) \\approx 0,645$", x=-.4, y=1.7, d=1, g=36)
        self.sag("Brötchen sollen sechzig Gramm wiegen. Unter fünfundfünfzig Gramm sind sie zu leicht.", K1, r[0], unter="Brötchen sollen 60 g wiegen. Unter 55 g sind sie zu leicht.")
        self.sag("Die Masse wird gemessen, also rechnen Sie mit der Normalverteilung.", [F, r[1]])
        self.sag("Die Anzahl der zu leichten wird gezählt. Jetzt ist es die Binomialverteilung.", r[2], r[3])
        self.heft("(1)  Medikament: Berechnen und deuten Sie  $f(6)$.", "(2)  Sonnensegel: Wie weit ist der Ursprung von der Ebene weg?", "(3)  Brötchen: Geben Sie  $P(X > 65)$  ohne Rechnung an.")
        self.sag("Jetzt Sie: Drei kurze Fragen zu den Beispielen. Halten Sie das Video dafür an.")
        self.denkpause()
        L = gut("$60 · e^{-3} \\approx 3,0$:   nach 6 Stunden 3 mg/l", "$8 : \\sqrt{6} \\approx 3,27$  (m)", "Symmetrie:   ebenfalls  $0,106$", y=-.2, d=1)
        self.sag("Nach sechs Stunden sind noch etwa drei Milligramm pro Liter im Blut.", L[0], unter="Nach 6 Stunden sind noch etwa 3 Milligramm pro Liter im Blut.")
        self.sag("Der Abstand ist etwa drei Komma zwei sieben Meter. Und fünfundsechzig liegt genauso weit von der Mitte entfernt wie fünfundfünfzig.", L[1], L[2], unter="Der Abstand ist etwa 3,27 m. Und 65 liegt genauso weit von der Mitte entfernt wie 55.")
        k, m = self.kasten("Mit Hilfsmitteln", "Ansatz aufschreiben, dann rechnen lassen", "Ergebnisse weiterverwenden", "mit Einheit antworten und deuten")
        self.sag("Merke: Der Rechner rechnet, aber den Ansatz schreiben Sie auf.", k, m[0])
        self.sag("Nutzen Sie frühere Ergebnisse und antworten Sie mit Einheit.", m[1], m[2], pause=.8)
