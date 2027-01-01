"""MJ2-2.5 Abi-Training: Die Rutsche"""
from bausteine import *


class MJ2_2_5(Video):
    nummer, titel = "MJ2-2.5", "Abi-Training: Die Rutsche"
    kurz, code = "Ein Graph wird zum Bauplan", "P9WAP"

    def inhalt(self):
        def ru(): N = Netz((0, 4), (0, 3), 1.1, ort=(-4.1, 0), namen=("$x$", "$y$")); g = lambda x: x ** 3 / 16 - 3 * x * x / 8 + 2; return N, g, N.kurve(g, 0, 4, Y_)
        self.teil("Passt die Rutsche an beiden Enden?")
        N, g, K1 = ru(); en = [Line(N.p(-.5, 2), N.p(0, 2), color=GRAU, stroke_width=8), Line(N.p(4, 0), N.p(4.5, 0), color=GRAU, stroke_width=8)]; r = fz("$f(x) = \\frac{1}{16}x^{3} - \\frac{3}{8}x^{2} + 2$", "$f(0) = 2$,   $f(4) = 4 - 6 + 2 = 0$", "$f'(x) = \\frac{3}{16}x^{2} - \\frac{3}{4}x$", "$f'(0) = 0$,   $f'(4) = 3 - 3 = 0$", x=-.8, y=1.8, d=1, g=38)
        self.sag("Das Profil einer Rutsche in Metern, von x gleich null bis vier.", [N, K1], r[0], unter="Das Profil einer Rutsche in Metern, von x gleich 0 bis 4.")
        self.sag("Sie beginnt in zwei Meter Höhe und endet am Boden.", r[1], en, unter="Sie beginnt in 2 m Höhe und endet am Boden.")
        self.sag("Ohne Knick heißt: gleiche Steigung. Die Ableitung ist an beiden Enden null, genau wie bei den waagrechten Stücken.", r[2], r[3], unter="Ohne Knick heißt: gleiche Steigung. Die Ableitung ist an beiden Enden 0, genau wie bei den waagrechten Stücken.")
        self.teil("Wo ist es am steilsten?")
        N, g, K1 = ru(); ta = Line(N.p(.9, 1 + .825), N.p(3.1, 1 - .825), color=M_, stroke_width=6); pu = N.punkt(2, 1, GRUEN); r = fz("$f''(x) = \\frac{3}{8}x - \\frac{3}{4} = 0$", "$x = 2$", "$f'(2) = \\frac{3}{4} - \\frac{3}{2} = -\\frac{3}{4}$", "$\\tan(α) = 0,75$,   $α \\approx 36,9°$", x=-.8, y=1.8, d=1, g=38)
        self.sag("Am steilsten ist es an der Wendestelle. Setzen Sie die zweite Ableitung gleich null.", [N, K1], r[0], unter="Am steilsten ist es an der Wendestelle. Setzen Sie die zweite Ableitung gleich 0.")
        self.sag("Das ist genau in der Mitte, bei x gleich zwei.", r[1], pu, unter="Das ist genau in der Mitte, bei x gleich 2.")
        self.sag("Die Steigung ist dort minus drei Viertel. Mit dem Tangens sind das knapp siebenunddreißig Grad.", ta, r[2], r[3], unter="Die Steigung ist dort minus drei Viertel. Mit dem Tangens sind das knapp 37°.")
        self.teil("Die Seitenwand")
        N, g, K1 = ru(); F = flaeche(N, g, 0, 4, BLAUFELD); r = fz("$\\int^{4}_{0} f(x)\\,dx$", "$= [\\,\\frac{1}{64}x^{4} - \\frac{1}{8}x^{3} + 2x\\,]^{4}_{0}$", "$= 4 - 8 + 8 = 4$  (m²)", x=-.8, y=1.7, d=1.1, g=40)
        self.sag("Die Fläche unter dem Graphen soll mit Holz verkleidet werden.", [N, K1, F], r[0])
        self.sag("Bilden Sie die Stammfunktion und setzen Sie vier und null ein.", r[1], unter="Bilden Sie die Stammfunktion und setzen Sie 4 und 0 ein.")
        self.sag("Für eine Seite brauchen Sie vier Quadratmeter Holz.", r[2], unter="Für eine Seite brauchen Sie 4 m² Holz.")
        self.teil("Die Höhe an einer Stelle")
        N, g, K1 = ru(); st = Line(N.p(1, 0), N.p(1, g(1)), color=C_, stroke_width=9); r = fz("$f(1) = \\frac{1}{16} - \\frac{3}{8} + 2 \\approx 1,69$  (m)", "höchstens 1 m hoch:", "$f(x) = 1$   bei   $x = 2$", "also für  $x \\geq 2$", x=-.8, y=1.7, d=1, g=38)
        self.sag("Ein Pfosten steht bei x gleich eins. Seine Länge ist einfach der Funktionswert.", [N, K1], [st, r[0]], unter="Ein Pfosten steht bei x gleich 1. Seine Länge ist einfach der Funktionswert.")
        self.sag("Umgekehrt: Wo ist die Rutsche höchstens ein Meter hoch? Dann setzen Sie den Term gleich eins.", r[1], unter="Umgekehrt: Wo ist die Rutsche höchstens 1 m hoch? Dann setzen Sie den Term gleich 1.")
        self.sag("Das passt für x gleich zwei. Ab dort ist sie niedriger.", r[2], r[3], unter="Das passt für x gleich 2. Ab dort ist sie niedriger.")
        self.heft("Ohne Hilfsmittel:", "(1)  Eine Parabel geht durch $(0|1)$ und hat bei $x = 2$", "die Tangente  $y = 3x - 1$.  Bestimmen Sie den Term.", "(2)  Extremstelle von  $f(x) = (x - 2) · e^{x}$?")
        self.sag("Jetzt Sie, und zwar ohne Taschenrechner. Halten Sie das Video dafür an.")
        self.denkpause()
        L = gut("$f(2) = 5$,   $f'(2) = 3$:   $f(x) = \\frac{1}{2}x^{2} + x + 1$", "$f'(x) = (x - 1) · e^{x} = 0$,   $x = 1$", y=-.7, d=1.05)
        self.sag("Die Tangente liefert zwei Bedingungen: den Punkt und die Steigung.", L[0])
        self.sag("Bei der zweiten Funktion ist die Ableitung null für x gleich eins. Dort liegt ein Tiefpunkt.", L[1], unter="Bei der zweiten Funktion ist die Ableitung 0 für x gleich 1. Dort liegt ein Tiefpunkt.")
        k, m = self.kasten("So gehen Sie vor", "ohne Knick: gleiche Höhe, gleiche Steigung", "am steilsten: Wendestelle", "Fläche: Integral,  Höhe: Funktionswert")
        self.sag("Merke: Übersetzen Sie jede Frage in f, in die Ableitung oder in das Integral.", k, m[0], m[1])
        self.sag("Achten Sie auf Einheiten und einen Antwortsatz.", m[2], pause=.8)
