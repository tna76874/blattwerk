"""MJ1-3.1 Gleichungssysteme mit Gauß"""
from bausteine import *


class MJ1_3_1(Video):
    nummer, titel = "MJ1-3.1", "Gleichungssysteme mit Gauß"
    kurz, code = "Drei Gleichungen, drei Unbekannte", "HA993"

    def inhalt(self):
        self.teil("Die Stufenform")
        z = koord("$x_{1} + 2x_{2} - x_{3} = 5$", "$x_{2} + x_{3} = 4$", "$3x_{3} = 9$", y=1.8, d=.9, g=44); [q.shift(RIGHT * d) for q, d in zip(z[1:], (1.1, 2.5))]; r = koord("$x_{3} = 3$", "$x_{2} = 4 - 3 = 1$", "$x_{1} = 5 - 2 + 3 = 6$", x=1.2, y=0, d=.85, g=42); [q.shift(UP * (1.8 - 2 * .9 * i + .0)) for i, q in enumerate(r)] if 0 else None
        self.sag("Dieses Gleichungssystem hat die Form einer Treppe. Es heißt Stufenform.", *z)
        self.sag("Das ist praktisch: Von unten nach oben fällt jede Lösung heraus. Zuerst x drei, das ist drei.", r[0], unter="Das ist praktisch: Von unten nach oben fällt jede Lösung heraus. Zuerst x 3, das ist 3.")
        self.sag("Einsetzen in die zweite Zeile liefert eins, und in der ersten ergibt sich sechs.", r[1], r[2], unter="Einsetzen in die zweite Zeile liefert 1, und in der ersten ergibt sich 6.")
        self.teil("Auf Stufenform bringen")
        z = koord("I:    $x_{1} + x_{2} + x_{3} = 6$", "II:   $2x_{1} + x_{2} - x_{3} = 1$", "III:  $x_{1} - x_{2} + 2x_{3} = 5$", y=1.9, d=.8, g=38, x=-6.2); w = koord("II $-$ 2 · I:   $-x_{2} - 3x_{3} = -11$", "III $-$ I:   $-2x_{2} + x_{3} = -1$", "III $-$ 2 · II:   $7x_{3} = 21$", x=-.2, y=1.1, d=.8, g=38); L_ = koord("$x_{3} = 3$,   $x_{2} = 11 - 9 = 2$,   $x_{1} = 6 - 2 - 3 = 1$", x=-6.2, y=-1.7, g=40)
        self.sag("Meistens müssen Sie die Stufen erst herstellen. Dafür gibt es das Gaußverfahren.", *z)
        self.sag("Ziehen Sie von der zweiten Zeile zweimal die erste ab, von der dritten einmal. Dann ist x eins dort weg.", w[0], w[1], unter="Ziehen Sie von der zweiten Zeile zweimal die erste ab, von der dritten einmal. Dann ist x 1 dort weg.")
        self.sag("Jetzt noch x zwei aus der dritten Zeile entfernen, mit der neuen zweiten.", w[2], unter="Jetzt noch x 2 aus der dritten Zeile entfernen, mit der neuen zweiten.")
        self.sag("Von unten nach oben einsetzen: Die Lösung ist eins, zwei und drei.", L_[0], unter="Von unten nach oben einsetzen: Die Lösung ist 1, 2 und 3.")
        self.teil("Kurz geschrieben")
        def mat(M_z, P, e=.72): V = VGroup(*[text(f"${v}$", 36, (X_, Y_, C_, DUNKEL)[j]).move_to(pt(P[0] + j * .85 + (.25 if j == 3 else 0), P[1] - i * e)) for i, r_ in enumerate(M_z) for j, v in enumerate(r_)]); h_ = (len(M_z) - .2) * e / 2; m_ = P[1] - (len(M_z) - 1) * e / 2; V.add(Line(pt(P[0] + 2.28, m_ + h_), pt(P[0] + 2.28, m_ - h_), color=DUNKEL, stroke_width=3), *[ArcBetweenPoints(pt(x, m_ + h_), pt(x, m_ - h_), angle=a, color=DUNKEL, stroke_width=3.5) for x, a in ((P[0] - .45, .6), (P[0] + 3.3, -.6))]); return V
        A_ = mat(((1, 1, 1, 6), (2, 1, -1, 1), (1, -1, 2, 5)), (-5.3, 1.3)); B_ = mat(((1, 1, 1, 6), (0, -1, -3, -11), (0, 0, 7, 21)), (.6, 1.3)); pf = Arrow(pt(-1.6, .6), pt(-.2, .6), color=GRAU, stroke_width=6, buff=0); w = zl("Jede Spalte gehört zu einer Unbekannten.", "Unter der Treppe stehen nur Nullen.", y=-1.2, d=.8, g=36)
        self.sag("Kürzer wird es mit einer Matrix. Sie schreiben nur noch die Zahlen auf.", A_, w[0])
        self.sag("Die Umformungen sind dieselben. Am Ende stehen links unten nur Nullen.", [GrowArrow(pf)], B_, w[1])
        self.teil("Wie viele Lösungen gibt es?")
        G, Z = tabelle([["letzte Zeile", "bedeutet", "Lösungen"], ["$0 \\;\\; 0 \\;\\; 7 \\;|\\; 21$", "$7x_{3} = 21$", "genau eine"], ["$0 \\;\\; 0 \\;\\; 0 \\;|\\; 5$", "$0 = 5$", "keine"], ["$0 \\;\\; 0 \\;\\; 0 \\;|\\; 0$", "$0 = 0$", "unendlich viele"]], (-.9, 1.1), (3.2, 2.8, 3.8), .75, 34); w = koord("$x_{1} + x_{3} = 4$,   $x_{2} - x_{3} = 1$,   $x_{3} = t$", "Lösungen:  $(4 - t\\,|\\,1 + t\\,|\\,t)$", y=-1.2, d=.85, g=38)
        self.sag("Die letzte Zeile verrät, wie viele Lösungen es gibt. Hier genau eine.", [G, *Z[0]], [*Z[1]])
        self.sag("Steht da null gleich fünf, ist das ein Widerspruch. Es gibt keine Lösung.", [*Z[2]], unter="Steht da 0 gleich 5, ist das ein Widerspruch. Es gibt keine Lösung.")
        self.sag("Bei null gleich null fehlt eine Bedingung. Dann dürfen Sie eine Unbekannte frei wählen und nennen sie t.", [*Z[3]], w[0], w[1], unter="Bei 0 gleich 0 fehlt eine Bedingung. Dann dürfen Sie eine Unbekannte frei wählen und nennen sie t.")
        self.heft("(1)  Lösen Sie:", "$x_{1} - x_{2} + 2x_{3} = 7$,    $x_{2} + x_{3} = 3$,    $2x_{3} = 4$", "(2)  Eine Umformung endet mit  $0 = 3$. Was bedeutet das?")
        self.sag("Jetzt Sie: Lösen Sie das System und deuten Sie die Zeile. Halten Sie das Video dafür an.")
        self.denkpause()
        L = gut("$x_{3} = 2$,   $x_{2} = 1$,   $x_{1} = 7 + 1 - 4 = 4$", "Widerspruch: keine Lösung", y=-.1, d=1)
        self.sag("Von unten nach oben: zwei, dann eins, dann vier.", L[0], unter="Von unten nach oben: 2, dann 1, dann 4.")
        self.sag("Null gleich drei ist falsch. Das System hat keine Lösung.", L[1], unter="0 gleich 3 ist falsch. Das System hat keine Lösung.")
        k, m = self.kasten("Gaußverfahren", "Zeilen so abziehen, dass Nullen entstehen", "Stufenform von unten nach oben lösen", "$0 = 5$: keine,  $0 = 0$: unendlich viele")
        self.sag("Merke: Erst die Treppe bauen, dann von unten nach oben lösen.", k, m[0], m[1])
        self.sag("Die letzte Zeile zeigt die Anzahl der Lösungen.", m[2], pause=.8)
