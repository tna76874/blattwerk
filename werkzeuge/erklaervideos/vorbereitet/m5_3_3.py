"""M5-3.3 Kreise und Punktsymmetrie"""
from bausteine import *


class M5_3_3(Video):
    nummer, titel = "M5-3.3", "Kreise und Punktsymmetrie"
    kurz, code = "Zirkel, Radius und die halbe Drehung", "N797E"

    def inhalt(self):
        self.teil("Was ein Kreis ist")
        M = pt(-3.8, .2); b, z_ = zirkel(M, 1.9, 0, 360, DUNKEL, 6); m0 = punkt(M, "$M$", DL); ra = Line(M, polar(M, 1.9, 35), color=X_, stroke_width=7); rn = text("$r$", 38, X_).move_to(polar(M, 1, 35) + UP * .32); d = Line(polar(M, 1.9, 160), polar(M, 1.9, -20), color=C_, stroke_width=7); dn = text("$d$", 38, C_).move_to(polar(M, 1.15, -20) + DOWN * .35); r = zl("alle Punkte gleich weit von $M$", ("Radius $r$", ("r", X_)), ("Durchmesser $d = 2 · r$", ("d=", C_), ("r", X_, 2)), x=-.9, y=1.6, d=1, g=38)
        self.sag("Ein Zirkel sticht in M ein und dreht sich. Der Abstand zu M bleibt dabei immer gleich. So entsteht ein Kreis.", m0, z_, r[0])
        self.sag("Dieser Abstand heißt Radius r.", [Create(ra), rn], r[1])
        self.sag("Der Durchmesser d geht von Rand zu Rand durch M. Er ist doppelt so lang wie der Radius.", [Create(d), dn], r[2])
        self.teil("Innen, außen oder auf dem Kreis?")
        N = Netz((0, 8), (0, 6), .66, ort=(-3.5, -.1)); kr = Circle(2 * .66, color=DUNKEL, stroke_width=6).move_to(N.p(4, 3)); p = [VGroup(N.punkt(*q, f), N.schild(text(f"${t}$", 34, f), *q, d, .1)) for t, q, f, d in (("M", (4, 3), DUNKEL, LEFT), ("A", (6, 3), GRUEN, RIGHT), ("B", (5, 4), X_, LEFT), ("C", (6, 5), ROT, RIGHT))]; r = zl(("$M(4|3)$,   $r = 2$"), ("$A$: Abstand 2, auf dem Kreis", ("A", GRUEN)), ("$B$: Abstand kleiner als 2, innen", ("B", X_)), ("$C$: Abstand größer als 2, außen", ("C", ROT)), x=.3, y=1.7, d=.95, g=36)
        self.sag("Dieser Kreis hat den Mittelpunkt M bei vier, drei und den Radius zwei.", [N, p[0], r[0]], Create(kr))
        self.sag("Ob ein Punkt auf dem Kreis liegt, entscheidet nur sein Abstand zu M. A ist genau zwei entfernt, also auf dem Kreis.", [p[1], r[1]], unter="Ob ein Punkt auf dem Kreis liegt, entscheidet nur sein Abstand zu M. A ist genau 2 entfernt, also auf dem Kreis.")
        self.sag("B ist näher an M, also innen. C ist weiter weg, also außen.", [p[2], r[2]], [p[3], r[3]])
        self.teil("Punktspiegelung: eine halbe Drehung")
        Z = pt(-2.4, .1); A = [(-5.9, .6), (-4.2, 1.9), (-3.6, .9)]; B = [(2 * Z[0] - x, 2 * Z[1] - y) for x, y in A]; D1 = vieleck(*A); D2 = vieleck(*B, farbe=OCKERHELL); li = [DashedLine(pt(*a), pt(*b), color=ZWEI, stroke_width=3, dash_length=.12) for a, b in zip(A, B)]; zp = punkt(Z, "$Z$", DOWN, ROT); r = zl(("Linie durch $Z$,", ("Z", ROT)), "auf der anderen Seite", "gleich weit", x=2.3, y=1.5, d=.75, g=36); dr = D1.copy()
        self.sag("Jetzt spiegeln wir an einem Punkt Z. Von jeder Ecke ziehst du eine Linie durch Z.", [D1, zp], [*[Create(q) for q in li], r[0]])
        self.sag("Auf der anderen Seite gehst du genauso weit. Dort liegt der Bildpunkt.", [r[1], r[2], *[FadeIn(Dot(pt(*q), .09, color=DUNKEL)) for q in B]])
        self.sag("Das Bild sieht aus wie das Original, nur um Z halb gedreht.", [Rotate(dr, PI, about_point=Z)], [FadeOut(dr), FadeIn(D2)])
        self.teil("Punktsymmetrische Figuren")
        f = [text(t, 130, DUNKEL, True).move_to(pt(x, .9)) for t, x in (("S", -5), ("Z", -2), ("A", 1))]; n = [text(t, 34, c).move_to(pt(x, -.7)) for t, x, c in (("ja ✓", -5, GRUEN), ("ja ✓", -2, GRUEN), ("nein ✗", 1, ROT))]; c = [q.copy() for q in f]; r = satz("Tipp: Stell das Blatt auf den Kopf.", -5.8, -1.9, g=36)
        self.sag("Sieht eine Figur nach einer halben Drehung genauso aus, heißt sie punktsymmetrisch.", f, r)
        self.sag("S und Z sehen auf dem Kopf genauso aus.", [Rotate(f[0], PI), Rotate(f[1], PI)], [n[0], n[1]])
        self.sag("Das A nicht. Es ist nur achsensymmetrisch.", Rotate(f[2], PI), n[2])
        self.heft("(1)  Ein Kreis hat $d = 9\\,$cm. Berechne $r$.", "(2)  Gib an, was punktsymmetrisch ist:", "Rechteck, gleichseitiges Dreieck, Buchstabe H")
        self.sag("Jetzt du: Berechne den Radius und entscheide, welche Figuren punktsymmetrisch sind. Halte das Video dafür an.")
        self.denkpause()
        L = gut("$r = 9\\,$cm${}: 2 = 4{,}5\\,$cm", "Rechteck und H", y=-.2, d=1.1)
        self.sag("Der Radius ist die Hälfte, also vier Komma fünf Zentimeter.", L[0], unter="Der Radius ist die Hälfte, also 4,5 Zentimeter.")
        self.sag("Das Rechteck und das H sind punktsymmetrisch. Das Dreieck steht nach der halben Drehung auf der Spitze.", L[1])
        k, m = self.kasten("Kreis und Punktsymmetrie", "Kreis: alle Punkte mit Abstand $r$ von $M$", "Durchmesser: $d = 2 · r$", "Punktsymmetrisch: nach halber Drehung gleich")
        self.sag("Merke: Auf dem Kreis haben alle Punkte denselben Abstand zum Mittelpunkt.", k, m[0], m[1])
        self.sag("Punktsymmetrisch heißt: Nach einer halben Drehung sieht es genauso aus.", m[2], pause=.8)
