"""P7-3.1 Sehen und Lichtausbreitung"""
from physik import *


class P7_3_1(Physik):
    nummer, titel = "P7-3.1", "Sehen und Lichtausbreitung"
    kurz, code = "Der Weg des Lichts ins Auge", "NT9A4"

    def inhalt(self):
        def lampe(x, y, r=.24): return VGroup(Circle(r, color=DUNKEL, stroke_width=4, fill_color=GELB, fill_opacity=1).move_to(pt(x, y)), *[Line(polar(pt(x, y), r + .08, w), polar(pt(x, y), r + .24, w), color=DUNKEL, stroke_width=4) for w in range(0, 360, 45)]).set_z_index(4)
        def auge(x, y): return VGroup(VMobject(color=DUNKEL, stroke_width=5, fill_color=WHITE, fill_opacity=1).set_points_smoothly([pt(x - .5, y), pt(x, y + .28), pt(x + .5, y)]), VMobject(color=DUNKEL, stroke_width=5, fill_color=WHITE, fill_opacity=1).set_points_smoothly([pt(x - .5, y), pt(x, y - .28), pt(x + .5, y)]), Dot(pt(x, y), .15, color=DUNKEL)).set_z_index(4)

        self.teil("Warum siehst du ein Buch?")
        la = lampe(-4.6, 1.8); bu = VGroup(Rectangle(width=1.5, height=.3, color=DUNKEL, stroke_width=4, fill_color=BLAU, fill_opacity=.6).move_to(pt(-.8, -1.2))).set_z_index(3); au_ = auge(3.6, 1.5); n = [ph(t, 30).move_to(pt(x, y)) for x, y, t in ((-4.6, 1.05, "Lampe"), (-.8, -1.7, "Buch"), (3.6, 2.15, "Auge"))]; p1 = pfeil((-4.25, 1.55), (-1, -.98), GELB, 8, .28); p2 = pfeil((-.6, -.98), (3.05, 1.28), GELB, 8, .28)
        w = pz("Licht fällt auf das Buch und von dort ins Auge.", x=-5.6, y=-2.5, g=36)
        self.sag("Du siehst ein Buch nur, wenn Licht von ihm in dein Auge fällt.", [la, bu, au_, *n])
        self.sag("Die Lampe sendet Licht aus. Es trifft auf das Buch.", GrowArrow(p1))
        self.sag("Das Buch wirft einen Teil des Lichts zurück. Erst wenn es in dein Auge gelangt, siehst du das Buch.", GrowArrow(p2), w[0])
        self.sag("Das Auge sendet nichts aus. Es ist nur der Empfänger.")
        self.teil("Lichtquelle oder beleuchtet?")
        ks = [VGroup(RoundedRectangle(width=5.2, height=3.3, corner_radius=.14, color=DUNKEL, stroke_width=4, fill_color=WHITE, fill_opacity=1).move_to(pt(x, .6)), text(a, 34, DUNKEL, True).move_to(pt(x, 1.8)), *[text(b, 32).move_to(pt(x, 1 - i * .6)) for i, b in enumerate(z)]) for x, a, z in ((-3, "Lichtquelle", ("Sonne", "Kerzenflamme", "Glühwürmchen")), (3, "beleuchteter Körper", ("Mond", "weiße Wand", "Reflektor am Rad")))]
        self.sag("Lichtquellen senden selbst Licht aus: die Sonne, eine Kerze und sogar ein Glühwürmchen.", ks[0])
        self.sag("Andere Körper werden nur beleuchtet. Auch der Mond leuchtet nicht selbst, er wirft Sonnenlicht zurück.", ks[1])
        self.sag("Ohne Lichtquelle siehst du nichts, auch nicht nach langer Zeit.")
        self.teil("Licht läuft geradeaus")
        la = lampe(-5, .5); bl = VGroup(Line(pt(-2, 2.3), pt(-2, 1.1), color=DUNKEL, stroke_width=13), Line(pt(-2, -.1), pt(-2, -1.3), color=DUNKEL, stroke_width=13)); sc = Line(pt(2, 2.3), pt(2, -1.3), color=DUNKEL, stroke_width=8); f = Polygon(pt(-5, .5), pt(2, 1.9), pt(2, -.9), stroke_width=0, fill_color=GELB, fill_opacity=.35).set_z_index(-1); r_ = [pfeil((-5, .5), (2, y), ROT, 5, .22) for y in (1.9, -.9)]; he = Line(pt(2.08, 1.9), pt(2.08, -.9), color=GELB, stroke_width=16); n = [ph(t, 30).move_to(pt(x, -1.65)) for x, t in ((-2, "Blende"), (2, "Schirm"))]
        w = pz("Randstrahlen:", "gerade Linien am", "Rand der Öffnung", x=2.9, y=1.6, d=.8, g=32) + pz("Der Lichtstrahl ist ein Modell. In Wirklichkeit gibt es Lichtbündel.", x=-5.6, y=-2.5, g=34)
        self.sag("Eine Lampe leuchtet durch eine Öffnung auf einen Schirm. Wo wird es hell?", [la, bl, sc, *n])
        self.sag("Licht breitet sich geradlinig aus. Zeichne mit dem Lineal zwei Strahlen durch die Ränder der Öffnung.", [Create(r_[0]), Create(r_[1]), FadeIn(w[0]), FadeIn(w[1]), FadeIn(w[2])])
        self.sag("Zwischen diesen Randstrahlen ist es hell.", [f, he])
        self.sag("Einzelne dünne Strahlen gibt es nicht wirklich. Der Lichtstrahl ist ein Modell, mit dem wir gut zeichnen können.", w[3])
        self.heft("Abends im Bett", "(1)  Beschreibe den Weg des Lichts, wenn du ein Poster siehst.", "(2)  Ordne zu: Fernseher, Spiegel, Blitz, Straßenschild.", "Was ist eine Lichtquelle?")
        self.sag("Jetzt du: Halte das Video an und schreibe in dein Heft.")
        self.denkpause()
        L = pz("Lampe, dann Poster, dann Auge", x=-5.6, y=-1.1) + pgut("Lichtquellen:  Fernseher, Blitz", y=-2, g=38) + pz("beleuchtet:  Spiegel, Straßenschild", x=-5.6, y=-2.8)
        self.sag("Das Licht läuft von der Lampe zum Poster und von dort in dein Auge.", L[0])
        self.sag("Der Fernseher und der Blitz leuchten selbst. Spiegel und Straßenschild werden nur beleuchtet.", L[1], L[2])
        k, m = self.kasten("Sehen", "Licht muss vom Gegenstand ins Auge fallen.", "Lichtquellen leuchten selbst.", "Licht breitet sich geradlinig aus.")
        self.sag("Merke: Du siehst etwas nur, wenn Licht davon in dein Auge fällt.", k, m[0], m[1])
        self.sag("Licht läuft dabei geradeaus.", m[2], pause=.8)
