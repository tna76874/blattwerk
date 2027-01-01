"""M9-5.1 Umfang und Fläche des Kreises"""
from bausteine import *


class M9_5_1(Video):
    nummer, titel = "M9-5.1", "Umfang und Fläche des Kreises"
    kurz, code = "Was π mit dem Kreis zu tun hat", "W9JW7"

    def inhalt(self):
        rolle(r=M_, d=C_, U=X_, A=ZWEI)
        self.teil("Eine Zahl für alle Kreise")
        M = pt(-4.4, .6); R = 1.35; Kr = Circle(R, color=X_, stroke_width=7, fill_color=WHITE, fill_opacity=1).move_to(M); du = Line(M + LEFT * R, M + RIGHT * R, color=C_, stroke_width=7); n = [text("$d$", 36).move_to(M + UP * .28), text("$U$", 36).move_to(M + polar(ORIGIN, R + .35, 40))]; st = [Line(pt(-6 + i * 2.7, -1.75), pt(-3.3 + i * 2.7, -1.75), color=C_ if i % 2 == 0 else Y_, stroke_width=9) for i in range(3)]; ab = Line(pt(-6, -1.45), pt(-6 + 2.7 * PI, -1.45), color=X_, stroke_width=9); r = zl("$U : d = 3,14159...$", "Diese Zahl heißt $π$.", "$U = π · d = 2 · π · r$", x=-.9, y=1.7, d=1, g=42)
        self.sag("Ein Kreis mit dem Durchmesser d. Wie lang ist sein Rand, der Umfang?", Kr, [du, *n])
        self.sag("Rolle den Rand ab und lege den Durchmesser daneben. Er passt dreimal hinein, und ein kleines Stück bleibt übrig.", Create(ab), *[[Create(q)] for q in st])
        self.sag("Das ist bei jedem Kreis so. Die Zahl heißt Pi und ist ungefähr drei Komma eins vier.", r[0], r[1], unter="Das ist bei jedem Kreis so. Die Zahl heißt Pi und ist ungefähr 3,14.")
        self.sag("Also ist der Umfang Pi mal Durchmesser, oder zwei mal Pi mal Radius.", r[2], unter="Also ist der Umfang Pi mal Durchmesser, oder 2 mal Pi mal Radius.")
        self.teil("Die Fläche zurechtlegen")
        n_ = 16; M = pt(-5, .6); R = 1.3; St = VGroup(*[Sector(radius=R, start_angle=(90 + i * 360 / n_) * DEGREES, angle=TAU / n_, arc_center=M, fill_color=BLAUFELD if i < n_ / 2 else OCKERHELL, fill_opacity=1, stroke_color=DUNKEL, stroke_width=2) for i in range(n_)]); w_ = 2 * R * np.sin(PI / n_); Ne = VGroup()
        for i in range(n_):
            oben = i >= n_ / 2; j = i % (n_ // 2); x = -2.3 + j * w_ + (w_ / 2 if oben else 0); S0 = pt(x, 1.25 if not oben else 1.25 - R * np.cos(PI / n_)); Ne.add(Sector(radius=R, start_angle=(-90 - 180 / n_ if not oben else 90 - 180 / n_) * DEGREES, angle=TAU / n_, arc_center=S0, fill_color=BLAUFELD if not oben else OCKERHELL, fill_opacity=1, stroke_color=DUNKEL, stroke_width=2))
        nn = [text("halber Umfang: $π · r$", 32).move_to(pt(-.1, -.55)), text("$r$", 38).move_to(pt(2.5, .6))]; r = zl("$A = π · r · r = π · r^{2}$", x=-5.6, y=-1.6, g=46)
        self.sag("Und die Fläche? Schneide den Kreis in viele schmale Stücke.", St)
        self.sag("Lege sie abwechselnd nach oben und unten. Es entsteht fast ein Rechteck.", TransformFromCopy(St, Ne))
        self.sag("Die lange Seite ist der halbe Umfang, also Pi mal r. Die kurze Seite ist der Radius.", nn[0], nn[1])
        self.sag("Die Fläche ist also Pi mal r Quadrat. Je feiner die Stücke, desto genauer stimmt es.", r[0])
        self.teil("Vorwärts und rückwärts")
        z = zl("$r = 8$ cm:   $U = 2 · π · 8 \\approx 50,27$ (cm)", "$A = π · 8^{2} \\approx 201,06$ (cm²)", "$U = 30$ cm:   $r = \\frac{30}{2 · π} \\approx 4,77$ (cm)", "$A = 50$ cm²:   $r = \\sqrt{50 : π} \\approx 3,99$ (cm)", y=1.9, d=1.1, g=42)
        self.sag("Ist der Radius acht Zentimeter, setzt du einfach ein. Achte auf das Quadrat: nur bei der Fläche.", z[0], z[1], unter="Ist der Radius 8 cm, setzt du einfach ein. Achte auf das Quadrat: nur bei der Fläche.")
        self.sag("Ist der Umfang bekannt, teilst du durch zwei Pi.", z[2], unter="Ist der Umfang bekannt, teilst du durch 2 Pi.")
        self.sag("Bei der Fläche teilst du durch Pi und ziehst dann die Wurzel.", z[3])
        self.teil("Zusammengesetzte Flächen")
        M = pt(-4.9, .5); Rg = VGroup(Circle(1.5, color=DUNKEL, stroke_width=4, fill_color=OCKERHELL, fill_opacity=1), Circle(.9, color=DUNKEL, stroke_width=4, fill_color=GRUND, fill_opacity=1)).move_to(M); rl = [Line(M, M + polar(ORIGIN, 1.5, 30), color=M_, stroke_width=6), Line(M, M + LEFT * .9, color=Y_, stroke_width=6), text("5", 32, M_).move_to(M + polar(ORIGIN, 1.15, 50)), text("3", 32, Y_).move_to(M + pt(-.45, .27))]; r1 = zl("$A = π · 5^{2} - π · 3^{2}$", "$= 16π \\approx 50,3$", x=-6.4, y=-1.6, d=.8, g=36, bis=-.4)
        Q = VGroup(Square(3, color=DUNKEL, stroke_width=4, fill_color=LILAHELL, fill_opacity=1), Circle(1.5, color=DUNKEL, stroke_width=4, fill_color=GRUND, fill_opacity=1)).move_to(pt(2.2, .5)); qn = text("8", 34, C_).move_to(pt(.45, .5)); r2 = zl("$A = 8^{2} - π · 4^{2}$", "$= 64 - 16π \\approx 13,7$", x=.3, y=-1.6, d=.8, g=36, bis=5)
        self.sag("Ein Kreisring: außen Radius fünf, innen Radius drei. Zieh den inneren Kreis ab.", [Rg, *rl], r1[0], r1[1], unter="Ein Kreisring: außen Radius 5, innen Radius 3. Zieh den inneren Kreis ab.")
        self.sag("Hier fehlt im Quadrat ein Kreis. Der Durchmesser ist acht, also ist der Radius vier.", [Q, qn], r2[0], unter="Hier fehlt im Quadrat ein Kreis. Der Durchmesser ist 8, also ist der Radius 4.")
        self.sag("Quadrat minus Kreis: Es bleiben ungefähr dreizehn Komma sieben.", r2[1], unter="Quadrat minus Kreis: Es bleiben ungefähr 13,7.")
        self.heft("(1)  $d = 9$ cm: Berechne Umfang und Fläche.", "(2)  Ein Baum hat 100 cm Umfang. Wie dick ist er?", "(3)  Kreisring mit den Radien 7 cm und 4 cm: Fläche?")
        self.sag("Jetzt du: Rechne die drei Aufgaben. Halte das Video dafür an.")
        self.denkpause()
        L = gut("$U \\approx 28,27$ cm,   $A = π · 4,5^{2} \\approx 63,62$ cm²", "$d = 100 : π \\approx 31,8$   (cm)", "$π · 7^{2} - π · 4^{2} = 33π \\approx 103,7$   (cm²)", y=-.1, d=1)
        self.sag("Für die Fläche brauchst du den Radius: die Hälfte von neun, also vier Komma fünf.", L[0], unter="Für die Fläche brauchst du den Radius: die Hälfte von 9, also 4,5.")
        self.sag("Der Baum ist etwa einunddreißig Komma acht Zentimeter dick. Der Ring hat ungefähr einhundertdrei Komma sieben Quadratzentimeter.", L[1], L[2], unter="Der Baum ist etwa 31,8 cm dick. Der Ring hat ungefähr 103,7 cm².")
        k, m = self.kasten("Kreis", "Umfang:  $U = 2 · π · r$", "Fläche:  $A = π · r^{2}$", "Ring: große Fläche minus kleine Fläche")
        self.sag("Merke: Der Umfang ist zwei Pi r, die Fläche ist Pi r Quadrat.", k, m[0], m[1], unter="Merke: Der Umfang ist 2 Pi r, die Fläche ist Pi r Quadrat.")
        self.sag("Verwechsle Radius und Durchmesser nicht. Der Radius ist die Hälfte.", m[2], pause=.8)
