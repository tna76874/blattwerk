"""M6-7.2 Kennwerte und Irreführung"""
from bausteine import *


class M6_7_2(Video):
    nummer, titel = "M6-7.2", "Kennwerte und Irreführung"
    kurz, code = "Mittelwert, Median und ehrliche Diagramme", "4X97J"

    def inhalt(self):
        self.teil("Erst ordnen")
        A = karten("9 2 15 4 5".split(), (-3.4, 1.7), 1, 1, WHITE, 40); B = karten("2 4 5 9 15".split(), (-3.4, .3), 1, 1, [BLAUFELD, WHITE, GELB, WHITE, LILAHELL], 40); r = zl(("Minimum 2,   Maximum 15", ("2", X_), ("15", Y_)), "Spannweite:  $15 - 2 = 13$", ("Median 5:  der Wert in der Mitte", ("5", ROT)), x=-5.8, y=-.9, d=.8, g=36, bis=5)
        self.sag("Fünf Kinder haben gezählt, wie viele Bücher sie im Jahr lesen. Ordne die Werte zuerst.", A, TransformFromCopy(A, B))
        self.sag("Jetzt siehst du den kleinsten und den größten Wert. Ihr Unterschied ist die Spannweite.", r[0], r[1])
        self.sag("In der Mitte der geordneten Liste steht der Median.", r[2])
        self.teil("Der Mittelwert: gerecht verteilen")
        w = [2, 4, 5, 9, 15]; s = .19; X = lambda i: -5.6 + i * .95; S1 = VGroup(*[Rectangle(width=.7, height=v * s, color=DUNKEL, stroke_width=4, fill_color=BLAUFELD, fill_opacity=1).move_to(pt(X(i), -1.3 + v * s / 2)) for i, v in enumerate(w)]); S2 = [q.copy().stretch_to_fit_height(7 * s).move_to(pt(X(i), -1.3 + 7 * s / 2)) for i, q in enumerate(S1)]; l = DashedLine(pt(-6.2, -1.3 + 7 * s), pt(-1.2, -1.3 + 7 * s), color=M_, stroke_width=5); r = zl("$2 + 4 + 5 + 9 + 15 = 35$", ("$35 : 5 = 7$", ("7", M_)), ("Mittelwert:  7", ("7", M_)), x=-.5, y=1.4, d=.95, g=40)
        self.sag("Für den Mittelwert legst du alles zusammen und verteilst es gerecht.", S1, r[0])
        self.sag("Fünfunddreißig Bücher auf fünf Kinder: Jedes bekäme sieben.", [Transform(a, b) for a, b in zip(S1, S2)], [Create(l), FadeIn(r[1]), FadeIn(r[2])], unter="35 Bücher auf 5 Kinder: Jedes bekäme 7.")
        self.teil("Wenn die Mitte fehlt")
        B = karten("4 6 9 13".split(), (-3.9, 1.5), 1, 1, [WHITE, GELB, GELB, WHITE], 40); r = zl("4 Werte: Es gibt zwei mittlere.", ("$(6 + 9) : 2 = 7,5$", ("7,5", ROT)), x=-5.8, y=0, d=.95, g=40)
        self.sag("Bei einer geraden Anzahl stehen zwei Werte in der Mitte.", B, r[0])
        self.sag("Dann nimmst du die Zahl genau dazwischen. Hier ist der Median sieben Komma fünf.", r[1], unter="Dann nimmst du die Zahl genau dazwischen. Hier ist der Median 7,5.")
        self.teil("Ein Ausreißer")
        B = karten("10 11 12 15 52".split(), (-3.4, 1.7), 1, 1, [WHITE, WHITE, GELB, WHITE, ROTHELL], 38); r = zl("Taschengeld in Euro", ("Mittelwert:  $100 : 5 = 20$", ("20", M_)), ("Median:  12", ("12", ROT)), "4 von 5 Kindern bekommen weniger als 20 €.", x=-5.8, y=.5, d=.9, g=38, bis=5)
        self.sag("Hier fällt ein Wert aus der Reihe: zweiundfünfzig. Das nennt man Ausreißer.", [B, r[0]], unter="Hier fällt ein Wert aus der Reihe: 52. Das nennt man Ausreißer.")
        self.sag("Er zieht den Mittelwert auf zwanzig hoch. Der Median bleibt bei zwölf.", r[1], r[2], unter="Er zieht den Mittelwert auf 20 hoch. Der Median bleibt bei 12.")
        self.sag("Vier von fünf Kindern liegen unter dem Mittelwert. Der Median passt hier besser.", r[3], unter="4 von 5 Kindern liegen unter dem Mittelwert. Der Median passt hier besser.")
        self.teil("Wenn ein Diagramm täuscht")
        def dia(x0, u, o_, t):
            f = 2.6 / (o_ - u); V = VGroup(Line(pt(x0, -1.3), pt(x0, 1.7), color=DUNKEL, stroke_width=4), Line(pt(x0, -1.3), pt(x0 + 3, -1.3), color=DUNKEL, stroke_width=4))
            for i, (v, c) in enumerate(((96, BLAUFELD), (100, OCKERHELL))): V.add(Rectangle(width=.9, height=(v - u) * f, color=DUNKEL, stroke_width=4, fill_color=c, fill_opacity=1).move_to(pt(x0 + .8 + i * 1.3, -1.3 + (v - u) * f / 2)), text(str(v), 30).move_to(pt(x0 + .8 + i * 1.3, -1 + (v - u) * f)))
            return VGroup(V, text(str(u), 28, ROT).move_to(pt(x0 - .4, -1.3)), text(t, 34).move_to(pt(x0 + 1.5, -1.9)))
        D = [dia(-5.5, 95, 100, "beginnt bei 95"), dia(0, 0, 100, "beginnt bei 0")]
        self.sag("Zum Schluss ein Trick. Dieses Diagramm tut so, als wäre Gelb viel größer als Blau.", D[0])
        self.sag("Schau auf die Achse: Sie beginnt erst bei fünfundneunzig. Ab null gezeichnet sind beide fast gleich.", D[1], unter="Schau auf die Achse: Sie beginnt erst bei 95. Ab null gezeichnet sind beide fast gleich.")
        self.heft("Bestimme Spannweite, Median und Mittelwert.", "8     3     6     11     2     6")
        self.sag("Jetzt du: Ordne die sechs Werte und bestimme die drei Kennwerte. Halte das Video dafür an.")
        self.denkpause()
        L = gut("geordnet:  2, 3, 6, 6, 8, 11", "Spannweite:  $11 - 2 = 9$,   Median 6", "Mittelwert:  $36 : 6 = 6$", y=.3, d=1)
        self.sag("Geordnet stehen in der Mitte zweimal die sechs. Der Median ist sechs, die Spannweite neun.", L[0], L[1], unter="Geordnet stehen in der Mitte zweimal die 6. Der Median ist 6, die Spannweite 9.")
        self.sag("Die Summe ist sechsunddreißig, durch sechs ergibt das den Mittelwert sechs.", L[2], unter="Die Summe ist 36, durch 6 ergibt das den Mittelwert 6.")
        k, m = self.kasten("Kennwerte", "Spannweite: Maximum minus Minimum", "Median: Mitte der geordneten Liste", "Mittelwert: Summe durch Anzahl")
        self.sag("Merke: Der Median steht in der Mitte, der Mittelwert verteilt gerecht.", k, m[0], m[1], m[2])
        self.sag("Und schau bei Diagrammen immer zuerst, wo die Achse beginnt.", pause=.8)
