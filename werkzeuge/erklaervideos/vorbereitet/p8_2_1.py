"""P8-2.1 Reflexion und Spiegelbild"""
from physik import *


class P8_2_1(Physik):
    nummer, titel = "P8-2.1", "Reflexion und Spiegelbild"
    kurz, code = "Wohin geht das Licht?", "HA33N"

    def inhalt(self):
        def spiegel(A, B, d): A, B, d = pt(*A), pt(*B), np.array([*d, 0]); n = int(np.linalg.norm(B - A) / .25); return VGroup(Line(A, B, color=DUNKEL, stroke_width=8), *[Line(A + (B - A) * (i + .5) / n, A + (B - A) * (i + .5) / n + d, color=GRAU, stroke_width=3) for i in range(n)])
        def strahl(A, B, farbe=ROT, w=6, wo=.55): A, B = pt(*A[:2]), pt(*B[:2]); return VGroup(Line(A, B, color=farbe, stroke_width=w), pfeil(A + (B - A) * wo - .42 * (B - A) / np.linalg.norm(B - A), A + (B - A) * wo, farbe, w, .28))
        def winkel_(P, a, b, farbe, r=.9): return Arc(r, a * DEGREES, (b - a) * DEGREES, arc_center=pt(*P), color=farbe, stroke_width=6)

        groessen(α=LAENGE, b=KRAFT)
        self.teil("Das Reflexionsgesetz")
        P = (-3.2, -1.3); sp_ = spiegel((-6, -1.3), (-.4, -1.3), (-.15, -.2)); lo = DashedLine(pt(*P), pt(-3.2, 2), color=GRAU, stroke_width=4); e = strahl(polar(pt(*P), 3.4, 135), P); a = strahl(P, polar(pt(*P), 3.4, 45)); w1, w2 = winkel_(P, 90, 135, LAENGE), winkel_(P, 90, 45, LAENGE); n = [ph("Lot", 32).move_to(pt(-3.2, 2.3)), ph("$α$", 38).move_to(polar(pt(*P), 1.3, 112)), ph("$α$", 38).move_to(polar(pt(*P), 1.3, 68)), ph("Spiegel", 32).move_to(pt(-3.2, -1.95))]
        w = pz("Lot:  senkrecht zum Spiegel", "Winkel immer zum Lot messen", "Einfallswinkel", "gleich Reflexionswinkel", x=.2, y=1.5, d=.95, g=36)
        self.sag("Ein Lichtstrahl trifft auf einen Spiegel.", [sp_, n[3], Create(e)])
        self.sag("Zeichne am Auftreffpunkt das Lot. Es steht senkrecht auf dem Spiegel.", [lo, n[0], w[0]])
        self.sag("Den Einfallswinkel misst du zwischen Strahl und Lot, nicht zum Spiegel.", [w1, n[1], w[1]])
        self.sag("Der Strahl wird unter demselben Winkel zurückgeworfen. Das ist das Reflexionsgesetz.", [Create(a), FadeIn(w2), FadeIn(n[2])], [w[2], w[3]])
        self.teil("Winkel berechnen")
        w = pz("Strahl und Spiegel bilden $25 °$.", "$α = 90 ° - 25 ° = 65 °$", "Beide Strahlen bilden zusammen $80 °$.", "$α = 80 ° : 2 = 40 °$", x=-5.6, y=1.7, d=1.1, g=42)
        self.sag("Oft kennst du nur den Winkel zum Spiegel. Hier sind es fünfundzwanzig Grad.", w[0], unter="Oft kennst du nur den Winkel zum Spiegel. Hier sind es 25 Grad.")
        self.sag("Lot und Spiegel bilden neunzig Grad. Also ist der Einfallswinkel fünfundsechzig Grad.", w[1], unter="Lot und Spiegel bilden 90 Grad. Also ist der Einfallswinkel 65 Grad.")
        self.sag("Bilden beide Strahlen zusammen achtzig Grad, dann teilst du durch zwei. Jeder Winkel ist vierzig Grad.", w[2], w[3], unter="Bilden beide Strahlen zusammen 80 Grad, dann teilst du durch 2. Jeder Winkel ist 40 Grad.")
        self.teil("Das Spiegelbild")
        sv = spiegel((-1.5, 2.3), (-1.5, -1.9), (.2, -.15)); g1 = pt(-3.9, 1); g2 = pt(.9, 1); ke = lambda P, o: VGroup(Rectangle(width=.3, height=1.1, color=DUNKEL, stroke_width=4, fill_color=BLAU, fill_opacity=o).move_to(P + DOWN * .55), VMobject(color=DUNKEL, stroke_width=3, fill_color=GELB, fill_opacity=o).set_points_smoothly([P, P + np.array([.14, .2, 0]), P + np.array([0, .5, 0]), P + np.array([-.14, .2, 0]), P])); k1, k2 = ke(g1, 1), ke(g2, .25); au_ = VGroup(VMobject(color=DUNKEL, stroke_width=5, fill_color=WHITE, fill_opacity=1).set_points_smoothly([pt(-5.9, -1.5), pt(-5.4, -1.22), pt(-4.9, -1.5)]), VMobject(color=DUNKEL, stroke_width=5, fill_color=WHITE, fill_opacity=1).set_points_smoothly([pt(-5.9, -1.5), pt(-5.4, -1.78), pt(-4.9, -1.5)]), Dot(pt(-5.4, -1.5), .14, color=DUNKEL)); F = g1 + UP * .25; F2 = g2 + UP * .25; Au = pt(-4.95, -1.45); t_ = (-1.5 - Au[0]) / (F2[0] - Au[0]); Sx = Au + (F2 - Au) * t_; s1, s2 = strahl(F, Sx), strahl(Sx, Au); ve = DashedLine(Sx, F2, color=ROT, stroke_width=4); n = [ph("Kerze", 30).move_to(pt(-3.9, -.45)), ph("Spiegelbild", 30).move_to(pt(.9, -.45))]; mm = [masse((-3.9, 1.85), (-1.5, 1.85), "$b$", UP, KRAFT, 34, 0), masse((-1.5, 1.85), (.9, 1.85), "$b$", UP, KRAFT, 34, 0)]
        w = pz("Das Auge verlängert", "den Strahl geradeaus.", "Das Bild liegt", "scheinbar hinter dem", "Spiegel, gleich weit weg.", x=2.4, y=1.7, d=.85, g=32)
        self.sag("Licht von der Kerze trifft auf den Spiegel und wird in dein Auge geworfen.", [sv, k1, au_, n[0]], [Create(s1)], [Create(s2)])
        self.sag("Dein Gehirn denkt, Licht komme immer geradeaus. Es verlängert den Strahl nach hinten.", [Create(ve), FadeIn(w[0]), FadeIn(w[1])])
        self.sag("So siehst du die Kerze scheinbar hinter dem Spiegel, genauso weit entfernt wie davor.", [k2, n[1], w[2], w[3], w[4]], mm)
        self.teil("Glatt oder rau?")
        s1_ = spiegel((-6, -1), (-1, -1), (-.15, -.2)); al = VGroup(*[strahl((x - 1.1, 1.3), (x, -1), ROT, 4) for x in (-4.6, -3.7, -2.8)], *[strahl((x, -1), (x + 1.1, 1.3), ROT, 4) for x in (-4.6, -3.7, -2.8)]); zk = [(1, -1), (1.5, -.8), (2, -1.1), (2.6, -.75), (3.2, -1.1), (3.8, -.85), (4.4, -1.1), (5, -.85), (5.6, -1)]; ru = VMobject(color=DUNKEL, stroke_width=7).set_points_as_corners([pt(*q) for q in zk]); rs = VGroup(*[VGroup(strahl((x - 1.1, 1.3), (x, y), ROT, 4), strahl((x, y), polar(pt(x, y), 1.9, g_), ROT, 4)) for x, y, g_ in ((2.3, -.93, 88), (3.5, -.97, 35), (4.7, -.97, 62))]); n = [ph(t, 34).move_to(pt(x, 2.05)) for x, t in ((-3.4, "glatt: Glas"), (3.4, "rau: Papier"))]; n2 = [ph(t, 32).move_to(pt(x, -1.75)) for x, t in ((-3.4, "geordnet, ein Bild entsteht"), (2.8, "in alle Richtungen, kein Bild"))]
        self.sag("In einer glatten Glasscheibe kannst du dich sehen. Alle Strahlen werden geordnet zurückgeworfen.", [s1_, n[0]], [al, n2[0]])
        self.sag("Papier ist rau. Jeder Strahl trifft auf eine andere Schräge, das Licht wird gestreut. Es entsteht kein Bild.", [ru, n[1]], [rs, n2[1]])
        self.heft("Vor dem Spiegel", "(1)  Ein Strahl bildet mit dem Spiegel $50 °$.", "Berechne den Reflexionswinkel.", "(2)  Du stehst $2 m$ vor dem Spiegel. Gib an,", "wie weit du von deinem Spiegelbild entfernt bist.")
        self.sag("Jetzt du: Halte das Video an und schreibe in dein Heft.")
        self.denkpause()
        L = pz("$α = 90 ° - 50 ° = 40 °$", "$2 · 2 m = 4 m$", x=-5.6, y=-1.6, d=.95)
        self.sag("Neunzig minus fünfzig sind vierzig. Der Reflexionswinkel ist vierzig Grad.", L[0], unter="90 minus 50 sind 40. Der Reflexionswinkel ist 40 Grad.")
        self.sag("Dein Bild liegt zwei Meter hinter dem Spiegel. Zusammen sind es vier Meter.", L[1], unter="Dein Bild liegt 2 m hinter dem Spiegel. Zusammen sind es 4 m.")
        k, m = self.kasten("Reflexion", "Einfallswinkel gleich Reflexionswinkel", "Beide misst man zum Lot.", "Das Spiegelbild liegt scheinbar hinter dem Spiegel.")
        self.sag("Merke: Einfallswinkel und Reflexionswinkel sind gleich groß.", k, m[0], m[1])
        self.sag("Das Spiegelbild liegt scheinbar so weit hinter dem Spiegel, wie du davor stehst.", m[2], pause=.8)
