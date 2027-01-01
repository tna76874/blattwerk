"""MJ2-1.5 Abi-Training: Die Glaspyramide"""
from bausteine import *


class MJ2_1_5(Video):
    nummer, titel = "MJ2-1.5", "Abi-Training: Die Glaspyramide"
    kurz, code = "Eine Figur, viele Fragen", "C4AHN"

    def inhalt(self):
        def pyr(): R = Raum((6, 6, 5), ort=(-4.5, -.5), e=.52, zahlen=False); P = R.p; A, B, C, O, S_ = [P(*q) for q in ((6, 0, 0), (6, 6, 0), (0, 6, 0), (0, 0, 0), (3, 3, 4))]; V = VGroup(Polygon(A, B, S_, color=DUNKEL, stroke_width=5, fill_color=BLAUFELD, fill_opacity=.85), Polygon(B, C, S_, color=DUNKEL, stroke_width=5, fill_color=PETROLHELL, fill_opacity=.85), DashedLine(O, S_, color=DUNKEL, stroke_width=3), *[text(t, 30).move_to(q) for t, q in (("$A$", A + LEFT * .35 + UP * .12), ("$B$", B + DR * .25), ("$C$", C + RIGHT * .1 + DOWN * .32), ("$S$", S_ + UP * .3 + RIGHT * .1))]); return R, V
        self.teil("Die Pyramide vermessen")
        R, V = pyr(); r = zl("$A(6|0|0)$,  $B(6|6|0)$,  $C(0|6|0)$", "Spitze  $S(3|3|4)$", "$V = \\frac{1}{3} · 6 · 6 · 4 = 48$  (m³)", x=0, y=1.8, d=1, g=37)
        self.sag("Ein Pavillon aus Glas hat die Form einer Pyramide. Die Grundfläche ist ein Quadrat, alle Angaben sind in Metern.", [R, V], r[0], r[1])
        self.sag("Die Höhe lesen Sie an der dritten Koordinate von S ab. Das Volumen ist achtundvierzig Kubikmeter.", r[2], unter="Die Höhe lesen Sie an der dritten Koordinate von S ab. Das Volumen ist 48 m³.")
        self.teil("Wie viel Glas?")
        R, V = pyr(); hl = Line(R.p(6, 3, 0), R.p(3, 3, 4), color=ROT, stroke_width=6); r = zl("Mitte von $AB$:   $M(6|3|0)$", "$|\\overrightarrow{MS}| = \\sqrt{3^{2} + 0^{2} + 4^{2}} = 5$", "ein Dreieck:  $\\frac{1}{2} · 6 · 5 = 15$", "vier Seiten:  $4 · 15 = 60$  (m²)", x=0, y=1.8, d=1, g=37)
        self.sag("Jede Seitenfläche ist ein Dreieck. Seine Höhe beginnt in der Mitte der Grundkante.", [R, V], [hl, r[0]])
        self.sag("Der Betrag des Vektors von M nach S ist fünf.", r[1], unter="Der Betrag des Vektors von M nach S ist 5.")
        self.sag("Ein Dreieck hat also fünfzehn Quadratmeter, alle vier zusammen sechzig.", r[2], r[3], unter="Ein Dreieck hat also 15 m², alle vier zusammen 60.")
        self.teil("Die Ebene einer Seitenfläche")
        q = reihe(-6, 1.7, spalte("1", "0", "0", farbe=M_), "$\\times$", spalte("-3", "-3", "4", farbe=BLAU), "$=$", spalte("0", "-4", "-3", farbe=GRUEN), "also", vek("n", GRUEN), "$=$", spalte("0", "4", "3", farbe=GRUEN), g=38); z = koord("$4x_{2} + 3x_{3} = 24$", x=-6, y=.3, g=40) + [satz("Neigung zum Boden:   $\\cos(α) = \\dfrac{3}{5 · 1}$,   $α \\approx 53,1°$", -6, -1.1, g=40)]
        self.sag("Für die Fläche BCS nehmen Sie die Richtung von BC und den Vektor von B nach S. Die Kante dürfen Sie kürzen.", q)
        self.sag("B einsetzen liefert vierundzwanzig. Prüfen Sie zur Kontrolle auch S.", z[0], unter="B einsetzen liefert 24. Prüfen Sie zur Kontrolle auch S.")
        self.sag("Die Neigung ist der Winkel zwischen den Normalenvektoren von Seitenfläche und Boden.", z[1])
        self.teil("Eine Lampe in der Mitte")
        z = zl("$L(3|3|0)$", x=-6, y=1.7, g=42) + [satz("$d = \\dfrac{|4 · 3 + 3 · 0 - 24|}{\\sqrt{4^{2} + 3^{2}}} = \\dfrac{12}{5} = 2,4$  (m)", -6, .2, g=42)]; w = zl("Aus Symmetrie gilt das für alle vier Seiten.", x=-6, y=-1.3, g=38)
        self.sag("In der Mitte des Bodens steht eine Lampe. Wie weit ist sie von den Glasflächen entfernt?", z[0])
        self.sag("Mit der Abstandsformel sind es zwei Komma vier Meter. Wegen der Symmetrie gilt das für alle vier Seiten.", z[1], w[0], unter="Mit der Abstandsformel sind es 2,4 m. Wegen der Symmetrie gilt das für alle vier Seiten.")
        self.heft("Ohne Hilfsmittel:", "(1)  Abstand von $P(3|2|4)$ zur Ebene  $2x_{1} + 2x_{2} + x_{3} = 5$?", "(2)  Eine Gondel startet in $(0|0|3)$ mit dem Vektor $(3|0|4)$", "in m/s. Wie schnell ist sie, und wo ist sie nach 4 s?")
        self.sag("Jetzt Sie, und zwar ohne Taschenrechner. Halten Sie das Video dafür an.")
        self.denkpause()
        L = gut("$|6 + 4 + 4 - 5| : 3 = 9 : 3 = 3$", "$\\sqrt{9 + 16} = 5$  (m/s),   nach 4 s:  $(12|0|19)$", y=-.7, d=1.05)
        self.sag("Der Abstand ist neun durch drei, also drei.", L[0], unter="Der Abstand ist 9 durch 3, also 3.")
        self.sag("Die Gondel fährt fünf Meter pro Sekunde. Nach vier Sekunden ist sie neunzehn Meter hoch.", L[1], unter="Die Gondel fährt 5 Meter pro Sekunde. Nach 4 Sekunden ist sie 19 m hoch.")
        k, m = self.kasten("So gehen Sie vor", "Skizze: Höhen und Mitten eintragen", "Ebene: Vektorprodukt, dann Punkt einsetzen", "Symmetrie nutzen und Rechnungen sparen")
        self.sag("Merke: Zeichnen Sie Höhen und Mitten in die Skizze ein.", k, m[0], m[1])
        self.sag("Symmetrie spart oft die halbe Rechnung.", m[2], pause=.8)
