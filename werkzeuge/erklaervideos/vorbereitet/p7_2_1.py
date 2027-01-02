"""P7-2.1 Wasser, Eis, Dampf und das Thermometer"""
from physik import *


class P7_2_1(Physik):
    nummer, titel = "P7-2.1", "Wasser, Eis, Dampf und das Thermometer"
    kurz, code = "Von fest bis gasförmig", "W7AD3"

    def inhalt(self):
        groessen(T=KRAFT, l=LAENGE)
        self.teil("Drei Zustände")
        rng = np.random.default_rng(5); O = [(-4.6, "fest", "Eis"), (0, "flüssig", "Wasser"), (4.6, "gasförmig", "Wasserdampf")]
        P = [[(-.66 + .33 * i, -.66 + .33 * j) for i in range(5) for j in range(5)], [(-.72 + .29 * i + rng.uniform(-.05, .05), -.74 + .29 * j + rng.uniform(-.05, .05)) for i in range(6) for j in range(4)], [(-.6, .5), (.3, .62), (.55, -.1), (-.2, -.05), (-.6, -.6), (.35, -.65)]]
        ks = [VGroup(Square(1.9, color=DUNKEL, stroke_width=5, fill_color=WHITE, fill_opacity=1).move_to(pt(x, .9)), *[Dot(pt(x + a, .9 + b), .12, color=X_) for a, b in p], ph(n, 36).move_to(pt(x, 2.25)), ph(m_, 32).move_to(pt(x, -.45))) for (x, n, m_), p in zip(O, P)]
        pf = [[pfeil((a, 1.3), (b, 1.3), ROT, 6), ph(t, 28).move_to(pt((a + b) / 2, 1.65))] for a, b, t in ((-3.4, -1.2, "schmelzen"), (1.2, 3.4, "verdampfen"))]; pr = [[pfeil((b, .5), (a, .5), BLAU, 6), ph(t, 28).move_to(pt((a + b) / 2, .15))] for a, b, t in ((-3.4, -1.2, "erstarren"), (1.2, 3.4, "kondensieren"))]
        w = pz("Wasserdampf:  unsichtbar,   Nebel:  winzige Tröpfchen", x=-5.6, y=-1.6, g=36)
        self.sag("Wasser gibt es fest, flüssig und gasförmig. Das sind die drei Aggregatzustände.", ks[0], ks[1], ks[2])
        self.sag("Erwärmst du Eis, schmilzt es. Erwärmst du Wasser weiter, verdampft es.", pf[0], pf[1])
        self.sag("Beim Abkühlen geht es zurück: Dampf kondensiert, Wasser erstarrt.", pr[1], pr[0])
        self.sag("Vorsicht: Wasserdampf kannst du nicht sehen. Der weiße Nebel über dem Topf besteht aus winzigen Tröpfchen.", w[0])
        self.teil("Eis auf der Heizplatte")
        D = Diagramm((0, 20, 4), (-20, 120, 20), ("Zeit in min", "Temperatur in °C"), (-5.7, -2.3), 6.2, 4.3); ku = VMobject(color=X_, stroke_width=6).set_points_as_corners([D.p(0, -20), D.p(2, 0), D.p(7, 0), D.p(15, 100), D.p(20, 100)]); ma = [Line(D.p(a, y), D.p(b, y), color=ROT, stroke_width=11) for a, b, y in ((2, 7, 0), (15, 20, 100))]
        w = pz("$0 °C$:  Eis schmilzt", "$100 °C$:  Wasser siedet", "Dabei bleibt die", "Temperatur gleich.", x=1.5, y=1.3, d=.95, g=36)
        self.sag("Zerkleinertes Eis wird gleichmäßig erwärmt. Die Temperatur steigt zuerst an.", D, Create(ku))
        self.sag("Bei null Grad Celsius bleibt die Kurve flach. Das Eis schmilzt.", [Create(ma[0]), FadeIn(w[0])], unter="Bei 0 °C bleibt die Kurve flach. Das Eis schmilzt.")
        self.sag("Bei einhundert Grad Celsius bleibt sie wieder flach. Nun siedet das Wasser.", [Create(ma[1]), FadeIn(w[1])], unter="Bei 100 °C bleibt sie wieder flach. Nun siedet das Wasser.")
        self.sag("Es wird weiter geheizt, aber die Temperatur steigt nicht. Die Energie wird für die Änderung des Zustands gebraucht.", [w[2], w[3]])
        self.teil("So entsteht die Skala")
        def th(f): return VGroup(RoundedRectangle(width=.36, height=4.1, corner_radius=.18, color=DUNKEL, stroke_width=4, fill_color=WHITE, fill_opacity=1).move_to(pt(-4.6, .35)), Circle(.38, color=DUNKEL, stroke_width=4, fill_color=ROT, fill_opacity=1).move_to(pt(-4.6, -1.9)))
        g = th(0); Y0, Y1 = -1.0, 2.0; fl = Line(pt(-4.6, -1.7), pt(-4.6, Y0), color=ROT, stroke_width=14); f2 = Line(pt(-4.6, -1.7), pt(-4.6, Y1), color=ROT, stroke_width=14); s0, s1 = [VGroup(Line(pt(-4.35, y), pt(-3.9, y), color=DUNKEL, stroke_width=6), ph(t, 32).next_to(pt(-3.85, y), RIGHT, .1)) for y, t in ((Y0, "$0 °C$"), (Y1, "$100 °C$"))]; st = VGroup(*[Line(pt(-4.35, Y0 + .3 * i), pt(-4.1, Y0 + .3 * i), color=DUNKEL, stroke_width=4) for i in range(1, 10)])
        w = pz("Eiswasser:  $0 °C$", "siedendes Wasser:  $100 °C$", "dazwischen gleich große Schritte", "Flüssigkeit wird warm:", "sie dehnt sich aus und steigt.", x=-1.2, y=1.6, d=.95, g=36)
        self.sag("Ein Thermometer braucht zwei feste Punkte. Der erste liegt in Eiswasser, das sind null Grad Celsius.", [g, fl], [s0, w[0]], unter="Ein Thermometer braucht zwei feste Punkte. Der erste liegt in Eiswasser, das sind 0 °C.")
        self.sag("Der zweite liegt in siedendem Wasser, das sind einhundert Grad Celsius.", [Transform(fl, f2), FadeIn(s1), FadeIn(w[1])], unter="Der zweite liegt in siedendem Wasser, das sind 100 °C.")
        self.sag("Den Abstand teilt man in gleich große Schritte.", [st, w[2]])
        self.sag("Das klappt, weil sich die Flüssigkeit beim Erwärmen ausdehnt. Im dünnen Rohr steigt sie dann deutlich.", [w[3], w[4]])
        self.heft("Ein Thermometer ohne Skala", "Zwischen $0 °C$ und $100 °C$ liegen $12 cm$.", "(1)  Berechne den Abstand für je $10 °C$.", "(2)  Wasser siedet und wird stärker geheizt.", "Gib an, was mit der Temperatur geschieht.")
        self.sag("Jetzt du: Halte das Video an und schreibe in dein Heft.")
        self.denkpause()
        L = pz("$12 cm : 10 = 1,2 cm$", x=-5.6, y=-1.6) + pgut("Sie bleibt gleich, es verdampft nur schneller.", y=-2.55, g=36)
        self.sag("Es sind zehn Schritte, also liegen die Striche ein Komma zwei Zentimeter auseinander.", L[0], unter="Es sind zehn Schritte, also liegen die Striche 1,2 cm auseinander.")
        self.sag("Die Temperatur bleibt bei einhundert Grad Celsius. Das Wasser verdampft nur schneller.", L[1], unter="Die Temperatur bleibt bei 100 °C. Das Wasser verdampft nur schneller.")
        k, m = self.kasten("Wasser und Thermometer", "fest, flüssig, gasförmig", "schmelzen bei $0 °C$, sieden bei $100 °C$", "Dabei bleibt die Temperatur gleich.")
        self.sag("Merke: Eis schmilzt bei null Grad Celsius, und Wasser siedet bei einhundert Grad Celsius.", k, m[0], m[1], unter="Merke: Eis schmilzt bei 0 °C, und Wasser siedet bei 100 °C.")
        self.sag("Solange der Zustand sich ändert, bleibt die Temperatur gleich.", m[2], pause=.8)
