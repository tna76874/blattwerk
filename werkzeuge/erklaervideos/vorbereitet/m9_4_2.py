"""M9-4.2 Längen in Figuren und Körpern"""
from bausteine import *


class M9_4_2(Video):
    nummer, titel = "M9-4.2", "Längen in Figuren und Körpern"
    kurz, code = "Rechte Winkel suchen und finden", "9MC7W"

    def inhalt(self):
        rolle(h=M_, d=ZWEI, e=M_, a=X_, s=C_, b=C_, c=Y_)
        self.teil("Zeichne eine Hilfslinie ein")
        k_ = .42; A, B, C = pt(-6, -1.3), pt(-6 + 12 * k_, -1.3), pt(-6 + 6 * k_, -1.3 + 8 * k_); D_ = vieleck(A, B, C); H = pt(C[0], -1.3); T_ = vieleck(H, B, C, farbe=OCKERHELL, deckung=1); hl = Line(H, C, color=M_, stroke_width=7); W = Winkel(H, B, C, GRUEN, r=.4, recht=True); n = [text("12", 34).move_to(pt(H[0], -1.7)), text("10", 34).move_to(pt(-5.1, .6)), text("10", 34).move_to(pt(-1.8, .6)), text("$h$", 36).move_to(pt(H[0] - .3, .1)), text("6", 34, C_).move_to(pt(H[0] + 1.3, -1))]; r = zl("$h^{2} = 10^{2} - 6^{2} = 64$", "$h = 8$", "$A = 12 · 8 : 2 = 48$", x=-.1, y=1.6, d=1, g=42)
        self.sag("Dieses Dreieck ist gleichschenklig, aber nicht rechtwinklig. Wie kommst du an die Höhe?", [D_, *n[:3]])
        self.sag("Zeichne sie ein! Sie halbiert die Grundseite, und es entsteht ein rechtwinkliges Dreieck.", T_, [hl, W, n[3], n[4]])
        self.sag("Die Hypotenuse ist zehn, eine Kathete sechs. Also ist die Höhe acht und die Fläche achtundvierzig.", r[0], r[1], r[2], unter="Die Hypotenuse ist 10, eine Kathete 6. Also ist die Höhe 8 und die Fläche 48.")
        self.teil("Zwei Formeln, die sich lohnen")
        Q = Square(2.4, color=DUNKEL, stroke_width=5, fill_color=BLAUFELD, fill_opacity=1).move_to(pt(-4.9, 1)); dg = Line(pt(-6.1, -.2), pt(-3.7, 2.2), color=ZWEI, stroke_width=7); n1 = [text("$a$", 36).move_to(pt(-4.9, -.5)), text("$a$", 36).move_to(pt(-3.4, 1)), text("$d$", 36).move_to(pt(-5.2, 1.25))]; z1 = zl("$d^{2} = a^{2} + a^{2} = 2a^{2}$", "$d = a · \\sqrt{2}$", x=-6.1, y=-1.3, d=.85, g=36, bis=-.6); G = vieleck((.6, -.2), (3.4, -.2), (2, 2.225), farbe=OCKERHELL, deckung=1); hl = Line(pt(2, -.2), pt(2, 2.225), color=M_, stroke_width=7); n2 = [text("$\\frac{a}{2}$", 38).move_to(pt(2.75, -.65)), text("$a$", 36).move_to(pt(3.1, 1.2)), text("$h$", 36).move_to(pt(1.75, .6))]; z2 = zl("$h^{2} = a^{2} - \\frac{a^{2}}{4} = \\frac{3}{4}a^{2}$", "$h = \\frac{a}{2} · \\sqrt{3}$", x=.5, y=-1.3, d=.95, g=36)
        self.sag("Im Quadrat ist die Diagonale die Hypotenuse. Beide Katheten sind a.", [Q, *n1[:2]], [dg, n1[2]])
        self.sag("Also ist d Quadrat gleich zweimal a Quadrat. Die Diagonale ist a mal Wurzel zwei.", z1[0], z1[1], unter="Also ist d Quadrat gleich zweimal a Quadrat. Die Diagonale ist a mal Wurzel 2.")
        self.sag("Im gleichseitigen Dreieck halbiert die Höhe die Seite. So kommst du auf a Halbe mal Wurzel drei.", [G, hl, *n2], z2[0], z2[1], unter="Im gleichseitigen Dreieck halbiert die Höhe die Seite. So kommst du auf a Halbe mal Wurzel 3.")
        self.teil("Einmal quer durch den Quader")
        P = (-5.4, -1.5); a, b, c = 3.6, 2.2, 1.9; V = quader(P, a, b, c, ("6", "3", "2"), farbe=BLAUFELD); V[:3].set_fill(opacity=.3); v = np.array([b * .36, b * .36, 0]); O = pt(*P); R1 = O + RIGHT * a + v; dl = Line(O, R1, color=ZWEI, stroke_width=7); el = Line(O, R1 + UP * c, color=M_, stroke_width=7); r = zl("Boden:  $d^{2} = 6^{2} + 3^{2} = 45$", "Raum:  $e^{2} = d^{2} + 2^{2} = 49$", "$e = 7$", "kurz:  $e^{2} = a^{2} + b^{2} + c^{2}$", x=-.1, y=1.5, d=1, g=40); n = [text("$d$", 34).move_to((O + R1) / 2 + DOWN * .02 + RIGHT * .5 + DOWN * .15), text("$e$", 34).move_to((O + R1 + UP * c) / 2 + UP * .3)]
        self.sag("Passt ein sieben Zentimeter langer Stift in diese Schachtel? Gesucht ist die Raumdiagonale e.", V, [Create(el), FadeIn(n[1])], unter="Passt ein 7 cm langer Stift in diese Schachtel? Gesucht ist die Raumdiagonale e.")
        self.sag("Gehe in zwei Schritten. Zuerst die Diagonale d am Boden: d Quadrat ist sechsunddreißig plus neun ist fünfundvierzig.", [Create(dl), FadeIn(n[0])], r[0], unter="Gehe in zwei Schritten. Zuerst die Diagonale d am Boden: d Quadrat ist 36 + 9 = 45.")
        self.sag("Sie bildet mit der Höhe wieder ein rechtwinkliges Dreieck. So wird e Quadrat zu neunundvierzig.", r[1], r[2], unter="Sie bildet mit der Höhe wieder ein rechtwinkliges Dreieck. So wird e Quadrat zu 49.")
        self.sag("Der Stift passt genau. Und es gibt eine Abkürzung: alle drei Kanten quadrieren und addieren.", r[3])
        self.teil("Höhen in der Pyramide")
        o = pt(-6, -1.5); u = RIGHT * 3.6; v = np.array([1.5, 1, 0]); E_ = [o, o + u, o + u + v, o + v]; M = (o + o + u + v) / 2; S_ = M + UP * 2.9; m_ = (E_[1] + E_[2]) / 2; ln = [Line(E_[0], E_[1], color=DUNKEL, stroke_width=5), Line(E_[1], E_[2], color=DUNKEL, stroke_width=5), DashedLine(E_[2], E_[3], color=DUNKEL, stroke_width=3), DashedLine(E_[3], E_[0], color=DUNKEL, stroke_width=3), *[Line(E_[i], S_, color=DUNKEL, stroke_width=5) for i in (0, 1, 2)], DashedLine(E_[3], S_, color=DUNKEL, stroke_width=3)]; F = Polygon(M, m_, S_, color=GRAU, stroke_width=3, fill_color=GELB, fill_opacity=.5); hl = Line(M, S_, color=M_, stroke_width=7); hs = Line(m_, S_, color=C_, stroke_width=7); n = [unterlegt(text("$h = 6$", 32).next_to(M + UP * 1, LEFT, buff=.14)), text("$a = 16$", 32).move_to(o + u / 2 + DOWN * .35), text("$h_{s}$", 34, C_).next_to((m_ + S_) / 2, RIGHT, buff=.25), text("8", 30).move_to(M + RIGHT * .5 + DOWN * .24)]; faerbe(n[2], C_); r = zl("$h_{s}^{2} = 6^{2} + 8^{2} = 100$", "$h_{s} = 10$", x=.3, y=1.4, d=1, g=42); [faerbe(q[:2], C_) for q in r]
        self.sag("In der quadratischen Pyramide steht die Höhe h in der Mitte. Wie hoch ist eine Seitenfläche?", [*ln, n[1]], [hl, n[0]])
        self.sag("Suche ein rechtwinkliges Dreieck im Inneren: Höhe, halbe Grundkante und Seitenhöhe.", F, [hs, n[2], n[3]])
        self.sag("Sechsunddreißig plus vierundsechzig ist einhundert. Die Seitenhöhe ist also zehn.", r[0], r[1], unter="36 + 64 = 100. Die Seitenhöhe ist also 10.")
        self.heft("(1)  Quadrat mit $a = 5$ cm: Wie lang ist die Diagonale?", "(2)  Gleichschenkliges Dreieck: Basis 10, Schenkel 13. Höhe?", "(3)  Quader 4, 4 und 7: Wie lang ist die Raumdiagonale?")
        self.sag("Jetzt du: Berechne die drei Längen. Halte das Video dafür an.")
        self.denkpause()
        L = gut("$5 · \\sqrt{2} \\approx 7,07$   (cm)", "$\\sqrt{169 - 25} = 12$", "$\\sqrt{16 + 16 + 49} = \\sqrt{81} = 9$", y=-.1, d=1)
        self.sag("Die Diagonale ist fünf mal Wurzel zwei, ungefähr sieben Komma null sieben Zentimeter.", L[0], unter="Die Diagonale ist 5 mal Wurzel 2, ungefähr 7,07 cm.")
        self.sag("Die Höhe ist zwölf, denn die halbe Basis ist fünf. Die Raumdiagonale ist neun.", L[1], L[2], unter="Die Höhe ist 12, denn die halbe Basis ist 5. Die Raumdiagonale ist 9.")
        k, m = self.kasten("Längen berechnen", "Rechtwinkliges Teildreieck suchen", "Quadrat: $d = a · \\sqrt{2}$", "Quader: $e^{2} = a^{2} + b^{2} + c^{2}$")
        self.sag("Merke: Suche immer ein rechtwinkliges Teildreieck. Oft hilft eine Höhe oder eine Diagonale.", k, m[0])
        self.sag("Für das Quadrat und den Quader gibt es kurze Formeln.", m[1], m[2], pause=.8)
