"""PJ1-5.1 Schwingungen beschreiben"""
from physik import *


class PJ1_5_1(Physik):
    nummer, titel = "PJ1-5.1", "Schwingungen beschreiben"
    kurz, code = "Amplitude, Periodendauer und drei Graphen", "T4CRN"

    def inhalt(self):
        groessen(s=FELD, v=STROM, a=Y_, T=LAENGE, f=ZWEI, ω=ZWEI, t=DUNKEL)
        self.teil("Hin und her um eine Mitte")
        u = ValueTracker(0); xs = lambda: 1.1 * np.sin(u.get_value()); O = pt(-4.9, -.2)
        de = Line(pt(-5.8, 2.5), pt(-4, 2.5), color=DUNKEL, stroke_width=8); fe = always_redraw(lambda: feder((-4.9, 2.5), (-4.9, .15 + xs()))); kp = always_redraw(lambda: Square(.7, color=DUNKEL, stroke_width=4, fill_color=BLAUFELD, fill_opacity=1).move_to(O + UP * xs())); mi = strecke(pt(-6.2, -.2), pt(-3.4, -.2), GRAU, 4, True); mt = text("Mitte", 24, GRAU).move_to(pt(-3.95, -.45)); se = always_redraw(lambda: pfeil((-3.7, -.2), (-3.7, -.2 + (xs() if abs(xs()) > .25 else .25)), FELD)); sn = ph("$s$", 34).move_to(pt(-3.3, .25))
        w = pz("Bewegung um eine Gleichgewichtslage,", "die sich immer gleich wiederholt", "Auslenkung $s$: Abstand zur Mitte,", "nach oben positiv", x=-2.6, y=1.6, d=.9, g=38)
        self.sag("Ein Körper hängt an einer Feder. In Ruhe ist er in der Gleichgewichtslage.", [de, fe, kp, mi, mt])
        self.sag("Lenkt man ihn aus, schwingt er um diese Lage hin und her. Die Bewegung wiederholt sich immer gleich.", [fahre(u, 0, TAU), FadeIn(w[0])], [fahre(u, TAU, 2 * TAU), FadeIn(w[1])])
        self.sag("Die Auslenkung s sagt, wie weit der Körper gerade von der Mitte entfernt ist und auf welcher Seite.", [fahre(u, 2 * TAU, 2 * TAU + PI / 2)], [se, sn, w[2], w[3]])
        self.teil("Der Graph und seine Größen")
        D = Diagramm((0, 2, .4), (-6, 6, 2), ("$t$ in s", "$s$ in cm"), (-6, -2), 5.6, 4); ku = D.kurve(lambda t: 5 * np.sin(TAU * t / .8), 0, 2, FELD); am = DoubleArrow(D.p(.2, 0), D.p(.2, 5), buff=0, color=FELD, stroke_width=5, tip_length=.18, max_stroke_width_to_length_ratio=99); an = unterlegt(ph("$\\hat{s}$", 34)).move_to(D.p(.34, 2.6)); pe = DoubleArrow(D.p(.2, 5.5), D.p(1, 5.5), buff=0, color=LAENGE, stroke_width=5, tip_length=.18, max_stroke_width_to_length_ratio=99); pn = unterlegt(ph("$T$", 34)).move_to(D.p(.62, 4.6))
        w = pz("Amplitude  $\\hat{s} = 5 cm$", "Periodendauer  $T = <T|0,8 s>$", "Frequenz  $f = \\dfrac{1}{T} = 1,25 Hz$", "Kreisfrequenz  $ω = \\dfrac{2π}{T} ≈ 7,85 1/s$", x=.6, y=2.1, d=1.1, g=36)
        self.sag("Trägt man s über der Zeit auf, entsteht eine Sinuskurve. Dann heißt die Schwingung harmonisch.", D, Create(ku))
        self.sag("Die Amplitude ist die größte Auslenkung, gemessen von der Mitte aus. Hier sind es fünf Zentimeter.", [am, an, w[0]], unter="Die Amplitude ist die größte Auslenkung, gemessen von der Mitte aus. Hier sind es 5 cm.")
        self.sag("Die Periodendauer T ist die Zeit für eine volle Schwingung, zum Beispiel von Hochpunkt zu Hochpunkt: null Komma acht Sekunden.", [pe, pn, w[1]], unter="Die Periodendauer T ist die Zeit für eine volle Schwingung, zum Beispiel von Hochpunkt zu Hochpunkt: 0,8 s.")
        self.sag("Die Frequenz ist der Kehrwert. Sie sagt, wie viele Schwingungen in einer Sekunde stattfinden.", w[2])
        self.sag("Die Kreisfrequenz Omega ist zwei Pi durch T. Man braucht sie für die Gleichung.", w[3], unter="Die Kreisfrequenz ω ist 2π/T. Man braucht sie für die Gleichung.")
        self.teil("Die Gleichung")
        w = pz("$s(t) = \\hat{s} · \\sin(ω · t)$", "$s(t) = 5 cm · \\sin(7,85 1/s · t)$", "Rechner auf Bogenmaß stellen!", "$s(<#17324d|0,1 s>) = 5 cm · \\sin(0,785) ≈ 3,5 cm$", x=-5.6, y=1.9, d=1.1, g=42)
        self.sag("Startet der Körper in der Mitte und bewegt sich nach oben, gilt diese Gleichung.", w[0])
        self.sag("Setzen Sie Amplitude und Kreisfrequenz ein. Stellen Sie den Rechner auf Bogenmaß.", w[1], w[2])
        self.sag("Nach einer Zehntelsekunde ist der Körper etwa drei Komma fünf Zentimeter über der Mitte.", w[3], unter="Nach einer Zehntelsekunde ist der Körper etwa 3,5 cm über der Mitte.")
        self.teil("Geschwindigkeit und Beschleunigung")
        DD = [Diagramm((0, 1.6, .4), (-1, 1, 1), ("$t$ in s", n), (-6, y), 5.2, 1.35, gitter=False, zahlen=(False, False)) for n, y in (("$s$", 1.2), ("$v$", -.75), ("$a$", -2.7))]; kk = [d.kurve(f, 0, 1.6, c) for d, f, c in zip(DD, (lambda t: np.sin(TAU * t / .8), lambda t: np.cos(TAU * t / .8), lambda t: -np.sin(TAU * t / .8)), (FELD, STROM, Y_))]; [d.remove(d[-2]) for d in DD[:2]]; li = [DashedLine(pt(DD[0].p(t, 0)[0], 2.5), pt(DD[0].p(t, 0)[0], -2.7), color=GRAU, stroke_width=3) for t in (.2, .4)]
        w = pz("$v$ ist die Steigung von $s$.", "Umkehrpunkt:  $v = 0$", "Mitte:  $v$ am größten", "$a$ ist die Steigung von $v$.", "$a$ zeigt immer zur Mitte.", x=.3, y=1.8, d=.9, g=36)
        self.sag("Die Geschwindigkeit ist die Steigung des ersten Graphen.", [DD[0], kk[0]], [DD[1], kk[1], w[0]])
        self.sag("Im Umkehrpunkt steht der Körper einen Moment still. In der Mitte ist er am schnellsten.", [li[0], w[1]], [li[1], w[2]])
        self.sag("Die Beschleunigung ist die Steigung der Geschwindigkeit. Sie ist der Auslenkung genau entgegengesetzt und zeigt immer zur Mitte.", [DD[2], kk[2], w[3]], w[4])
        self.heft("Eine Schwingung hat die Gleichung", "$s(t) = 6 cm · \\sin(<ω|π \\;\\tfrac{1}{'s'}> · t)$.", "(1)  Geben Sie Amplitude und Kreisfrequenz an.", "(2)  Berechnen Sie Periodendauer und Frequenz.", "(3)  Berechnen Sie $s$ nach einer halben Sekunde.")
        self.sag("Jetzt Sie: Lesen Sie die Gleichung genau. Halten Sie das Video dafür an.")
        self.denkpause()
        L = pgut("$\\hat{s} = 6 cm$,   $ω = π \\;\\tfrac{1}{'s'}$", "$T = \\tfrac{2π}{ω} = 2 s$,   $f = 0,5 Hz$", "$s = 6 cm · \\sin(0,5 · π) = 6 cm$", y=-1.45, d=.85, g=36)
        self.sag("Vor dem Sinus steht die Amplitude, sechs Zentimeter. Vor dem t steht die Kreisfrequenz Pi.", L[0], unter="Vor dem Sinus steht die Amplitude, 6 cm. Vor dem t steht die Kreisfrequenz Pi.")
        self.sag("Zwei Pi durch Pi ergibt eine Periodendauer von zwei Sekunden. Die Frequenz ist ein halbes Hertz.", L[1], unter="Zwei Pi durch Pi ergibt eine Periodendauer von 2 s. Die Frequenz ist ein halbes Hertz.")
        self.sag("Eine halbe Sekunde ist ein Viertel der Periode. Der Körper ist im Umkehrpunkt.", L[2])
        k, m = self.kasten("Schwingungen", "Amplitude $\\hat{s}$: von der Mitte bis zum Umkehrpunkt", "$f = \\dfrac{1}{T}$,   $ω = \\dfrac{2π}{T}$,   $s(t) = \\hat{s} · \\sin(ω · t)$", "Mitte: $v$ am größten,  Umkehrpunkt: $a$ am größten")
        self.sag("Merke: Amplitude und Periodendauer beschreiben eine harmonische Schwingung.", k, m[0], m[1])
        self.sag("In der Mitte ist die Geschwindigkeit am größten, im Umkehrpunkt die Beschleunigung.", m[2], pause=.8)
