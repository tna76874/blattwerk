"""PJ2-4.2 Atommodelle und Orbitale"""
from physik import *


class PJ2_4_2(Physik):
    nummer, titel = "PJ2-4.2", "Atommodelle und Orbitale"
    kurz, code = "Vom Kügelchen zur Wahrscheinlichkeit", "449DN"

    def inhalt(self):
        groessen(n=DUNKEL)
        import random
        self.teil("Ein Modell löst das nächste ab")
        X = (-5.4, -1.9, 1.6, 5.1)
        b1 = Circle(.75, color=DUNKEL, stroke_width=4, fill_color="#b8c4cf", fill_opacity=1).move_to(pt(X[0], .9))
        b2 = VGroup(Circle(.75, color=DUNKEL, stroke_width=4, fill_color=OCKERHELL, fill_opacity=1).move_to(pt(X[1], .9)), *[ladung((X[1] + .45 * np.cos(a), .9 + .45 * np.sin(a)), r=.12) for a in (.4, 1.9, 3.3, 4.9)])
        b3 = VGroup(DashedVMobject(Circle(.75, color=GRAU, stroke_width=4), num_dashes=24).move_to(pt(X[2], .9)), Dot(pt(X[2], .9), .09, color=STROM), *[ladung((X[2] + d, .9 + e), r=.12) for d, e in ((.5, .35), (-.45, -.4), (-.1, .6))])
        b4 = VGroup(*[Circle(r, color=GRAU, stroke_width=3).move_to(pt(X[3], .9)) for r in (.38, .75)], Dot(pt(X[3], .9), .09, color=STROM), ladung((X[3] + .75, .9), r=.12))
        nn = [VGroup(*[text(q, 28 if i == 0 else 24, DUNKEL, i == 0) for i, q in enumerate(t)]).arrange(DOWN, buff=.14).next_to(pt(x, 0), DOWN, buff=.1) for x, t in zip(X, (("Dalton", "Kugel"), ("Thomson", "Masse mit", "Elektronen darin"), ("Rutherford", "kleiner Kern,", "fast leere Hülle"), ("Bohr", "feste", "Energiestufen")))]
        self.sag("Am Anfang stand die Kugel. Sie erklärt, warum jedes Element eine feste Atommasse hat.", [b1, nn[0]])
        self.sag("Dann fand man Elektronen im Atom. Thomson stellte sie sich wie Rosinen in einem Kuchen vor.", [b2, nn[1]])
        self.sag("Rutherford entdeckte den winzigen Kern, Bohr erklärte die Linien des Wasserstoffs mit festen Energiestufen.", [b3, nn[2]], [b4, nn[3]])
        self.teil("Der Versuch mit der Goldfolie")
        fo = Rectangle(width=.18, height=3.4, color=DUNKEL, stroke_width=3, fill_color=GELB, fill_opacity=1).move_to(pt(-3.6, .2)); ge = [pfeil((-6.4, y), (-1.2, y), STROM, 4, .18) for y in (1.5, .9, -.5, -1.1)]; zr = [Line(pt(-6.4, .2), pt(-3.7, .2), color=STROM, stroke_width=4), pfeil((-3.7, .2), (-5.9, 1.9), STROM, 5, .2)]
        w = pz("Teilchen fliegen auf dünnes Gold.", "fast alle:  glatt hindurch", "ganz wenige:  prallen zurück", "Folgerung:  kleiner, schwerer Kern", "in einer fast leeren Hülle", x=-.8, y=1.9, d=.92, g=36)
        self.sag("Rutherford schoss schnelle, positiv geladene Teilchen auf eine hauchdünne Goldfolie.", [fo, w[0]])
        self.sag("Fast alle flogen glatt hindurch. Das Atom ist also fast leer.", [*ge, w[1]])
        self.sag("Ganz wenige prallten zurück. Irgendwo muss die Masse in einem winzigen Kern stecken.", [*zr, w[2]], [w[3], w[4]])
        self.teil("Orbitale")
        zu = random.Random(7)
        def wolke(x, dichte, R, n=300):
            Q = []
            while len(Q) < n:
                a, b = zu.uniform(-R, R), zu.uniform(-R, R)
                if zu.random() < dichte(a, b): Q.append(Dot(pt(x + a, .7 + b), .028, color=FELD))
            return VGroup(*Q, Dot(pt(x, .7), .06, color=STROM).set_z_index(3))
        o1 = wolke(-5.2, lambda a, b: np.exp(-3.4 * np.hypot(a, b)), 1.2, 220); o2 = wolke(-.6, lambda a, b: ((2 - 3.4 * np.hypot(a, b)) ** 2 * np.exp(-3.4 * np.hypot(a, b))) / 4, 1.55, 330); o3 = wolke(4, lambda a, b: min(1, (2.6 * b) ** 2 * np.exp(-2.6 * np.hypot(a, b)) * 1.8), 1.6, 330); on = [text(t, 30, DUNKEL, True).move_to(pt(x, -1.15)) for t, x in (("1s", -5.2), ("2s", -.6), ("2p", 4))]
        w = pz("ein Punkt:  eine Ortsmessung.   Dicht:  große Wahrscheinlichkeit", x=-5.6, y=-2, g=34)
        self.sag("Heute weiß man: Das Elektron hat keine Bahn. Man kann nur angeben, wo man es wahrscheinlich findet.", [o1, on[0]])
        self.sag("Jeder Punkt ist das Ergebnis einer gedachten Messung. Wo die Punkte dicht liegen, findet man das Elektron oft. Das ist ein Orbital.", w[0])
        self.sag("Zu jedem Energiewert gehören eigene Formen: Kugeln, Kugeln mit einer Lücke oder zwei Keulen.", [o2, on[1]], [o3, on[2]])
        self.teil("Welches Modell ist richtig?")
        R = [["", "Kugel", "Bohr", "Orbital"], ["Atommasse", "ja", "ja", "ja"], ["Linien von Wasserstoff", "nein", "ja", "ja"], ["Form von Molekülen", "nein", "nein", "ja"]]; G, Z = tabelle(R, (-.4, .9), (5.2, 2.2), .85, 34); w = pz("Gut ist das einfachste Modell, das die Frage beantwortet.", x=-5.6, y=-1.7, g=38)
        self.sag("Was erklärt welches Modell? Die Atommasse kann schon die Kugel.", [G, *[q for q in Z[0] if len(q)], *[Z[i][0] for i in (1, 2, 3)]], [*Z[1][1:]])
        self.sag("Für Linienspektren brauchen Sie mindestens Bohr, für die Form von Molekülen die Orbitale.", [*Z[2][1:]], [*Z[3][1:]])
        self.sag("Alte Modelle sind also nicht wertlos. Nehmen Sie das einfachste, das Ihre Frage beantwortet.", w[0])
        self.heft("Richtig oder falsch? Begründen Sie kurz.", "(1)  Im Orbital kreist das Elektron auf einer unscharfen Bahn.", "(2)  Die Goldfolie zeigt, dass Atome fast leer sind.", "(3)  Bohrs Modell ist heute nutzlos.")
        self.sag("Jetzt Sie: Ein Satz Begründung genügt jeweils. Halten Sie das Video dafür an.")
        self.denkpause()
        L = pgut("falsch:  keine Bahn, nur Wahrscheinlichkeiten", "richtig:  Fast alle Teilchen fliegen hindurch.", "falsch:  Energien von Wasserstoff stimmen", y=-.95, d=.9, g=36)
        self.sag("Ein Orbital ist keine Bahn, sondern eine Verteilung von Wahrscheinlichkeiten.", L[0])
        self.sag("Die zweite Aussage stimmt, denn fast alle Teilchen durchqueren die Folie.", L[1])
        self.sag("Bohrs Modell liefert die richtigen Energiestufen des Wasserstoffs. Dafür ist es weiter nützlich.", L[2])
        k, m = self.kasten("Atommodelle", "Rutherford:  kleiner Kern, fast leere Hülle", "Bohr:  feste Energiestufen", "Orbital:  Wahrscheinlichkeit statt Bahn")
        self.sag("Merke: Jedes Modell erklärt etwas und hat Grenzen.", k, m[0], m[1])
        self.sag("Das Orbital ersetzt die Bahn durch Wahrscheinlichkeiten.", m[2], pause=.8)
