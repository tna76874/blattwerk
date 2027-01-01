"""MJ1-3.6 Abi-Training: Ein Zelt im Garten"""
from bausteine import *


class MJ1_3_6(Video):
    nummer, titel = "MJ1-3.6", "Abi-Training: Ein Zelt im Garten"
    kurz, code = "Volumen, Ebene, Winkel und Abstand", "XN3XD"

    def inhalt(self):
        def zelt(): R = Raum((4, 6, 3), ort=(-4.9, -.9), e=.6, zahlen=False); P = R.p; A, B, C, O, E_, F_ = [P(*q) for q in ((4, 0, 0), (4, 6, 0), (0, 6, 0), (0, 0, 0), (2, 0, 3), (2, 6, 3))]; V = VGroup(Polygon(A, B, F_, E_, color=DUNKEL, stroke_width=5, fill_color=OCKERHELL, fill_opacity=.85), Polygon(B, C, F_, color=DUNKEL, stroke_width=5, fill_color=BLAUFELD, fill_opacity=.85), DashedLine(O, E_, color=DUNKEL, stroke_width=3), *[text(t, 28).move_to(q) for t, q in (("$A$", A + LEFT * .36 + UP * .12), ("$B$", B + DR * .22), ("$C$", C + RIGHT * .1 + DOWN * .3), ("$E$", E_ + UP * .28 + LEFT * .1), ("$F$", F_ + UP * .28))]); return R, V
        self.teil("Das Zelt vermessen")
        R, V = zelt(); r = zl("$A(4|0|0)$,  $B(4|6|0)$,  $C(0|6|0)$", "$E(2|0|3)$,  $F(2|6|3)$", "Giebel:  $\\frac{1}{2} · 4 · 3 = 6$  (m²)", "$V = 6 · 6 = 36$  (m³)", x=.1, y=1.9, d=.95, g=36)
        self.sag("Ein Zelt als liegendes Prisma. Alle Angaben sind in Metern.", [R, V], r[0], r[1])
        self.sag("Die Giebelfläche ist ein Dreieck: vier Meter breit und drei Meter hoch. Mal die Länge sechs ergibt das Volumen.", r[2], r[3], unter="Die Giebelfläche ist ein Dreieck: 4 m breit und 3 m hoch. Mal die Länge 6 ergibt das Volumen.")
        self.teil("Wie viel Stoff?")
        R, V = zelt(); r = zl("$|\\overrightarrow{AE}| = \\sqrt{2^{2} + 3^{2}} = \\sqrt{13} \\approx 3,61$", "Dachfläche:  $6 · 3,61 \\approx 21,6$", "gesamt:  $2 · 21,6 + 2 · 6 = 55,2$", "etwa 55 m² Stoff", x=-.1, y=1.9, d=1, g=36)
        self.sag("Jede Dachfläche ist ein Rechteck. Eine Seite ist sechs Meter lang, die andere ist der Betrag des Vektors von A nach E.", [R, V], r[0], r[1], unter="Jede Dachfläche ist ein Rechteck. Eine Seite ist 6 m lang, die andere ist der Betrag des Vektors von A nach E.")
        self.sag("Zwei Dachflächen und zwei Giebel brauchen zusammen rund fünfundfünfzig Quadratmeter Stoff.", r[2], r[3], unter="Zwei Dachflächen und zwei Giebel brauchen zusammen rund 55 m² Stoff.")
        self.teil("Die Dachebene und ihr Winkel")
        q = reihe(-6, 1.7, vek("n", GRUEN), "$=$", spalte("0", "1", "0", farbe=M_), "$\\times$", spalte("-2", "0", "3", farbe=BLAU), "$=$", spalte("3", "0", "2", farbe=GRUEN), g=38); z = koord("$3x_{1} + 2x_{3} = 12$", "Boden:  $\\vec{n}_{2} = (0|0|1)$", x=-6, y=.3, d=.9, g=40) + [satz("$\\cos(α) = \\dfrac{2}{\\sqrt{13} · 1}$,   $α \\approx 56,3°$", -6, -1.8, g=40)]
        self.sag("Die Dachfläche durch A, B, F und E liegt in einer Ebene. Ihr Normalenvektor ist das Vektorprodukt.", q)
        self.sag("Einsetzen von A liefert die rechte Seite zwölf.", z[0], unter="Einsetzen von A liefert die rechte Seite 12.")
        self.sag("Der Winkel zwischen Dach und Boden ist der Winkel zwischen den Normalenvektoren: etwa sechsundfünfzig Komma drei Grad.", z[1], z[2], unter="Der Winkel zwischen Dach und Boden ist der Winkel zwischen den Normalenvektoren: etwa 56,3°.")
        self.teil("Wie nah hängt die Lampe am Dach?")
        q = reihe(-6, 1.7, "$L(2|3|2)$", ":", vek("x"), "$=$", spalte("2", "3", "2"), "$+\\; t ·$", spalte("3", "0", "2", farbe=GRUEN), g=38); z = zl("$3 · (2 + 3t) + 2 · (2 + 2t) = 12$", "$10 + 13t = 12$,   $t = \\frac{2}{13}$", "Abstand:  $\\frac{2}{13} · \\sqrt{13} \\approx 0,55$  (m)", x=-6, y=.3, d=1, g=40)
        self.sag("In L hängt eine Lampe. Der kürzeste Weg zum Dach führt in Richtung des Normalenvektors.", q)
        self.sag("Diese Gerade schneiden Sie mit der Dachebene.", z[0], z[1])
        self.sag("T mal die Länge des Normalenvektors ist der Abstand, ungefähr fünfundfünfzig Zentimeter.", z[2], unter="t mal die Länge des Normalenvektors ist der Abstand, ungefähr 55 cm.")
        self.heft("Ohne Hilfsmittel:", "(1)  Gerade durch $(2|1|0)$ mit Richtung $(2|1|-2)$: Welche Lage", "hat sie zur Ebene  $x_{1} + 2x_{2} + 2x_{3} = 10$?", "(2)  $A(0|0|0)$, $B(3|1|0)$, $D(-1|3|4)$: Ergänzen Sie $C$ zum Rechteck.")
        self.sag("Jetzt Sie, und zwar ohne Taschenrechner. Halten Sie das Video dafür an.")
        self.denkpause()
        L = gut("$(2 + 2t) + 2(1 + t) - 4t = 4$,   aber $4 \\neq 10$:   parallel", "$\\overrightarrow{AB} · \\overrightarrow{AD} = -3 + 3 = 0$,   $C(2|4|4)$", y=-.7, d=1)
        self.sag("T fällt heraus, und vier ist nicht zehn. Die Gerade ist parallel zur Ebene.", L[0], unter="t fällt heraus, und 4 ist nicht 10. Die Gerade ist parallel zur Ebene.")
        self.sag("Das Skalarprodukt ist null, also ist bei A ein rechter Winkel. C liegt bei zwei, vier, vier.", L[1], unter="Das Skalarprodukt ist 0, also ist bei A ein rechter Winkel. C liegt bei 2, 4, 4.")
        k, m = self.kasten("So gehen Sie vor", "Skizze mit allen Punkten", "Ebene: Normalenvektor mit dem Vektorprodukt", "Abstand: Gerade in Richtung des Normalenvektors")
        self.sag("Merke: Zeichnen Sie eine Skizze und tragen Sie alles ein, was Sie wissen.", k, m[0])
        self.sag("Der Normalenvektor hilft bei der Ebene, beim Winkel und beim Abstand.", m[1], m[2], pause=.8)
