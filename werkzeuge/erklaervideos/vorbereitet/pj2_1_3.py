"""PJ2-1.3 Stehende Wellen"""
from physik import *


class PJ2_1_3(Physik):
    nummer, titel = "PJ2-1.3", "Stehende Wellen"
    kurz, code = "Knoten, Bäuche und Eigenfrequenzen", "DA49K"

    def inhalt(self):
        groessen(λ=LAENGE, L=LAENGE, c=STROM, f=ZWEI, d=LAENGE)
        self.teil("Zwei Wellen treffen sich")
        u = ValueTracker(0); a, b = -6.1, -1.1
        l1 = always_redraw(lambda: welle(a, b, 1.9, .4, 2, -u.get_value())); l2 = always_redraw(lambda: welle(a, b, .7, .4, 2, u.get_value(), M_)); su = always_redraw(lambda: VMobject(color=Y_, stroke_width=7).set_points_smoothly([pt(a + (b - a) * t, -1.1 + .8 * np.sin(TAU * 2 * t) * np.cos(u.get_value())) for t in np.linspace(0, 1, 120)])); kn = [Dot(pt(a + (b - a) * i / 4, -1.1), .11, color=DUNKEL).set_z_index(3) for i in range(5)]
        w = pz("oben:  Welle nach rechts", "Mitte:  Welle nach links", "unten:  die Summe", "Knoten:  immer in Ruhe", "dazwischen Bäuche:  größte Amplitude", x=-.4, y=2.05, d=.92, g=36)
        self.sag("Am Ende eines Seils wird eine Welle zurückgeworfen. Dann laufen zwei gleiche Wellen gegeneinander.", [l1, l2, w[0], w[1]], fahre(u, 0, TAU))
        self.sag("Unten sehen Sie ihre Summe. Sie wandert nicht, sie schwingt nur auf der Stelle: eine stehende Welle.", [su, w[2]], fahre(u, TAU, 3 * TAU))
        self.sag("Manche Stellen bleiben immer in Ruhe. Das sind die Knoten.", [*kn, w[3]], fahre(u, 3 * TAU, 4 * TAU))
        self.sag("In der Mitte zwischen zwei Knoten liegt ein Bauch. Dort ist die Amplitude am größten.", [w[4]], fahre(u, 4 * TAU, 5 * TAU))
        self.teil("Der Abstand der Knoten")
        def steh(x0, x1, y, A, n, f=Y_): return VGroup(*[welle(x0, x1, y, s * A, n / 2, 0, f, 6 if s == 1 else 4).set_stroke(opacity=1 if abs(s) == 1 else .45) for s in (1, -1, .5, -.5)], *[Dot(pt(x0 + (x1 - x0) * i / n, y), .1, color=DUNKEL).set_z_index(3) for i in range(n + 1)])
        S_ = steh(-5.8, -1.3, .9, .8, 3); mm = [masse((-5.8, 0), (-4.3, 0), "$\\dfrac{λ}{2}$", DOWN, LAENGE, 30, .05), masse((-5.8, 2), (-1.3, 2), "$L$", UP, LAENGE, 32, .0)]
        w = pz("Knotenabstand:  $\\dfrac{λ}{2}$", "3 Bäuche auf  $L = 1,5 m$", "$\\dfrac{λ}{2} = <L|1,5 m> : 3 = 0,5 m$,  $λ = 1 m$", "$f = 4 Hz$:  $c = λ · f = <c|4 \\;\\tfrac{'m'}{'s'}>$", x=-.5, y=1.8, d=1.15, g=36)
        self.sag("Benachbarte Knoten haben den Abstand einer halben Wellenlänge. Nicht einer ganzen, das ist der häufigste Fehler.", [S_, mm[0], w[0]])
        self.sag("Auf ein Komma fünf Meter passen hier drei Bäuche. Eine halbe Wellenlänge ist also null Komma fünf Meter, eine ganze ein Meter.", [mm[1], w[1]], w[2], unter="Auf 1,5 m passen hier drei Bäuche. Eine halbe Wellenlänge ist also 0,5 m, eine ganze 1 m.")
        self.sag("Mit der Frequenz ergibt sich wie immer die Geschwindigkeit.", w[3])
        self.teil("Festes und loses Ende")
        e1 = steh(-6, -1.4, 1.2, .55, 3); e2 = VGroup(*[welle(-6, -1.4, -1, s * .55, 1.25, 0, Y_, 6) for s in (1, -1)], *[Dot(pt(-6 + 4.6 * i / 2.5, -1), .1, color=DUNKEL).set_z_index(3) for i in range(3)]); wa = [Line(pt(-1.4, .5), pt(-1.4, 1.9), color=DUNKEL, stroke_width=9), Line(pt(-1.4, -1.8), pt(-1.4, -.2), color=DUNKEL, stroke_width=4)]
        w = pz("festes Ende:  Knoten", "Ein Berg kommt als Tal zurück.", "loses Ende:  Bauch", "Ein Berg kommt als Berg zurück.", x=-.7, y=1.6, d=.95, g=38)
        self.sag("Ist das Seil rechts festgebunden, kann es sich dort nicht bewegen. Am festen Ende liegt ein Knoten.", [e1, wa[0], w[0]], w[1])
        self.sag("Kann das Ende frei an einer Stange gleiten, liegt dort ein Bauch.", [e2, wa[1], w[2]], w[3])
        self.teil("Töne einer Saite")
        R = [steh(-6, -2, y, .42, n) for y, n in ((1.7, 1), (.3, 2), (-1.1, 3))]; nn = [ph(t, 32).move_to(pt(-1.5, y)) for t, y in (("$f_1$", 1.7), ("$f_2$", .3), ("$f_3$", -1.1))]
        w = pz("Grundschwingung:  $L = \\dfrac{λ}{2}$", "$f_1 = \\dfrac{c}{2 · L}$", "$f_2 = 2 · f_1$,   $f_3 = 3 · f_1$", "kürzere Saite:  höherer Ton", x=-.4, y=1.8, d=1.15, g=38)
        self.sag("Eine Saite ist an beiden Enden fest. Es passen nur ganz bestimmte Wellen darauf.", [R[0], nn[0]], [w[0]])
        self.sag("Bei der Grundschwingung ist die Saite eine halbe Wellenlänge lang. Daraus folgt die Frequenz.", w[1])
        self.sag("Die nächsten Schwingungen haben zwei und drei Bäuche, also die doppelte und die dreifache Frequenz.", [R[1], nn[1]], [R[2], nn[2], w[2]])
        self.sag("Verkürzt man die Saite, wird die Wellenlänge kleiner und der Ton höher.", w[3])
        self.heft("Saite mit  $L = 50 cm$,  Grundschwingung  $<f|f_1 = 200 Hz>$", "(1)  Berechnen Sie Wellenlänge und Geschwindigkeit.", "(2)  Geben Sie $f_3$ an.", "(3)  Beschreiben Sie, wo bei $f_3$ die Knoten liegen.")
        self.sag("Jetzt Sie: Eine Skizze hilft. Halten Sie das Video dafür an.")
        self.denkpause()
        L = pgut("$λ = 2 · L = 1 m$,   $c = 1 m · 200 Hz = 200 \\;\\tfrac{'m'}{'s'}$", "$f_3 = 600 Hz$", "an den Enden und bei einem und zwei Dritteln", y=-.9, d=.9, g=36)
        self.sag("Die Wellenlänge ist ein Meter. Mal zweihundert Hertz ergibt das zweihundert Meter pro Sekunde.", L[0], unter="Die Wellenlänge ist 1 m. Mal 200 Hz ergibt das 200 m/s.")
        self.sag("Die dritte Eigenfrequenz ist dreimal so groß, sechshundert Hertz.", L[1], unter="Die dritte Eigenfrequenz ist dreimal so groß, 600 Hz.")
        self.sag("Die Knoten liegen an den Enden sowie bei einem und bei zwei Dritteln der Saite.", L[2])
        k, m = self.kasten("Stehende Wellen", "entstehen aus zwei gegenläufigen Wellen", "Knotenabstand  $\\dfrac{λ}{2}$", "Saite:  $f_n = n · f_1$")
        self.sag("Merke: Zwischen zwei Knoten liegt eine halbe Wellenlänge.", k, m[0], m[1])
        self.sag("Eine Saite schwingt nur mit Vielfachen ihrer Grundfrequenz.", m[2], pause=.8)
