"""MJ2-2.1 Funktionsterme bestimmen"""
from bausteine import *


class MJ2_2_1(Video):
    nummer, titel = "MJ2-2.1", "Funktionsterme bestimmen"
    kurz, code = "Aus Eigenschaften wird ein Term", "4HKK9"

    def inhalt(self):
        self.teil("Eigenschaften übersetzen")
        G, Z = tabelle([["Text", "Gleichung"], ["Der Graph geht durch $P(2|4)$.", "$f(2) = 4$"], ["Steigung $3$ an der Stelle $1$", "$f'(1) = 3$"], ["Extrempunkt an der Stelle $2$", "$f'(2) = 0$"], ["Wendepunkt an der Stelle $1$", "$f''(1) = 0$"]], (-1, .6), (6.4, 3.4), .82, 34)
        self.sag("Sie kennen Eigenschaften eines Graphen und suchen den Funktionsterm. Übersetzen Sie zuerst jede Eigenschaft in eine Gleichung.", [G, *Z[0]])
        self.sag("Ein Punkt gehört zu f, eine Steigung zur ersten Ableitung.", [*Z[1]], [*Z[2]])
        self.sag("Bei einem Extrempunkt ist die erste Ableitung null, bei einem Wendepunkt die zweite.", [*Z[3]], [*Z[4]], unter="Bei einem Extrempunkt ist die erste Ableitung 0, bei einem Wendepunkt die zweite.")
        self.teil("Eine Funktion dritten Grades")
        N = Netz((-1, 4), (-1, 5), .75, .6, ort=(-4.5, -.1)); g = lambda x: -x ** 3 + 3 * x * x; K1 = N.kurve(g, -1, 3.2, Y_); pk = [N.punkt(0, 0, GRUEN), N.punkt(2, 4, GRUEN)]; r = fz("$f(x) = ax^{3} + bx^{2} + cx + d$", "$f(0) = 0$,   $f'(0) = 0$:   $c = d = 0$", "$f(2) = 4$:   $8a + 4b = 4$", "$f'(2) = 0$:   $12a + 4b = 0$", "$a = -1$,   $b = 3$", x=-1.5, y=1.9, d=.9, g=37)
        self.sag("Gesucht ist eine Funktion dritten Grades. Der Tiefpunkt liegt im Ursprung, der Hochpunkt bei zwei und vier.", [N, *pk], r[0], unter="Gesucht ist eine Funktion dritten Grades. Der Tiefpunkt liegt im Ursprung, der Hochpunkt bei 2 und 4.")
        self.sag("Der Ursprung liefert zwei Gleichungen. Damit fallen c und d weg.", r[1])
        self.sag("Der Hochpunkt liefert auch zwei: eine für den Punkt und eine für die Steigung null.", r[2], r[3], unter="Der Hochpunkt liefert auch zwei: eine für den Punkt und eine für die Steigung 0.")
        self.sag("Ziehen Sie die Gleichungen voneinander ab. a ist minus eins und b ist drei. Der Graph passt.", r[4], K1, unter="Ziehen Sie die Gleichungen voneinander ab. a ist −1 und b ist 3. Der Graph passt.")
        self.teil("Symmetrie spart Arbeit")
        z = fz("Symmetrie zur $y$-Achse:   $f(x) = ax^{4} + bx^{2} + c$", "durch $(0|3)$:   $c = 3$", "Tiefpunkt $(2|-5)$:   $16a + 4b = -8$,   $32a + 4b = 0$", "$f(x) = \\frac{1}{2}x^{4} - 4x^{2} + 3$", y=1.7, d=1, g=38)
        self.sag("Ist der Graph symmetrisch zur y-Achse, kommen nur gerade Hochzahlen vor. Beim Ursprung sind es nur ungerade.", z[0])
        self.sag("Statt fünf Unbekannten bleiben drei. Der Punkt auf der y-Achse gibt c.", z[1])
        self.sag("Der Tiefpunkt liefert die beiden anderen Gleichungen.", z[2], z[3])
        self.teil("Auch mit der e-Funktion")
        z = fz("$f(x) = a · e^{kx}$,   $f(0) = 2$,   $f(3) = 6$", "$a = 2$", "$2 · e^{3k} = 6$,   $3k = \\ln(3)$", "$k = \\frac{1}{3} · \\ln(3) \\approx 0,366$", y=1.7, d=1, g=40)
        self.sag("Bei Wachstum suchen Sie a und k. Der Wert bei null ist sofort a.", z[0], z[1], unter="Bei Wachstum suchen Sie a und k. Der Wert bei 0 ist sofort a.")
        self.sag("Den zweiten Punkt einsetzen und mit dem Logarithmus auflösen.", z[2], z[3])
        self.heft("(1)  Parabel: Tiefpunkt $(2|-1)$,  durch $(0|3)$", "(2)  $f$ hat Grad 3, ist symmetrisch zum Ursprung und hat", "den Hochpunkt $(1|2)$.  Bestimmen Sie beide Terme.")
        self.sag("Jetzt Sie: Bestimmen Sie die zwei Funktionsterme. Halten Sie das Video dafür an.")
        self.denkpause()
        L = gut("$a · 4 - 1 = 3$,   $f(x) = (x - 2)^{2} - 1$", "$a + b = 2$,   $3a + b = 0$:   $f(x) = -x^{3} + 3x$", y=-.2, d=1.05)
        self.sag("Bei der Parabel hilft die Scheitelform. a ist eins.", L[0], unter="Bei der Parabel hilft die Scheitelform. a ist 1.")
        self.sag("Bei der zweiten Funktion genügen zwei Unbekannte: minus eins und drei.", L[1], unter="Bei der zweiten Funktion genügen zwei Unbekannte: −1 und 3.")
        k, m = self.kasten("Funktionsterme bestimmen", "Ansatz wählen, Symmetrie nutzen", "jede Eigenschaft in eine Gleichung übersetzen", "System lösen, am Graphen prüfen")
        self.sag("Merke: Für jede Unbekannte brauchen Sie eine Gleichung.", k, m[0], m[1])
        self.sag("Prüfen Sie am Ende, ob der Graph wirklich alle Eigenschaften hat.", m[2], pause=.8)
