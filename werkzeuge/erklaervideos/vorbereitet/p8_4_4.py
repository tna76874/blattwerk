"""P8-4.4 Kräfte wirken zusammen"""
from physik import *


class P8_4_4(Physik):
    nummer, titel = "P8-4.4", "Kräfte wirken zusammen"
    kurz, code = "Addieren, ausgleichen, Gegenkraft", "74K3T"

    def inhalt(self):
        def wagen(x, y, b=1.5, farbe=BLAUHELL): return VGroup(Rectangle(width=b, height=.55, color=DUNKEL, stroke_width=4, fill_color=farbe, fill_opacity=1).move_to(pt(x, y + .45)), *[Circle(.17, color=DUNKEL, stroke_width=4, fill_color=WHITE, fill_opacity=1).move_to(pt(x + d * b * .3, y + .17)) for d in (-1, 1)])
        def mensch(x, y, h=1.3, farbe=DUNKEL, dreh=0): e = h / 1.3; return VGroup(Circle(.17 * e, color=farbe, stroke_width=5, fill_color=WHITE, fill_opacity=1).move_to(pt(x, y + 1.13 * e)), *[Line(pt(x + a * e, y + b * e), pt(x + c * e, y + d * e), color=farbe, stroke_width=6) for a, b, c, d in ((0, .96, 0, .42), (0, .8, -.24, .5), (0, .8, .24, .5), (0, .42, -.18, 0), (0, .42, .18, 0))]).rotate(dreh * DEGREES, about_point=pt(x, y))
        def boden(x0, x1, y): return Line(pt(x0, y), pt(x1, y), color=GRAU, stroke_width=5)
        def ball(x, y, r=.17, farbe=BLAU): return Circle(r, color=DUNKEL, stroke_width=3, fill_color=farbe, fill_opacity=1).move_to(pt(x, y))

        groessen(F=KRAFT)
        def klotz(x, y, b=1.4, h=.9): return Rectangle(width=b, height=h, color=DUNKEL, stroke_width=5, fill_color=BLAUHELL, fill_opacity=1).move_to(pt(x, y))
        def kr_(x, y, n, l=.5, d=1, v=True): A = pt(x, y); return VGroup(pfeil(A, A + RIGHT * n * l * d, KRAFT, 9, .28), ph(f"${n} N$", 32).move_to(A + RIGHT * n * l * d / 2 + UP * .36))
        self.teil("Die resultierende Kraft")
        K1 = klotz(-5.4, 1.1); a = kr_(-4.7, 1.3, 4); b = kr_(-4.7, .75, 2); b[1].shift(DOWN * .72); K2 = klotz(-3.4, -1.4); c = kr_(-2.7, -1.4, 6); d = kr_(-4.1, -1.4, 2, d=-1); w = pz("gleiche Richtung:", "$4 N + 2 N = 6 N$", "nach rechts", x=1.6, y=1.9, d=.8, g=38); u = pz("entgegengesetzt:", "$6 N - 2 N = 4 N$", "nach rechts", x=1.6, y=-.7, d=.8, g=38)
        self.sag("Oft wirken mehrere Kräfte auf einen Körper. Zusammen wirken sie wie eine einzige, die resultierende Kraft.")
        self.sag("Zeigen beide in dieselbe Richtung, addierst du: vier plus zwei gleich sechs Newton.", [K1, a, b], [w[0], w[1], w[2]], unter="Zeigen beide in dieselbe Richtung, addierst du: 4 plus 2 gleich 6 Newton.")
        self.sag("Zeigen sie gegeneinander, subtrahierst du: sechs minus zwei gleich vier Newton. Die größere Kraft gibt die Richtung vor.", [K2, c, d], [u[0], u[1], u[2]], unter="Zeigen sie gegeneinander, subtrahierst du: 6 minus 2 gleich 4 Newton. Die größere Kraft gibt die Richtung vor.")
        self.teil("Kräftegleichgewicht")
        ti = VGroup(Line(pt(-6.2, -.6), pt(-2.2, -.6), color=DUNKEL, stroke_width=10), *[Line(pt(x, -.6), pt(x, -2.4), color=DUNKEL, stroke_width=7) for x in (-5.8, -2.6)]); bu = Rectangle(width=1.6, height=.5, color=DUNKEL, stroke_width=4, fill_color=GELB, fill_opacity=1).move_to(pt(-4.2, -.3)); f1 = pfeil((-4.05, -.3), (-4.05, -1.9), KRAFT, 9, .3); f2 = pfeil((-4.35, -.3), (-4.35, 1.3), KRAFT, 9, .3); n1 = links(ph("$F_G$", 36), -3.9, -1.5); n2 = ph("Kraft des Tischs", 32, KRAFT).move_to(pt(-4.35, 1.65)); w = pz("gleich groß,", "entgegengesetzt:", "resultierende Kraft $0 N$", "Das Buch bleibt in Ruhe.", "gilt auch bei", "gleichförmiger Bewegung", x=.6, y=1.8, d=.72, g=36)
        self.sag("Ein Buch liegt auf dem Tisch. Die Gewichtskraft zieht es nach unten. Warum fällt es nicht?", [ti, bu, f1, n1])
        self.sag("Der Tisch drückt mit gleicher Kraft nach oben.", [f2, n2, w[0], w[1]])
        self.sag("Zusammen ergibt das null. Das nennt man Kräftegleichgewicht. Das Buch bleibt in Ruhe.", w[2], w[3])
        self.sag("Gleichgewicht heißt aber nicht immer Ruhe. Auch wer gleichmäßig geradeaus fährt, ist im Kräftegleichgewicht.", [w[4], w[5]])
        self.teil("Schneller oder langsamer?")
        r = [["Antrieb", "Reibung", "zusammen", "Das Fahrrad"], ["$60 N$", "$60 N$", "$0 N$", "bleibt gleich schnell"], ["$90 N$", "$60 N$", "$30 N$ nach vorn", "wird schneller"], ["$20 N$", "$60 N$", "$40 N$ nach hinten", "wird langsamer"]]; G, Z = tabelle([["x"] * 4 for _ in r], (0, .5), (2.2, 2.2, 3.8, 4.4), .85, 34); Z = [[ph(a, 34, fett=i == 0).move_to(p) for a, p in zip(a_, b_)] for i, (a_, b_) in enumerate(zip(r, Z))]
        self.sag("Ein Fahrrad fährt nach vorn. Der Antrieb schiebt, die Reibung bremst.", [G, *Z[0]])
        self.sag("Sind beide gleich groß, bleibt es gleich schnell.", Z[1])
        self.sag("Ist der Antrieb größer, wird es schneller. Ist die Reibung größer, wird es langsamer.", Z[2], Z[3])
        self.teil("Kraft und Gegenkraft")
        M = [mensch(-4.5, -.5, 1.9), mensch(-2.7, -.5, 1.9)]; sk = [VGroup(Line(pt(x - .5, -.53), pt(x + .5, -.53), color=DUNKEL, stroke_width=8), *[Circle(.11, color=DUNKEL, stroke_width=4, fill_color=WHITE, fill_opacity=1).move_to(pt(x + d, -.68)) for d in (-.3, .3)]) for x in (-4.5, -2.7)]; bo = boden(-6.8, -.4, -.82); arm = Line(pt(-4.5, .68), pt(-2.7, .68), color=DUNKEL, stroke_width=6); p1 = pfeil((-4.9, .4), (-6.3, .4), KRAFT, 9, .3); p2 = pfeil((-2.3, .4), (-.9, .4), KRAFT, 9, .3); nn = [ph(t, 34).move_to(pt(x, 1.75)) for t, x in (("Tom", -4.5), ("Lea", -2.7))]; w = pz("gleich groß,", "entgegengesetzt,", "auf zwei verschiedene", "Körper", x=.8, y=1.7, d=.78, g=38); u = pz("Schwimmen:  Hand drückt Wasser nach hinten,", "Wasser drückt dich nach vorn.", x=-5.6, y=-1.9, d=.8, g=36, bis=5)
        self.sag("Tom und Lea stehen auf Skateboards. Lea stößt Tom weg. Was passiert?", [*M, *sk, bo, arm, *nn])
        self.sag("Beide rollen los. Auf Tom wirkt eine Kraft nach links, auf Lea eine gleich große nach rechts.", p1, p2)
        self.sag("Zu jeder Kraft gibt es eine Gegenkraft. Sie ist gleich groß, entgegengesetzt und wirkt auf den anderen Körper.", w[0], w[1], [w[2], w[3]])
        self.sag("So schwimmst du auch: Deine Hand drückt das Wasser nach hinten, und das Wasser drückt dich nach vorn.", u[0], u[1])
        self.heft("Kräfte im Spiel", "(1)  Beim Schlittenziehen ziehen zwei Kinder mit $50 N$ und", "$40 N$ nach vorn. Die Reibung ist $65 N$.", "Berechne die resultierende Kraft.", "(2)  Nenne die Gegenkraft: Dein Fuß drückt den Boden nach hinten.")
        self.sag("Jetzt du: Halte das Video an und schreibe in dein Heft.")
        self.denkpause()
        L = pz("$50 N + 40 N - 65 N = 25 N$ nach vorn", x=-5.6, y=-1.6, g=38) + pz("Der Boden drückt deinen Fuß nach vorn.", x=-5.6, y=-2.5, g=38)
        self.sag("Fünfzig plus vierzig minus fünfundsechzig gleich fünfundzwanzig. Der Schlitten wird mit fünfundzwanzig Newton nach vorn beschleunigt.", L[0], unter="50 plus 40 minus 65 gleich 25. Der Schlitten wird mit 25 Newton nach vorn beschleunigt.")
        self.sag("Der Boden drückt deinen Fuß nach vorn. So kommst du beim Laufen vorwärts.", L[1])
        k, m = self.kasten("Kräfte zusammen", "gleiche Richtung addieren, sonst subtrahieren", "Summe null:  Kräftegleichgewicht", "Gegenkraft:  gleich groß, am anderen Körper")
        self.sag("Merke: Gleiche Richtung addieren, entgegengesetzt subtrahieren. Kommt null heraus, herrscht Gleichgewicht.", k, m[0], m[1])
        self.sag("Und zu jeder Kraft gehört eine Gegenkraft am anderen Körper.", m[2], pause=.8)
