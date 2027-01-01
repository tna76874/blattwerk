"""M5-3.1 Geraden und Achsensymmetrie"""
from bausteine import *


class M5_3_1(Video):
    nummer, titel = "M5-3.1", "Geraden und Achsensymmetrie"
    kurz, code = "Senkrecht, parallel und gespiegelt", "3T4HA"

    def inhalt(self):
        self.teil("Senkrecht und parallel")
        a = 20; M = pt(-4.2, .6); g = Line(polar(M, -2.3, a), polar(M, 2.3, a), color=X_, stroke_width=6); h = Line(polar(M, -1.9, a + 90), polar(M, 1.9, a + 90), color=M_, stroke_width=6); R = Winkel(M, polar(M, 1, a), polar(M, 1, a + 90), DUNKEL, r=.55, recht=True); N = [text(t, 36, f).move_to(P) for t, f, P in (("$g$", X_, polar(M, 2.3, a) + UP * .35), ("$h$", M_, polar(M, 1.9, a + 90) + RIGHT * .35))]
        Q = pt(3, .6); p1 = Line(polar(Q, 2.3, a), polar(Q, -2.3, a), color=X_, stroke_width=6).shift(polar(pt(0, 0), .75, a + 90)); p2 = Line(polar(Q, 2.3, a), polar(Q, -2.3, a), color=C_, stroke_width=6).shift(polar(pt(0, 0), .75, a - 90)); ab = [DashedLine(polar(Q + polar(pt(0, 0), .75, a + 90), t, a), polar(Q + polar(pt(0, 0), .75, a - 90), t, a), color=DUNKEL, stroke_width=4, dash_length=.12) for t in (-1.2, 1.2)]; n2 = [text("$g$", 36, X_).next_to(p1.get_start(), UR, buff=.08), text("$k$", 36, C_).next_to(p2.get_start(), UR, buff=.08)]; r = [satz("$g \\perp h$   orthogonal", -6, -2.1, g=38), satz("$g \\parallel k$   parallel", 1, -2.1, g=38)]
        self.sag("Zwei Geraden schneiden sich im rechten Winkel. Dann heißen sie orthogonal oder senkrecht zueinander.", [Create(g), N[0]], [Create(h), N[1]], [R, r[0]])
        self.sag("Haben zwei Geraden überall denselben Abstand, heißen sie parallel. Sie treffen sich nie.", [Create(p1), Create(p2), *n2], ab, r[1])
        self.sag("Das Zeichen für senkrecht steht wie ein umgedrehtes T, das für parallel sind zwei Striche.", hebe(r[0], 1.1), hebe(r[1], 1.1))
        self.teil("Zeichnen mit dem Geodreieck")
        def geo(P, w, s=2.1):
            u = polar(pt(0, 0), 1, w); v = polar(pt(0, 0), 1, w - 90); return VGroup(Polygon(P - u * s, P + u * s, P + v * s, color=ZWEI, stroke_width=4, fill_color=PETROLHELL, fill_opacity=.45), Line(P, P + v * s, color=ZWEI, stroke_width=3), *[Line(P + u * k * .35, P + u * k * .35 + v * .14, color=ZWEI, stroke_width=3) for k in range(-5, 6)])
        g = Line(pt(-6.3, -1.7), pt(.3, -.4), color=X_, stroke_width=6); w = float(np.degrees(np.arctan2(1.3, 6.6))); u = polar(pt(0, 0), 1, w); F = pt(-6.3, -1.7) + u * 3; P = F + polar(pt(0, 0), 1.6, w + 90); k = punkt(P, "$P$", UL, buff=.05); d = geo(F, w + 90); h = Line(F - polar(pt(0, 0), .8, w + 90), P + polar(pt(0, 0), .9, w + 90), color=M_, stroke_width=6); ra = Winkel(F, F + u, P, DUNKEL, r=.45, recht=True); q = Line(P - u * 2.6, P + u * 2.9, color=C_, stroke_width=6); z = zl("Mittellinie auf $g$ legen,", "Kante durch $P$: Senkrechte", "", "Zur Senkrechten wieder", "eine Senkrechte: Parallele", x=1.5, y=1.9, d=.75, g=34)
        self.sag("So zeichnest du eine Senkrechte durch einen Punkt P. Lege die Mittellinie des Geodreiecks auf die Gerade.", [g, k], d, z[0])
        self.sag("Schiebe, bis die lange Kante durch P geht, und ziehe die Linie.", [Create(h), z[1]], [FadeOut(d), ra])
        self.sag("Zeichnest du durch P noch eine Senkrechte zu dieser Linie, hast du die Parallele.", [Create(q), z[3], z[4]])
        self.teil("An einer Achse spiegeln")
        A = [(-5.6, 1.7), (-3.4, 1), (-4.6, -1.3)]; x0 = -2.3; B = [(2 * x0 - x, y) for x, y in A]; ach = DashedLine(pt(x0, 2.5), pt(x0, -2.3), color=DUNKEL, stroke_width=5, dash_length=.2); D1, D2 = vieleck(*A), vieleck(*B, farbe=OCKERHELL); l = [DashedLine(pt(*p), pt(*q), color=ZWEI, stroke_width=3, dash_length=.12) for p, q in zip(A, B)]; z = zl("senkrecht zur Achse", "auf beiden Seiten", "gleich weit", x=2.3, y=1.5, d=.75, g=36); c = [Dot(pt(*p), .09, color=DUNKEL) for p in A + B]
        self.sag("Jetzt spiegeln wir ein Dreieck an einer Achse.", [D1, *c[:3], ach])
        self.sag("Von jeder Ecke gehst du senkrecht zur Achse und auf der anderen Seite gleich weit weiter.", [*[Create(q) for q in l], z[0]], [z[1], z[2], *c[3:]])
        self.sag("Die neuen Ecken verbindest du. Das Spiegelbild ist gleich groß, nur seitenverkehrt.", D2)
        self.teil("Wie viele Symmetrieachsen?")
        f = [vieleck((-6, -.6), (-3.2, -.6), (-3.2, 1.2), (-6, 1.2)), vieleck((-1.7, -.8), (.5, -.8), (.5, 1.4), (-1.7, 1.4), farbe=OCKERHELL), vieleck((2, -.7), (4.6, -.7), (3.3, 1.55), farbe=LILAHELL)]; L = lambda P, Q: DashedLine(pt(*P), pt(*Q), color=ROT, stroke_width=4, dash_length=.14); S_ = [[L((-4.6, 1.5), (-4.6, -.9)), L((-6.3, .3), (-2.9, .3))], [L((-.6, 1.8), (-.6, -1.2)), L((-2.1, .3), (.9, .3)), L((-2, -1.1), (.8, 1.7)), L((-2, 1.7), (.8, -1.1))], [L((3.3, 1.9), (3.3, -1)), L((1.7, -.873), (4.3, .628)), L((4.9, -.873), (2.3, .628))]]; n = [text(t, 36).move_to(pt(x, -1.9)) for t, x in (("2 Achsen", -4.6), ("4 Achsen", -.6), ("3 Achsen", 3.3))]
        self.sag("Manche Figuren passen beim Falten genau auf sich selbst. Die Faltlinie heißt Symmetrieachse.", f)
        self.sag("Ein Rechteck hat zwei Achsen. Die Diagonalen gehören nicht dazu!", [*[Create(q) for q in S_[0]], n[0]], unter="Ein Rechteck hat 2 Achsen. Die Diagonalen gehören nicht dazu!")
        self.sag("Beim Quadrat gehen auch die Diagonalen, das sind vier. Ein Dreieck mit drei gleichen Seiten hat drei.", [*[Create(q) for q in S_[1]], n[1]], [*[Create(q) for q in S_[2]], n[2]], unter="Beim Quadrat gehen auch die Diagonalen, das sind 4. Ein Dreieck mit drei gleichen Seiten hat 3.")
        self.heft("Bestimme die Anzahl der Symmetrieachsen.", "(1)  Buchstabe H     (2)  Buchstabe N     (3)  Kreis")
        b = [text(t, 110, DUNKEL, True).move_to(pt(x, .2)) for t, x in (("H", -5), ("N", -1.6))]; kr = Circle(.75, color=DUNKEL, stroke_width=7).move_to(pt(2.8, .2))
        self.sag("Jetzt du: Wie viele Symmetrieachsen haben der Buchstabe H, der Buchstabe N und ein Kreis? Halte das Video dafür an.", [*b, kr])
        self.denkpause()
        L_ = [text(t + " ✓", 38, GRUEN, True).move_to(pt(x, -1.5)) for t, x in (("2", -5), ("keine", -1.6), ("unendlich viele", 2.8))]
        self.sag("Das H hat zwei Achsen, das N gar keine.", [L_[0], *[Create(q) for q in (L((-5, 1.1), (-5, -.8)), L((-6, .2), (-4, .2)))]], L_[1], unter="Das H hat 2 Achsen, das N gar keine.")
        self.sag("Beim Kreis ist jede Gerade durch den Mittelpunkt eine Achse. Das sind unendlich viele.", [*[Create(L((2.8 - 1.1 * np.cos(w), .2 - 1.1 * np.sin(w)), (2.8 + 1.1 * np.cos(w), .2 + 1.1 * np.sin(w)))) for w in (0, PI / 4, PI / 2, 3 * PI / 4)], L_[2]])
        k, m = self.kasten("Geraden und Symmetrie", "Orthogonal: rechter Winkel,  $g \\perp h$", "Parallel: überall gleicher Abstand,  $g \\parallel h$", "Spiegeln: senkrecht zur Achse, gleich weit")
        self.sag("Merke: Orthogonale Geraden bilden einen rechten Winkel, parallele haben überall denselben Abstand.", k, m[0], m[1])
        self.sag("Punkt und Spiegelpunkt liegen sich senkrecht zur Achse gegenüber, gleich weit entfernt.", m[2], pause=.8)
