"""MJ1-2.4 Graph und Stammfunktion"""
from bausteine import *


class MJ1_2_4(Video):
    nummer, titel = "MJ1-2.4", "Graph und Stammfunktion"
    kurz, code = "Aus dem Graphen von f auf F schließen", "EK44N"

    def inhalt(self):
        f = lambda x: .5 * (x + 1) * (x - 3); F = lambda x: x ** 3 / 6 - x * x / 2 - 1.5 * x
        self.teil("Zwei Graphen, eine Geschichte")
        N = Netz((-3, 5), (-5, 3), .6, ort=(-3.6, -.2)); K1 = N.kurve(f, -2.16, 4.16, Y_); K2 = N.kurve(F, -2.9, 5, ZWEI, strich=False); n = [N.schild(text("$f$", 34, Y_), -2.1, 2.4, LEFT), N.schild(text("$F$", 34, ZWEI), 4.9, 1.2, LEFT)]; r = fz("$F'(x) = f(x)$", "$f(x) > 0$:   $F$ steigt", "$f(x) < 0$:   $F$ fällt", x=.5, y=1.8, d=1, g=42); S1 = [flaeche(N, f, -2.16, -1, BLAUFELD), flaeche(N, f, 3, 4.16, BLAUFELD), flaeche(N, f, -1, 3, ROTHELL)]
        self.sag("Sie kennen den Graphen von f. Wie sieht eine Stammfunktion F dazu aus?", [N, K1, n[0]], r[0])
        self.sag("F ist die Steigung von F. Wo f positiv ist, steigt F. Wo f negativ ist, fällt F.", [S1[0], S1[1], r[1]], [S1[2], r[2]], unter="f ist die Steigung von F. Wo f positiv ist, steigt F. Wo f negativ ist, fällt F.")
        self.sag("Damit ist die Form schon klar: erst hoch, dann runter, dann wieder hoch.", [Create(K2), FadeIn(n[1])])
        self.teil("Besondere Stellen")
        N = Netz((-3, 5), (-5, 3), .6, ort=(-3.6, -.2)); K1 = N.kurve(f, -2.16, 4.16, Y_); K2 = N.kurve(F, -2.9, 5, ZWEI); v = [DashedLine(N.p(x, 2.6), N.p(x, -4.9), color=c, stroke_width=4) for x, c in ((-1, M_), (3, M_), (1, C_))]; p = [N.punkt(x, F(x), c) for x, c in ((-1, M_), (3, M_), (1, C_))]; r = zl("$f$ Nullstelle, $+$ nach $-$:", "$F$ Hochpunkt", "$f$ Nullstelle, $-$ nach $+$:", "$F$ Tiefpunkt", "$f$ Extremstelle:  $F$ Wendestelle", x=.4, y=1.9, d=.82, g=36); [faerbe(r[i], M_) for i in (1, 3)]; faerbe(r[4], C_)
        self.sag("Bei minus eins wechselt f von plus nach minus. Dort hat F einen Hochpunkt.", [N, K1, K2], [Create(v[0]), FadeIn(p[0])], [r[0], r[1]], unter="Bei −1 wechselt f von plus nach minus. Dort hat F einen Hochpunkt.")
        self.sag("Bei drei wechselt f von minus nach plus. Dort liegt ein Tiefpunkt von F.", [Create(v[1]), FadeIn(p[1])], [r[2], r[3]], unter="Bei 3 wechselt f von minus nach plus. Dort liegt ein Tiefpunkt von F.")
        self.sag("Bei eins ist f am kleinsten. F fällt dort am steilsten: eine Wendestelle.", [Create(v[2]), FadeIn(p[2])], r[4], unter="Bei 1 ist f am kleinsten. F fällt dort am steilsten: eine Wendestelle.")
        self.teil("Verschieben ist erlaubt")
        N = Netz((-3, 5), (-5, 5), .6, .48, ort=(-3.6, -.2)); Ks = [N.kurve(lambda x, c=c: F(x) + c, a, b, q) for c, a, b, q in ((0, -2.9, 5, ZWEI), (2, -3, 5, X_), (4, -3, 4.75, C_))]; r = zl("gleiche Steigung an jeder Stelle", "$F(x) + c$  ist auch Stammfunktion", "Ein Punkt legt $c$ fest.", x=.4, y=1.6, d=1, g=36)
        self.sag("Es gibt nicht nur eine Stammfunktion. Verschieben Sie F nach oben, bleibt die Steigung gleich.", N, [Create(Ks[0])], [Create(Ks[1])], [Create(Ks[2])])
        self.sag("Alle diese Graphen gehören zu f. Erst ein gegebener Punkt legt fest, welcher gemeint ist.", r[0], r[1], r[2])
        self.teil("Werte aus Flächen")
        z = fz("$F(3) = F(0) + \\int^{3}_{0} f(x)\\,dx$", "gegeben:  $F(0) = 2$", "Fläche unter der Achse:  $4,5$", "$F(3) = 2 - 4,5 = -2,5$", y=1.8, d=1.05, g=44)
        self.sag("Auch Funktionswerte von F bekommen Sie aus dem Graphen von f.", z[0])
        self.sag("F von null ist zwei, und die Fläche zwischen null und drei hat den Inhalt vier Komma fünf. Sie liegt unter der Achse.", z[1], z[2], unter="F von 0 ist 2, und die Fläche zwischen 0 und 3 hat den Inhalt 4,5. Sie liegt unter der Achse.")
        self.sag("Also nimmt F um vier Komma fünf ab und landet bei minus zwei Komma fünf.", z[3], unter="Also nimmt F um 4,5 ab und landet bei −2,5.")
        self.heft("Gegeben ist $f(x) = 2 - x$.  $F$ ist Stammfunktion mit $F(0) = 0$.", "(1)  Wo hat $F$ eine Extremstelle, und welche Art?", "(2)  Bestimmen Sie den Term von $F$ und den Extrempunkt.")
        self.sag("Jetzt Sie: Schließen Sie von f auf F. Halten Sie das Video dafür an.")
        self.denkpause()
        L = gut("bei $x = 2$, von $+$ nach $-$:   Hochpunkt", "$F(x) = 2x - \\frac{1}{2}x^{2}$", "$F(2) = 4 - 2 = 2$:   $H(2|2)$", y=0, d=1.05)
        self.sag("F hat bei zwei eine Nullstelle mit Wechsel von plus nach minus. Also ein Hochpunkt.", L[0], unter="f hat bei 2 eine Nullstelle mit Wechsel von plus nach minus. Also ein Hochpunkt.")
        self.sag("Der Term bestätigt das. Der Hochpunkt liegt bei zwei und zwei.", L[1], L[2], unter="Der Term bestätigt das. Der Hochpunkt liegt bei 2 und 2.")
        k, m = self.kasten("Graph von f und Graph von F", "$f$ positiv: $F$ steigt,  $f$ negativ: $F$ fällt", "$f$ Nullstelle mit Wechsel: $F$ Extremstelle", "$f$ Extremstelle: $F$ Wendestelle")
        self.sag("Merke: f ist die Steigung von F.", k, m[0])
        self.sag("Nullstellen von f werden zu Extremstellen, Extremstellen von f zu Wendestellen.", m[1], m[2], pause=.8)
