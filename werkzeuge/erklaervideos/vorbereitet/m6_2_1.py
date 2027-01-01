"""M6-2.1 Brüche und Anteile"""
from bausteine import *


class M6_2_1(Video):
    nummer, titel = "M6-2.1", "Brüche und Anteile"
    kurz, code = "Was Zähler und Nenner bedeuten", "XNR34"

    def inhalt(self):
        self.teil("Ein Ganzes wird geteilt")
        P = kreisteile(4, 0, (-4.6, .5), 1.6); Q = kreisteile(4, 3, (-4.6, .5), 1.6); b = satz("$\\dfrac{3}{4}$", -2, .5, g=76); farbig(b, X_, 0); farbig(b, C_, 2); n = zl(("3 Teile nehmen:  Zähler", ("3", X_)), ("in 4 gleiche Teile teilen:  Nenner", ("4", C_)), x=-.6, y=1.3, d=1.6, g=36)
        self.sag("Diese Pizza ist in vier gleiche Teile geschnitten. Die vier schreiben wir unten hin, das ist der Nenner.", P, [FadeIn(VGroup(b[1], b[2])), n[1]], unter="Diese Pizza ist in 4 gleiche Teile geschnitten. Die 4 schreiben wir unten hin, das ist der Nenner.")
        self.sag("Drei Teile nimmst du. Die drei steht oben, das ist der Zähler. Zusammen sind es drei Viertel.", [FadeIn(Q), FadeIn(b[0]), n[0]], unter="3 Teile nimmst du. Die 3 steht oben, das ist der Zähler. Zusammen sind es drei Viertel.")
        w = zl("Die Teile müssen gleich groß sein!", y=-1.9, g=38, farbe=ROT)
        self.sag("Wichtig: Alle Teile müssen gleich groß sein.", w)
        self.teil("Derselbe Bruch, andere Form")
        A = [balken(5, 2, (-6, 1.4), 4.6, .9), gitter((-.4, .6), 5, 2, .75, lambda i, j: BLAUFELD if i < 2 else WHITE), VGroup(*[Dot(pt(-5.6 + i * .95, -1.1), .33, color=BLAU if i < 2 else HELL).set_stroke(DUNKEL, 4) for i in range(5)])]; r = [satz("$\\dfrac{2}{5}$", 4.6, 1.3, g=56), satz("weiß: $\\dfrac{3}{5}$", 4.2, -.6, g=40)]
        self.sag("Zwei Fünftel können ganz verschieden aussehen: als Streifen, als Rechteck oder als Punkte.", A[0], A[1], A[2], r[0])
        self.sag("Was nicht gefärbt ist, sind drei Fünftel. Beide zusammen ergeben das Ganze.", r[1])
        self.teil("Ein Bruch von einer Größe")
        B = balken(6, 5, (-5.6, 1.3), 9, .9); mz = [VGroup(Line(pt(-5.6, 2.15), pt(3.4, 2.15), color=DUNKEL, stroke_width=3), text("60 min", 34, C_).move_to(pt(-1.1, 2.5))), *[text("10", 32).move_to(pt(-4.85 + i * 1.5, 1.3)) for i in range(6)]]; r = zl("$\\dfrac{5}{6}$ h  =  ? min", ("$60 : 6 = 10$", ("60", C_)), ("$10 · 5 = 50$,   also 50 min", ("5", X_), ("50min", Y_)), y=-.1, d=1.15, g=40, bis=5)
        self.sag("Wie viele Minuten sind fünf Sechstel einer Stunde? Das Ganze sind sechzig Minuten.", [B, mz[0]], r[0], unter="Wie viele Minuten sind fünf Sechstel einer Stunde? Das Ganze sind 60 Minuten.")
        self.sag("Zuerst teilst du durch den Nenner. Ein Sechstel sind zehn Minuten.", mz[1:], r[1], unter="Zuerst teilst du durch den Nenner. Ein Sechstel sind 10 Minuten.")
        self.sag("Dann nimmst du mal den Zähler. Fünf solche Teile sind fünfzig Minuten.", r[2], unter="Dann nimmst du mal den Zähler. 5 solche Teile sind 50 Minuten.")
        self.teil("Ein Bruch ist auch eine Division")
        P = [kreisteile(3, 3, (-5.4 + i * 2.5, .9), 1.05, f) for i, f in ((0, BLAUFELD), (1, OCKERHELL))]; r = zl("2 Pizzen für 3 Kinder", "Jedes Kind bekommt von jeder Pizza $\\frac{1}{3}$.", "$2 : 3 = \\frac{2}{3}$", x=-5.8, y=-.8, d=.9, g=38, bis=5); t3 = [VGroup(Sector(radius=1.05, start_angle=PI / 2 - TAU / 3, angle=TAU / 3, arc_center=pt(1.6, .9), fill_color=BLAUFELD, fill_opacity=1, stroke_color=DUNKEL, stroke_width=4), Sector(radius=1.05, start_angle=PI / 2 - 2 * TAU / 3, angle=TAU / 3, arc_center=pt(1.6, .9), fill_color=OCKERHELL, fill_opacity=1, stroke_color=DUNKEL, stroke_width=4))]
        self.sag("Zwei Pizzen für drei Kinder. Schneide jede Pizza in Drittel.", P, r[0], unter="2 Pizzen für 3 Kinder. Schneide jede Pizza in Drittel.")
        self.sag("Jedes Kind bekommt zwei Stücke, also zwei Drittel Pizza.", r[1], t3[0])
        self.sag("Der Bruchstrich bedeutet also auch: geteilt durch. Zwei geteilt durch drei ist zwei Drittel.", r[2], unter="Der Bruchstrich bedeutet also auch: geteilt durch. 2 : 3 = 2/3.")
        self.heft("(1)  Gib $\\frac{3}{8}$ kg in g an.", "(2)  4 Liter Saft werden auf 5 Flaschen verteilt.", "Welcher Bruchteil eines Liters ist in jeder Flasche?")
        self.sag("Jetzt du: Wandle um und verteile den Saft. Halte das Video dafür an.")
        self.denkpause()
        L = gut("$1000 : 8 · 3 = 375$,   also 375 g", "$4 : 5 = \\frac{4}{5}$ Liter", y=-.1, d=1.2)
        self.sag("Eintausend Gramm durch acht sind einhundertfünfundzwanzig, mal drei sind dreihundertfünfundsiebzig Gramm.", L[0], unter="1000 Gramm durch 8 sind 125, mal 3 sind 375 Gramm.")
        self.sag("Vier geteilt durch fünf sind vier Fünftel Liter.", L[1], unter="4 : 5 sind vier Fünftel Liter.")
        k, m = self.kasten("Brüche", "Nenner: in so viele gleiche Teile teilen", "Zähler: so viele Teile nehmen", "Anteil berechnen: durch den Nenner, mal den Zähler")
        self.sag("Merke: Der Nenner sagt, in wie viele gleiche Teile man teilt. Der Zähler sagt, wie viele man nimmt.", k, m[0], m[1])
        self.sag("Einen Anteil berechnest du mit geteilt durch den Nenner und mal den Zähler.", m[2], pause=.8)
