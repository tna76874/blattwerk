"""PJ1-4.2 Das Induktionsgesetz"""
from physik import *


class PJ1_4_2(Physik):
    nummer, titel = "PJ1-4.2", "Das Induktionsgesetz"
    kurz, code = "Auf die Änderung kommt es an", "ER9NH"

    def inhalt(self):
        groessen(B=FELD, Φ=Y_, A=LAENGE, U=SPANNUNG, Uind=SPANNUNG)
        self.teil("Der magnetische Fluss")
        def schleife(x, h, t): return VGroup(Line(pt(x, -h), pt(x, h), color=LAENGE, stroke_width=10), ph(t, 32).move_to(pt(x, 1.95)))
        li = [pfeil((-6.4, y), (-1.3, y), FELD, 4, .2) for y in np.linspace(-1.6, 1.6, 7)]; s1 = schleife(-3.9, 1.35, "$A$"); bn = ph("$B$", 34).move_to(pt(-1, 1.6))
        w = pz("$Φ = A · B$", "$A$: Fläche quer zum Feld", "Einheit:  $1 \\,'T' · 'm'^{2} = 1 \\,'Vs'$", "anschaulich: Wie viele Feldlinien", "gehen durch die Schleife?", x=-.4, y=1.7, d=.95, g=36)
        self.sag("Eine Leiterschleife steht im Magnetfeld, hier von der Seite gesehen. Wie viel Feld geht hindurch?", [*li, bn], s1)
        self.sag("Das beschreibt der magnetische Fluss Phi. Er ist Fläche mal Flussdichte.", w[0], w[1], unter="Das beschreibt der magnetische Fluss Φ. Er ist Fläche mal Flussdichte.")
        self.sag("Anschaulich zählt er die Feldlinien durch die Schleife. Die Einheit ist Voltsekunde.", w[3], [w[2], w[4]])
        self.teil("Drei Wege, den Fluss zu ändern")
        q = []
        for i, (x, t) in enumerate(((-4.8, "$B$ ändern"), (0, "$A$ ändern"), (4.8, "drehen"))):
            L_ = [pfeil((x - 1.5, y), (x + 1.5, y), FELD, 4, .17) for y in ((-.9, -.3, .3, .9) if i else (-.9, -.6, -.3, 0, .3, .6, .9))]; z = Line(pt(x, -1.1), pt(x, 1.1), color=LAENGE, stroke_width=9) if i != 1 else Line(pt(x, -.5), pt(x, .5), color=LAENGE, stroke_width=9)
            if i == 2: z.rotate(-60 * DEGREES)
            q.append([*L_, z, ph(t, 34).move_to(pt(x, 1.8))])
        w = pz("In jedem Fall ändert sich die Zahl der Feldlinien in der Schleife.", x=-5.6, y=-2, g=36)
        self.sag("Den Fluss können Sie auf drei Arten ändern. Das Feld wird stärker oder schwächer.", q[0])
        self.sag("Oder die Fläche im Feld ändert sich.", q[1])
        self.sag("Oder die Schleife dreht sich. Parallel zu den Feldlinien ist der Fluss null.", q[2], w[0])
        self.teil("Das Induktionsgesetz")
        w = pz("$U_{ind} = -n · \\dfrac{ΔΦ}{Δt}$", "$n$: Windungen,   $\\dfrac{ΔΦ}{Δt}$: Änderungsrate des Flusses", "$n = 100$,   $Φ$ steigt in $0,5 s$ um $1 mVs$", "$U_{ind} = -100 · \\dfrac{0,001 Vs}{0,5 s} = <U|-0,2 \\;'V'>$", x=-5.6, y=1.9, d=1.3, g=42)
        self.sag("Ändert sich der Fluss, entsteht eine Spannung. Sie ist umso größer, je schneller er sich ändert und je mehr Windungen die Spule hat.", w[0], w[1])
        self.sag("Ein Beispiel: In einer Spule mit einhundert Windungen steigt der Fluss in einer halben Sekunde um eine Millivoltsekunde.", w[2], unter="Ein Beispiel: In einer Spule mit 100 Windungen steigt der Fluss in einer halben Sekunde um eine Millivoltsekunde.")
        self.sag("Die Spannung beträgt dann null Komma zwei Volt, mit negativem Vorzeichen.", w[3], unter="Die Spannung beträgt dann 0,2 V, mit negativem Vorzeichen.")
        self.sag("Achtung: Ein großer Fluss allein reicht nicht. Bleibt er gleich, ist die Spannung null.")
        self.teil("Vom Fluss zur Spannung")
        D1 = Diagramm((0, 6, 1), (0, 3, 1), ("$t$ in s", "$Φ$ in mVs"), (-6, .5), 5.6, 2); D2 = Diagramm((0, 6, 1), (-200, 200, 100), ("$t$ in s", "$U$ in mV"), (-6, -2.9), 5.6, 2.1); z1 = D1.zug((0, 0), (2, 2), (4, 2), (5, 0), (6, 0), farbe=Y_); z2 = [D2.zug(*p, farbe=SPANNUNG) for p in (((0, -100), (2, -100)), ((2, 0), (4, 0)), ((4, 200), (5, 200)), ((5, 0), (6, 0)))]
        w = pz("$n = 100$", "$Φ$ steigt:  $U$ negativ", "$Φ$ bleibt gleich:  $U = 0$", "$Φ$ fällt doppelt so schnell:", "$U$ positiv, doppelt so groß", x=.8, y=1.8, d=.85, g=36)
        self.sag("Im Diagramm heißt Änderungsrate: Steigung. Steigt der Fluss gleichmäßig, ist die Spannung konstant und negativ.", [D1, z1, D2, w[0]], [Create(z2[0]), FadeIn(w[1])])
        self.sag("Bleibt der Fluss gleich, ist die Spannung null.", [Create(z2[1]), FadeIn(w[2])])
        self.sag("Fällt er doppelt so schnell, ist die Spannung doppelt so groß und positiv.", [Create(z2[2]), Create(z2[3]), FadeIn(w[3]), FadeIn(w[4])])
        self.teil("Woher kommt das Minus?")
        ri = VGroup(ellipse(pt(-2.6, 0), 1.3, q=.3).rotate(PI / 2), ph("$<#17324d|'Ring'>$", 30).move_to(pt(-2.6, -1.75))); mg = magnet((-5.5, 0), 1.9, .6); vp = vektor((-5.5, .6), (1.2, 0), None, STROM); gp = vektor((-2.2, 0), (1.2, 0), None, KRAFT); n = text("N", 32, DUNKEL, True).move_to(pt(-3.3, 1.2))
        w = pz("Magnet kommt näher:  Fluss wächst.", "Strom im Ring erzeugt ein Gegenfeld.", "Der Ring weicht aus.", "Lenz:  Der Induktionsstrom wirkt", "seiner Ursache entgegen.", x=-.5, y=1.8, d=.9, g=36)
        self.sag("Ein Magnet nähert sich einem Metallring. Der Fluss durch den Ring wächst.", [ri, mg, vp], w[0])
        self.sag("Die Spannung treibt einen Strom durch den Ring. Er macht den Ring selbst zum Magneten, mit dem Nordpol zum Nordpol.", [n, w[1]])
        self.sag("Der Ring wird abgestoßen. Das ist die Regel von Lenz: Der Induktionsstrom wirkt seiner Ursache entgegen. Darum steht das Minus in der Formel.", [gp, w[2]], [w[3], w[4]])
        self.sag("Wäre es anders, würde sich der Ring selbst immer stärker beschleunigen. Die Energie käme aus dem Nichts.")
        self.heft("Spule mit $n = 50$ Windungen", "Der Fluss steigt in $2 s$ gleichmäßig von $0$ auf $6 mVs$,", "dann bleibt er $3 s$ lang konstant.", "(1)  Berechnen Sie die Spannung in beiden Abschnitten.", "(2)  Geben Sie an, was bei doppelt so schnellem Anstieg gilt.")
        self.sag("Jetzt Sie: Achten Sie auf die Änderung. Halten Sie das Video dafür an.")
        self.denkpause()
        L = pz("$U_{ind} = -50 · \\dfrac{0,006 Vs}{2 s} = <U|-150 \\;'mV'>$,   danach  $U = 0$", x=-5.6, y=-1.6, g=38) + pgut("doppelt so groß:  $-300 mV$", y=-2.7)
        self.sag("Im ersten Abschnitt sind es minus einhundertfünfzig Millivolt, danach ist die Spannung null.", L[0], unter="Im ersten Abschnitt sind es minus 150 mV, danach ist die Spannung null.")
        self.sag("Doppelt so schnell heißt doppelte Spannung, also minus dreihundert Millivolt.", L[1], unter="Doppelt so schnell heißt doppelte Spannung, also minus 300 mV.")
        k, m = self.kasten("Induktionsgesetz", "Fluss:  $Φ = A · B$", "$U_{ind} = -n · \\dfrac{ΔΦ}{Δt}$", "Lenz:  Der Strom wirkt seiner Ursache entgegen.")
        self.sag("Merke: Nur wenn sich der Fluss ändert, entsteht eine Spannung.", k, m[0], m[1])
        self.sag("Der Induktionsstrom wirkt immer gegen seine Ursache.", m[2], pause=.8)
