"""M6-6.3 Umfang und Flächeninhalt des Kreises"""
from bausteine import *


class M6_6_3(Video):
    nummer, titel = "M6-6.3", "Umfang und Flächeninhalt des Kreises"
    kurz, code = "Woher die Zahl Pi kommt", "RKW79"

    def inhalt(self):
        rolle(d=X_, U=M_, r=C_, A=Y_, π=GRUEN)
        self.teil("Ein Rad rollt ab")
        r0 = .62; y0 = .6; x0 = -5.6; gl_ = Line(pt(-6.3, y0), pt(4, y0), color=GRAU, stroke_width=4); R = VGroup(Circle(r0, color=M_, stroke_width=7), Line(LEFT * r0, RIGHT * r0, color=X_, stroke_width=6)).move_to(pt(x0, y0 + r0)); n = text("$d$", 34).next_to(R, UP, buff=.12)
        R0 = R.copy()
        def rollt(m, t): t = smooth(t); m.become(R0.copy().rotate(-TAU * t).shift(RIGHT * TAU * r0 * t))
        spur = Line(pt(x0, y0), pt(x0 + TAU * r0, y0), color=M_, stroke_width=9); K3 = VGroup(*[Line(pt(x0 + i * 2 * r0, y0 - .45), pt(x0 + min((i + 1) * 2, TAU) * r0, y0 - .45), color=X_ if i < 3 else GRAU, stroke_width=8) for i in range(4)], *[Line(pt(x0 + i * 2 * r0, y0 - .58), pt(x0 + i * 2 * r0, y0 - .32), color=DUNKEL, stroke_width=3) for i in range(4)]); n2 = [text("$d$", 32).move_to(pt(x0 + (2 * i + 1) * r0, y0 - .85)) for i in range(3)]; n3 = text("$U$", 34).move_to(pt(x0 + PI * r0, y0 + .4))
        self.sag("Ein Rad mit dem Durchmesser d rollt genau einmal ab. Wie weit kommt es?", [gl_, R, n])
        self.sag("So weit wie sein Umfang U lang ist.", [FadeOut(n), UpdateFromAlphaFunc(R, rollt), Create(spur)], n3)
        r = zl("$U$ ist gut dreimal so lang wie $d$.", "$U = π · d$", "$π \\approx 3,14$", y=-1, d=.8, g=40, bis=5)
        self.sag("Der Durchmesser passt dreimal hinein, und ein kleines Stück bleibt übrig.", K3, n2, r[0])
        self.sag("Das ist bei jedem Kreis so. Die Zahl heißt Pi, ungefähr drei Komma eins vier.", r[1], r[2], unter="Das ist bei jedem Kreis so. Die Zahl heißt Pi, ungefähr 3,14.")
        self.teil("Den Umfang berechnen")
        C1 = VGroup(Circle(1.3, color=M_, stroke_width=7, fill_color=WHITE, fill_opacity=1), Line(LEFT * 1.3, RIGHT * 1.3, color=X_, stroke_width=6), Dot(ORIGIN, .08, color=DUNKEL)).move_to(pt(-4.6, .6)); n = text("12 cm", 32, X_).move_to(pt(-4.6, .9)); z = zl("$U = π · d$", ("$= 3,14 · 12$", ("3,14", GRUEN), ("12", X_)), ("$= 37,68$   (cm)", ("37,68", M_)), x=-2.2, y=1.4, d=1, g=44); w = zl("Radius gegeben?   $d = 2 · r$", x=-5.9, y=-1.6, g=40)
        self.sag("Dieser Kreis hat zwölf Zentimeter Durchmesser.", [C1, n], z[0], unter="Dieser Kreis hat 12 cm Durchmesser.")
        self.sag("Drei Komma eins vier mal zwölf ist siebenunddreißig Komma sechs acht. Der Umfang ist knapp achtunddreißig Zentimeter.", z[1], z[2], unter="3,14 · 12 = 37,68. Der Umfang ist knapp 38 cm.")
        self.sag("Kennst du nur den Radius, verdopple ihn zuerst. Der Durchmesser ist zweimal der Radius.", w)
        self.teil("Den Kreis neu zusammenlegen")
        N = 16; R1 = 1.35; M = pt(-5, .4); f = lambda i: BLAUFELD if i % 2 else OCKERHELL; S1 = VGroup(*[Sector(radius=R1, start_angle=i * TAU / N, angle=TAU / N, arc_center=M, fill_color=f(i), fill_opacity=1, stroke_color=DUNKEL, stroke_width=2) for i in range(N)]); b = 2 * R1 * np.sin(PI / N); S2 = VGroup(*[Sector(radius=R1, start_angle=(-PI / 2 if i % 2 == 0 else PI / 2) - PI / N, angle=TAU / N, arc_center=pt(-1.9 + i * b / 2, .4 + (R1 / 2 if i % 2 == 0 else -R1 / 2)), fill_color=f(i), fill_opacity=1, stroke_color=DUNKEL, stroke_width=2) for i in range(N)]); n = [text("$r$", 38).move_to(pt(2.75, .4)), text("halber Umfang:  $π · r$", 34).move_to(pt(.3, -.75))]; r = zl("$A = π · r · r = π · r^{2}$", y=-1.9, g=44)
        self.sag("Jetzt die Fläche. Zerschneide den Kreis in viele schmale Stücke.", S1)
        self.sag("Lege sie abwechselnd nach oben und nach unten nebeneinander.", TransformFromCopy(S1, S2))
        self.sag("Das wird fast ein Rechteck. Es ist so hoch wie der Radius und so breit wie der halbe Umfang.", n[0], n[1])
        self.sag("Die Fläche ist also Pi mal r mal r, kurz Pi mal r Quadrat.", r)
        self.teil("Die Fläche berechnen")
        z = zl("$r = 5$ cm", "$A = π · r^{2}$", ("$= 3,14 · 5 · 5$", ("3,14", GRUEN), ("5", C_, 0), ("5", C_, 1)), ("$= 78,5$   (cm²)", ("78,5", Y_)), y=1.9, d=.95, g=44); w = zl("Zuerst das Quadrat, dann mal $π$.", y=-2.1, g=36)
        self.sag("Ein Kreis mit Radius fünf Zentimeter. Rechne zuerst das Quadrat: fünfundzwanzig.", z[0], z[1], z[2], unter="Ein Kreis mit Radius 5 cm. Rechne zuerst das Quadrat: 25.")
        self.sag("Mal drei Komma eins vier sind das achtundsiebzig Komma fünf Quadratzentimeter.", z[3], w, unter="Mal 3,14 sind das 78,5 cm².")
        self.heft("Rechne mit $π \\approx 3,14$.", "(1)  $d = 20$ cm:  Umfang?     (2)  $r = 3$ cm:  Fläche?", "(3)  Halbkreis mit $r = 2$ cm:  Fläche?")
        self.sag("Jetzt du: Berechne den Umfang und die beiden Flächen. Halte das Video dafür an.")
        self.denkpause()
        L = gut("$3,14 · 20 = 62,8$   (cm)", "$3,14 · 9 = 28,26$   (cm²)", "$3,14 · 4 : 2 = 6,28$   (cm²)", y=0, d=1)
        self.sag("Der Umfang ist zweiundsechzig Komma acht Zentimeter. Die Fläche ist drei Komma eins vier mal neun, also achtundzwanzig Komma zwei sechs Quadratzentimeter.", L[0], L[1], unter="Der Umfang ist 62,8 cm. Die Fläche ist 3,14 · 9, also 28,26 cm².")
        self.sag("Der Halbkreis hat die halbe Fläche: sechs Komma zwei acht Quadratzentimeter.", L[2], unter="Der Halbkreis hat die halbe Fläche: 6,28 cm².")
        k, m = self.kasten("Kreis", "Umfang: $U = π · d = 2 · π · r$", "Flächeninhalt: $A = π · r^{2}$", "$π \\approx 3,14$,   $d = 2 · r$")
        self.sag("Merke: Der Umfang ist Pi mal Durchmesser. Die Fläche ist Pi mal Radius zum Quadrat.", k, m[0], m[1])
        self.sag("Achte immer darauf, ob der Radius oder der Durchmesser gegeben ist.", m[2], pause=.8)
