"""M9-3.1 Kongruente Figuren"""
from bausteine import *


class M9_3_1(Video):
    nummer, titel = "M9-3.1", "Kongruente Figuren"
    kurz, code = "Wann passen Dreiecke genau aufeinander?", "P7X9C"

    def inhalt(self):
        rolle(a=X_)
        self.teil("Deckungsgleich")
        A, B, C = pt(-5.8, -1), pt(-3, -1), pt(-5, 1); D1 = vieleck(A, B, C); D2 = vieleck(pt(3.4, -1), pt(.6, -1), pt(2.6, 1), farbe=OCKERHELL); w = zl("Kongruent: genau aufeinander zu legen", y=-2, g=38)
        self.sag("Zwei Dreiecke. Passen sie genau aufeinander?", D1, D2)
        self.sag("Dieses musst du erst umklappen.", D2.animate.flip(UP))
        self.sag("Dann kannst du es hinüberschieben.", D2.animate.shift(pt(-5.8, -1) - pt(.6, -1)))
        self.sag("Sie decken sich genau. Solche Figuren heißen kongruent. Seiten und Winkel stimmen überein.", w)
        self.teil("Drei Angaben reichen")
        r = zl("sss:  drei Seiten", "sws:  zwei Seiten und der Winkel dazwischen", "wsw:  eine Seite und zwei Winkel", "Ssw:  zwei Seiten und der Winkel", "gegenüber der größeren", y=1.9, d=.9, g=38); r[4].shift(RIGHT * 1.15 + UP * .2); [faerbe(q[:3], M_) for q in r[:4]]; w = zl("www reicht nicht: gleiche Form, andere Größe", y=-2.6, g=34, farbe=ROT)
        self.sag("Ein Dreieck hat sechs Größen. Um es festzulegen, reichen drei passende.", r[0], r[1])
        self.sag("Das sind die Kongruenzsätze. S steht für Seite, w für Winkel.", r[2], [r[3], r[4]])
        self.sag("Drei Winkel reichen nicht. Damit kannst du das Dreieck beliebig groß zeichnen.", w)
        self.teil("Konstruieren mit drei Seiten")
        e = .62; A = pt(-5.9, -1.5); B = A + RIGHT * 7 * e; C = kreise(A, 5 * e, B, 6 * e)[0]; c_ = strecke(A, B, C_, 7); b1, z1 = zirkel(A, 5 * e, 25, 75); b2, z2 = zirkel(B, 6 * e, 110, 160); P = [punkt(A, "$A$", DL), punkt(B, "$B$", DR), punkt(C, "$C$", UP)]; r = zl("$c = 7$ cm,  $a = 6$ cm,  $b = 5$ cm", "1.  Seite $c$ zeichnen", "2.  Kreis um $A$ mit Radius $b$", "3.  Kreis um $B$ mit Radius $a$", "4.  Schnittpunkt ist $C$", x=-.2, y=1.9, d=.9, g=36)
        self.sag("Zum Beispiel drei Seiten: sieben, sechs und fünf Zentimeter. Beginne mit der längsten.", r[0], [Create(c_), FadeIn(P[0]), FadeIn(P[1]), FadeIn(r[1])], unter="Zum Beispiel drei Seiten: 7, 6 und 5 cm. Beginne mit der längsten.")
        self.sag("Nimm fünf Zentimeter in den Zirkel und stich in A ein. Alle Punkte auf dem Bogen sind fünf Zentimeter entfernt.", [*z1, FadeIn(r[2])], unter="Nimm 5 cm in den Zirkel und stich in A ein. Alle Punkte auf dem Bogen sind 5 cm entfernt.")
        self.sag("Dann sechs Zentimeter um B. Wo sich die Bögen schneiden, liegt C.", [*z2, FadeIn(r[3])], [P[2], r[4]], unter="Dann 6 cm um B. Wo sich die Bögen schneiden, liegt C.")
        self.sag("Verbinden, fertig. Jeder, der so zeichnet, bekommt das gleiche Dreieck.", [Create(strecke(B, C, X_, 7)), Create(strecke(A, C, Y_, 7))])
        self.teil("Vorsicht: zwei Dreiecke möglich")
        A = pt(-5.9, -1.3); g_ = 35; u = polar(pt(0, 0), 1, g_); C0 = A + u * 4.2; f = lot(C0, A, A + RIGHT); h = laenge(C0, f); q = (2.7 ** 2 - h * h) ** .5; B1, B2 = f + LEFT * q, f + RIGHT * q; gl = Line(A, A + RIGHT * 6.4, color=GRAU, stroke_width=4); b_ = strecke(A, C0, Y_, 7); W = Winkel(A, B1, C0, M_, "$α$", r=.9); a1, a2 = strecke(C0, B1, X_, 7), strecke(C0, B2, C_, 7); bo = Arc(2.7, (richtung(C0, B1) - 8) * DEGREES, (richtung(C0, B2) - richtung(C0, B1) + 16) * DEGREES, arc_center=C0, color=ZWEI, stroke_width=3); P = [punkt(A, "$A$", DL), punkt(C0, "$C$", UP), punkt(B1, "$B_{1}$", DOWN), punkt(B2, "$B_{2}$", DOWN)]; r = zl("$b$, $a$ und $α$ gegeben", "$a$ ist kürzer als $b$", "Zwei Dreiecke passen!", x=1.4, y=1.7, d=.95, g=38)
        self.sag("Hier sind zwei Seiten und ein Winkel gegeben. Aber der Winkel liegt der kürzeren Seite gegenüber.", [gl, b_, W, P[0], P[1]], r[0], r[1])
        self.sag("Der Bogen trifft die Gerade zweimal. Es gibt zwei verschiedene Dreiecke.", Create(bo), [a1, P[2]], [a2, P[3], r[2]])
        self.sag("Deshalb muss der Winkel bei Ssw der größeren Seite gegenüberliegen.", hebe(r[2], 1.1))
        self.heft("Welcher Kongruenzsatz passt? Oder reicht es nicht?", "(1)  $b$, $c$ und $α$     (2)  $c$, $α$ und $β$", "(3)  $α$, $β$ und $γ$     (4)  $a$, $b$ und $α$  mit  $a > b$")
        self.sag("Jetzt du: Nenne zu jeder Angabe den passenden Satz. Halte das Video dafür an.")
        self.denkpause()
        L = gut("sws,   denn $α$ liegt zwischen $b$ und $c$", "wsw", "reicht nicht: nur ähnlich", "Ssw,   denn $α$ liegt $a$ gegenüber", y=.1, d=.85, g=36)
        self.sag("Alpha liegt zwischen b und c, also sws. Die zweite Angabe ist wsw.", L[0], L[1])
        self.sag("Drei Winkel reichen nicht. Bei der vierten liegt Alpha der größeren Seite gegenüber: Ssw.", L[2], L[3])
        k, m = self.kasten("Kongruenz", "Kongruent: deckungsgleich", "Dreiecke: sss, sws, wsw, Ssw", "Drei Winkel reichen nicht")
        self.sag("Merke: Kongruente Figuren passen genau aufeinander.", k, m[0])
        self.sag("Bei Dreiecken reichen drei passende Angaben, mindestens eine davon ist eine Seite.", m[1], m[2], pause=.8)
