"""MJ1-1.2 Produktregel und Kettenregel"""
from bausteine import *


class MJ1_1_2(Video):
    nummer, titel = "MJ1-1.2", "Produktregel und Kettenregel"
    kurz, code = "Welche Regel, und in welcher Reihenfolge?", "JNP3D"

    def inhalt(self):
        self.teil("Ein Produkt ableiten")
        z = fz("$f(x) = x^{2} · e^{x}$", "$f'(x) = 2x · e^{x} + x^{2} · e^{x}$", "$f'(x) = (2x + x^{2}) · e^{x}$", y=.6, d=1.05, g=46); h_ = satz("$(u · v)' = u' · v + u · v'$", -5.6, 1.9, g=46, z="(u·v)'=u'·v+u·v'"); farbig(h_, X_, 1, 7, 8, 12); farbig(h_, C_, 3, 10, 14, 15); farbig(z[0], X_, 5, 6); farbig(z[0], C_, 8, 9); farbig(z[1], X_, 6, 7, 12, 13); farbig(z[1], C_, 9, 10, 15, 16)
        self.sag("Hier werden zwei Funktionen multipliziert: x Quadrat und e hoch x. Dafür gibt es die Produktregel.", z[0], h_, unter="Hier werden zwei Funktionen multipliziert: x² und e hoch x. Dafür gibt es die Produktregel.")
        self.sag("Leiten Sie erst den einen Faktor ab, dann den anderen, und addieren Sie.", z[1])
        self.sag("Klammern Sie e hoch x aus. Das hilft später beim Suchen der Nullstellen.", z[2])
        self.teil("Außen und innen")
        z = fz("$f(x) = (2x + 1)^{4}$", "$f'(x) = 4 · (2x + 1)^{3} · 2$", "$f'(x) = 8 · (2x + 1)^{3}$", x=-5.6, y=1.9, d=1, g=44); u = [satz(t, 1.6, y, g=34) for t, y in (("außen:  $(...)^{4}$", 1.9), ("innen:  $2x + 1$", 1.1), ("innen abgeleitet:  $2$", .3))]; [faerbe(q, f) for q, f in zip(u, (Y_, C_, M_))]; e_ = fz("$g(x) = e^{3x}$", "$g'(x) = e^{3x} · 3 = 3e^{3x}$", y=-1.1, d=1, g=44); farbig(z[1], M_, len(z[1]) - 1); farbig(e_[1], M_, 10)
        self.sag("Diese Funktion ist verkettet. Außen steht hoch vier, innen zwei x plus eins.", z[0], u[0], u[1], unter="Diese Funktion ist verkettet. Außen steht hoch 4, innen 2x plus 1.")
        self.sag("Kettenregel: äußere Ableitung mal innere Ableitung. Das Innere bleibt dabei stehen.", z[1], u[2], z[2])
        self.sag("Bei e hoch drei x bleibt die e-Funktion, und der Faktor drei kommt von innen dazu.", e_[0], e_[1], unter="Bei e hoch 3x bleibt die e-Funktion, und der Faktor 3 kommt von innen dazu.")
        self.teil("Beide Regeln zusammen")
        z = fz("$f(x) = (2x - 1) · e^{-2x}$", "$f'(x) = 2 · e^{-2x} + (2x - 1) · (-2) · e^{-2x}$", "$f'(x) = (2 - 4x + 2) · e^{-2x}$", "$f'(x) = (4 - 4x) · e^{-2x}$", "waagrechte Tangente:  $4 - 4x = 0$,   $x = 1$", y=1.9, d=.95, g=42); farbig(z[1], C_, *range(20, 24))
        self.sag("Jetzt ein Produkt, in dem eine Verkettung steckt.", z[0])
        self.sag("Die Produktregel gibt den Rahmen vor. Für den zweiten Faktor brauchen Sie die Kettenregel, daher kommt die minus zwei.", z[1], unter="Die Produktregel gibt den Rahmen vor. Für den zweiten Faktor brauchen Sie die Kettenregel, daher kommt die −2.")
        self.sag("Ausklammern und zusammenfassen. Achten Sie auf die Vorzeichen.", z[2], z[3])
        self.sag("Die e-Funktion wird nie null. Also entscheidet nur die Klammer: x ist eins.", z[4], unter="Die e-Funktion wird nie 0. Also entscheidet nur die Klammer: x ist 1.")
        self.teil("Erst schauen, dann rechnen")
        G, Z = tabelle([["Funktion", "Regel"], ["$e^{5x}$", "Kette"], ["$x · \\sin(x)$", "Produkt"], ["$x^{3} + e^{x}$", "nur Summe"], ["$x^{2} · e^{-x}$", "Produkt und Kette"]], (-1.8, .5), (3.6, 4.8), .8, 36)
        self.sag("Entscheiden Sie zuerst, welche Regel Sie brauchen.", [G, *Z[0]], *[[*q] for q in Z[1:3]])
        self.sag("Eine Summe braucht weder die eine noch die andere Regel. Beim letzten Term brauchen Sie beide.", [*Z[3]], [*Z[4]])
        self.heft("Leiten Sie ab.", "(1)  $f(x) = x · e^{4x}$     (2)  $f(x) = \\sin(3x)$     (3)  $f(x) = x^{3} · e^{x}$")
        self.sag("Jetzt Sie: Leiten Sie die drei Funktionen ab. Halten Sie das Video dafür an.")
        self.denkpause()
        L = gut("$f'(x) = e^{4x} + x · 4e^{4x} = (1 + 4x) · e^{4x}$", "$f'(x) = 3 · \\cos(3x)$", "$f'(x) = (3x^{2} + x^{3}) · e^{x}$", y=.3, d=1.05)
        self.sag("Die erste braucht Produktregel und Kettenregel.", L[0])
        self.sag("Beim Sinus kommt die drei nach vorn. Die dritte ist ein reines Produkt.", L[1], L[2], unter="Beim Sinus kommt die 3 nach vorn. Die dritte ist ein reines Produkt.")
        k, m = self.kasten("Ableitungsregeln", "Produkt:  $u' · v + u · v'$", "Kette: äußere mal innere Ableitung", "$e^{mx}$ abgeleitet:  $m · e^{mx}$")
        self.sag("Merke: Beim Produkt entstehen zwei Summanden.", k, m[0])
        self.sag("Bei der Verkettung multiplizieren Sie mit der inneren Ableitung.", m[1], m[2], pause=.8)
