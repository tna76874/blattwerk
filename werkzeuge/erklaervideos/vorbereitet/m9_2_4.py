"""M9-2.4 Bruchgleichungen und Ungleichungen"""
from bausteine import *


class M9_2_4(Video):
    nummer, titel = "M9-2.4", "Bruchgleichungen und Ungleichungen"
    kurz, code = "Nenner wegbringen, Bereiche ablesen", "NFW3M"

    def inhalt(self):
        self.teil("Weg mit dem Nenner")
        z = [satz("$x + 2 = \\dfrac{15}{x}$", -5.6, 1.7, g=46), satz("$x^{2} + 2x = 15$", -5.6, .5, g=46), satz("$x^{2} + 2x - 15 = 0$", -5.6, -.5, g=46), satz("$x_{1} = -5$,   $x_{2} = 3$", -5.6, -1.5, g=46)]; farbig(z[0], X_, 0, -1); u = text("$|\\,{·}\\,x$", 40, GRAU).move_to(pt(.2, 1.7), aligned_edge=LEFT); w = [satz(t, .6, y, g=38) for t, y in (("$x = -5$:   $-3 = -3$  ✓", .5), ("$x = 3$:   $5 = 5$  ✓", -.5))]
        self.sag("Hier steht x im Nenner. Multipliziere beide Seiten mit x, dann verschwindet der Bruch.", z[0], [u, z[1]])
        self.sag("Achtung: Jeder Summand links wird mit x multipliziert. Jetzt ist es eine quadratische Gleichung.", hebe(z[1], 1.1), z[2])
        self.sag("Die Lösungen sind minus fünf und drei. Mit der Probe siehst du: Beide passen.", z[3], w[0], w[1], unter="Die Lösungen sind −5 und 3. Mit der Probe siehst du: Beide passen.")
        self.teil("Eine Lösung fällt weg")
        z = [satz("$\\dfrac{x^{2} - 3x}{x - 3} = 5$", -5.6, 1.7, g=46), satz("$x^{2} - 3x = 5x - 15$", -5.6, .4, g=46), satz("$x^{2} - 8x + 15 = 0$", -5.6, -.6, g=46), satz("$x_{1} = 3$,   $x_{2} = 5$", -5.6, -1.6, g=46)]; u = text("$|\\,{·}\\,(x - 3)$", 40, GRAU).move_to(pt(-.8, 1.7), aligned_edge=LEFT); w = zl("Nenner für $x = 3$:   $3 - 3 = 0$", "3 ist verboten, also nur $x = 5$", x=.1, y=-.2, d=.9, g=38, farbe=ROT); [faerbe(q, ROT) for q in w]
        self.sag("Hier ist der Nenner x minus drei. Damit multiplizierst du beide Seiten.", z[0], [u, z[1]], unter="Hier ist der Nenner x minus 3. Damit multiplizierst du beide Seiten.")
        self.sag("Die Formel liefert drei und fünf.", z[2], z[3], unter="Die Formel liefert 3 und 5.")
        self.sag("Aber setz die drei in den Nenner ein: Da steht null. Durch null darf man nicht teilen.", w[0], unter="Aber setz die 3 in den Nenner ein: Da steht 0. Durch 0 darf man nicht teilen.")
        self.sag("Die drei ist also keine Lösung. Es bleibt nur die fünf. Darum gehört die Probe immer dazu.", w[1], unter="Die 3 ist also keine Lösung. Es bleibt nur die 5. Darum gehört die Probe immer dazu.")
        self.teil("Wo liegt die Parabel unten?")
        N = Netz((-3, 5), (-5, 4), .52, ort=(-3.9, -.3)); f = lambda x: x * x - 2 * x - 3; K1 = N.kurve(f, -1.8, 3.8, DUNKEL); Ku = N.kurve(f, -1, 3, ROT, breite=11); Ko = [N.kurve(f, -1.8, -1, BLAU, breite=11), N.kurve(f, 3, 3.8, BLAU, breite=11)]; p = [N.punkt(-1, 0, GRUEN), N.punkt(3, 0, GRUEN)]; r = zl("$x^{2} - 2x - 3 < 0$", "Nullstellen:  $-1$ und $3$", "unter der Achse:  $-1 < x < 3$", "$x^{2} - 2x - 3 > 0$", "über der Achse:  $x < -1$ oder $x > 3$", x=-.5, y=1.9, d=.87, g=38); [faerbe(r[i], ROT) for i in (0, 2)]; [faerbe(r[i], BLAU) for i in (3, 4)]
        self.sag("Jetzt eine Ungleichung: Für welche x ist der Term kleiner als null?", [N, K1], r[0], unter="Jetzt eine Ungleichung: Für welche x ist der Term kleiner als 0?")
        self.sag("Berechne die Nullstellen: minus eins und drei. Dort trifft die Parabel die Achse.", r[1], [p[0], p[1]], unter="Berechne die Nullstellen: −1 und 3. Dort trifft die Parabel die Achse.")
        self.sag("Kleiner als null heißt: unter der Achse. Das ist sie zwischen minus eins und drei.", Create(Ku), r[2], unter="Kleiner als 0 heißt: unter der Achse. Das ist sie zwischen −1 und 3.")
        self.sag("Größer als null ist der Term links von minus eins und rechts von drei. Das sind zwei Bereiche.", [Create(q) for q in Ko], [r[3], r[4]], unter="Größer als 0 ist der Term links von −1 und rechts von 3. Das sind zwei Bereiche.")
        self.heft("Löse.", "(1)  $\\frac{18}{x} = 2x$     (2)  $\\frac{20}{x + 1} = x$     (3)  $x^{2} - 9 > 0$")
        self.sag("Jetzt du: Löse die beiden Gleichungen und die Ungleichung. Halte das Video dafür an.")
        self.denkpause()
        L = gut("$18 = 2x^{2}$:   $x_{1} = -3$,   $x_{2} = 3$", "$x^{2} + x - 20 = 0$:   $x_{1} = -5$,   $x_{2} = 4$", "$x < -3$ oder $x > 3$", y=.4, d=1.1)
        self.sag("Die erste wird zu x Quadrat ist neun. Bei der zweiten multiplizierst du mit x plus eins.", L[0], L[1], unter="Die erste wird zu x² = 9. Bei der zweiten multiplizierst du mit x plus 1.")
        self.sag("Die dritte Parabel liegt links von minus drei und rechts von drei über der Achse.", L[2], unter="Die dritte Parabel liegt links von −3 und rechts von 3 über der Achse.")
        k, m = self.kasten("Bruchgleichungen und Ungleichungen", "Mit dem Nenner multiplizieren, dann lösen", "Probe: Nenner darf nicht 0 werden", "Ungleichung: Nullstellen, Skizze, Bereich ablesen")
        self.sag("Merke: Multipliziere mit dem Nenner und mache am Ende die Probe.", k, m[0], m[1])
        self.sag("Ungleichungen löst du mit Nullstellen und einer schnellen Skizze.", m[2], pause=.8)
