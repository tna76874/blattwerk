"""MJ1-1.4 Funktionen mit e untersuchen"""
from bausteine import *


class MJ1_1_4(Video):
    nummer, titel = "MJ1-1.4", "Funktionen mit e untersuchen"
    kurz, code = "Von der Gleichung zum Graphen", "7733X"

    def inhalt(self):
        rolle(W=DUNKEL)
        self.teil("Schnittpunkte und Verhalten")
        z = fz("$f(x) = (x + 2) · e^{-x}$", "Nullstelle:  $x + 2 = 0$,   $x = -2$", "$y$-Achse:  $f(0) = 2 · e^{0} = 2$", "$x → ∞$:   $f(x) → 0$", "$x → -∞$:   $f(x) → -∞$", y=1.9, d=.95, g=42)
        self.sag("Untersuchen wir diese Funktion Schritt für Schritt. Zuerst die Schnittpunkte mit den Achsen.", z[0], z[1], z[2])
        self.sag("Für große x geht e hoch minus x gegen null, und zwar schneller als die Klammer wächst.", z[3], unter="Für große x geht e hoch minus x gegen 0, und zwar schneller als die Klammer wächst.")
        self.sag("Für sehr kleine x ist die Klammer negativ und die e-Potenz riesig. Der Graph kommt also von unten.", z[4])
        self.teil("Hochpunkt und Wendepunkt")
        z = fz("$f'(x) = (1 - (x + 2)) · e^{-x} = (-x - 1) · e^{-x}$", "$-x - 1 = 0$,   $x = -1$,   $f(-1) = e$", "von $+$ nach $-$:   Hochpunkt $H(-1|e)$", "$f''(x) = (-1 + x + 1) · e^{-x} = x · e^{-x}$", "$x = 0$ mit Wechsel:   Wendepunkt $W(0|2)$", y=1.9, d=.95, g=40)
        self.sag("Ableiten mit Produktregel und Kettenregel. Die Klammer wird bei minus eins null.", z[0], z[1], unter="Ableiten mit Produktregel und Kettenregel. Die Klammer wird bei −1 null.")
        self.sag("Dort wechselt die Ableitung von plus nach minus. Das ist ein Hochpunkt.", z[2])
        self.sag("Die zweite Ableitung ist x mal e hoch minus x. Bei null wechselt sie das Vorzeichen: ein Wendepunkt.", z[3], z[4], unter="Die zweite Ableitung ist x mal e hoch minus x. Bei 0 wechselt sie das Vorzeichen: ein Wendepunkt.")
        self.teil("Jetzt zeichnen")
        N = Netz((-3, 5), (-3, 4), .66, ort=(-3.4, -.2)); K1 = N.kurve(lambda x: (x + 2) * np.exp(-x), -2.27, 5, Y_); p = [N.punkt(-2, 0, GRUEN), N.punkt(-1, np.e, GRUEN), N.punkt(0, 2, GRUEN)]; n = [N.schild(text("$H$", 32), -1, np.e, UL), N.schild(text("$W$", 32), 0, 2, UR)]; r = zl("$N(-2|0)$", "$H(-1|2,7)$", "$W(0|2)$", "rechts: Annäherung", "an die $x$-Achse", x=1.8, y=1.8, d=.85, g=38)
        self.sag("Tragen Sie alle Punkte ein.", N, [p[0], r[0]], [p[1], n[0], r[1]], [p[2], n[1], r[2]])
        self.sag("Der Graph kommt von unten, steigt bis zum Hochpunkt, fällt und nähert sich der x-Achse.", Create(K1), [r[3], r[4]])
        self.teil("Eine Summe statt eines Produkts")
        N = Netz((-2, 3), (-2, 5), .7, ort=(-4.2, -.2)); K1 = N.kurve(lambda x: np.exp(x) - 2 * x, -1.45, 2.14, Y_); A_ = N.gerade(-2, 0, C_, strich=True); p = N.punkt(np.log(2), 2 - 2 * np.log(2), GRUEN); r = fz("$f(x) = e^{x} - 2x$", "$f'(x) = e^{x} - 2 = 0$", "$x = \\ln(2) \\approx 0,69$", "$T(0,69|0,61)$:  keine Nullstelle", "$x → -∞$:  Gerade $y = -2x$", x=-.9, y=1.9, d=.95, g=38)
        self.sag("Hier kommt keine Klammer vor. Die Ableitung ist e hoch x minus zwei.", r[0], r[1], unter="Hier kommt keine Klammer vor. Die Ableitung ist e hoch x minus 2.")
        self.sag("Nullsetzen und logarithmieren. Der Tiefpunkt liegt über der x-Achse, also gibt es keine Nullstelle.", r[2], [N, K1], [p, r[3]])
        self.sag("Nach links wird e hoch x winzig. Übrig bleibt die Gerade y gleich minus zwei x. Ihr nähert sich der Graph.", [A_, r[4]], unter="Nach links wird e hoch x winzig. Übrig bleibt die Gerade y gleich −2x. Ihr nähert sich der Graph.")
        self.heft("Gegeben ist $f(x) = (x - 1) · e^{x}$.", "(1)  Bestimmen Sie die Nullstelle und den Extrempunkt.", "(2)  Beschreiben Sie das Verhalten für $x → -∞$.")
        self.sag("Jetzt Sie: Untersuchen Sie diese Funktion. Halten Sie das Video dafür an.")
        self.denkpause()
        L = gut("Nullstelle:  $x = 1$", "$f'(x) = x · e^{x} = 0$:   $T(0|-1)$", "$f(x) → 0$:   Annäherung an die $x$-Achse", y=0, d=1)
        self.sag("Die Nullstelle ist eins. Die Ableitung ist x mal e hoch x, also liegt bei null ein Tiefpunkt.", L[0], L[1], unter="Die Nullstelle ist 1. Die Ableitung ist x mal e hoch x, also liegt bei 0 ein Tiefpunkt.")
        self.sag("Nach links gewinnt die e-Potenz. Der Graph nähert sich der x-Achse von unten.", L[2])
        k, m = self.kasten("Funktionen mit e untersuchen", "Nullstellen: nur der andere Faktor zählt", "Für $x → ±∞$ gewinnt die e-Potenz", "$f'(x) = 0$: Extrempunkte,  $f''(x) = 0$: Wendepunkte")
        self.sag("Merke: Bei Produkten entscheidet immer der Faktor ohne e.", k, m[0])
        self.sag("Für das Verhalten am Rand gewinnt die e-Potenz. Der Rest läuft wie gewohnt.", m[1], m[2], pause=.8)
