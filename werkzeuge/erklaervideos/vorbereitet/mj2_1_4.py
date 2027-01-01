"""MJ2-1.4 Beweisen mit Vektoren"""
from bausteine import *


class MJ2_1_4(Video):
    nummer, titel = "MJ2-1.4", "Beweisen mit Vektoren"
    kurz, code = "Leistungsfach: Wenige Vektoren, klare Schritte", "7NM4P"

    def inhalt(self):
        rolle(a=M_, b=BLAU, c=BLAU)
        self.teil("Ein Beweis in vier Schritten")
        z = zl("(1)  Skizze, Voraussetzung und Behauptung", "(2)  wenige Vektoren festlegen", "(3)  gesuchte Vektoren damit ausdrücken", "(4)  umformen und in Worten deuten", y=1.7, d=1, g=40)
        self.sag("Mit Vektoren lassen sich Sätze der Geometrie beweisen. Ein Plan hilft dabei.", z[0])
        self.sag("Suchen Sie zwei oder drei Vektoren, mit denen sich alles in der Figur beschreiben lässt.", z[1], z[2])
        self.sag("Am Ende sagen Sie in Worten, was die Gleichung bedeutet.", z[3])
        self.teil("Die Mittellinie im Dreieck")
        A, B, C = pt(-6, -1.5), pt(-1.4, -1.5), pt(-2.9, 1.5); M1, N1 = (A + C) / 2, (B + C) / 2; dr = Polygon(A, B, C, color=DUNKEL, stroke_width=4); ar = [Arrow(C, A, buff=0, color=M_, stroke_width=7), Arrow(C, B, buff=0, color=BLAU, stroke_width=7)]; mi = [Line(M1, N1, color=GRUEN, stroke_width=8), Dot(M1, .1, color=DUNKEL), Dot(N1, .1, color=DUNKEL)]; n = [text(t, 34, f).move_to(p) for t, p, f in (("$A$", A + DOWN * .35, DUNKEL), ("$B$", B + DOWN * .35, DUNKEL), ("$C$", C + UP * .35, DUNKEL), ("$M$", M1 + LEFT * .4 + UP * .2, DUNKEL), ("$N$", N1 + RIGHT * .45, DUNKEL), ("$\\vec{a}$", C * .25 + A * .75 + UP * .5 + LEFT * .1, M_), ("$\\vec{b}$", C * .2 + B * .8 + RIGHT * .4 + UP * .1, BLAU))]; r = [satz("$\\overrightarrow{AB} = -\\vec{a} + \\vec{b}$", -.2, 1.5, g=40, z="AB=−→a+→b"), satz("$\\overrightarrow{MN} = -\\frac{1}{2}\\vec{a} + \\frac{1}{2}\\vec{b}$", -.2, .5, g=40, z="MN=−½→a+½→b"), satz("$\\overrightarrow{MN} = \\frac{1}{2} · \\overrightarrow{AB}$", -.2, -.5, g=40, z="MN=½·AB")] if 0 else zl("$\\overrightarrow{AB} = -\\vec{a} + \\vec{b}$", "$\\overrightarrow{MN} = -\\frac{1}{2}\\vec{a} + \\frac{1}{2}\\vec{b}$", "$\\overrightarrow{MN} = \\frac{1}{2} · \\overrightarrow{AB}$", "parallel und halb so lang", x=-.2, y=1.5, d=1, g=40)
        self.sag("M und N sind Seitenmitten. Behauptung: Die Strecke MN ist parallel zu AB und halb so lang.", [dr, *mi, *n[:5]])
        self.sag("Zwei Vektoren genügen: Von C nach A und von C nach B.", [[GrowArrow(v) for v in ar], n[5], n[6]])
        self.sag("Drücken Sie beide Strecken damit aus. Der Vergleich zeigt: MN ist genau die Hälfte von AB.", r[0], r[1], r[2])
        self.sag("In Worten: parallel und halb so lang. Das gilt für jedes Dreieck.", r[3])
        self.teil("Der Satz des Thales")
        O = pt(-3.8, -1.2); ra = 2.3; A, B, C = O + LEFT * ra, O + RIGHT * ra, polar(O, ra, 62); bo = Arc(ra, 0, PI, arc_center=O, color=GRAU, stroke_width=4); li = [Line(A, C, color=DUNKEL, stroke_width=5), Line(B, C, color=DUNKEL, stroke_width=5), Line(A, B, color=DUNKEL, stroke_width=4)]; ar = [Arrow(O, B, buff=0, color=M_, stroke_width=7), Arrow(O, C, buff=0, color=BLAU, stroke_width=7)]; n = [text(t, 34, f).move_to(p) for t, p, f in (("$A$", A + DOWN * .35, DUNKEL), ("$B$", B + DOWN * .35, DUNKEL), ("$C$", C + UP * .38, DUNKEL), ("$M$", O + DOWN * .35, DUNKEL), ("$\\vec{a}$", O + RIGHT * 1.3 + DOWN * .4, M_), ("$\\vec{c}$", O + RIGHT * .2 + UP * 1.1, BLAU))]; r = zl("$\\overrightarrow{AC} = \\vec{a} + \\vec{c}$,   $\\overrightarrow{BC} = \\vec{c} - \\vec{a}$", "$(\\vec{c} + \\vec{a}) · (\\vec{c} - \\vec{a}) = |\\vec{c}|^{2} - |\\vec{a}|^{2}$", "beide sind Radien:   $= 0$", "rechter Winkel bei $C$", x=-.9, y=1.5, d=1, g=37)
        self.sag("C liegt auf dem Halbkreis über AB. Behauptung: Bei C ist ein rechter Winkel.", [bo, *li, *n[:4]])
        self.sag("Wählen Sie die Vektoren vom Mittelpunkt aus. Beide sind Radien, also gleich lang.", [[GrowArrow(v) for v in ar], n[4], n[5]], r[0])
        self.sag("Das Skalarprodukt der Seiten ist mit der dritten binomischen Formel ganz kurz. Es ist null.", r[1], r[2], unter="Das Skalarprodukt der Seiten ist mit der dritten binomischen Formel ganz kurz. Es ist 0.")
        self.sag("Skalarprodukt null heißt: rechter Winkel.", r[3], unter="Skalarprodukt 0 heißt: rechter Winkel.")
        self.teil("Diese Übersetzungen brauchen Sie")
        G, Z = tabelle([["Geometrie", "Vektoren"], ["parallel", "Vielfaches voneinander"], ["senkrecht", "Skalarprodukt $0$"], ["gleich lang", "gleicher Betrag"], ["Mitte von $AB$", "halber Weg von $A$ nach $B$"]], (-1.2, .5), (4.2, 6), .78, 34)
        self.sag("Für die Voraussetzungen und das Ergebnis brauchen Sie diese Übersetzungen.", [G, *Z[0]], [*Z[1]], [*Z[2]])
        self.sag("Gleich lang heißt gleicher Betrag, und eine Mitte ist der halbe Weg.", [*Z[3]], [*Z[4]])
        self.heft("Eine Raute hat die Seitenvektoren  $\\vec{a}$  und  $\\vec{b}$.", "Alle Seiten sind gleich lang.", "Zeigen Sie: Die Diagonalen sind orthogonal.")
        self.sag("Jetzt Sie: Führen Sie diesen Beweis. Halten Sie das Video dafür an.")
        self.denkpause()
        L = gut("Diagonalen:   $\\vec{b} + \\vec{a}$   und   $\\vec{b} - \\vec{a}$", "$(\\vec{b} + \\vec{a}) · (\\vec{b} - \\vec{a}) = |\\vec{b}|^{2} - |\\vec{a}|^{2} = 0$", y=-.2, d=1.05)
        self.sag("Die eine Diagonale ist die Summe der Seitenvektoren, die andere ihre Differenz.", L[0])
        self.sag("Weil beide Seiten gleich lang sind, ist das Skalarprodukt null.", L[1], unter="Weil beide Seiten gleich lang sind, ist das Skalarprodukt 0.")
        k, m = self.kasten("Beweisen mit Vektoren", "wenige Vektoren wählen, alles damit ausdrücken", "parallel: Vielfaches,  senkrecht: Skalarprodukt 0", "zum Schluss in Worten deuten")
        self.sag("Merke: Wählen Sie wenige Vektoren und drücken Sie alles damit aus.", k, m[0])
        self.sag("Übersetzen Sie am Ende die Gleichung zurück in Geometrie.", m[1], m[2], pause=.8)
