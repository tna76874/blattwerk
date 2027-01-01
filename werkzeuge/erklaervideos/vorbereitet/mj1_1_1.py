"""MJ1-1.1 Die Zahl e und die e-Funktion"""
from bausteine import *


class MJ1_1_1(Video):
    nummer, titel = "MJ1-1.1", "Die Zahl e und die e-Funktion"
    kurz, code = "Eine Funktion, die ihre eigene Ableitung ist", "RJP4R"

    def inhalt(self):
        self.teil("Welche Basis passt genau?")
        N = Netz((-3, 2), (-1, 6), .68, .58, ort=(-4.2, -.1)); t_ = N.gerade(1, 1, GRAU, strich=True); K2 = N.kurve(lambda x: 2 ** x, -3, 2, C_, breite=5); K3 = N.kurve(lambda x: 3 ** x, -3, 1.63, Y_, breite=5); Ke = N.kurve(np.exp, -3, 1.79, ROT); n = [N.schild(text("$2^{x}$", 32, C_), 2, 3.6, RIGHT), N.schild(text("$3^{x}$", 32, Y_), 1.1, 5.6, LEFT), N.schild(text("$e^{x}$", 34, ROT), 1.75, 5.6, RIGHT)]; r = zl("Steigung bei $x = 0$:", "$2^{x}$:   etwa $0,69$", "$3^{x}$:   etwa $1,10$", "$e^{x}$:   genau $1$", "$e \\approx 2,71828$", x=.1, y=1.9, d=.9, g=40); faerbe(r[1], C_); faerbe(r[2], Y_); faerbe(r[3], ROT)
        self.sag("Zwei Exponentialfunktionen, zwei hoch x und drei hoch x. Beide gehen durch den Punkt null und eins.", N, [Create(K2), FadeIn(n[0])], [Create(K3), FadeIn(n[1])], unter="Zwei Exponentialfunktionen, 2 hoch x und 3 hoch x. Beide gehen durch den Punkt 0 und 1.")
        self.sag("Wie steil sind sie dort? Die eine etwas flacher als eins, die andere etwas steiler.", r[0], r[1], r[2], unter="Wie steil sind sie dort? Die eine etwas flacher als 1, die andere etwas steiler.")
        self.sag("Dazwischen gibt es eine Basis, bei der die Steigung genau eins ist. Sie heißt e, die Eulersche Zahl.", [Create(Ke), FadeIn(n[2]), FadeIn(t_)], r[3], r[4], unter="Dazwischen gibt es eine Basis, bei der die Steigung genau 1 ist. Sie heißt e, die Eulersche Zahl.")
        self.teil("Ableitung gleich Funktion")
        N = Netz((-3, 2), (-1, 6), .68, .58, ort=(-4.2, -.1)); Ke = N.kurve(np.exp, -3, 1.79, Y_); ta = [N.kurve(lambda x, a=a: np.exp(a) * (x - a + 1), a - .9, a + .7, BLAU, breite=5) for a in (0, 1)]; p = [N.punkt(0, 1, DUNKEL), N.punkt(1, np.e, DUNKEL)]; r = fz("$f(x) = e^{x}$,   $f'(x) = e^{x}$", "bei $x = 0$:  Höhe $1$, Steigung $1$", "bei $x = 1$:  Höhe $e$, Steigung $e$", "$e^{x} > 0$  für alle $x$", x=-.3, y=1.9, d=1, g=40)
        self.sag("Das Besondere: Die e-Funktion ist ihre eigene Ableitung.", [N, Ke], r[0])
        self.sag("An jeder Stelle ist die Steigung so groß wie der Funktionswert. Bei null ist beides eins, bei eins ist beides e.", [FadeIn(r[1]), FadeIn(p[0]), Create(ta[0])], [FadeIn(r[2]), FadeIn(p[1]), Create(ta[1])], unter="An jeder Stelle ist die Steigung so groß wie der Funktionswert. Bei 0 ist beides 1, bei 1 ist beides e.")
        self.sag("Der Graph liegt immer über der x-Achse. Nach links kommt er ihr beliebig nahe.", r[3])
        self.teil("Ableitung und Stammfunktion")
        z = fz("$f(x) = 5e^{x} - x^{2}$", "$f'(x) = 5e^{x} - 2x$", "$F(x) = 5e^{x} - \\frac{1}{3}x^{3}$", y=1.8, d=1.15, g=48); w = zl("$e^{x}$ bleibt, der Faktor bleibt auch.", y=-1.6, g=38)
        self.sag("Für Summen und Faktoren gelten die bekannten Regeln. Leiten wir diese Funktion ab.", z[0])
        self.sag("Fünf mal e hoch x bleibt stehen. Aus x Quadrat wird zwei x.", z[1], unter="5 mal e hoch x bleibt stehen. Aus x² wird 2x.")
        self.sag("Auch eine Stammfunktion ist einfach. Der Teil mit e hoch x ändert sich wieder nicht.", z[2], w[0])
        self.teil("Verwandte am Graphen erkennen")
        def kl(x, f, c): n = Netz((-2, 2), (-3, 3), .56, .5, ort=(x, .7), zahlen=False); g = [t for t in np.linspace(-2, 2, 200) if -3 <= f(t) <= 3]; return [n, n.kurve(f, g[0], g[-1], c)]
        B = [kl(-5, lambda x: np.exp(x) + 1, X_), kl(-1.6, lambda x: -np.exp(x), C_), kl(1.8, lambda x: np.exp(-x), M_)]; n = [text(t, 38, f).move_to(pt(x, -1.5)) for t, x, f in (("$e^{x} + 1$", -5, X_), ("$-e^{x}$", -1.6, C_), ("$e^{-x}$", 1.8, M_))]; w = [text(t, 24).move_to(pt(x, -2.2)) for t, x in (("nach oben", -5), ("an $x$-Achse gespiegelt", -1.6), ("an $y$-Achse gespiegelt", 2.1))]
        self.sag("Plus eins schiebt den Graphen nach oben. Die Asymptote liegt jetzt bei y gleich eins.", B[0], [n[0], w[0]], unter="Plus 1 schiebt den Graphen nach oben. Die Asymptote liegt jetzt bei y gleich 1.")
        self.sag("Ein Minus vor der e-Funktion spiegelt an der x-Achse.", B[1], [n[1], w[1]])
        self.sag("Ein Minus im Exponenten spiegelt an der y-Achse. Der Graph fällt dann.", B[2], [n[2], w[2]])
        self.heft("(1)  Leiten Sie ab:  $f(x) = 4e^{x} + x^{3}$", "(2)  Geben Sie eine Stammfunktion an:  $f(x) = 3e^{x} - 2$", "(3)  Bestimmen Sie die Tangente an $f(x) = e^{x}$ bei $x = 1$.")
        self.sag("Jetzt Sie: Bearbeiten Sie die drei Aufgaben. Halten Sie das Video dafür an.")
        self.denkpause()
        L = gut("$f'(x) = 4e^{x} + 3x^{2}$", "$F(x) = 3e^{x} - 2x$", "$y = e · x$", y=0, d=1)
        self.sag("Der Teil mit e hoch x bleibt in beiden Fällen stehen.", L[0], L[1])
        self.sag("Bei eins sind Höhe und Steigung gleich e. Die Tangente geht durch den Ursprung.", L[2], unter="Bei 1 sind Höhe und Steigung gleich e. Die Tangente geht durch den Ursprung.")
        k, m = self.kasten("e-Funktion", "$f(x) = e^{x}$  mit  $e \\approx 2,71828$", "$f'(x) = e^{x}$,  Stammfunktion $e^{x}$", "$e^{x} > 0$,  Asymptote: $x$-Achse")
        self.sag("Merke: Die e-Funktion ist ihre eigene Ableitung und ihre eigene Stammfunktion.", k, m[0], m[1])
        self.sag("Sie ist immer positiv.", m[2], pause=.8)
