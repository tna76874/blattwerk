"""MJ1-3.2 Skalarprodukt und Winkel"""
from bausteine import *


class MJ1_3_2(Video):
    nummer, titel = "MJ1-3.2", "Skalarprodukt und Winkel"
    kurz, code = "Eine Zahl verrät den Winkel", "PPW4D"

    def inhalt(self):
        rolle(a=M_, b=BLAU, α=GRUEN)
        self.teil("Zwei Vektoren, eine Zahl")
        q = reihe(-5.8, 1.3, vek("a", M_), "$·$", vek("b", BLAU), "$=$", spalte("3", "1", "2", farbe=M_), "$·$", spalte("1", "-2", "4", farbe=BLAU), "$=$", "$3 · 1 + 1 · (-2) + 2 · 4$", "$=$", "$9$", g=40); w = zl("zeilenweise multiplizieren, dann addieren", "Das Ergebnis ist eine Zahl, kein Vektor.", y=-.6, d=.9, g=38)
        self.sag("Das Skalarprodukt macht aus zwei Vektoren eine Zahl.", VGroup(*q[:7]))
        self.sag("Multiplizieren Sie Zeile für Zeile und addieren Sie. Hier kommt neun heraus.", VGroup(*q[7:]), w[0], w[1], unter="Multiplizieren Sie Zeile für Zeile und addieren Sie. Hier kommt 9 heraus.")
        self.teil("Null heißt rechter Winkel")
        q = reihe(-5.8, 1.5, spalte("2", "1", "-2", farbe=M_), "$·$", spalte("1", "4", "3", farbe=BLAU), "$=$", "$2 + 4 - 6$", "$=$", "$0$", g=40); S0 = pt(-.1, -.9) + RIGHT * 3; p1, p2 = S0 + RIGHT * 2.2 + UP * .5, S0 + LEFT * .5 + UP * 2.2; V = [Arrow(S0, p1, buff=0, color=M_, stroke_width=7), Arrow(S0, p2, buff=0, color=BLAU, stroke_width=7)]; W = Winkel(S0, p1, p2, GRUEN, r=.55, recht=True); w = zl("$\\vec{a} · \\vec{b} = 0$:   senkrecht, orthogonal", y=-.4, g=40, bis=1.6); u = reihe(-5.8, -1.9, spalte("t", "2", "1", farbe=M_), "$·$", spalte("3", "-1", "-4", farbe=BLAU), "$=$", "$3t - 6$", "$=$", "$0$", "für", "$t = 2$", g=36)
        self.sag("Besonders wichtig ist der Fall null. Dann stehen die Vektoren senkrecht aufeinander.", q, [*[GrowArrow(v) for v in V], FadeIn(W)], w[0], unter="Besonders wichtig ist der Fall 0. Dann stehen die Vektoren senkrecht aufeinander.")
        self.sag("Damit finden Sie auch fehlende Zahlen. Setzen Sie das Skalarprodukt gleich null und lösen Sie nach t auf.", u, unter="Damit finden Sie auch fehlende Zahlen. Setzen Sie das Skalarprodukt gleich 0 und lösen Sie nach t auf.")
        self.teil("Jeden Winkel berechnen")
        z = [satz("$\\cos(α) = \\dfrac{\\vec{a} · \\vec{b}}{|\\vec{a}| · |\\vec{b}|}$", -5.8, 1.6, ("a", M_, None), ("b", BLAU, None), ("α", GRUEN), g=44, z="cos(α)=→a·→b/|→a|·|→b|")]; q = reihe(.2, 1.6, vek("a", M_), "$=$", spalte("2", "2", "1", farbe=M_), ",", vek("b", BLAU), "$=$", spalte("4", "0", "3", farbe=BLAU), g=38); r = zl("$\\vec{a} · \\vec{b} = 8 + 0 + 3 = 11$", "$|\\vec{a}| = \\sqrt{4 + 4 + 1} = 3$,   $|\\vec{b}| = \\sqrt{16 + 0 + 9} = 5$", "$\\cos(α) = \\frac{11}{15}$,   $α \\approx 42,8°$", x=-5.8, y=0, d=.95, g=40)
        self.sag("Für andere Winkel teilen Sie das Skalarprodukt durch die beiden Längen. Das ist der Kosinus.", z[0], q)
        self.sag("Berechnen Sie zuerst das Skalarprodukt, dann die Beträge drei und fünf.", r[0], r[1], unter="Berechnen Sie zuerst das Skalarprodukt, dann die Beträge 3 und 5.")
        self.sag("Elf durch fünfzehn, und mit der Umkehrtaste ungefähr zweiundvierzig Komma acht Grad.", r[2], unter="11 durch 15, und mit der Umkehrtaste ungefähr 42,8°.")
        self.teil("Das Vorzeichen sagt schon viel")
        def zw(x, g_, f): S_ = pt(x, -.7); a, b = S_ + RIGHT * 1.9, polar(S_, 1.9, g_); return VGroup(Arrow(S_, a, buff=0, color=M_, stroke_width=7), Arrow(S_, b, buff=0, color=BLAU, stroke_width=7), Winkel(S_, a, b, f, r=.6, recht=g_ == 90))
        B = [zw(-5.9, 50, GRUEN), zw(-2, 90, GRUEN), zw(2.5, 130, GRUEN)]; n = [text(t, 36).move_to(pt(x, -1.5)) for t, x in (("positiv: spitz", -4.9), ("$0$: rechter Winkel", -1), ("negativ: stumpf", 3))]
        self.sag("Ist das Skalarprodukt positiv, ist der Winkel spitz.", [B[0], n[0]])
        self.sag("Bei null ist es ein rechter Winkel, und bei einem negativen Ergebnis ist er stumpf.", [B[1], n[1]], [B[2], n[2]], unter="Bei 0 ist es ein rechter Winkel, und bei einem negativen Ergebnis ist er stumpf.")
        self.heft("(1)  Sind  $(1|2|2)$  und  $(2|1|-2)$  orthogonal?", "(2)  Berechnen Sie den Winkel zwischen  $(1|0|1)$  und  $(0|1|1)$.")
        self.sag("Jetzt Sie: Die Vektoren sind hier waagrecht geschrieben. Halten Sie das Video dafür an.")
        self.denkpause()
        L = gut("$2 + 2 - 4 = 0$:   ja", "$\\cos(α) = \\frac{1}{\\sqrt{2} · \\sqrt{2}} = \\frac{1}{2}$,   $α = 60°$", y=.1, d=1.15)
        self.sag("Das erste Skalarprodukt ist null, also sind die Vektoren orthogonal.", L[0], unter="Das erste Skalarprodukt ist 0, also sind die Vektoren orthogonal.")
        self.sag("Beim zweiten ist der Kosinus ein Halb. Das sind sechzig Grad.", L[1], unter="Beim zweiten ist der Kosinus ein Halb. Das sind 60°.")
        k, m = self.kasten("Skalarprodukt", "zeilenweise multiplizieren und addieren", "$\\vec{a} · \\vec{b} = 0$:  orthogonal", "$\\cos(α)$: Skalarprodukt durch beide Beträge")
        self.sag("Merke: Das Skalarprodukt ist eine Zahl. Ist sie null, stehen die Vektoren senkrecht.", k, m[0], m[1], unter="Merke: Das Skalarprodukt ist eine Zahl. Ist sie 0, stehen die Vektoren senkrecht.")
        self.sag("Mit den Beträgen bekommen Sie jeden Winkel.", m[2], pause=.8)
