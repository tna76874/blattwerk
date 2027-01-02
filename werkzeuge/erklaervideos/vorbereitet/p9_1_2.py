"""P9-1.2 Lageenergie berechnen"""
from physik import *


class P9_1_2(Physik):
    nummer, titel = "P9-1.2", "Lageenergie berechnen"
    kurz, code = "Masse mal Ortsfaktor mal Höhe", "AKH9C"

    def inhalt(self):
        def wagen(x, y, b=1.5, farbe=BLAUHELL): return VGroup(Rectangle(width=b, height=.55, color=DUNKEL, stroke_width=4, fill_color=farbe, fill_opacity=1).move_to(pt(x, y + .45)), *[Circle(.17, color=DUNKEL, stroke_width=4, fill_color=WHITE, fill_opacity=1).move_to(pt(x + d * b * .3, y + .17)) for d in (-1, 1)])
        def mensch(x, y, h=1.3, farbe=DUNKEL, dreh=0): e = h / 1.3; return VGroup(Circle(.17 * e, color=farbe, stroke_width=5, fill_color=WHITE, fill_opacity=1).move_to(pt(x, y + 1.13 * e)), *[Line(pt(x + a * e, y + b * e), pt(x + c * e, y + d * e), color=farbe, stroke_width=6) for a, b, c, d in ((0, .96, 0, .42), (0, .8, -.24, .5), (0, .8, .24, .5), (0, .42, -.18, 0), (0, .42, .18, 0))]).rotate(dreh * DEGREES, about_point=pt(x, y))
        def boden(x0, x1, y): return Line(pt(x0, y), pt(x1, y), color=GRAU, stroke_width=5)
        def ball(x, y, r=.17, farbe=BLAU): return Circle(r, color=DUNKEL, stroke_width=3, fill_color=farbe, fill_opacity=1).move_to(pt(x, y))

        groessen(E=KRAFT, m=ROT, g=BLAU, h=LAENGE)
        self.teil("Wovon hängt sie ab?")
        bo = boden(-6.3, .4, -1.9); re = [Line(pt(a, y), pt(a + 1.7, y), color=DUNKEL, stroke_width=9) for a, y in ((-5.9, -.7), (-3.7, -.7), (-1.5, .7))]; ki = [VGroup(Rectangle(width=.8, height=.5 * n, color=DUNKEL, stroke_width=4, fill_color=GELB, fill_opacity=1)).move_to(pt(a + .6, y + .25 * n)) for a, y, n in ((-5.9, -.7, 1), (-3.7, -.7, 2), (-1.5, .7, 1))]; ms = [VGroup(DoubleArrow(pt(a + 1.4, -1.9), pt(a + 1.4, y), buff=0, color=LAENGE, stroke_width=4, tip_length=.18, max_stroke_width_to_length_ratio=99, max_tip_length_to_length_ratio=.4)) for a, y in ((-5.9, -.7), (-3.7, -.7), (-1.5, .7))]; w = pz("doppelte Masse:", "doppelte Lageenergie", "doppelte Höhe:", "doppelte Lageenergie", x=1.5, y=1.7, d=.9, g=38)
        self.sag("Eine Kiste steht im Regal. Je höher sie steht, desto mehr Energie hat das Hochheben gekostet.", [bo, re[0], ki[0], ms[0]])
        self.sag("Zwei Kisten übereinander haben doppelt so viel Masse und doppelt so viel Lageenergie.", [re[1], ki[1], ms[1], w[0], w[1]])
        self.sag("Auch bei doppelter Höhe verdoppelt sie sich.", [re[2], ki[2], ms[2], w[2], w[3]])
        self.teil("Die Formel")
        f = pz("$E_{Lage} = m · g · h$", x=-5.6, y=1.7, g=54); e = pz("$m$:  Masse in kg", "$g$:  Ortsfaktor", "$h$:  Höhe in m", x=1.9, y=2, d=.8, g=36); w = pz("Eine Kiste mit $4 kg$ steht $1,5 m$ hoch.  $g ≈ 10 N/kg$", "$E = 4 · 10 · 1,5 = 60$,  also $60 J$", x=-5.6, y=-.9, d=1.1, g=42)
        self.sag("Die Lageenergie ist Masse mal Ortsfaktor mal Höhe.", [f[0], e[0], e[1], e[2]])
        self.sag("Die Kiste hat vier Kilogramm und steht eineinhalb Meter hoch. Für den Ortsfaktor nehmen wir zehn.", w[0], unter="Die Kiste hat 4 Kilogramm und steht eineinhalb Meter hoch. Für den Ortsfaktor nehmen wir 10.")
        self.sag("Vier mal zehn mal eins Komma fünf ist sechzig. Die Lageenergie ist sechzig Joule.", w[1], unter="4 mal 10 mal 1,5 ist 60. Die Lageenergie ist 60 Joule.")
        self.teil("Umstellen")
        A = pz(r"$h = \dfrac{E}{m · g}$", "Ein Ball ($0,5 kg$) hat $20 J$.", r"$h = \dfrac{20}{0,5 · 10} = \dfrac{20}{5} = 4$,  also $4 m$", x=-5.6, y=1.7, d=1.35, g=42); B = pz("genauso:", r"$m = \dfrac{E}{g · h}$", x=2.4, y=1.7, d=1.35, g=42)
        self.sag("Suchst du die Höhe, teilst du die Energie durch Masse mal Ortsfaktor.", A[0])
        self.sag("Ein Ball mit einem halben Kilogramm hat zwanzig Joule Lageenergie. Wie hoch ist er?", A[1], unter="Ein Ball mit einem halben Kilogramm hat 20 Joule Lageenergie. Wie hoch ist er?")
        self.sag("Null Komma fünf mal zehn ist fünf, und zwanzig durch fünf ist vier. Er ist vier Meter hoch.", A[2], unter="0,5 mal 10 ist 5, und 20 durch 5 ist 4. Er ist 4 Meter hoch.")
        self.sag("Genauso findest du die Masse.", B[0], B[1])
        self.teil("Wo ist die Höhe null?")
        ba = Line(pt(-6, .9), pt(-3.2, .9), color=DUNKEL, stroke_width=10); bo = boden(-6.4, -1, -1.7); bl = VGroup(Rectangle(width=.7, height=.55, color=DUNKEL, stroke_width=4, fill_color=GELB, fill_opacity=1).move_to(pt(-4.6, 1.2)), Line(pt(-4.6, 1.48), pt(-4.6, 1.95), color=GRUEN, stroke_width=9)); ms = masse((-2.6, -1.7), (-2.6, .9), "", RIGHT, LAENGE, 34, 0); ml = links(ph("$6 m$", 36), -2.3, -.4); nn = [links(ph(t, 32, GRAU), -6.2, y) for t, y in (("Balkon", .55), ("Hof", -1.4))]; w = pz("Blumentopf mit $3 kg$", "vom Hof aus:", "$3 · 10 · 6 = 180$,  also $180 J$", "vom Balkon aus:  $0 J$", "Nullniveau angeben!", x=-.5, y=1.8, d=.9, g=38)
        self.sag("Ein Blumentopf steht auf dem Balkon. Welche Lageenergie hat er?", [ba, bo, bl, *nn, w[0]])
        self.sag("Das hängt davon ab, wo du die Höhe null festlegst. Vom Hof aus sind es sechs Meter, also einhundertachtzig Joule.", [ms, ml, w[1], w[2]], unter="Das hängt davon ab, wo du die Höhe null festlegst. Vom Hof aus sind es 6 Meter, also 180 Joule.")
        self.sag("Vom Balkon aus ist die Höhe null, also auch die Lageenergie.", w[3])
        self.sag("Deshalb gibst du immer an, wo dein Nullniveau liegt.", w[4])
        self.heft("Hoch hinaus", "(1)  Eine Kletterin ($60 kg$) steigt $12 m$ hoch.", "Berechne ihre zusätzliche Lageenergie.", "(2)  Ein Rucksack bekommt beim Heben um $2 m$ die Energie $160 J$.", "Berechne seine Masse.")
        self.sag("Jetzt du: Halte das Video an und rechne in deinem Heft. Nimm für den Ortsfaktor zehn.", unter="Jetzt du: Halte das Video an und rechne in deinem Heft. Nimm für den Ortsfaktor 10.")
        self.denkpause()
        L = pz("$E = 60 · 10 · 12 = 7200$,  also $7200 J$", x=-5.6, y=-1.6, g=38) + pz("$m = 160 : (10 · 2) = 8$,  also $8 kg$", x=-5.6, y=-2.5, g=38)
        self.sag("Sechzig mal zehn mal zwölf ist siebentausendzweihundert. Es sind siebentausendzweihundert Joule.", L[0], unter="60 mal 10 mal 12 ist 7200. Es sind 7200 Joule.")
        self.sag("Einhundertsechzig durch zwanzig ist acht. Der Rucksack hat acht Kilogramm.", L[1], unter="160 durch 20 ist 8. Der Rucksack hat 8 Kilogramm.")
        k, m = self.kasten("Lageenergie", "$E_{Lage} = m · g · h$", "doppelte Höhe, doppelte Energie", "Die Höhe zählt ab dem Nullniveau.")
        self.sag("Merke: Lageenergie ist Masse mal Ortsfaktor mal Höhe.", k, m[0], m[1])
        self.sag("Die Höhe zählst du ab dem Nullniveau.", m[2], pause=.8)
