"""MJ1-3.4 Ebenen beschreiben und zeichnen"""
from bausteine import *


class MJ1_3_4(Video):
    nummer, titel = "MJ1-3.4", "Ebenen beschreiben und zeichnen"
    kurz, code = "Von drei Punkten zur Gleichung", "4M4RW"

    def inhalt(self):
        self.teil("Drei Punkte legen eine Ebene fest")
        q = [reihe(-6, .6, vek("x"), "$=$", spalte("1", "0", "2"), "$+\\; r ·$", spalte("2", "1", "0", farbe=M_), "$+\\; s ·$", spalte("0", "2", "-1", farbe=BLAU), g=40)]; z = zl("$A(1|0|2)$,   $B(3|1|2)$,   $C(1|2|1)$", x=-6, y=2, g=40); w = [text(t, 32, f).move_to(pt(x, -.7)) for t, x, f in (("Stützvektor", -4.2, DUNKEL), ("$\\overrightarrow{AB}$", -1.55, M_), ("$\\overrightarrow{AC}$", 1.05, BLAU))]; u = zl("Parameterdarstellung", x=-6, y=-1.8, g=38)
        self.sag("Eine Ebene ist durch drei Punkte bestimmt, die nicht auf einer Geraden liegen.", z[0])
        self.sag("Starten Sie bei A. Von dort führen zwei Vektoren zu B und zu C.", [q[0], w[0]], [w[1], w[2]])
        self.sag("Mit r und s erreichen Sie jeden Punkt der Ebene. Das ist die Parameterdarstellung.", u[0])
        self.teil("Die Koordinatengleichung")
        q = reihe(-6, 1.6, vek("n", GRUEN), "$=$", spalte("2", "1", "0", farbe=M_), "$\\times$", spalte("0", "2", "-1", farbe=BLAU), "$=$", spalte("-1", "2", "4", farbe=GRUEN), g=40); z = koord("$-x_{1} + 2x_{2} + 4x_{3} = d$", "$A$ einsetzen:   $-1 + 0 + 8 = 7$", "$-x_{1} + 2x_{2} + 4x_{3} = 7$", x=-6, y=.1, d=.95, g=42)
        self.sag("Oft ist eine andere Form bequemer. Dazu brauchen Sie einen Vektor, der senkrecht auf der Ebene steht.", q)
        self.sag("Dieser Normalenvektor liefert die Zahlen vor x eins, x zwei und x drei.", z[0], unter="Dieser Normalenvektor liefert die Zahlen vor x 1, x 2 und x 3.")
        self.sag("Für die rechte Seite setzen Sie einen Punkt ein. Hier kommt sieben heraus.", z[1], z[2], unter="Für die rechte Seite setzen Sie einen Punkt ein. Hier kommt 7 heraus.")
        self.teil("Die Ebene sichtbar machen")
        R = Raum((4, 3, 4), ort=(-4.4, -.9), e=.7); P = R.p; S1, S2, S3 = P(4, 0, 0), P(0, 3, 0), P(0, 0, 4); E_ = Polygon(S1, S2, S3, color=GRUEN, stroke_width=6, fill_color=PETROLHELL, fill_opacity=.6); pu = [R.punkt(p_, None, farbe=f) for p_, f in (((4, 0, 0), X_), ((0, 3, 0), Y_), ((0, 0, 4), C_))]; r = koord("$3x_{1} + 4x_{2} + 3x_{3} = 12$", "$x_{2} = x_{3} = 0$:   $S_{1}(4|0|0)$", "$x_{1} = x_{3} = 0$:   $S_{2}(0|3|0)$", "$x_{1} = x_{2} = 0$:   $S_{3}(0|0|4)$", x=-.6, y=1.8, d=1, g=40)
        self.sag("Zum Zeichnen suchen Sie die Schnittpunkte mit den Achsen, die Spurpunkte.", R, r[0])
        self.sag("Setzen Sie dafür immer zwei Koordinaten gleich null.", [r[1], pu[0]], [r[2], pu[1]], [r[3], pu[2]], unter="Setzen Sie dafür immer zwei Koordinaten gleich 0.")
        self.sag("Verbinden Sie die Punkte. Das Dreieck ist ein Ausschnitt der Ebene.", E_)
        self.teil("Punktprobe und besondere Lagen")
        z = koord("$P(1|4|0)$:   $-1 + 8 + 0 = 7$   liegt in der Ebene  ✓", "$Q(2|1|1)$:   $-2 + 2 + 4 = 4$   liegt nicht darin", "$x_{3} = 2$:   parallel zum Boden", "$x_{1} + x_{2} = 3$:   parallel zur $x_{3}$-Achse", y=1.8, d=1, g=38); faerbe([z[0][-1]], GRUEN)
        self.sag("Liegt ein Punkt in der Ebene? Einsetzen genügt.", z[0], z[1])
        self.sag("Fehlen Koordinaten in der Gleichung, liegt die Ebene besonders. Was fehlt, ist frei.", z[2], z[3])
        self.heft("Gegeben ist die Ebene  $2x_{1} + x_{2} + 2x_{3} = 8$.", "(1)  Bestimmen Sie die drei Spurpunkte.", "(2)  Liegt $P(1|2|2)$ in der Ebene?", "(3)  Geben Sie einen Normalenvektor an.")
        self.sag("Jetzt Sie: Untersuchen Sie diese Ebene. Halten Sie das Video dafür an.")
        self.denkpause()
        L = gut("$S_{1}(4|0|0)$,   $S_{2}(0|8|0)$,   $S_{3}(0|0|4)$", "$2 + 2 + 4 = 8$:   ja", "$\\vec{n} = (2|1|2)$", y=-.5, d=.95)
        self.sag("Die Spurpunkte liegen bei vier, acht und vier. Der Punkt P erfüllt die Gleichung.", L[0], L[1], unter="Die Spurpunkte liegen bei 4, 8 und 4. Der Punkt P erfüllt die Gleichung.")
        self.sag("Den Normalenvektor lesen Sie direkt ab.", L[2])
        k, m = self.kasten("Ebenen", "Parameterdarstellung: Stützvektor, zwei Richtungen", "Koordinatengleichung: Normalenvektor und ein Punkt", "Spurpunkte: zwei Koordinaten null setzen")
        self.sag("Merke: Mit dem Vektorprodukt kommen Sie von der einen Form zur anderen.", k, m[0], m[1])
        self.sag("Zum Zeichnen reichen die drei Spurpunkte.", m[2], pause=.8)
