"""PJ2-2.1 Modelle des Lichts"""
from physik import *


class PJ2_2_1(Physik):
    nummer, titel = "PJ2-2.1", "Modelle des Lichts"
    kurz, code = "Strahl oder Welle?", "W37R7"

    def inhalt(self):
        groessen(λ=LAENGE, c=STROM, f=ZWEI, b=LAENGE)
        self.teil("Das Strahlenmodell")
        la = Dot(pt(-6.1, .4), .16, color=DUNKEL); bu = Rectangle(width=.3, height=1.1, color=DUNKEL, stroke_width=4, fill_color=HELL, fill_opacity=1).move_to(pt(-4.4, .4)); sc = Line(pt(-1.6, -1.9), pt(-1.6, 2.5), color=DUNKEL, stroke_width=8); st = [Line(pt(-6.1, .4), pt(-1.6, .4 + s * 4.5 * h), color=STROM, stroke_width=4) for s in (1, -1) for h in (.36, .44)]; sa = Line(pt(-1.5, .4 - 1.55), pt(-1.5, .4 + 1.55), color=GRAU, stroke_width=14)
        w = pz("Licht läuft geradeaus.", "erklärt Schatten, Spiegel, Linsen", "einfach und im Alltag völlig ausreichend", x=-1, y=1.6, d=.95, g=36)
        self.sag("Licht kann man sich als Strahlen vorstellen. Sie laufen geradeaus.", [la, *[Create(q) for q in st], w[0]])
        self.sag("Damit erklären Sie, warum hinter einem Hindernis ein Schatten entsteht.", [bu, sc, sa, w[1]])
        self.sag("Für Spiegel, Linsen und Schatten genügt dieses Modell völlig.", w[2])
        self.teil("Wo der Strahl versagt")
        def spalt(y, o, B, t):
            return VGroup(Line(pt(-4.6, y + .85), pt(-4.6, y + o), color=DUNKEL, stroke_width=10), Line(pt(-4.6, y - o), pt(-4.6, y - .85), color=DUNKEL, stroke_width=10), Polygon(pt(-6.3, y + o), pt(-4.6, y + o), pt(-1.7, y + B), pt(-1.7, y - B), pt(-4.6, y - o), pt(-6.3, y - o), stroke_width=0, fill_color=GELB, fill_opacity=.75).set_z_index(-1), Line(pt(-1.7, y - .95), pt(-1.7, y + .95), color=DUNKEL, stroke_width=6), text(t, 26).move_to(pt(-4, y - 1.15)))
        g1, g2 = spalt(1.5, .3, .32, "Spalt 1 mm breit"), spalt(-.9, .05, .75, "Spalt 0,01 mm breit")
        w = pz("breiter Spalt:  schmaler Fleck", "sehr enger Spalt:  breiter Fleck!", "Strahlen müssten schmaler werden.", "Das ist Beugung, also eine Welle.", x=-1.1, y=1.7, d=.95, g=36)
        self.sag("Laserlicht fällt durch einen Spalt. Auf dem Schirm sieht man einen Fleck, so breit wie der Spalt.", [g1, w[0]])
        self.sag("Macht man den Spalt immer enger, wird der Fleck irgendwann wieder breiter. Das passt nicht zu geraden Strahlen.", [g2, w[1]], w[2])
        self.sag("Es ist Beugung, und die kennen nur Wellen. Licht braucht also ein zweites Modell.", w[3])
        self.teil("Das Wellenmodell")
        w = pz("Licht ist eine elektromagnetische Welle.", "$λ$ von etwa $380 nm$ (violett) bis $780 nm$ (rot)", "erklärt zusätzlich Beugung und Interferenz", "nötig, wenn Öffnungen ähnlich klein sind wie $λ$", x=-5.6, y=1.7, d=1, g=40)
        self.sag("Im Wellenmodell ist Licht eine elektromagnetische Welle. Die Wellenlänge bestimmt die Farbe.", w[0], w[1])
        self.sag("Das Modell erklärt alles, was auch Strahlen erklären, und dazu Beugung und Interferenz.", w[2])
        self.sag("Man braucht es aber nur, wenn die Öffnungen sehr klein sind. Ein gutes Modell ist so einfach wie möglich.", w[3])
        self.teil("Was Laserlicht besonders macht")
        l1 = [welle(-6.2, -1.6, y, .22, 5, 0, STROM, 4) for y in (2, 1.4, .8)]; l2 = [welle(-6.2, -1.6, y, .22, n, p, c, 4) for y, n, p, c in ((-.5, 5, 1, STROM), (-1.1, 7.3, 2.2, FELD), (-1.7, 6, 4, ZWEI))]; nn = [text("Laser", 28, DUNKEL, True).move_to(pt(-3.9, 2.55)), text("Glühlampe", 28, DUNKEL, True).move_to(pt(-3.9, .1))]
        w = pz("Laser:  eine Wellenlänge", "feste Phasenbeziehung:  kohärent", "Glühlampe:  viele Wellenlängen,", "durcheinander:  nicht kohärent", "Interferenz braucht Kohärenz.", x=-1.1, y=1.9, d=.9, g=36)
        self.sag("Laserlicht hat nur eine Wellenlänge, und alle Wellen schwingen im Takt. Man nennt es kohärent.", [*l1, nn[0], w[0]], w[1])
        self.sag("Eine Glühlampe sendet viele Wellenlängen aus, völlig durcheinander.", [*l2, nn[1], w[2]], w[3])
        self.sag("Für ein deutliches Interferenzmuster brauchen Sie kohärentes Licht.", w[4])
        self.heft("Welches Modell brauchen Sie mindestens?", "(1)  Bild einer Lochkamera", "(2)  Streifen hinter zwei sehr engen Spalten", "(3)  Berechnen Sie die Frequenz von Licht mit $500 nm$.")
        self.sag("Jetzt Sie: Wählen Sie immer das einfachste passende Modell. Halten Sie das Video dafür an.")
        self.denkpause()
        L = pgut("Strahlenmodell", "Wellenmodell", y=-.75, d=.8) + pz("$f = \\dfrac{c}{λ} = \\dfrac{3 · 10^{8} m/s}{5 · 10^{-7} m} = 6 · 10^{14} Hz$", x=-5.6, y=-2.45, g=36)
        self.sag("Für die Lochkamera genügen Strahlen. Die Streifen zeigen Interferenz, dafür braucht es Wellen.", L[0], L[1])
        self.sag("Die Frequenz ist Lichtgeschwindigkeit durch Wellenlänge, sechs mal zehn hoch vierzehn Hertz.", L[2], unter="Die Frequenz ist Lichtgeschwindigkeit durch Wellenlänge, 6 mal zehn hoch 14 Hertz.")
        k, m = self.kasten("Modelle des Lichts", "Strahl:  Schatten, Spiegel, Linsen", "Welle:  zusätzlich Beugung und Interferenz", "Das einfachste passende Modell genügt.")
        self.sag("Merke: Das Wellenmodell braucht man bei sehr kleinen Öffnungen.", k, m[0], m[1])
        self.sag("Sonst genügt der Strahl.", m[2], pause=.8)
