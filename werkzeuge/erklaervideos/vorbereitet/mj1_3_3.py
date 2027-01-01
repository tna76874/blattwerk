"""MJ1-3.3 Vektorprodukt, Flächen und Volumen"""
from bausteine import *


class MJ1_3_3(Video):
    nummer, titel = "MJ1-3.3", "Vektorprodukt, Flächen und Volumen"
    kurz, code = "Ein Vektor, der auf beiden senkrecht steht", "4KWR9"

    def inhalt(self):
        rolle(a=M_, b=BLAU)
        self.teil("Senkrecht auf beiden")
        q = reihe(-6, 1.6, spalte("1", "2", "0", farbe=M_), "$\\times$", spalte("0", "1", "3", farbe=BLAU), "$=$", spalte("2 · 3 - 0 · 1", "0 · 0 - 1 · 3", "1 · 1 - 2 · 0", farbe=GRUEN), "$=$", spalte("6", "-3", "1", farbe=GRUEN), g=40); w = zl("Probe:   $6 · 1 + (-3) · 2 + 1 · 0 = 0$  ✓", "Probe:   $6 · 0 + (-3) · 1 + 1 · 3 = 0$  ✓", y=-.7, d=.9, g=40); [faerbe([v[-1]], GRUEN) for v in w]
        self.sag("Das Vektorprodukt liefert einen neuen Vektor. Er steht senkrecht auf beiden.", VGroup(*q[:4]))
        self.sag("In jeder Zeile lassen Sie die eigene Zeile weg und rechnen über Kreuz mit den beiden anderen.", VGroup(*q[4:]))
        self.sag("Machen Sie immer die Probe mit dem Skalarprodukt. Beide Male muss null herauskommen.", w[0], w[1], unter="Machen Sie immer die Probe mit dem Skalarprodukt. Beide Male muss 0 herauskommen.")
        self.teil("Die Länge ist eine Fläche")
        O = pt(-6, -1); a, b = np.array([3, .4, 0]), np.array([1, 1.9, 0]); Pa = Polygon(O, O + a, O + a + b, O + b, color=DUNKEL, stroke_width=3, fill_color=OCKERHELL, fill_opacity=1).set_z_index(-2); D_ = Polygon(O, O + a, O + b, color=DUNKEL, stroke_width=3, fill_color=PETROLHELL, fill_opacity=1).set_z_index(-1); ar = [Arrow(O, O + a, buff=0, color=M_, stroke_width=7), Arrow(O, O + b, buff=0, color=BLAU, stroke_width=7)]; r = [satz("$|\\vec{a} \\times \\vec{b}|$:   Parallelogramm", -1.2, 1.5, g=40, z="|→a×→b|:Parallelogramm"), *zl("$\\sqrt{36 + 9 + 1} = \\sqrt{46} \\approx 6,78$", "Dreieck: die Hälfte,  $3,39$", x=-1.2, y=.5, d=1, g=40)]
        self.sag("Zwei Vektoren spannen ein Parallelogramm auf. Der Betrag des Vektorprodukts ist sein Flächeninhalt.", [Pa, *[GrowArrow(v) for v in ar]], r[0])
        self.sag("In unserem Beispiel sind das ungefähr sechs Komma sieben acht.", r[1], unter="In unserem Beispiel sind das ungefähr 6,78.")
        self.sag("Ein Dreieck ist genau die Hälfte davon.", D_, r[2])
        self.teil("Das Volumen einer Pyramide")
        R = Raum((3, 4, 5), ort=(-4.5, -1), e=.56, zahlen=False); P = R.p; A, B, S_, O = P(3, 0, 0), P(0, 4, 0), P(1, 1, 5), P(0, 0, 0); ln = [Polygon(O, A, B, color=DUNKEL, stroke_width=3, fill_color=PETROLHELL, fill_opacity=.8), *[Line(u, S_, color=DUNKEL, stroke_width=5) for u in (A, B)], DashedLine(O, S_, color=DUNKEL, stroke_width=4), Line(A, B, color=DUNKEL, stroke_width=5)]; n = [text(t, 30).move_to(u) for t, u in (("$A$", A + LEFT * .35), ("$B$", B + DOWN * .35), ("$S$", S_ + RIGHT * .35 + UP * .1))]; r = zl("$A(3|0|0)$,  $B(0|4|0)$,  $S(1|1|5)$", "$\\vec{a} \\times \\vec{b} = (0|0|12)$", "Skalarprodukt mit $\\vec{s}$:   $12 · 5 = 60$", "$V = \\frac{1}{6} · 60 = 10$", "Probe:  $\\frac{1}{3} · 6 · 5 = 10$  ✓", x=-.9, y=1.9, d=.95, g=37)
        self.sag("Diese Pyramide hat eine dreieckige Grundfläche und die Spitze S.", [R, *ln, *n], r[0])
        self.sag("Nehmen Sie das Vektorprodukt der beiden Grundkanten und dann das Skalarprodukt mit der dritten Kante.", r[1], r[2])
        self.sag("Ein Sechstel davon ist das Volumen. Mit Grundfläche mal Höhe kommt dasselbe heraus.", r[3], r[4])
        self.teil("Zwei Eigenschaften")
        z = [satz("$\\vec{b} \\times \\vec{a} = -(\\vec{a} \\times \\vec{b})$", -5.6, 1.7, g=44, z="→b×→a=−(→a×→b)"), *zl("Reihenfolge tauschen: andere Richtung", y=.8, g=38), satz("$\\vec{a} \\times \\vec{b} = \\vec{0}$", -5.6, -.5, g=44, z="→a×→b=→0"), *zl("Die Vektoren sind parallel: keine Fläche", y=-1.4, g=38)]
        self.sag("Vertauschen Sie die Vektoren, zeigt das Ergebnis in die Gegenrichtung.", z[0], z[1])
        self.sag("Kommt der Nullvektor heraus, sind die beiden parallel. Dann gibt es kein Parallelogramm.", z[2], z[3])
        self.heft("Gegeben sind  $\\vec{a} = (2|1|2)$  und  $\\vec{b} = (1|2|-2)$.", "(1)  Berechnen Sie das Vektorprodukt.", "(2)  Berechnen Sie den Flächeninhalt des Dreiecks.")
        self.sag("Jetzt Sie: Berechnen Sie Vektorprodukt und Dreiecksfläche. Halten Sie das Video dafür an.")
        self.denkpause()
        L = gut("$(-2 - 4\\,|\\,2 + 4\\,|\\,4 - 1) = (-6|6|3)$", "$\\frac{1}{2} · \\sqrt{36 + 36 + 9} = \\frac{1}{2} · 9 = 4,5$", y=-.1, d=1.15)
        self.sag("Das Vektorprodukt ist minus sechs, sechs, drei. Prüfen Sie es mit dem Skalarprodukt.", L[0], unter="Das Vektorprodukt ist −6, 6, 3. Prüfen Sie es mit dem Skalarprodukt.")
        self.sag("Der Betrag ist neun, das Dreieck hat also den Inhalt vier Komma fünf.", L[1], unter="Der Betrag ist 9, das Dreieck hat also den Inhalt 4,5.")
        k, m = self.kasten("Vektorprodukt", "steht senkrecht auf beiden Vektoren", "Betrag: Inhalt des Parallelogramms", "Dreieck: die Hälfte,  Pyramide: ein Sechstel")
        self.sag("Merke: Das Vektorprodukt ist ein Vektor und steht auf beiden senkrecht.", k, m[0])
        self.sag("Sein Betrag ist der Flächeninhalt des Parallelogramms.", m[1], m[2], pause=.8)
