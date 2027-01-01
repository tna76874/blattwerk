"""M9-4.1 Der Satz des Pythagoras"""
from bausteine import *


class M9_4_1(Video):
    nummer, titel = "M9-4.1", "Der Satz des Pythagoras"
    kurz, code = "Drei Quadrate, eine Gleichung", "CX44K"

    def inhalt(self):
        rolle(a=X_, b=C_, c=M_)
        self.teil("Drei Quadrate")
        e = .5; A, B, C = pt(-5.1, -.6), pt(-5.1 + 5 * e, -.6), pt(-5.1 + 5 * e * .64, -.6 + 5 * e * .48); D_ = Polygon(A, B, C, color=DUNKEL, stroke_width=5, fill_color=WHITE, fill_opacity=1)
        def qd(P, Q, f, t): v = Q - P; o = np.array([-v[1], v[0], 0]); return VGroup(Polygon(P, Q, Q + o, P + o, color=DUNKEL, stroke_width=4, fill_color=f, fill_opacity=1), text(t, 36).move_to((P + Q + o) / 2 + o * 0))
        q = [qd(C, B, BLAUFELD, "$a^{2}$"), qd(A, C, OCKERHELL, "$b^{2}$"), qd(B, A, ROTHELL, "$c^{2}$")]; W = Winkel(C, A, B, GRUEN, r=.4, recht=True); r = zl("rechter Winkel bei $C$", "$c$:  Hypotenuse, die längste Seite", "$a$ und $b$:  Katheten", "$a^{2} + b^{2} = c^{2}$", x=-.6, y=1.7, d=1, g=40)
        self.sag("Dieses Dreieck hat einen rechten Winkel. Die Seite gegenüber ist die längste: die Hypotenuse.", [D_, W], r[0], r[1])
        self.sag("Die beiden anderen heißen Katheten. Zeichne über jeder Seite ein Quadrat.", r[2], q[0], q[1], q[2])
        self.sag("Die beiden kleinen Quadrate sind zusammen genau so groß wie das große.", hebe(q[0], 1.1), hebe(q[1], 1.1), [hebe(q[2], 1.1), FadeIn(r[3])])
        self.teil("Warum stimmt das?")
        e = .5; a, b = 3 * e, 4.4 * e; s_ = a + b
        def dr(o, *P, f=HELL): return Polygon(*[pt(o[0] + x, o[1] + y) for x, y in P], color=DUNKEL, stroke_width=4, fill_color=f, fill_opacity=1)
        o = (-6, -1.6); L1 = [dr(o, (0, 0), (a, 0), (0, b)), dr(o, (a, 0), (s_, 0), (s_, a)), dr(o, (s_, a), (s_, s_), (b, s_)), dr(o, (b, s_), (0, s_), (0, b))]; M1 = dr(o, (a, 0), (s_, a), (b, s_), (0, b), f=ROTHELL); t1 = text("$c^{2}$", 40).move_to(pt(o[0] + s_ / 2, o[1] + s_ / 2))
        o2 = (-.6, -1.6); L2 = [dr(o2, (a, a), (a, s_), (0, a)), dr(o2, (0, s_), (0, a), (a, s_)), dr(o2, (a, 0), (s_, 0), (s_, a)), dr(o2, (a, 0), (s_, a), (a, a))]; M2 = [dr(o2, (0, 0), (a, 0), (a, a), (0, a), f=BLAUFELD), dr(o2, (a, a), (s_, a), (s_, s_), (a, s_), f=OCKERHELL)]; t2 = [text("$a^{2}$", 38).move_to(M2[0]), text("$b^{2}$", 38).move_to(M2[1])]; w = zl("beide großen Quadrate gleich groß, überall vier gleiche Dreiecke", x=-6, y=-2.3, g=30)
        self.sag("Ein Beweis zum Anschauen: Lege vier gleiche Dreiecke in ein großes Quadrat. In der Mitte bleibt c Quadrat frei.", [*L1], [M1, t1])
        self.sag("Jetzt schiebst du dieselben vier Dreiecke anders zusammen.", [TransformFromCopy(p, q) for p, q in zip(L1, L2)])
        self.sag("Frei bleiben nun a Quadrat und b Quadrat. Die freie Fläche ist aber gleich groß geblieben!", [*M2, *t2], w)
        self.teil("Seiten berechnen")
        z = zl("Katheten 6 cm und 8 cm", "$c^{2} = 6^{2} + 8^{2} = 100$", "$c = \\sqrt{100} = 10$  (cm)", x=-6.2, y=1.9, d=1, g=38, bis=-.1) + zl("Hypotenuse 13 cm, Kathete 5 cm", "$b^{2} = 13^{2} - 5^{2} = 144$", "$b = \\sqrt{144} = 12$  (cm)", x=.2, y=1.9, d=1, g=38); w = zl("Hypotenuse gesucht: addieren", x=-6.2, y=-1.3, g=33, farbe=M_, bis=-.1) + zl("Kathete gesucht: subtrahieren", x=.2, y=-1.3, g=33, farbe=C_)
        self.sag("Ist die Hypotenuse gesucht, addierst du die Quadrate und ziehst die Wurzel. Hier sind es zehn Zentimeter.", z[0], z[1], [z[2], w[0]], unter="Ist die Hypotenuse gesucht, addierst du die Quadrate und ziehst die Wurzel. Hier sind es 10 cm.")
        self.sag("Fehlt eine Kathete, ziehst du ab: einhundertneunundsechzig minus fünfundzwanzig ist einhundertvierundvierzig. Die Wurzel ist zwölf.", z[3], z[4], [z[5], w[1]], unter="Fehlt eine Kathete, ziehst du ab: 169 − 25 = 144. Die Wurzel ist 12.")
        self.sag("Überlege also immer zuerst, welche Seite die Hypotenuse ist.", hebe(w[0], 1.1), hebe(w[1], 1.1))
        self.teil("Rechtwinklig oder nicht?")
        z = zl("Seiten 7, 24, 25:", "$7^{2} + 24^{2} = 49 + 576 = 625$", "$25^{2} = 625$   also rechtwinklig  ✓", "Seiten 5, 7, 9:", "$25 + 49 = 74$,   aber   $9^{2} = 81$", y=2, d=.95, g=40); faerbe(z[2][7:], GRUEN)
        self.sag("Der Satz gilt auch umgekehrt. Damit kannst du rechte Winkel prüfen, ohne zu messen.", z[0])
        self.sag("Die beiden kleinen Quadrate zusammen sind sechshundertfünfundzwanzig, das große auch. Also ist das Dreieck rechtwinklig.", z[1], z[2], unter="Die beiden kleinen Quadrate zusammen sind 625, das große auch. Also ist das Dreieck rechtwinklig.")
        self.sag("Hier passt es nicht: vierundsiebzig ist nicht einundachtzig. Kein rechter Winkel.", z[3], z[4], unter="Hier passt es nicht: 74 ist nicht 81. Kein rechter Winkel.")
        self.heft("(1)  Katheten 4 cm und 5 cm: Hypotenuse?", "(2)  Hypotenuse 17 cm, Kathete 8 cm: andere Kathete?", "(3)  Eine 6,5 m lange Leiter steht 2,5 m von der Wand entfernt.", "Wie hoch reicht sie?")
        self.sag("Jetzt du: Berechne die fehlenden Längen. Halte das Video dafür an.")
        self.denkpause()
        L = gut("$\\sqrt{16 + 25} = \\sqrt{41} \\approx 6,4$   (cm)", "$\\sqrt{289 - 64} = \\sqrt{225} = 15$   (cm)", "$\\sqrt{42,25 - 6,25} = \\sqrt{36} = 6$   (m)", y=-.7, d=.85, g=38)
        self.sag("Die erste ist die Wurzel aus einundvierzig, ungefähr sechs Komma vier Zentimeter. Die zweite ist fünfzehn Zentimeter.", L[0], L[1], unter="Die erste ist die Wurzel aus 41, ungefähr 6,4 cm. Die zweite ist 15 cm.")
        self.sag("Die Leiter ist die Hypotenuse. Sie reicht sechs Meter hoch.", L[2], unter="Die Leiter ist die Hypotenuse. Sie reicht 6 m hoch.")
        k, m = self.kasten("Satz des Pythagoras", "Bei rechtem Winkel:  $a^{2} + b^{2} = c^{2}$", "$c$ ist die Hypotenuse, gegenüber dem rechten Winkel", "Kathete gesucht: subtrahieren")
        self.sag("Merke: Die Quadrate der Katheten sind zusammen so groß wie das Quadrat der Hypotenuse.", k, m[0], m[1])
        self.sag("Suchst du eine Kathete, ziehst du ab.", m[2], pause=.8)
