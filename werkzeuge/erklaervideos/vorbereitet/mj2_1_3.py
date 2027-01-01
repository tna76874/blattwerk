"""MJ2-1.3 Abstände von Geraden"""
from bausteine import *


class MJ2_1_3(Video):
    nummer, titel = "MJ2-1.3", "Abstände von Geraden"
    kurz, code = "Leistungsfach: Eine Hilfsebene hilft", "C4HFF"

    def inhalt(self):
        self.teil("Punkt und Gerade")
        q = reihe(-6, 1.7, "$g$:", vek("x"), "$=$", spalte("1", "0", "1"), "$+\\; t ·$", spalte("2", "1", "2", farbe=M_), ",", "$P(4|3|1)$", g=38); z = koord("Hilfsebene durch $P$:   $2x_{1} + x_{2} + 2x_{3} = 13$", x=-6, y=.3, g=40) + zl("$4 + 9t = 13$,   $t = 1$,   $F(3|1|3)$", "$|\\overrightarrow{FP}| = \\sqrt{1^{2} + 2^{2} + (-2)^{2}} = 3$", x=-6, y=-.65, d=1, g=40)
        self.sag("Im Raum gibt es viele Richtungen, die senkrecht zu einer Geraden stehen. Darum hilft eine Ebene.", q)
        self.sag("Legen Sie durch P die Ebene, die senkrecht auf g steht. Ihr Normalenvektor ist der Richtungsvektor.", z[0])
        self.sag("Der Schnittpunkt mit g ist der Lotfußpunkt. Der Abstand ist drei.", z[1], z[2], unter="Der Schnittpunkt mit g ist der Lotfußpunkt. Der Abstand ist 3.")
        self.teil("Parallele Geraden")
        g1, g2 = Line(pt(-6, -.8), pt(-1.6, .5), color=M_, stroke_width=7), Line(pt(-6, .8), pt(-1.6, 2.1), color=BLAU, stroke_width=7); d_ = np.array([4.4, 1.3, 0]); d_ = d_ / np.linalg.norm(d_); H1 = pt(-4, .8 + 2 * 1.3 / 4.4); t_ = np.dot(H1 - pt(-6, -.8), d_); F1 = pt(-6, -.8) + t_ * d_; lo = [Line(H1, F1, color=GRUEN, stroke_width=7), Winkel(F1, F1 + d_, H1, GRUEN, r=.4, recht=True), Dot(H1, .1, color=DUNKEL)]; n = [text("$g$", 36, M_).move_to(pt(-1.3, .5)), text("$h$", 36, BLAU).move_to(pt(-1.3, 2.1))]; w = zl("überall gleich weit entfernt", "einen Punkt von $h$ wählen", "Abstand Punkt und Gerade", x=-.2, y=1.3, d=.95, g=38)
        self.sag("Parallele Geraden sind überall gleich weit voneinander entfernt.", [g1, g2, *n], w[0])
        self.sag("Nehmen Sie also irgendeinen Punkt von h, zum Beispiel den Aufpunkt. Dann rechnen Sie wie eben.", lo, w[1], w[2])
        self.teil("Windschiefe Geraden")
        q = reihe(-6, 1.7, "$g$:", vek("x"), "$=$", spalte("1", "0", "1"), "$+\\; t ·$", spalte("2", "1", "2", farbe=M_), g=36); p = reihe(0, 1.7, "$h$:", vek("x"), "$=$", spalte("1", "5", "3"), "$+\\; s ·$", spalte("1", "2", "-2", farbe=BLAU), g=36); r = reihe(-6, 0, spalte("2", "1", "2", farbe=M_), "$\\times$", spalte("1", "2", "-2", farbe=BLAU), "$=$", spalte("-6", "6", "3", farbe=GRUEN), "$= 3 ·$", spalte("-2", "2", "1", farbe=GRUEN), g=36); z = koord("Ebene durch $g$:   $-2x_{1} + 2x_{2} + x_{3} = -1$", "Abstand von $(1|5|3)$:   $|-2 + 10 + 3 + 1| : 3 = 4$", x=-6, y=-1.4, d=.85, g=36)
        self.sag("Windschiefe Geraden schneiden sich nicht und sind nicht parallel.", q, p)
        self.sag("Das Vektorprodukt der Richtungen steht senkrecht auf beiden. Damit bauen Sie eine Ebene, die g enthält und parallel zu h ist.", r, z[0])
        self.sag("Nun brauchen Sie nur noch den Abstand eines Punkts von h zu dieser Ebene. Er ist vier.", z[1], unter="Nun brauchen Sie nur noch den Abstand eines Punkts von h zu dieser Ebene. Er ist 4.")
        self.teil("Welcher Weg passt?")
        G, Z = tabelle([["gesucht", "Weg"], ["Punkt, Gerade", "Ebene senkrecht zu $g$"], ["parallele Geraden", "Punkt von $h$ wählen"], ["windschiefe Geraden", "Ebene durch $g$, parallel zu $h$"]], (-1.2, .6), (4.4, 6.2), .85, 34)
        self.sag("Prüfen Sie darum immer zuerst die Lage.", [G, *Z[0]])
        self.sag("Je nachdem wählen Sie die passende Hilfsebene.", [*Z[1]], [*Z[2]], [*Z[3]])
        self.heft("(1)  Abstand von $P(4|1|1)$ zur Geraden durch den", "Ursprung mit der Richtung $(1|1|1)$?", "(2)  Abstand der $x_{1}$-Achse von der Geraden durch $(0|0|5)$", "mit der Richtung $(0|1|0)$?")
        self.sag("Jetzt Sie: Bestimmen Sie beide Abstände. Halten Sie das Video dafür an.")
        self.denkpause()
        L = gut("$3t = 6$,   $F(2|2|2)$,   Abstand  $\\sqrt{6} \\approx 2,45$", "windschief, $\\vec{n} = (0|0|1)$:   Abstand 5", y=-.7, d=1.05)
        self.sag("Die Hilfsebene liefert t gleich zwei. Der Abstand ist die Wurzel aus sechs.", L[0], unter="Die Hilfsebene liefert t gleich 2. Der Abstand ist die Wurzel aus 6.")
        self.sag("Die zweite Gerade verläuft genau fünf über der ersten Achse.", L[1], unter="Die zweite Gerade verläuft genau 5 über der ersten Achse.")
        k, m = self.kasten("Abstände von Geraden", "Punkt: Hilfsebene senkrecht zu $g$", "parallel: einen Punkt wählen", "windschief: Normalenvektor mit Vektorprodukt")
        self.sag("Merke: Eine Hilfsebene macht aus jedem Abstand eine bekannte Aufgabe.", k, m[0])
        self.sag("Prüfen Sie zuerst, wie die Geraden liegen.", m[1], m[2], pause=.8)
