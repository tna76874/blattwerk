"""MJ2-2.4 Quotienten und Newton-Verfahren"""
from bausteine import *


class MJ2_2_4(Video):
    nummer, titel = "MJ2-2.4", "Quotienten und Newton-Verfahren"
    kurz, code = "Leistungsfach: Asymptoten und schnelle Näherungen", "4JP9T"

    def inhalt(self):
        self.teil("Brüche ableiten")
        z = fz("$f(x) = \\frac{4}{x - 2} = 4 · (x - 2)^{-1}$", "$f'(x) = -4 · (x - 2)^{-2} = -\\frac{4}{(x - 2)^{2}}$", y=1.6, d=1.2, g=44); w = zl("Bruch als Potenz schreiben, dann Kettenregel", y=-.9, g=38)
        self.sag("Wie leiten Sie einen Bruch ab, bei dem x im Nenner steht? Schreiben Sie ihn als Potenz.", z[0])
        self.sag("Dann genügt die Kettenregel. Die Hochzahl minus eins kommt nach vorn und wird um eins kleiner.", z[1], w[0], unter="Dann genügt die Kettenregel. Die Hochzahl −1 kommt nach vorn und wird um 1 kleiner.")
        self.teil("Nullstellen und Asymptoten")
        N = Netz((-6, 4), (-4, 6), .46, .44, ort=(-4, -.1), schritt=(2, 2)); g = lambda x: (x - 1) / (x + 2); K1 = [N.kurve(g, -6, -2.6, Y_), N.kurve(g, -1.4, 4, Y_)]; a1 = DashedLine(N.p(-2, -4), N.p(-2, 6), color=C_, stroke_width=6); a2 = DashedLine(N.p(-6, 1), N.p(4, 1), color=GRUEN, stroke_width=6); pu = N.punkt(1, 0, ROT); r = fz("$f(x) = \\frac{x - 1}{x + 2}$", "Zähler 0:   Nullstelle  $x = 1$", "Nenner 0:   senkrechte Asymptote", "bei  $x = -2$", "$x \\to \\infty$:   $f(x) \\to 1$", x=-.9, y=1.9, d=.9, g=38)
        self.sag("Ein Bruch ist null, wenn der Zähler null ist und der Nenner nicht.", [N, *K1], r[0], [r[1], pu], unter="Ein Bruch ist 0, wenn der Zähler 0 ist und der Nenner nicht.")
        self.sag("Wird der Nenner null, darf x nicht eingesetzt werden. Der Graph geht dort ins Unendliche.", [r[2], r[3], a1], unter="Wird der Nenner 0, darf x nicht eingesetzt werden. Der Graph geht dort ins Unendliche.")
        self.sag("Für große x spielen minus eins und zwei keine Rolle mehr. Der Graph nähert sich der Geraden y gleich eins.", [r[4], a2], unter="Für große x spielen −1 und 2 keine Rolle mehr. Der Graph nähert sich der Geraden y gleich 1.")
        self.teil("Die Idee von Newton")
        N = Netz((0, 4), (-2, 6), .95, .48, ort=(-4.4, -.1)); g = lambda x: .5 * x * x - 2; K1 = N.kurve(g, 0, 4, Y_); p0 = N.punkt(4, 6, M_); t1 = Line(N.p(2.5, 0), N.p(4, 6), color=M_, stroke_width=6); p1 = N.punkt(2.5, 0, M_); q1 = N.punkt(2.5, 1.125, M_); t2 = Line(N.p(2.05, 0), N.p(3.2, 2.875), color=C_, stroke_width=5); r = zl("Startwert  $x_{0} = 4$", "Tangente bis zur $x$-Achse", "nächster Wert  $x_{1} = 2{,}5$", "dann  $x_{2} = 2{,}05$", x=-1.3, y=1.9, d=.82, g=38) + [satz("$x_{n+1} = x_{n} - \\dfrac{f(x_{n})}{f'(x_{n})}$", -1.3, -1.9, g=42)]
        self.sag("Viele Nullstellen lassen sich nicht ausrechnen, aber schnell annähern. Starten Sie mit einem geschätzten Wert.", [N, K1], [p0, r[0]])
        self.sag("Gehen Sie auf der Tangente bis zur x-Achse. Dort liegt ein besserer Wert.", [t1, r[1]], [p1, r[2]])
        self.sag("Wiederholen Sie das. Nach zwei Schritten sind Sie fast bei der Nullstelle zwei.", [q1, t2, r[3]], unter="Wiederholen Sie das. Nach zwei Schritten sind Sie fast bei der Nullstelle 2.")
        self.sag("Als Formel: Wert minus Funktionswert durch Ableitung.", r[4])
        self.teil("Newton im Rechner")
        z = fz("$f(x) = x^{3} - 2x - 5$,     $f'(x) = 3x^{2} - 2$", y=1.9, g=40); G, Z = tabelle([["$n$", "$x_{n}$", "$f(x_{n})$", "$f'(x_{n})$"], ["$0$", "$2$", "$-1$", "$10$"], ["$1$", "$2{,}1$", "$0{,}061$", "$11{,}23$"], ["$2$", "$2{,}0946$", "$0{,}0005$", ""]], (-1.6, -.2), (1.4, 2.6, 2.6, 2.6), .75, 36)
        self.sag("Nehmen Sie diese Funktion und den Startwert zwei.", z[0], [G, *Z[0]], [*Z[1]], unter="Nehmen Sie diese Funktion und den Startwert 2.")
        self.sag("Zwei minus minus eins durch zehn ist zwei Komma eins. Im nächsten Schritt sind es schon zwei Komma null neun vier sechs.", [*Z[2]], [*Z[3]], unter="2 minus −1 durch 10 ist 2,1. Im nächsten Schritt sind es schon 2,0946.")
        self.sag("Der Funktionswert ist fast null. Ist die Ableitung am Startwert null, brauchen Sie einen anderen Startwert.", unter="Der Funktionswert ist fast 0. Ist die Ableitung am Startwert 0, brauchen Sie einen anderen Startwert.")
        self.heft("(1)  Leiten Sie  $f(x) = \\frac{3}{x + 1}$  ab.", "(2)  Nullstelle und Asymptoten von  $f(x) = \\frac{x - 4}{x + 1}$?", "(3)  Ein Newton-Schritt für  $f(x) = x^{2} - 3$  mit  $x_{0} = 2$?")
        self.sag("Jetzt Sie: Bearbeiten Sie alle drei Aufgaben. Halten Sie das Video dafür an.")
        self.denkpause()
        L = gut("$f'(x) = -\\frac{3}{(x + 1)^{2}}$", "Nullstelle 4,   Asymptoten  $x = -1$  und  $y = 1$", "$2 - \\frac{1}{4} = 1,75$", y=-.3, d=1)
        self.sag("Die Ableitung ist minus drei durch x plus eins zum Quadrat.", L[0], unter="Die Ableitung ist −3 durch x plus 1 zum Quadrat.")
        self.sag("Zähler null bei vier, Nenner null bei minus eins. Der Newton-Schritt ergibt eins Komma sieben fünf.", L[1], L[2], unter="Zähler 0 bei 4, Nenner 0 bei −1. Der Newton-Schritt ergibt 1,75.")
        k, m = self.kasten("Quotienten und Newton", "Zähler 0: Nullstelle", "Nenner 0: senkrechte Asymptote", "Newton: Tangente bis zur $x$-Achse")
        self.sag("Merke: Schauen Sie bei Brüchen getrennt auf Zähler und Nenner.", k, m[0], m[1])
        self.sag("Das Newton-Verfahren folgt immer wieder der Tangente.", m[2], pause=.8)
