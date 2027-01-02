"""P8-2.2 Brechung und Sammellinse"""
from physik import *


class P8_2_2(Physik):
    nummer, titel = "P8-2.2", "Brechung und Sammellinse"
    kurz, code = "Wenn Licht abknickt", "WC3HX"

    def inhalt(self):
        def spiegel(A, B, d): A, B, d = pt(*A), pt(*B), np.array([*d, 0]); n = int(np.linalg.norm(B - A) / .25); return VGroup(Line(A, B, color=DUNKEL, stroke_width=8), *[Line(A + (B - A) * (i + .5) / n, A + (B - A) * (i + .5) / n + d, color=GRAU, stroke_width=3) for i in range(n)])
        def strahl(A, B, farbe=ROT, w=6, wo=.55): A, B = pt(*A[:2]), pt(*B[:2]); return VGroup(Line(A, B, color=farbe, stroke_width=w), pfeil(A + (B - A) * wo - .42 * (B - A) / np.linalg.norm(B - A), A + (B - A) * wo, farbe, w, .28))
        def winkel_(P, a, b, farbe, r=.9): return Arc(r, a * DEGREES, (b - a) * DEGREES, arc_center=pt(*P), color=farbe, stroke_width=6)

        groessen(α=LAENGE, β=KRAFT, f=GRUEN, l=GRUEN)
        self.teil("Licht knickt ab")
        P = (-3, .2); wa = Rectangle(width=5.8, height=2.4, stroke_width=0, fill_color=BLAU, fill_opacity=.22).move_to(pt(-3, -1)); gr = Line(pt(-5.9, .2), pt(-.1, .2), color=DUNKEL, stroke_width=5); lo = DashedLine(pt(-3, 2.5), pt(-3, -2.1), color=GRAU, stroke_width=4); be_ = np.degrees(np.arcsin(np.sin(50 * DEGREES) / 1.33)); e = strahl(polar(pt(*P), 2.9, 140), P); g_ = strahl(P, polar(pt(*P), 2.5, 270 + be_)); w1, w2 = winkel_(P, 90, 140, LAENGE), winkel_(P, 270, 270 + be_, KRAFT); n = [ph("Luft", 32).move_to(pt(-.8, .55)), ph("Wasser", 32).move_to(pt(-.9, -.15)), ph("$α$", 36).move_to(polar(pt(*P), 1.25, 114)), ph("$β$", 36).move_to(polar(pt(*P), 1.3, 270 + be_ / 2))]
        w = pz("Luft in Wasser oder Glas:", "zum Lot hin,  $β < α$", "Wasser oder Glas in Luft:", "vom Lot weg", "senkrecht:  kein Knick", x=.5, y=1.7, d=.9, g=36)
        self.sag("Licht läuft schräg aus der Luft ins Wasser.", [wa, gr, lo, n[0], n[1]], Create(e))
        self.sag("An der Grenze ändert es seine Richtung. Das heißt Brechung. Der Winkel im Wasser ist kleiner, der Strahl knickt zum Lot hin.", [Create(g_), FadeIn(w1), FadeIn(w2), FadeIn(n[2]), FadeIn(n[3])], [w[0], w[1]])
        self.sag("Umgekehrt, aus dem Wasser in die Luft, knickt er vom Lot weg.", [w[2], w[3]])
        self.sag("Trifft Licht senkrecht auf die Grenze, geht es gerade weiter.", w[4])
        self.teil("Die auftauchende Münze")
        ta = VMobject(color=DUNKEL, stroke_width=8).set_points_as_corners([pt(-5.2, .95), pt(-5.2, -1.7), pt(-1.4, -1.7), pt(-1.4, .95)]); wa = Rectangle(width=3.75, height=1.85, stroke_width=0, fill_color=BLAU, fill_opacity=.25).move_to(pt(-3.3, -.76)); mu = Ellipse(width=.7, height=.18, color=DUNKEL, stroke_width=3, fill_color=GELB, fill_opacity=1).move_to(pt(-3.7, -1.6)); O = pt(-2.55, .17); M_0 = pt(-3.7, -1.55); ai = np.arctan2(O[0] - M_0[0], O[1] - M_0[1]); ao = np.arcsin(min(.99, 1.33 * np.sin(ai))); En = O + 3.0 * np.array([np.sin(ao), np.cos(ao), 0]); s1, s2 = strahl(M_0, O), strahl(O, En); hi = DashedLine(O, O - 1.75 * np.array([np.sin(ao), np.cos(ao), 0]), color=ROT, stroke_width=4); m2 = mu.copy().set_opacity(.35).move_to(O - 1.55 * np.array([np.sin(ao), np.cos(ao), 0])); ex, ey = En[0] + .55, En[1] + .1; au_ = VGroup(VMobject(color=DUNKEL, stroke_width=5, fill_color=WHITE, fill_opacity=1).set_points_smoothly([pt(ex - .5, ey), pt(ex, ey + .28), pt(ex + .5, ey)]), VMobject(color=DUNKEL, stroke_width=5, fill_color=WHITE, fill_opacity=1).set_points_smoothly([pt(ex - .5, ey), pt(ex, ey - .28), pt(ex + .5, ey)]), Dot(pt(ex, ey), .14, color=DUNKEL))
        w = pz("Licht knickt an der", "Oberfläche vom Lot weg.", "Die Münze scheint", "höher zu liegen.", x=1.3, y=.6, d=.85, g=36)
        self.sag("In einer Tasse liegt eine Münze. Der Rand verdeckt sie, du siehst sie nicht.", [ta, mu, au_])
        self.sag("Gießt du Wasser ein, taucht sie plötzlich auf. An der Oberfläche knickt das Licht vom Lot weg und gelangt über den Rand in dein Auge.", wa, [Create(s1)], [Create(s2), FadeIn(w[0]), FadeIn(w[1])])
        self.sag("Dein Gehirn verlängert den Strahl gerade nach hinten. Deshalb scheint die Münze höher zu liegen.", [Create(hi), FadeIn(m2), FadeIn(w[2]), FadeIn(w[3])])
        self.sag("Auch ein See wirkt dadurch flacher, als er ist. Sei also vorsichtig!")
        self.teil("Die Sammellinse")
        li_ = VGroup(ArcBetweenPoints(pt(-3, -1.9), pt(-3, 1.9), angle=.75, color=DUNKEL, stroke_width=5), ArcBetweenPoints(pt(-3, 1.9), pt(-3, -1.9), angle=.75, color=DUNKEL, stroke_width=5)); fu = VMobject(stroke_width=0, fill_color=BLAU, fill_opacity=.2).set_points_as_corners([*[li_[0].point_from_proportion(t) for t in np.linspace(0, 1, 30)], *[li_[1].point_from_proportion(t) for t in np.linspace(0, 1, 30)]]); ac = DashedLine(pt(-6.3, 0), pt(1.2, 0), color=GRAU, stroke_width=3); Yp = (1.3, .65, 0, -.65, -1.3); ein = [strahl((-6.2, y), (-3, y), ROT, 5) for y in Yp]; aus = [Line(pt(-3, y), pt(1.1, -y * (4.1 - 2.6) / 2.6), color=ROT, stroke_width=5) for y in Yp]; Fp = Dot(pt(-.4, 0), .12, color=GRUEN).set_z_index(5); n = ph("F", 36, GRUEN, True).move_to(pt(-.4, .5)); mf = masse((-3, -2.2), (-.4, -2.2), "$f$", DOWN, GRUEN, 34, 0)
        w = pz("in der Mitte dicker", "als am Rand", "paralleles Licht trifft", "sich im Brennpunkt F", "$f$:  Brennweite", x=1.6, y=1.7, d=.85, g=34)
        self.sag("Eine Sammellinse ist in der Mitte dicker als am Rand.", [fu, li_, ac, w[0], w[1]])
        self.sag("Fällt paralleles Licht auf sie, bricht sie alle Strahlen zur Mitte hin.", [*[Create(s_) for s_ in ein]])
        self.sag("Sie treffen sich in einem Punkt, dem Brennpunkt.", [*[Create(s_) for s_ in aus], FadeIn(Fp), FadeIn(n), FadeIn(w[2]), FadeIn(w[3])])
        self.sag("Der Abstand von der Linse zum Brennpunkt heißt Brennweite.", [mf, w[4]])
        self.sag("Im Brennpunkt wird es sehr heiß. Schau nie mit einer Lupe in die Sonne!")
        self.heft("Lupe und Glas", "(1)  Eine Lupe macht im Sonnenlicht in $15 cm$ Abstand", "den kleinsten Fleck. Gib ihre Brennweite an.", "(2)  Licht geht aus Glas schräg in Luft. Beschreibe den Knick.")
        self.sag("Jetzt du: Halte das Video an und schreibe in dein Heft.")
        self.denkpause()
        L = pz("$f = 15 cm$,  Sonnenlicht ist fast parallel", x=-5.6, y=-1.2) + pgut("vom Lot weg", y=-2.15)
        self.sag("Sonnenlicht kommt fast parallel an. Also ist die Brennweite fünfzehn Zentimeter.", L[0], unter="Sonnenlicht kommt fast parallel an. Also ist die Brennweite 15 cm.")
        self.sag("Aus Glas in Luft knickt das Licht vom Lot weg.", L[1])
        k, m = self.kasten("Brechung", "in Wasser oder Glas hinein:  zum Lot hin", "in die Luft hinaus:  vom Lot weg", "Sammellinse:  paralleles Licht trifft sich im Brennpunkt.")
        self.sag("Merke: Beim Eintritt in Wasser oder Glas knickt Licht zum Lot hin, beim Austritt vom Lot weg.", k, m[0], m[1])
        self.sag("Eine Sammellinse vereinigt paralleles Licht im Brennpunkt.", m[2], pause=.8)
