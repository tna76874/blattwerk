"""P8-1.1 Magnete und ihre Pole"""
from physik import *


class P8_1_1(Physik):
    nummer, titel = "P8-1.1", "Magnete und ihre Pole"
    kurz, code = "Anziehen, abstoßen, teilen", "ER9D4"

    def inhalt(self):
        self.teil("Was zieht ein Magnet an?")
        r = [["wird angezogen", "wird nicht angezogen"], ["Eisennagel", "Goldring"], ["Büroklammer aus Stahl", "Kupferdraht"], ["Kronkorken", "Bleistift aus Holz"]]; G, Z = tabelle(r, (0, .9), (5.4, 5.4), .8, 34); w = pz("nur Eisen, Nickel und Cobalt", x=-5.6, y=-1.5, g=40, fett=True)
        self.sag("Ein Magnet zieht nicht jedes Metall an. Den Eisennagel zieht er an, den Goldring nicht.", [G, *Z[0]], [*Z[1]])
        self.sag("Stahl besteht zum größten Teil aus Eisen. Deshalb haftet die Büroklammer, der Kupferdraht aber nicht.", [*Z[2]], [*Z[3]])
        self.sag("Angezogen werden nur Körper aus Eisen, Nickel oder Cobalt.", w[0])
        self.teil("Nordpol und Südpol")
        Y = (1.7, .35, -1); L_ = [("rechts", "rechts", True), ("rechts", "links", False), ("links", "rechts", False)]; tx = ("ziehen sich an", "stoßen sich ab", "stoßen sich ab")
        R = [VGroup(magnet((-4.7, y), 2.1, .75, a), magnet((-1.2, y), 2.1, .75, b)) for y, (a, b, _) in zip(Y, L_)]; P_ = [VGroup(*([pfeil((-3.6, y), (-3.05, y), ROT, 7, .2), pfeil((-2.3, y), (-2.85, y), ROT, 7, .2)] if z else [pfeil((-5.85, y + .0), (-6.5, y), ROT, 7, .2), pfeil((-.05, y), (.6, y), ROT, 7, .2)])) for y, (_, _, z) in zip(Y, L_)]; tt = [links(ph(t, 36), 1.4, y) for t, y in zip(tx, Y)]; w = pz("An den Polen ist ein Magnet am stärksten.", x=-5.6, y=-2.2, g=36)
        self.sag("Jeder Magnet hat zwei Pole: den Nordpol und den Südpol. Dort ist er am stärksten.", R[0], w[0])
        self.sag("Nordpol und Südpol ziehen sich an.", [P_[0], tt[0]])
        self.sag("Zwei Nordpole stoßen sich ab.", [R[1], P_[1], tt[1]])
        self.sag("Zwei Südpole stoßen sich auch ab. Gleiche Pole stoßen sich ab, verschiedene ziehen sich an.", [R[2], P_[2], tt[2]])
        self.teil("Das Modell der Elementarmagnete")
        rng = np.random.default_rng(4); ka = lambda y: Rectangle(width=5.4, height=1.5, color=DUNKEL, stroke_width=5, fill_color=WHITE, fill_opacity=1).move_to(pt(-3, y)); kl = lambda x, y, a: VGroup(Rectangle(width=.3, height=.2, stroke_width=0, fill_color=WHITE, fill_opacity=1).shift(LEFT * .15), Rectangle(width=.3, height=.2, stroke_width=0, fill_color=DUNKEL, fill_opacity=1).shift(RIGHT * .15), Rectangle(width=.6, height=.2, color=DUNKEL, stroke_width=2)).rotate(a, about_point=ORIGIN).move_to(pt(x, y))
        q_ = [(-5.2 + .88 * i, dy) for i in range(6) for dy in (-.4, 0, .4)]; A = VGroup(ka(1.4), *[kl(x, 1.4 + d_, rng.uniform(0, 6.28)) for x, d_ in q_[::2]]); B = VGroup(ka(-.9), *[kl(x, -.9 + d_, 0) for x, d_ in q_]); n = [text(t, 34, DUNKEL, True).move_to(pt(x, -.9)) for t, x in (("S", -6.05), ("N", .05))]
        w = pz("unmagnetisch:", "durcheinander", "Magnet:", "alle in dieselbe", "Richtung", x=1, y=1.7, d=.82, g=36)
        self.sag("Warum ist Eisen manchmal magnetisch? Stell dir vor, darin stecken winzige Magnete, die Elementarmagnete.")
        self.sag("In gewöhnlichem Eisen liegen sie durcheinander. Ihre Wirkungen heben sich auf.", [A, w[0], w[1]])
        self.sag("Im Magneten zeigen alle in dieselbe Richtung. So entstehen ein Nordpol und ein Südpol.", [B, *n, w[2], w[3], w[4]])
        self.sag("Streichst du mit einem Magneten mehrmals über einen Nagel, ordnen sie sich. Erhitzen oder Hammerschläge bringen sie wieder durcheinander.")
        self.teil("Ein Magnet wird zerteilt")
        gz = magnet((-2.2, 1.3), 5.2, .95); t1, t2 = magnet((-4.1, -.7), 2.6, .95), magnet((-.3, -.7), 2.6, .95); pf = [pfeil((-2.9, .7), (-3.7, -.05), GRAU, 6), pfeil((-1.5, .7), (-.7, -.05), GRAU, 6)]; w = pz("Jedes Stück ist", "wieder ein Magnet", "mit zwei Polen.", x=1.8, y=.9, d=.85, g=36)
        self.sag("Was passiert, wenn du einen Magneten in der Mitte teilst? Bekommst du einen einzelnen Nordpol?", gz)
        self.sag("Nein. Jedes Stück hat wieder zwei Pole.", [*pf, t1, t2, w[0], w[1], w[2]])
        self.sag("Die Elementarmagnete zeigen ja in jedem Stück weiter in dieselbe Richtung.")
        self.heft("Magnetforscher", "(1)  Gib an, was angezogen wird: Ein-Euro-Kern aus Nickel,", "Silberkette, Schraube aus Eisen, Alufolie.", "(2)  Ein Magnet fällt oft auf den Boden und wird schwächer.", "Erkläre das mit dem Modell.")
        self.sag("Jetzt du: Halte das Video an und schreibe in dein Heft.")
        self.denkpause()
        L = pgut("Kern aus Nickel,  Schraube aus Eisen", y=-1.7, g=36) + pz("Elementarmagnete geraten durcheinander.", x=-5.6, y=-2.6, g=36)
        self.sag("Angezogen werden Nickel und Eisen. Silber und Aluminium nicht.", L[0])
        self.sag("Die Stöße bringen die Elementarmagnete durcheinander. Der Magnet wird schwächer.", L[1])
        k, m = self.kasten("Magnete", "Sie ziehen Eisen, Nickel und Cobalt an.", "Gleiche Pole stoßen sich ab, verschiedene ziehen sich an.", "Jedes Bruchstück hat wieder zwei Pole.")
        self.sag("Merke: Gleiche Pole stoßen sich ab, verschiedene ziehen sich an.", k, m[0], m[1])
        self.sag("Einen einzelnen Pol gibt es nicht.", m[2], pause=.8)
