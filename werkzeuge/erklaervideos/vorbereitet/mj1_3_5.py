"""MJ1-3.5 Lage von Geraden und Ebenen"""
from bausteine import *


class MJ1_3_5(Video):
    nummer, titel = "MJ1-3.5", "Lage von Geraden und Ebenen"
    kurz, code = "Schneiden, parallel oder darin", "JAN7C"

    def inhalt(self):
        self.teil("Trifft die Gerade die Ebene?")
        q = reihe(-6, 1.7, "$g$:", vek("x"), "$=$", spalte("1", "2", "1"), "$+\\; t ·$", spalte("2", "-1", "1", farbe=M_), g=38); z = koord("$x_{1} + 2x_{2} + 3x_{3} = 14$", x=.7, y=1.7, g=40) + zl("$(1 + 2t) + 2 · (2 - t) + 3 · (1 + t) = 14$", "$8 + 3t = 14$,   $t = 2$", "$S(5|0|3)$", x=-6, y=.3, d=.95, g=42); [male(v, ("t", M_, None)) for v in z[1:3]]
        self.sag("Eine Gerade und eine Ebene. Gibt es einen gemeinsamen Punkt?", q, z[0])
        self.sag("Setzen Sie die drei Zeilen der Geraden in die Ebenengleichung ein.", z[1])
        self.sag("Lösen Sie nach t auf: t ist zwei. In die Gerade eingesetzt ergibt das den Schnittpunkt.", z[2], z[3], unter="Lösen Sie nach t auf: t ist 2. In die Gerade eingesetzt ergibt das den Schnittpunkt.")
        self.teil("Drei mögliche Fälle")
        eb = lambda x: Polygon(pt(x - 1.5, -.3), pt(x + .9, -.3), pt(x + 1.6, .7), pt(x - .8, .7), color=DUNKEL, stroke_width=4, fill_color=PETROLHELL, fill_opacity=1); B = [VGroup(Line(pt(-5.3, -1.1), pt(-4.75, .2), color=M_, stroke_width=7), eb(-4.8), Line(pt(-4.75, .2), pt(-4, 1.9), color=M_, stroke_width=7), Dot(pt(-4.75, .2), .1, color=DUNKEL)), VGroup(eb(-.9), Line(pt(-2.4, 1.1), pt(.7, 1.6), color=M_, stroke_width=7)), VGroup(eb(3), Line(pt(2, -.1), pt(4.1, .5), color=M_, stroke_width=7))]; n = [[text(a, 34).move_to(pt(x, -1.45)), text(b, 32, GRAU).move_to(pt(x, -2.05))] for a, b, x in (("Schnittpunkt", "$t = 2$", -4.8), ("parallel", "$8 = 14$", -.9), ("liegt darin", "$14 = 14$", 3))]
        self.sag("Gibt es genau ein t, schneiden sie sich in einem Punkt.", [B[0], *n[0]])
        self.sag("Fällt t heraus und bleibt etwas Falsches übrig, ist die Gerade parallel zur Ebene.", [B[1], *n[1]])
        self.sag("Bleibt etwas Wahres übrig, liegt die ganze Gerade in der Ebene.", [B[2], *n[2]])
        self.teil("Und zwei Ebenen?")
        z = koord("$x_{1} + 2x_{2} + 3x_{3} = 14$", "$2x_{1} + 4x_{2} + 6x_{3} = 10$:   parallel", "$2x_{1} + 4x_{2} + 6x_{3} = 28$:   gleich", "$x_{1} - x_{2} + x_{3} = 2$:   Schnittgerade", y=1.8, d=.95, g=42); w = zl("Vergleichen Sie zuerst die Normalenvektoren.", y=-2, g=36, farbe=BLAU)
        self.sag("Bei zwei Ebenen schauen Sie auf die Normalenvektoren, also auf die Zahlen vor den x.", z[0], w[0])
        self.sag("Hier sind sie Vielfache voneinander. Passt die rechte Seite nicht dazu, sind die Ebenen parallel.", z[1])
        self.sag("Ist die ganze Gleichung ein Vielfaches, beschreibt sie dieselbe Ebene. Sonst gibt es eine Schnittgerade.", z[2], z[3])
        self.teil("Ein Mast wirft Schatten")
        R = Raum((3, 6, 4), ort=(-5.1, -.8), e=.6, zahlen=False); P = R.p; ma = Line(P(1, 2, 0), P(1, 2, 4), color=DUNKEL, stroke_width=9); so = DashedLine(P(1, 2, 4), P(3, 6, 0), color=C_, stroke_width=6); sch = Line(P(1, 2, 0), P(3, 6, 0), color=GRAU, stroke_width=10); q = reihe(-.2, 1.8, vek("x"), "$=$", spalte("1", "2", "4"), "$+\\; t ·$", spalte("1", "2", "-2", farbe=C_), g=36); r = koord("Boden:  $x_{3} = 0$", "$4 - 2t = 0$,   $t = 2$", "Schatten der Spitze:  $(3|6|0)$", "Länge:  $\\sqrt{2^{2} + 4^{2}} \\approx 4,5$ (m)", x=-.2, y=.5, d=.82, g=36)
        self.sag("Ein vier Meter hoher Mast steht auf dem Boden. Die Sonnenstrahlen laufen wie eine Gerade durch die Spitze.", [R, ma], [so, q], unter="Ein 4 m hoher Mast steht auf dem Boden. Die Sonnenstrahlen laufen wie eine Gerade durch die Spitze.")
        self.sag("Der Boden ist die Ebene x drei gleich null. Der Schatten der Spitze ist der Schnittpunkt.", r[0], r[1], unter="Der Boden ist die Ebene x 3 gleich 0. Der Schatten der Spitze ist der Schnittpunkt.")
        self.sag("Der Schatten reicht vom Fußpunkt bis dorthin. Er ist etwa vier Komma fünf Meter lang.", [sch, r[2]], r[3], unter="Der Schatten reicht vom Fußpunkt bis dorthin. Er ist etwa 4,5 m lang.")
        self.heft("(1)  Gerade durch $(0|1|2)$ mit Richtung $(1|1|1)$:", "Wo schneidet sie die Ebene  $2x_{1} + x_{2} - x_{3} = 5$?", "(2)  Lage von  $x_{1} - x_{2} + x_{3} = 2$  und  $3x_{1} - 3x_{2} + 3x_{3} = 6$?")
        self.sag("Jetzt Sie: Bestimmen Sie den Schnittpunkt und die Lage der Ebenen. Halten Sie das Video dafür an.")
        self.denkpause()
        L = gut("$2t + (1 + t) - (2 + t) = 5$,   $t = 3$", "$S(3|4|5)$", "Dreifache der ersten Gleichung:  gleich", y=-.2, d=.95)
        self.sag("Einsetzen ergibt zwei Tonnen minus eins gleich fünf, also t gleich drei.", L[0], L[1], unter="Einsetzen ergibt 2t minus 1 gleich 5, also t gleich 3.")
        self.sag("Die zweite Gleichung ist genau das Dreifache. Es ist dieselbe Ebene.", L[2])
        k, m = self.kasten("Lagebeziehungen", "Gerade in die Ebenengleichung einsetzen", "ein $t$: Schnittpunkt,  falsch: parallel,  wahr: darin", "zwei Ebenen: Normalenvektoren vergleichen")
        self.sag("Merke: Einsetzen und auflösen. Das Ergebnis verrät die Lage.", k, m[0], m[1])
        self.sag("Bei zwei Ebenen vergleichen Sie zuerst die Normalenvektoren.", m[2], pause=.8)
