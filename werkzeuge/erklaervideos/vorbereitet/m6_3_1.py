"""M6-3.1 Brüche addieren und subtrahieren"""
from bausteine import *


class M6_3_1(Video):
    nummer, titel = "M6-3.1", "Brüche addieren und subtrahieren"
    kurz, code = "Erst gleich große Stücke, dann rechnen", "WXT4K"

    def inhalt(self):
        self.teil("Gleich große Stücke")
        A = balken(8, 3, (-6, 1.6), 8, .8); B = VGroup(*[A[i].copy().set_fill(OCKERHELL, 1) for i in (3, 4)]); e = satz("$\\dfrac{3}{8} + \\dfrac{2}{8} = \\dfrac{5}{8}$", -5.6, -.2, g=50); male(e, ("3", X_), ("2", C_)); n = zl("Zähler addieren, Nenner behalten", y=-1.9, g=38)
        self.sag("Drei Achtel und zwei Achtel: Alle Stücke sind gleich groß, also zählst du sie einfach.", A, B)
        self.sag("Das sind fünf Achtel. Der Nenner bleibt, denn die Stücke ändern ihre Größe nicht.", e, n[0])
        self.teil("Verschieden große Stücke")
        A = balken(4, 1, (-6, 2), 7.2, .7); B = balken(3, 2, (-6, .8), 7.2, .7, OCKERHELL); C = balken(12, 3, (-6, -.4), 7.2, .7); C2 = VGroup(*[C[i].copy().set_fill(OCKERHELL, 1) for i in range(3, 11)]); b = [satz("$\\dfrac{1}{4}$", 1.8, 2, g=32, farbe=X_), satz("$\\dfrac{2}{3}$", 1.8, .8, g=32, farbe=C_)]; e = satz("$\\dfrac{1}{4} + \\dfrac{2}{3} = \\dfrac{3}{12} + \\dfrac{8}{12} = \\dfrac{11}{12}$", -5.8, -1.9, g=46); male(e, ("1/4", X_), ("2/3", C_), ("3/12", X_), ("8/12", C_))
        self.sag("Ein Viertel und zwei Drittel: Diese Stücke sind verschieden groß. So kannst du nicht zählen.", [A, b[0]], [B, b[1]])
        self.sag("Teile beide feiner. Zwölftel passen in Viertel und in Drittel.", C, C2)
        self.sag("Aus ein Viertel werden drei Zwölftel, aus zwei Drittel werden acht Zwölftel. Zusammen sind es elf Zwölftel.", e, unter="Aus 1/4 werden 3 Zwölftel, aus 2/3 werden 8 Zwölftel. Zusammen sind es elf Zwölftel.")
        self.teil("Mit Ganzen rechnen")
        z = [satz(t, -5.6, y, g=46) for t, y in (("$3\\dfrac{1}{4} - 1\\dfrac{5}{6}$", 1.7), ("$= 3\\dfrac{3}{12} - 1\\dfrac{10}{12}$", .1), ("$= 2\\dfrac{15}{12} - 1\\dfrac{10}{12} = 1\\dfrac{5}{12}$", -1.5))]; n = [text(t, 34).move_to(pt(2.2, y), aligned_edge=LEFT) for t, y in (("gleicher Nenner", .1), ("ein Ganzes wechseln", -1.5))]; n[1].shift(RIGHT * .6)
        self.sag("Bei gemischten Zahlen kannst du die Ganzen stehen lassen. Zuerst wieder der gleiche Nenner.", z[0], [z[1], n[0]])
        self.sag("Drei Zwölftel minus zehn Zwölftel geht nicht. Wechsle ein Ganzes in zwölf Zwölftel um.", [z[2], n[1]], unter="3 Zwölftel minus 10 Zwölftel geht nicht. Wechsle ein Ganzes in 12 Zwölftel um.")
        self.sag("Fünfzehn minus zehn sind fünf. Es bleibt ein Ganzes und fünf Zwölftel.", hebe(VGroup(*z[2][-5:]), 1.1), unter="15 minus 10 sind 5. Es bleibt ein Ganzes und fünf Zwölftel.")
        self.teil("Auch mit Minuszeichen")
        z = [satz(t, -5.6, y, g=46) for t, y in (("$\\dfrac{1}{6} - \\left(-\\dfrac{3}{4}\\right) = \\dfrac{1}{6} + \\dfrac{3}{4} = \\dfrac{2}{12} + \\dfrac{9}{12} = \\dfrac{11}{12}$", 1.3), ("$-\\dfrac{1}{6} - \\dfrac{3}{4} = -\\dfrac{2}{12} - \\dfrac{9}{12} = -\\dfrac{11}{12}$", -1))]; passt(z[0])
        self.sag("Für die Vorzeichen gilt dasselbe wie bei ganzen Zahlen. Minus minus wird plus.", z[0])
        self.sag("Und zweimal minus heißt: zweimal nach links gehen.", z[1])
        self.heft("Berechne und kürze, wenn es geht.", "(1)  $\\frac{3}{10} + \\frac{2}{5}$     (2)  $\\frac{5}{6} - \\frac{3}{4}$     (3)  $-\\frac{1}{2} - \\frac{1}{10}$")
        self.sag("Jetzt du: Berechne alle drei Aufgaben. Halte das Video dafür an.")
        self.denkpause()
        L = gut("$\\frac{3}{10} + \\frac{4}{10} = \\frac{7}{10}$", "$\\frac{10}{12} - \\frac{9}{12} = \\frac{1}{12}$", "$-\\frac{5}{10} - \\frac{1}{10} = -\\frac{6}{10} = -\\frac{3}{5}$", y=.4, d=1.1)
        self.sag("Zehntel passen für beide: sieben Zehntel. Bei der zweiten nimmst du Zwölftel.", L[0], L[1])
        self.sag("Die dritte ergibt minus sechs Zehntel, gekürzt minus drei Fünftel.", L[2], unter="Die dritte ergibt minus sechs Zehntel, gekürzt −3/5.")
        k, m = self.kasten("Brüche addieren und subtrahieren", "Auf den gleichen Nenner erweitern", "Zähler addieren oder subtrahieren", "Nenner behalten, am Ende kürzen")
        self.sag("Merke: Zuerst brauchst du gleich große Stücke, also den gleichen Nenner.", k, m[0])
        self.sag("Dann rechnest du nur mit den Zählern. Der Nenner bleibt.", m[1], m[2], pause=.8)
