"""PJ1-3.1 Lorentzkraft und Bahnen"""
from physik import *


class PJ1_3_1(Physik):
    nummer, titel = "PJ1-3.1", "Lorentzkraft und Bahnen"
    kurz, code = "Warum Elektronen im Kreis fliegen", "WX7JM"

    def inhalt(self):
        groessen(B=FELD, v=STROM, F=KRAFT, FL=KRAFT)
        self.teil("Kraft auf eine bewegte Ladung")
        fe = feldraum(-6.2, -1.9, -1.8, 1.9, 6, 5, name="B"); el = ladung((-5.9, .75)); vp = vektor((-5.65, .75), (1.3, 0), "v", STROM, UP, grund=BLAUHELL); E1 = ladung((-4, .75)); fp = vektor((-4, .5), (0, -1.3), "F_L", KRAFT, RIGHT, grund=BLAUHELL)
        w = pz("Strom: viele bewegte Elektronen", "Kraft auf den Draht: Summe der", "Kräfte auf die einzelnen Ladungen", "Lorentzkraft  $F_L$", x=-.6, y=1.6, d=.95)
        self.sag("Auf einen Draht mit Strom wirkt im Magnetfeld eine Kraft. Strom ist aber nichts anderes als bewegte Ladung.", fe, [el, w[0]])
        self.sag("Also wirkt die Kraft auf jede einzelne bewegte Ladung, auch ohne Draht.", [el.animate.move_to(pt(-4, .75)), FadeIn(vp), FadeIn(w[1]), FadeIn(w[2])])
        self.sag("Sie heißt Lorentzkraft und steht senkrecht auf der Bewegung und senkrecht auf dem Feld.", [GrowArrow(fp[0]), FadeIn(fp[1]), FadeIn(w[3])])
        self.teil("Die Richtung: linke Hand für Elektronen")
        ha = hand((-4.3, -.5), ("v", "B", "F_L"), e=.74); w = pz("linke Hand:  Elektronen", "Daumen:  Bewegung $v$", "Zeigefinger:  Feld $B$", "Mittelfinger:  Lorentzkraft $F_L$", "positive Ladung:  umgekehrt", x=-.5, y=1.8, d=.95, g=36)
        self.sag("Die Richtung finden Sie mit drei Fingern der linken Hand. Der Daumen zeigt in die Richtung, in die das Elektron fliegt.", [ha[0], w[0]], [*ha[1], w[1]])
        self.sag("Der Zeigefinger zeigt in Feldrichtung, der Mittelfinger gibt die Lorentzkraft an.", [*ha[2], w[2]], [*ha[3], w[3]])
        self.sag("Es ist dieselbe Regel wie beim Draht, denn dort fließen ebenfalls Elektronen. Auf positive Ladungen wirkt die Kraft genau umgekehrt.", w[4])
        self.teil("Der Betrag")
        w = pz("$F_L = q · v · B$,   wenn $v$ senkrecht zu $B$", "Elektron:  $q = e = 1,6 · 10^{-19} C$", "$v = 2 · 10^{6} m/s$,   $B = 1 mT$", "$F_L = 1,6 · 10^{-19} C · 2 · 10^{6} m/s · 0,001 T$", "$F_L = 3,2 · 10^{-16} N$", x=-5.6, y=2, d=1, g=40)
        self.sag("Je größer Ladung, Geschwindigkeit und Flussdichte, desto größer die Kraft. Es gilt: Die Lorentzkraft ist q mal v mal B.", w[0])
        self.sag("Ein Elektron trägt die Elementarladung. Es fliegt mit zwei Millionen Metern pro Sekunde durch ein Feld von ein Millitesla.", w[1], w[2], unter="Ein Elektron trägt die Elementarladung. Es fliegt mit zwei Millionen Metern pro Sekunde durch ein Feld von 1 mT.")
        self.sag("Die Kraft ist winzig. Aber auch die Masse des Elektrons ist winzig, deshalb wird es stark abgelenkt.", w[3], w[4])
        self.teil("Die Bahn wird ein Kreis")
        fe = feldraum(-6.3, -2.3, -1.7, 2.3, 6, 6, name="B"); M = pt(-4, 0); c = Arc(1.5, PI / 2, -TAU, arc_center=M, color=DUNKEL, stroke_width=5); el = ladung(c.get_start())
        def pf(g): P = polar(M, 1.5, g); return VGroup(pfeil(P, P + polar(ORIGIN, .95, g - 90), STROM), pfeil(P, P + polar(ORIGIN, .85, g + 180), KRAFT))
        p1, p2, p3 = pf(90), pf(-30), pf(210)
        w = pz("$F_L$ immer senkrecht zu $v$:", "nur die Richtung ändert sich,", "der Betrag von $v$ bleibt gleich.", "größeres $v$:  größerer Kreis", "größeres $B$:  kleinerer Kreis", x=-.7, y=1.8, d=.9)
        self.sag("Die Kraft steht immer senkrecht zur Bewegung. Sie macht das Elektron nicht schneller und nicht langsamer, sie lenkt es nur um.", [fe, el, p1, w[0]], [w[1], w[2]])
        self.sag("So entsteht eine Kreisbahn. Die Lorentzkraft zeigt immer zum Mittelpunkt.", [Create(c, rate_func=linear), MoveAlongPath(el, c, rate_func=linear)], [p2, p3])
        self.sag("Schnellere Elektronen fliegen größere Kreise. Ein stärkeres Feld macht die Kreise enger.", w[3], w[4])
        self.teil("Schräg ins Feld: die Schraubenbahn")
        li = VGroup(*[pfeil((-6.4, y), (-.9, y), FELD, 4, .2) for y in (1.3, 0, -1.3)]); bn = ph("$B$", 34, FELD).move_to(pt(-.6, 1.3)); hx = VMobject(color=DUNKEL, stroke_width=5).set_points_smoothly([pt(-6.1 + 4.6 * t + .28 * np.cos(TAU * 5 * t), .85 * np.sin(TAU * 5 * t)) for t in np.linspace(0, 1, 240)]); el = ladung(hx.get_start())
        w = pz("$v$ senkrecht zu $B$:  Kreis", "$v$ parallel zu $B$:  keine Kraft", "schräg:  beides zugleich", "Schraubenbahn", x=.2, y=1.5, d=.95)
        self.sag("Fliegt ein Elektron parallel zu den Feldlinien, wirkt keine Kraft. Es fliegt geradeaus.", [li, bn, w[0]], w[1])
        self.sag("Fliegt es schräg, kommt beides zusammen: ein Kreis und eine gerade Bewegung. Das ergibt eine Schraubenbahn.", [Create(hx, rate_func=linear), MoveAlongPath(el, hx, rate_func=linear), FadeIn(w[2])], w[3])
        self.sag("So laufen Teilchen von der Sonne entlang der Feldlinien zu den Polen der Erde. Dort entstehen Polarlichter.")
        self.heft("Ein Elektron fliegt nach links.", "Das Feld zeigt in die Zeichenebene hinein.", "(1)  Geben Sie die Richtung der Lorentzkraft an.", "(2)  Geben Sie an, wie sich $F_L$ bei doppeltem $v$ ändert.", "(3)  Beschreiben Sie die Bahn bei $v$ parallel zu $B$.")
        self.sag("Jetzt Sie: Nehmen Sie die linke Hand. Halten Sie das Video dafür an.")
        self.denkpause()
        L = pgut("linke Hand: Kraft nach oben", "$F_L$ verdoppelt sich", "gerade Bahn, keine Kraft", y=-1.5, d=.85)
        self.sag("Linke Hand: Der Daumen zeigt nach links, der Zeigefinger in das Bild hinein. Der Mittelfinger zeigt nach oben.", L[0])
        self.sag("Die Kraft ist proportional zur Geschwindigkeit. Parallel zum Feld wirkt keine Kraft.", L[1], L[2])
        k, m = self.kasten("Lorentzkraft", "$F_L = q · v · B$,  senkrecht zu $v$ und zu $B$", "linke Hand: Elektronen,  positive Ladung: umgekehrt", "senkrecht: Kreis,  schräg: Schraubenbahn")
        self.sag("Merke: Auf bewegte Ladungen wirkt im Magnetfeld die Lorentzkraft.", k, m[0], m[1])
        self.sag("Sie ändert die Richtung, aber nie den Betrag der Geschwindigkeit.", m[2], pause=.8)
