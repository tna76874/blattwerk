"""MJ2-1.1 Schnittwinkel und Abstand Punkt–Ebene"""
from bausteine import *


class MJ2_1_1(Video):
    nummer, titel = "MJ2-1.1", "Schnittwinkel und Abstand Punkt–Ebene"
    kurz, code = "Der kürzeste Weg geht senkrecht", "F97RM"

    def inhalt(self):
        self.teil("Der kürzeste Weg")
        eb = Polygon(pt(-6.2, -1.3), pt(-2.4, -1.3), pt(-1.2, .1), pt(-5, .1), color=DUNKEL, stroke_width=4, fill_color=PETROLHELL, fill_opacity=1); F_, P_ = pt(-3.6, -.6), pt(-3.6, 1.8); lo = Line(P_, F_, color=GRUEN, stroke_width=7); rw = Winkel(F_, F_ + RIGHT, P_, GRUEN, r=.45, recht=True); pk = [Dot(P_, .11, color=M_), Dot(F_, .11, color=BLAU), text("$P$", 36, M_).move_to(P_ + LEFT * .4), text("$F$", 36, BLAU).move_to(F_ + LEFT * .4)]; w = zl("Abstand: Länge der Strecke $PF$", "Richtung: Normalenvektor", "$F$ heißt Lotfußpunkt.", x=-.2, y=1.5, d=.95, g=38)
        self.sag("Wie weit ist ein Punkt von einer Ebene entfernt? Gemeint ist immer der kürzeste Weg.", [eb, pk[0], pk[2]])
        self.sag("Er geht senkrecht auf die Ebene, also in Richtung des Normalenvektors.", [lo, rw], w[0], w[1])
        self.sag("Der Punkt, in dem er auftrifft, heißt Lotfußpunkt.", [pk[1], pk[3]], w[2])
        self.teil("Lotfußpunkt berechnen")
        q = reihe(-6, 1.7, "$P(5|-1|4)$", ",", vek("x"), "$=$", spalte("5", "-1", "4"), "$+\\; t ·$", spalte("2", "-1", "2", farbe=GRUEN), g=38); z = koord("$2x_{1} - x_{2} + 2x_{3} = 1$", x=1.9, y=1.7, g=38) + zl("$2 · (5 + 2t) - (-1 - t) + 2 · (4 + 2t) = 1$", "$19 + 9t = 1$,   $t = -2$", "$F(1|1|0)$,   Abstand:  $2 · 3 = 6$", x=-6, y=.3, d=.95, g=40)
        self.sag("Stellen Sie durch P eine Gerade auf. Ihre Richtung ist der Normalenvektor der Ebene.", z[0], q)
        self.sag("Schneiden Sie diese Gerade mit der Ebene. t ist minus zwei.", z[1], z[2], unter="Schneiden Sie diese Gerade mit der Ebene. t ist −2.")
        self.sag("Das ergibt den Lotfußpunkt. Der Weg ist zweimal der Normalenvektor, und der hat die Länge drei.", z[3], unter="Das ergibt den Lotfußpunkt. Der Weg ist zweimal der Normalenvektor, und der hat die Länge 3.")
        self.teil("Kürzer mit der Formel")
        z = [satz("$d = \\dfrac{|2 · 5 - (-1) + 2 · 4 - 1|}{\\sqrt{2^{2} + 1^{2} + 2^{2}}} = \\dfrac{18}{3} = 6$", -6, 1.5, g=44)]; w = zl("oben: Punkt einsetzen, rechte Seite abziehen", "unten: Betrag des Normalenvektors", y=-.3, d=.9, g=38)
        self.sag("Brauchen Sie nur den Abstand, geht es schneller. Setzen Sie den Punkt in die Ebenengleichung ein und ziehen Sie die rechte Seite ab.", w[0])
        self.sag("Teilen Sie den Betrag davon durch die Länge des Normalenvektors. Wieder kommt sechs heraus.", z[0], w[1], unter="Teilen Sie den Betrag davon durch die Länge des Normalenvektors. Wieder kommt 6 heraus.")
        self.teil("Winkel mit einer Ebene")
        q = reihe(-6, 1.7, vek("u", M_), "$=$", spalte("1", "1", "0", farbe=M_), ",", vek("n", GRUEN), "$=$", spalte("1", "2", "2", farbe=GRUEN), g=38); z = [satz("Gerade und Ebene:   $\\sin(α) = \\dfrac{3}{\\sqrt{2} · 3}$,   $α = 45°$", -6, 0, g=40), satz("Ebene und Ebene:   $\\cos(α) = \\dfrac{8}{3 · 3}$,   $α \\approx 27,3°$", -6, -1.7, g=40)]
        self.sag("Beim Winkel zwischen Gerade und Ebene nehmen Sie den Sinus, denn der Normalenvektor steht senkrecht auf der Ebene.", q, z[0])
        self.sag("Bei zwei Ebenen nehmen Sie den Kosinus mit beiden Normalenvektoren. Oben steht immer ein Betrag.", z[1])
        self.heft("Gegeben ist die Ebene  $x_{1} + 2x_{2} + 2x_{3} = 3$.", "(1)  Berechnen Sie den Abstand von $P(4|1|6)$ zur Ebene.", "(2)  Berechnen Sie den Schnittwinkel mit einer Geraden", "in Richtung  $(0|1|1)$.")
        self.sag("Jetzt Sie: Berechnen Sie Abstand und Winkel. Halten Sie das Video dafür an.")
        self.denkpause()
        L = gut("$|4 + 2 + 12 - 3| : 3 = 15 : 3 = 5$", "$\\sin(α) = \\frac{4}{\\sqrt{2} · 3}$,   $α \\approx 70,5°$", y=-.6, d=1.1)
        self.sag("Der Abstand ist fünfzehn durch drei, also fünf.", L[0], unter="Der Abstand ist 15 durch 3, also 5.")
        self.sag("Beim Winkel mit einer Geraden gilt der Sinus. Es sind etwa siebzig Komma fünf Grad.", L[1], unter="Beim Winkel mit einer Geraden gilt der Sinus. Es sind etwa 70,5°.")
        k, m = self.kasten("Abstand und Winkel", "Abstand: Lotgerade in Richtung Normalenvektor", "Gerade und Ebene: Sinus", "Ebene und Ebene: Kosinus")
        self.sag("Merke: Der Abstand geht immer in Richtung des Normalenvektors.", k, m[0])
        self.sag("Nur bei Gerade und Ebene brauchen Sie den Sinus.", m[1], m[2], pause=.8)
