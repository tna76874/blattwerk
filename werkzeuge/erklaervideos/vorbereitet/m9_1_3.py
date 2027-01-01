"""M9-1.3 Mit Parabeln modellieren"""
from bausteine import *


class M9_1_3(Video):
    nummer, titel = "M9-1.3", "Mit Parabeln modellieren"
    kurz, code = "Größte Werte, Bögen und Würfe", "T3AW9"

    def inhalt(self):
        rolle(d=X_, e=Y_, A=Y_)
        self.teil("Der größte Auslauf")
        W = Rectangle(width=5.4, height=.35, color=DUNKEL, stroke_width=3, fill_color=HELL, fill_opacity=1).move_to(pt(-3.9, 1.9)); F = Rectangle(width=3.8, height=1.7, stroke_width=0, fill_color=BLAUFELD, fill_opacity=.7).move_to(pt(-3.9, .875)); Zn = [Line(pt(-5.8, 1.72), pt(-5.8, .02), color=X_, stroke_width=8), Line(pt(-2, 1.72), pt(-2, .02), color=X_, stroke_width=8), Line(pt(-5.8, .02), pt(-2, .02), color=C_, stroke_width=8)]; n = [text("Mauer", 28).move_to(W), text("$x$", 36).move_to(pt(-6.15, .9)), text("$x$", 36).move_to(pt(-1.65, .9)), text("$20 - 2x$", 36, C_).move_to(pt(-3.9, -.4))]; faerbe(n[3], C_); r = zl("20 m Zaun", "$A(x) = x · (20 - 2x)$", "$= -2x^{2} + 20x$", x=-.7, y=1.7, d=1, g=42)
        self.sag("Mit zwanzig Meter Zaun soll an einer Mauer ein Auslauf entstehen. Er soll möglichst groß sein.", [W, n[0]], [F, *Zn], r[0], unter="Mit 20 m Zaun soll an einer Mauer ein Auslauf entstehen. Er soll möglichst groß sein.")
        self.sag("Nenne die kurze Seite x. Davon gibt es zwei. Für die lange Seite bleibt zwanzig minus zwei x.", [n[1], n[2]], n[3], unter="Nenne die kurze Seite x. Davon gibt es zwei. Für die lange Seite bleibt 20 minus 2x.")
        self.sag("Die Fläche ist Seite mal Seite. Das ergibt eine nach unten geöffnete Parabel.", r[1], r[2])
        self.teil("Der Scheitel gibt die Antwort")
        N = Netz((0, 11), (0, 55), .46, .058, ort=(-3.7, -.3), schritt=(2, 10), namen=("$x$", "$A$")); K1 = N.kurve(lambda x: -2 * x * x + 20 * x, 0, 10, ROT); p = [N.punkt(0, 0), N.punkt(10, 0), N.punkt(5, 50, ROT)]; r = zl("$A(x) = x · (20 - 2x)$", "Nullstellen:  0 und 10", "Mitte:  $x = 5$", "$A(5) = 5 · 10 = 50$", "5 m und 10 m, Fläche 50 m²", x=-.1, y=1.9, d=.95, g=40)
        self.sag("Null wird die Fläche bei null und bei zehn. Der höchste Punkt liegt genau dazwischen.", [N, Create(K1), r[0]], [p[0], p[1], r[1]], unter="Null wird die Fläche bei 0 und bei 10. Der höchste Punkt liegt genau dazwischen.")
        self.sag("Bei x gleich fünf ist die Fläche fünfzig Quadratmeter groß. Mehr geht nicht.", [r[2], p[2]], r[3], unter="Bei x gleich 5 ist die Fläche 50 m² groß. Mehr geht nicht.")
        self.sag("Antworte im Sachzusammenhang: Der Auslauf ist fünf Meter breit und zehn Meter lang.", r[4], unter="Antworte im Sachzusammenhang: Der Auslauf ist 5 m breit und 10 m lang.")
        self.teil("Ein Brückenbogen")
        N = Netz((-22, 22), (-11, 2), .125, .2, ort=(-3.5, .3), schritt=(10, 5)); K1 = N.kurve(lambda x: -.025 * x * x, -20, 20, ROT); p = [N.punkt(20, -10, ROT), N.punkt(10, -2.5, GRUEN)]; B = Line(N.p(-22, -10), N.p(22, -10), color=DUNKEL, stroke_width=5); hl = Line(N.p(10, -10), N.p(10, -2.5), color=GRUEN, stroke_width=5); r = zl("40 m breit, 10 m hoch", "$y = a · x^{2}$", "$-10 = a · 20^{2}$,   $a = -0,025$", "$y(10) = -0,025 · 100 = -2,5$", "Höhe:  $10 - 2,5 = 7,5$ (m)", x=.2, y=1.9, d=.95, g=38)
        self.sag("Ein Bogen ist vierzig Meter breit und zehn Meter hoch. Lege den Ursprung in den höchsten Punkt.", [N, B, K1], r[0], unter="Ein Bogen ist 40 m breit und 10 m hoch. Lege den Ursprung in den höchsten Punkt.")
        self.sag("Dann brauchst du nur a. Der rechte Fußpunkt liegt bei zwanzig und minus zehn.", r[1], [p[0], r[2]], unter="Dann brauchst du nur a. Der rechte Fußpunkt liegt bei 20 und −10.")
        self.sag("Wie hoch ist er zehn Meter neben der Mitte? Dort ist y gleich minus zwei Komma fünf. Zum Boden sind es also sieben Komma fünf Meter.", r[3], [p[1], hl, r[4]], unter="Wie hoch ist er 10 m neben der Mitte? Dort ist y gleich −2,5. Zum Boden sind es also 7,5 m.")
        self.teil("Ein Ballwurf")
        N = Netz((0, 9), (0, 6), .56, ort=(-3.7, -.3)); f = lambda x: -.25 * (x - 4) ** 2 + 5; K1 = N.kurve(f, 0, 8.47, ROT); p = [N.punkt(4, 5, ROT), N.punkt(0, 1, GRUEN)]; n = [N.schild(text("$S(4|5)$", 30), 4, 5, UP), N.schild(text("$P(0|1)$", 30), 0, 1, RIGHT)]; r = zl("$y = a · (x - 4)^{2} + 5$", "$1 = a · 16 + 5$", "$a = -0,25$", "$y = -0,25 · (x - 4)^{2} + 5$", x=-.2, y=1.8, d=1, g=40)
        self.sag("Ein Ball wird in ein Meter Höhe abgeworfen. Nach vier Meter ist er am höchsten Punkt, fünf Meter hoch.", [N, Create(K1)], [p[1], n[1]], [p[0], n[0]], unter="Ein Ball wird in 1 m Höhe abgeworfen. Nach 4 m ist er am höchsten Punkt, 5 m hoch.")
        self.sag("Kennst du den Scheitel, nimm die Scheitelform. Der Abwurfpunkt liefert a.", r[0], r[1])
        self.sag("A ist minus null Komma zwei fünf. Damit kannst du jede Höhe auf der Bahn berechnen.", r[2], r[3], unter="a ist −0,25. Damit kannst du jede Höhe auf der Bahn berechnen.")
        self.heft("(1)  Zwei Zahlen haben die Summe 14.", "Ihr Produkt soll möglichst groß sein. Bestimme sie.", "(2)  Ein Bogen ist 12 m breit und 9 m hoch. Gib die Gleichung an.")
        self.sag("Jetzt du: Bestimme die beiden Zahlen und die Gleichung des Bogens. Halte das Video dafür an.")
        self.denkpause()
        L = gut("$x · (14 - x)$:   Nullstellen 0 und 14,   $x = 7$", "$-9 = a · 6^{2}$,   $a = -0,25$:   $y = -0,25x^{2}$", y=-.1, d=1.1)
        self.sag("Das Produkt ist x mal vierzehn minus x. In der Mitte liegt die sieben. Beide Zahlen sind sieben.", L[0], unter="Das Produkt ist x mal 14 minus x. In der Mitte liegt die 7. Beide Zahlen sind 7.")
        self.sag("Beim Bogen ist der Fußpunkt bei sechs und minus neun. Also ist a gleich minus null Komma zwei fünf.", L[1], unter="Beim Bogen ist der Fußpunkt bei 6 und −9. Also ist a gleich −0,25.")
        k, m = self.kasten("Mit Parabeln modellieren", "Skizze, Größe mit einer Variable aufschreiben", "Scheitel bestimmen: größter oder kleinster Wert", "Ursprung geschickt legen, $a$ mit einem Punkt")
        self.sag("Merke: Stelle einen Term mit nur einer Variable auf und suche den Scheitel.", k, m[0], m[1])
        self.sag("Bei Bögen und Würfen legst du den Ursprung geschickt und bestimmst a mit einem Punkt.", m[2], pause=.8)
