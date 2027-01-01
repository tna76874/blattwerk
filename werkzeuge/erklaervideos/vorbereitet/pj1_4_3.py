"""PJ1-4.3 Technische Anwendungen der Induktion"""
from physik import *


class PJ1_4_3(Physik):
    nummer, titel = "PJ1-4.3", "Technische Anwendungen der Induktion"
    kurz, code = "Generator, Transformator, Induktionsherd", "PP4CC"

    def inhalt(self):
        groessen(B=FELD, U=SPANNUNG, U1=SPANNUNG, U2=SPANNUNG, I=STROM, Φ=Y_, n1=LAENGE, n2=LAENGE)
        self.teil("Der Generator")
        u = ValueTracker(0)
        po = [VGroup(Rectangle(width=.9, height=2, color=DUNKEL, stroke_width=4, fill_color=c, fill_opacity=1), text(t, 40, f, True)) for c, t, f in ((DUNKEL, "N", WHITE), (WHITE, "S", DUNKEL))]; po[0].move_to(pt(-6.2, .9)); po[1].move_to(pt(-1.9, .9)); fl = [pfeil((-5.7, y), (-2.4, y), FELD, 3, .16) for y in (.2, .9, 1.6)]
        M = pt(-4.05, .9); dr = always_redraw(lambda: VGroup(Line(polar(M, .95, 90 - u.get_value()), polar(M, .95, 270 - u.get_value()), color=LAENGE, stroke_width=10), Dot(M, .09, color=DUNKEL)).set_z_index(3))
        D = Diagramm((0, 900, 90), (-1, 1, 1), ("Drehwinkel", "$U$"), (-6.1, -2.9), 4.9, 1.9, gitter=False, zahlen=(False, False)); D[-2].next_to(D.p(900, 0), RIGHT, buff=.45)
        ku = always_redraw(lambda: VMobject(color=SPANNUNG, stroke_width=6).set_points_as_corners([D.p(a, .9 * np.sin(a * DEGREES)) for a in np.linspace(0, max(u.get_value(), 1), 90)]))
        w = pz("Spule dreht sich im festen Feld:", "Der Fluss ändert sich ständig.", "Fläche quer zum Feld:  $U = 0$", "Fläche parallel zum Feld:", "$U$ am größten", x=-.9, y=2, d=.85, g=36)
        self.sag("Im Generator dreht sich eine Spule zwischen zwei Magnetpolen. Hier sehen Sie sie von der Seite.", [*po, *fl, dr, w[0]])
        self.add(ku)
        self.sag("Beim Drehen ändert sich der Fluss ständig. Es entsteht eine Wechselspannung mit sinusförmigem Verlauf.", [D, w[1]], [fahre(u, 0, 360)], [fahre(u, 360, 720)])
        self.sag("Steht die Fläche quer zum Feld, ist der Fluss am größten. Er ändert sich dort aber kaum, die Spannung ist null.", w[2])
        self.sag("Liegt die Fläche parallel zum Feld, ändert sich der Fluss am schnellsten. Dann ist die Spannung am größten.", [fahre(u, 720, 810), FadeIn(w[3]), FadeIn(w[4])])
        self.teil("Der Transformator")
        ke = VGroup(Rectangle(width=3.4, height=2.7, color=DUNKEL, stroke_width=4, fill_color="#b8c4cf", fill_opacity=1), Rectangle(width=2.2, height=1.5, color=DUNKEL, stroke_width=4, fill_color=GRUND, fill_opacity=1)).move_to(pt(-4, .5)); wi = [Line(pt(-5.85, y), pt(-4.95, y + .08), color=LAENGE, stroke_width=6) for y in np.linspace(-.1, 1.1, 8)]; wj = [Line(pt(-3.05, y), pt(-2.15, y + .08), color=LAENGE, stroke_width=6) for y in np.linspace(.2, .8, 4)]
        be = [ph("$U_1$", 34).move_to(pt(-6.35, .5)), ph("$U_2$", 34).move_to(pt(-1.65, .5)), ph("$n_1$", 32).move_to(pt(-4.5, .5)), ph("$n_2$", 32).move_to(pt(-3.45, .5))]
        w = pz("Wechselstrom in Spule 1", "wechselndes Feld im Eisenkern", "Fluss durch Spule 2 ändert sich", "Wechselspannung in Spule 2", "$\\dfrac{U_1}{U_2} = \\dfrac{n_1}{n_2}$   (ohne Verluste)", x=-.7, y=2, d=.95, g=36)
        self.sag("Ein Transformator hat zwei Spulen auf einem Eisenkern. Sie sind elektrisch nicht verbunden.", [ke, *wi, *wj, *be])
        self.sag("Wechselstrom in der ersten Spule erzeugt ein wechselndes Magnetfeld. Der Eisenkern führt es durch die zweite Spule.", w[0], w[1])
        self.sag("Dort ändert sich der Fluss ständig. Also wird eine Wechselspannung induziert.", w[2], w[3])
        self.sag("Die Spannungen verhalten sich wie die Windungszahlen.", w[4])
        self.sag("Mit Gleichspannung geht das nicht. Das Feld bleibt dann konstant, und nichts wird induziert.")
        self.teil("Ein Beispiel")
        w = pz("$U_1 = 230 V$,   $<n1|n_1 = 1000>$,   $<n2|n_2 = 50>$", "$U_2 = U_1 · \\dfrac{n_2}{n_1} = 230 V · \\dfrac{<n2|50>}{<n1|1000>}$", "$U_2 = 11,5 V$", x=-5.6, y=1.8, d=1.3, g=42)
        self.sag("Ein Netzteil hängt an zweihundertdreißig Volt. Die erste Spule hat eintausend Windungen, die zweite nur fünfzig.", w[0], unter="Ein Netzteil hängt an 230 V. Die erste Spule hat 1000 Windungen, die zweite nur 50.")
        self.sag("Die zweite Spule hat ein Zwanzigstel der Windungen, also entsteht auch nur ein Zwanzigstel der Spannung: elf Komma fünf Volt.", w[1], w[2], unter="Die zweite Spule hat ein Zwanzigstel der Windungen, also entsteht auch nur ein Zwanzigstel der Spannung: 11,5 V.")
        self.teil("Wirbelströme: der Induktionsherd")
        to = [Rectangle(width=3.6, height=.35, color=DUNKEL, stroke_width=4, fill_color="#b8c4cf", fill_opacity=1).move_to(pt(-4, .9)), Line(pt(-5.8, .9), pt(-5.8, 2.2), color=DUNKEL, stroke_width=6), Line(pt(-2.2, .9), pt(-2.2, 2.2), color=DUNKEL, stroke_width=6), text("Topf", 28).move_to(pt(-4, 1.7))]; gl_ = [Rectangle(width=4.6, height=.22, color=DUNKEL, stroke_width=3, fill_color=WHITE, fill_opacity=1).move_to(pt(-4, .45)), text("Glas", 22).move_to(pt(-1.38, .45))]; sp = spule((-4, -1), 3.2, .01, 6)[:6]; fb = [CurvedDoubleArrow(pt(x, -.7), pt(x + .01, 1.2), angle=.01, color=FELD, stroke_width=4, tip_length=.16) for x in (-4.9, -4, -3.1)]
        wb = [kreuz((x, .9), i % 2 == 0, STROM, .12, 3, WHITE) for i, x in enumerate((-5.3, -4.5, -3.5, -2.7))]
        w = pz("Spule mit schnellem Wechselstrom", "wechselndes Feld im Topfboden", "Wirbelströme $I$ heizen den Boden.", "Glas leitet nicht: keine Ströme", x=-.8, y=1.7, d=.95, g=36)
        self.sag("Unter der Glasplatte eines Induktionsherds liegt eine Spule mit schnell wechselndem Strom.", [*to, *gl_, sp, w[0]])
        self.sag("Ihr Feld durchsetzt den Topfboden und ändert sich ständig. Im Metall werden Ströme induziert, die im Kreis fließen: Wirbelströme.", [*fb, w[1]], [*wb, w[2]])
        self.sag("Sie heizen den Boden auf. Glas leitet nicht, deshalb wird die Platte nur vom Topf warm.", w[3])
        self.heft("Ein Ladegerät macht aus $230 V$ nur $11,5 V$.", "Die erste Spule hat $<n1|n_1 = 2000>$ Windungen.", "(1)  Berechnen Sie $n_2$.", "(2)  Begründen Sie, dass es an einer Batterie nicht funktioniert.")
        self.sag("Jetzt Sie: Nutzen Sie das Verhältnis der Spannungen. Halten Sie das Video dafür an.")
        self.denkpause()
        L = pz("$n_2 = n_1 · \\dfrac{U_2}{U_1} = <n1|2000> · \\dfrac{11,5 V}{230 V} = <n2|100>$", x=-5.6, y=-1.1, g=40) + pgut("Gleichstrom: Der Fluss bleibt gleich.", y=-2.3)
        self.sag("Die Spannung sinkt auf ein Zwanzigstel, also braucht es einhundert Windungen.", L[0], unter="Die Spannung sinkt auf ein Zwanzigstel, also braucht es 100 Windungen.")
        self.sag("Eine Batterie liefert Gleichstrom. Der Fluss ändert sich nicht, also entsteht keine Spannung.", L[1])
        k, m = self.kasten("Induktion in der Technik", "Generator:  Drehung ändert den Fluss.", "Transformator:  $\\dfrac{U_1}{U_2} = \\dfrac{n_1}{n_2}$", "Wirbelströme heizen oder bremsen.")
        self.sag("Merke: Alle Geräte nutzen dasselbe Prinzip. Ein Fluss ändert sich, und eine Spannung entsteht.", k, m[0], m[1])
        self.sag("In ganzen Metallstücken fließen Wirbelströme.", m[2], pause=.8)
