"""MJ1-2.3 Flächeninhalte berechnen"""
from bausteine import *


class MJ1_2_3(Video):
    nummer, titel = "MJ1-2.3", "Flächeninhalte berechnen"
    kurz, code = "Nullstellen, Schnittstellen, Beträge", "MX7A4"

    def inhalt(self):
        self.teil("Integral oder Fläche?")
        N = Netz((-3, 3), (-4, 4), .72, .5, ort=(-4.2, -.2)); g = lambda x: x ** 3 - 4 * x; K1 = N.kurve(g, -2.38, 2.38, Y_); F = [flaeche(N, g, -2, 0, BLAUFELD), flaeche(N, g, 0, 2, ROTHELL)]; n = [text(t, 34, f).move_to(N.p(a, b)).set_z_index(3) for t, a, b, f in (("$+4$", -1.15, 1.3, X_), ("$-4$", 1.15, -1.3, ROT))]; r = fz("$f(x) = x^{3} - 4x$", "$\\int^{2}_{-2} f(x)\\,dx = 4 - 4 = 0$", "Fläche:  $4 + 4 = 8$", "Nullstellen:  $-2$, $0$, $2$", x=-1.2, y=1.9, d=1, g=40)
        self.sag("Wie groß ist die gefärbte Fläche? Links liegt sie über der Achse, rechts darunter.", [N, K1, r[0]], [F[0], F[1]])
        self.sag("Das Integral von minus zwei bis zwei ist null. Die Fläche ist aber nicht null!", [n[0], n[1]], r[1], unter="Das Integral von −2 bis 2 ist 0. Die Fläche ist aber nicht 0!")
        self.sag("Rechnen Sie deshalb von Nullstelle zu Nullstelle und addieren Sie die Beträge.", r[3], r[2])
        self.teil("Vom Graphen eingeschlossen")
        N = Netz((-1, 5), (-2, 4), .7, ort=(-4.2, -.2)); g = lambda x: x * x - 4 * x + 3; K1 = N.kurve(g, -.236, 4.236, Y_); F = flaeche(N, g, 1, 3, BLAUFELD); r = fz("$f(x) = x^{2} - 4x + 3$", "Nullstellen:  $1$ und $3$", "$\\int^{3}_{1} f(x)\\,dx = [\\,\\frac{1}{3}x^{3} - 2x^{2} + 3x\\,]^{3}_{1}$", "$= 0 - \\frac{4}{3} = -\\frac{4}{3}$", "$A = \\frac{4}{3}$", x=-1.2, y=1.9, d=.97, g=38)
        self.sag("Welche Fläche schließt diese Parabel mit der x-Achse ein? Die Grenzen sind die Nullstellen.", [N, K1, r[0]], r[1], F)
        self.sag("Das Integral ist negativ, weil die Fläche unter der Achse liegt.", r[2], r[3])
        self.sag("Der Flächeninhalt ist der Betrag: vier Drittel.", r[4])
        self.teil("Zwischen zwei Graphen")
        N = Netz((-3, 3), (-1, 5), .7, ort=(-4.2, -.2)); f = lambda x: 4 - x * x; g = lambda x: x + 2; K1 = N.kurve(f, -2.236, 2.236, Y_); K2 = N.gerade(1, 2, BLAU, strich=True); F = flaeche(N, f, -2, 1, OCKERHELL, g); n = [N.schild(text("$f$", 32, Y_), 1.5, 2.1, RIGHT), N.schild(text("$g$", 32, BLAU), 2.5, 4.2, DR)]; r = fz("$4 - x^{2} = x + 2$:   $-2$ und $1$", ("$f(x) - g(x) = 2 - x - x^{2}$", ("g(x)", X_)), "$\\int^{1}_{-2} (2 - x - x^{2})\\,dx$", "$= \\frac{7}{6} - (-\\frac{10}{3}) = 4,5$", x=-1.1, y=1.9, d=1.05, g=40)
        self.sag("Jetzt zwei Graphen. Setzen Sie gleich: Sie schneiden sich bei minus zwei und eins.", [N, K1, K2, *n], r[0], unter="Jetzt zwei Graphen. Setzen Sie gleich: Sie schneiden sich bei −2 und 1.")
        self.sag("Zwischen den Schnittstellen liegt f oben. Integrieren Sie die Differenz, oben minus unten.", F, r[1], r[2])
        self.sag("Das ergibt vier Komma fünf. Ob die Fläche über oder unter der x-Achse liegt, ist dabei egal.", r[3], unter="Das ergibt 4,5. Ob die Fläche über oder unter der x-Achse liegt, ist dabei egal.")
        self.teil("So finden Sie den Ansatz")
        z = zl("1.  Skizze und Grenzen: Nullstellen oder Schnittstellen", "2.  Teilflächen bilden, wenn die Lage wechselt", "3.  Oben minus unten integrieren", "4.  Beträge addieren", y=1.8, d=1.05, g=40)
        self.sag("Gehen Sie immer gleich vor. Eine Skizze zeigt, wo die Grenzen liegen.", z[0])
        self.sag("Kreuzen sich die Graphen mehrmals, teilen Sie die Fläche auf.", z[1], z[2], z[3])
        self.heft("Berechnen Sie den Inhalt der eingeschlossenen Fläche.", "(1)  $f(x) = 9 - x^{2}$ und die $x$-Achse", "(2)  $f(x) = x^{2}$ und $g(x) = 2x$")
        self.sag("Jetzt Sie: Berechnen Sie beide Flächen. Halten Sie das Video dafür an.")
        self.denkpause()
        L = gut("$[\\,9x - \\frac{1}{3}x^{3}\\,]^{3}_{-3} = 18 + 18 = 36$", "$[\\,x^{2} - \\frac{1}{3}x^{3}\\,]^{2}_{0} = 4 - \\frac{8}{3} = \\frac{4}{3}$", y=0, d=1.2)
        self.sag("Die Nullstellen sind minus drei und drei. Die Fläche ist sechsunddreißig.", L[0], unter="Die Nullstellen sind −3 und 3. Die Fläche ist 36.")
        self.sag("Die Schnittstellen sind null und zwei, und die Gerade liegt oben. Das ergibt vier Drittel.", L[1], unter="Die Schnittstellen sind 0 und 2, und die Gerade liegt oben. Das ergibt vier Drittel.")
        k, m = self.kasten("Flächeninhalte", "mit der $x$-Achse: von Nullstelle zu Nullstelle", "zwischen Graphen: von Schnittstelle zu Schnittstelle", "oben minus unten, Beträge addieren")
        self.sag("Merke: Erst die Grenzen bestimmen, dann integrieren.", k, m[0], m[1])
        self.sag("Flächeninhalte sind nie negativ. Achten Sie auf den Wechsel von oben und unten.", m[2], pause=.8)
