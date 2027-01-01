"""M5-2.3 Umfragen und Diagramme"""
from bausteine import *


class M5_2_3(Video):
    nummer, titel = "M5-2.3", "Umfragen und Diagramme"
    kurz, code = "Zählen, zeichnen und kritisch hinschauen", "E7J47"

    def inhalt(self):
        self.teil("Vom Strich zur Zahl")
        def striche5(n, P):
            g = VGroup()
            for i in range(n):
                q, r = divmod(i, 5); x = P[0] + q * .95; g.add(Line(pt(x - .12, P[1] - .2), pt(x + .62, P[1] + .2), color=DUNKEL, stroke_width=4) if r == 4 else Line(pt(x + r * .16, P[1] - .25), pt(x + r * .16, P[1] + .25), color=DUNKEL, stroke_width=4))
            return g
        T_ = [["Haustier", "Strichliste", "Anzahl"], ["Hund", "", "7"], ["Katze", "", "9"], ["Fisch", "", "3"], ["keins", "", "6"]]; G, c = tabelle(T_, (-1.9, .4), (2.3, 3, 2), .85, 34, farben={2: Y_}); st = [striche5(n, (-3.1, y)) for n, y in ((7, 1.25), (9, .4), (3, -.45), (6, -1.3))]
        self.sag("Eine Klasse fragt: Welches Haustier hast du? Jede Antwort wird ein Strich. Der fünfte liegt quer.", [G, *c[0], *[c[i][0] for i in range(1, 5)]], *st)
        self.sag("Dann zählst du. Diese Anzahlen heißen absolute Häufigkeiten.", *[c[i][2] for i in range(1, 5)])
        s = satz("$7 + 9 + 3 + 6 = 25$", -5.5, -2.6, g=38)
        self.sag("Zusammen sind es fünfundzwanzig Antworten. So prüfst du, ob du niemanden vergessen hast.", s, unter="Zusammen sind es 25 Antworten. So prüfst du, ob du niemanden vergessen hast.")
        self.teil("Das Säulendiagramm")
        o = pt(-5.6, -2); e = .42; ax = VGroup(Line(o, o + RIGHT * 7.2, color=DUNKEL, stroke_width=4), Arrow(o, o + UP * 4.5, buff=0, color=DUNKEL, stroke_width=4, tip_length=.2, max_stroke_width_to_length_ratio=99), *[Line(o + UP * k * e, o + pt(7.2, k * e), color=NETZ, stroke_width=2) for k in range(1, 11)], *[text(str(k), 28, Y_).next_to(o + UP * k * e, LEFT, buff=.15) for k in range(0, 11, 2)]); B = [Rectangle(width=1, height=n * e, color=DUNKEL, stroke_width=4, fill_color=LILAHELL, fill_opacity=1).move_to(o + pt(1 + i * 1.7, 0), aligned_edge=DOWN) for i, n in enumerate((7, 9, 3, 6))]; nm = [text(t, 30).move_to(o + pt(1 + i * 1.7, -.38)) for i, t in enumerate(("Hund", "Katze", "Fisch", "keins"))]; r = zl("Achse beginnt bei 0", "gleiche Abstände", "Säulen gleich breit", x=2.3, y=1.8, d=.85, g=34)
        self.sag("Im Säulendiagramm siehst du sofort, was am häufigsten ist. Zuerst kommt die Achse. Sie beginnt bei null.", ax, r[0], unter="Im Säulendiagramm siehst du sofort, was am häufigsten ist. Zuerst kommt die Achse. Sie beginnt bei 0.")
        self.sag("Die Zahlen haben überall den gleichen Abstand.", r[1])
        self.sag("Jede Säule ist so hoch wie ihre Anzahl, und alle sind gleich breit.", *[[FadeIn(b), FadeIn(n)] for b, n in zip(B, nm)], r[2])
        self.teil("Vorsicht, Trick!")
        def dia(x, von, t):
            o = pt(x, -1.6); h = lambda w: (w - von) * 3.2 / (52 - von); return VGroup(Line(o, o + RIGHT * 4, color=DUNKEL, stroke_width=4), Line(o, o + UP * 3.4, color=DUNKEL, stroke_width=4), text(str(von), 30, Y_).next_to(o, LEFT, buff=.15), text("50", 30, Y_).next_to(o + UP * h(50), LEFT, buff=.15), Line(o + UP * h(50), o + pt(4, h(50)), color=NETZ, stroke_width=2), *[Rectangle(width=1, height=h(w), color=DUNKEL, stroke_width=4, fill_color=f, fill_opacity=1).move_to(o + pt(q, 0), aligned_edge=DOWN) for w, q, f in ((48, 1.1, BLAUFELD), (51, 2.8, OCKERHELL))], *[text(t, 30).move_to(o + pt(q, -.38)) for t, q in (("A: 48", 1.1), ("B: 51", 2.8))], text(t, 34, DUNKEL, True).move_to(o + pt(2, 3.9)))
        D = dia(-5.6, 45, "Achse ab 45"); D2 = dia(.9, 0, "Achse ab 0"); r = satz("Schau immer zuerst auf die Achse!", -5.6, -2.9, g=36, fett=True)
        self.sag("Ist B hier doppelt so beliebt wie A? Es sieht so aus.", D)
        self.sag("Aber die Achse beginnt erst bei fünfundvierzig. In Wahrheit sind es achtundvierzig und einundfünfzig Stimmen, also fast gleich viele.", D2, unter="Aber die Achse beginnt erst bei 45. In Wahrheit sind es 48 und 51 Stimmen, also fast gleich viele.")
        self.sag("Darum schaust du in jedem Diagramm zuerst auf die Achse.", r)
        self.heft("In einer Umfrage nennen 8 Kinder Rad,", "5 Kinder Bus, 11 Kinder „zu Fuß“ und 2 Kinder Auto.", "(1)  Berechne, wie viele Kinder befragt wurden.", "(2)  Zeichne ein Säulendiagramm.")
        self.sag("Jetzt du: Berechne, wie viele Kinder befragt wurden, und zeichne ein Säulendiagramm. Halte das Video dafür an.")
        self.denkpause()
        L = gut("$8 + 5 + 11 + 2 = 26$", y=-.6); o = pt(1.1, -2.6); e = .2; B = VGroup(Line(o, o + RIGHT * 4, color=DUNKEL, stroke_width=4), Line(o, o + UP * 2.6, color=DUNKEL, stroke_width=4), *[Rectangle(width=.6, height=n * e, color=DUNKEL, stroke_width=3, fill_color=LILAHELL, fill_opacity=1).move_to(o + pt(.6 + i * .95, 0), aligned_edge=DOWN) for i, n in enumerate((8, 5, 11, 2))], *[text(t, 24).move_to(o + pt(.6 + i * .95, -.25)) for i, t in enumerate(("Rad", "Bus", "Fuß", "Auto"))], *[text(str(n), 26, Y_).move_to(o + pt(.6 + i * .95, n * e + .2)) for i, n in enumerate((8, 5, 11, 2))])
        self.sag("Befragt wurden sechsundzwanzig Kinder.", L[0], unter="Befragt wurden 26 Kinder.")
        self.sag("Die höchste Säule gehört zu den Kindern, die zu Fuß kommen.", B)
        k, m = self.kasten("Umfragen auswerten", "Strichliste, dann Häufigkeitstabelle", "Säulendiagramm: Höhe zeigt die Anzahl", "Achse ab 0, sonst täuscht das Bild")
        self.sag("Merke: Erst zählen, dann zeichnen. Die Höhe der Säule zeigt die Anzahl.", k, m[0], m[1])
        self.sag("Beginnt die Achse nicht bei null, täuscht das Bild.", m[2], pause=.8, unter="Beginnt die Achse nicht bei 0, täuscht das Bild.")
