"""P7-3.3 Schatten"""
from physik import *


class P7_3_3(Physik):
    nummer, titel = "P7-3.3", "Schatten"
    kurz, code = "Wo kein Licht hinkommt", "93FAR"

    def inhalt(self):
        def lampe(x, y, r=.24): return VGroup(Circle(r, color=DUNKEL, stroke_width=4, fill_color=GELB, fill_opacity=1).move_to(pt(x, y)), *[Line(polar(pt(x, y), r + .08, w), polar(pt(x, y), r + .24, w), color=DUNKEL, stroke_width=4) for w in range(0, 360, 45)]).set_z_index(4)
        def auge(x, y): return VGroup(VMobject(color=DUNKEL, stroke_width=5, fill_color=WHITE, fill_opacity=1).set_points_smoothly([pt(x - .5, y), pt(x, y + .28), pt(x + .5, y)]), VMobject(color=DUNKEL, stroke_width=5, fill_color=WHITE, fill_opacity=1).set_points_smoothly([pt(x - .5, y), pt(x, y - .28), pt(x + .5, y)]), Dot(pt(x, y), .15, color=DUNKEL)).set_z_index(4)

        groessen(a=LAENGE)
        self.teil("So entsteht ein Schatten")
        la = lampe(-5, .4); kb = Rectangle(width=.22, height=1.3, color=DUNKEL, stroke_width=4, fill_color=BLAU, fill_opacity=.7).move_to(pt(-2, .4)); wa = Line(pt(2, 2.4), pt(2, -1.7), color=DUNKEL, stroke_width=9); g_ = lambda s: .4 + s * .65 * 7 / 3; r_ = [Line(pt(-5, .4), pt(2, g_(s)), color=ROT, stroke_width=5) for s in (1, -1)]; sr = Polygon(pt(-1.89, 1.05), pt(2, g_(1)), pt(2, g_(-1)), pt(-1.89, -.25), stroke_width=0, fill_color=GRAU, fill_opacity=.25).set_z_index(-1); sb = Line(pt(2.1, g_(1)), pt(2.1, g_(-1)), color=DUNKEL, stroke_width=18); n = [ph(t, 30).move_to(pt(x, -2.05)) for x, t in ((-5, "Lampe"), (-2, "Buch"), (2, "Wand"))]; n2 = ph("Schattenraum", 30).move_to(pt(.3, .4)); w = pz("Randstrahlen", "streifen den", "Rand des Buchs.", "Dazwischen:", "kein Licht", x=2.7, y=1.9, d=.8, g=32)
        self.sag("Ein Buch steht zwischen einer kleinen Lampe und einer Wand.", [la, kb, wa, *n])
        self.sag("Zeichne zwei Strahlen, die den Rand des Buchs gerade noch streifen. Das sind die Randstrahlen.", [Create(r_[0]), Create(r_[1]), FadeIn(w[0]), FadeIn(w[1]), FadeIn(w[2])])
        self.sag("Zwischen ihnen kommt kein Licht an. Dort liegt der Schattenraum.", [sr, n2, w[3], w[4]])
        self.sag("An der Wand siehst du das Schattenbild.", sb)
        self.teil("Wie groß ist der Schatten?")
        la = lampe(-5.2, -1); kb = Line(pt(-3.2, -1), pt(-3.2, 0), color=BLAU, stroke_width=11); wa = Line(pt(.8, -1), pt(.8, 2.5), color=DUNKEL, stroke_width=7); bo = Line(pt(-5.6, -1.02), pt(1.1, -1.02), color=GRAU, stroke_width=4).set_z_index(-2); ra = Line(pt(-5.2, -1), pt(.8, 2), color=ROT, stroke_width=5); sb = Line(pt(.93, -1), pt(.93, 2), color=DUNKEL, stroke_width=16); ms = [masse((-5.2, -1.45), (-3.2, -1.45), "30 cm", DOWN, LAENGE, 30, 0), masse((-5.2, -2.2), (.8, -2.2), "90 cm", DOWN, LAENGE, 30, 0)]
        w = pz("Figur:  $20 cm$ hoch", "$90 : 30 = 3$", "Wand $3$-mal so weit weg", "Schatten $3$-mal so hoch:", "$3 · 20 cm = 60 cm$", x=1.6, y=1.9, d=.9, g=34)
        self.sag("Eine zwanzig Zentimeter hohe Figur steht dreißig Zentimeter vor der Lampe. Die Wand ist neunzig Zentimeter von der Lampe entfernt.", [la, kb, wa, bo, *ms, w[0]], unter="Eine 20 cm hohe Figur steht 30 cm vor der Lampe. Die Wand ist 90 cm von der Lampe entfernt.")
        self.sag("Die Wand ist dreimal so weit weg wie die Figur.", w[1], w[2])
        self.sag("Dann ist auch der Schatten dreimal so hoch, also sechzig Zentimeter.", [Create(ra), FadeIn(sb), FadeIn(w[3]), FadeIn(w[4])], unter="Dann ist auch der Schatten dreimal so hoch, also 60 cm.")
        self.sag("Rückst du die Figur näher an die Lampe, wird der Schatten größer.")
        self.teil("Zwei Lampen")
        L1, L2 = (-5, .95), (-5, -.15); X = -2; Wx = 2; o, u = 1.0, -.2; s_ = lambda p, y: p[1] + (y - p[1]) * (Wx - p[0]) / (X - p[0]); a1, b1, a2, b2 = s_(L1, o), s_(L1, u), s_(L2, o), s_(L2, u)
        la = [lampe(*p) for p in (L1, L2)]; nl = [ph(t, 28).move_to(pt(-5.75, y)) for t, y in (("L1", .95), ("L2", -.15))]; kb = Line(pt(X, o), pt(X, u), color=BLAU, stroke_width=14).set_z_index(3); wa = Line(pt(Wx, 3), pt(Wx, -2.4), color=DUNKEL, stroke_width=7).scale(.95)
        st = [VGroup(*[Line(pt(*p), pt(Wx, s_(p, y)), color=c, stroke_width=4) if c == ROT else DashedLine(pt(*p), pt(Wx, s_(p, y)), color=c, stroke_width=4) for y in (o, u)]) for p, c in ((L1, ROT), (L2, KRAFT))]
        be = lambda y0, y1, c: Rectangle(width=.3, height=abs(y1 - y0), color=DUNKEL, stroke_width=3, fill_color=c, fill_opacity=1).move_to(pt(Wx + .2, (y0 + y1) / 2)); B = [be(a2, a1, "#b9c0cb"), be(a1, b2, DUNKEL), be(b2, b1, "#b9c0cb")]; tx = [links(ph(t, 32), Wx + .55, y) for t, y in (("Halbschatten", (a2 + a1) / 2), ("Kernschatten", (a1 + b2) / 2), ("Halbschatten", (b2 + b1) / 2))]
        self.sag("Nun leuchten zwei Lampen auf das Buch. Jede wirft ihren eigenen Schatten.", [*la, *nl, kb, wa], Create(st[0]), Create(st[1]))
        self.sag("In der Mitte überlappen sie sich. Dort kommt von keiner Lampe Licht an. Das ist der Kernschatten.", [B[1], tx[1]])
        self.sag("Daneben kommt Licht von nur einer Lampe an. Das ist der Halbschatten. Er ist heller.", [B[0], tx[0], B[2], tx[2]])
        self.heft("Schattentheater", "Eine $15 cm$ hohe Figur steht $40 cm$ vor einer Lampe.", "Die Leinwand ist $160 cm$ von der Lampe entfernt.", "(1)  Berechne die Höhe des Schattens.", "(2)  Gib an, wie der Schatten kleiner wird.")
        self.sag("Jetzt du: Halte das Video an und schreibe in dein Heft.")
        self.denkpause()
        L = pz("$160 : 40 = 4$,   $4 · 15 cm = 60 cm$", x=-5.6, y=-1.65) + pgut("Figur näher an die Leinwand", y=-2.6, g=38)
        self.sag("Die Leinwand ist viermal so weit weg. Der Schatten ist also sechzig Zentimeter hoch.", L[0], unter="Die Leinwand ist viermal so weit weg. Der Schatten ist also 60 cm hoch.")
        self.sag("Er wird kleiner, wenn die Figur näher an die Leinwand rückt.", L[1])
        k, m = self.kasten("Schatten", "Randstrahlen begrenzen den Schattenraum.", "Kernschatten:  gar kein Licht", "Halbschatten:  Licht von einem Teil der Lampen")
        self.sag("Merke: Randstrahlen zeigen dir, wo der Schatten liegt.", k, m[0])
        self.sag("Im Kernschatten ist kein Licht, im Halbschatten nur ein Teil davon.", m[1], m[2], pause=.8)
