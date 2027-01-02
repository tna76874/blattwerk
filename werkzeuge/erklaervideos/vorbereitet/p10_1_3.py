"""P10-1.3 Reihen- und Parallelschaltung"""
from physik import *


class P10_1_3(Physik):
    nummer, titel = "P10-1.3", "Reihen- und Parallelschaltung"
    kurz, code = "Gesamtwiderstand berechnen", "MT99C"

    def inhalt(self):
        def maske(x, y, b=.6, h=.5): return Rectangle(width=b, height=h, stroke_width=0, fill_color=GRUND, fill_opacity=1).move_to(pt(x, y))
        def quelle(x, y, plus=True, hoch=False):
            """Batterie, langer Strich ist Plus. plus: Plus links"""
            d = -1 if plus else 1; G = VGroup(maske(x, y, .3, .9), Line(pt(x + .15 * d, y - .42), pt(x + .15 * d, y + .42), color=DUNKEL, stroke_width=5), Line(pt(x - .15 * d, y - .22), pt(x - .15 * d, y + .22), color=DUNKEL, stroke_width=11)); G.add(text("$+$", 34, DUNKEL, True).move_to(pt(x + .5 * d, y + .35)), text("$-$", 34, DUNKEL, True).move_to(pt(x - .5 * d, y + .35))); return G
        def lampe(x, y, an=False, r=.34, name=None, wo=UP):
            P = pt(x, y); q = r * .707; G = VGroup(Circle(r, color=DUNKEL, stroke_width=5, fill_color=GELB if an else WHITE, fill_opacity=1).move_to(P), *[Line(P + pt(-q, -q * s), P + pt(q, q * s), color=DUNKEL, stroke_width=4) for s in (1, -1)])
            if name: G.add(ph(name, 32).next_to(G[0], wo, buff=.14))
            return G
        def schalter(x, y, zu=False): return VGroup(maske(x, y, .8, .3), Line(pt(x - .4, y), pt(x + .4, y) if zu else pt(x + .3, y + .42), color=DUNKEL, stroke_width=5), *[Dot(pt(x + d, y), .07, color=DUNKEL) for d in (-.4, .4)])
        def widerstand(x, y, hoch=False, name=None, wo=UP):
            G = VGroup(Rectangle(width=.38 if hoch else 1, height=1 if hoch else .38, color=DUNKEL, stroke_width=5, fill_color=WHITE, fill_opacity=1).move_to(pt(x, y)))
            if name: G.add(ph(name, 32).next_to(G[0], wo, buff=.14))
            return G
        def geraet(x, y, t, farbe=DUNKEL, r=.36): return VGroup(Circle(r, color=farbe, stroke_width=5, fill_color=WHITE, fill_opacity=1).move_to(pt(x, y)), text(t, 36, farbe, True).move_to(pt(x, y)))
        def led(x, y): return VGroup(Polygon(pt(x - .25, y + .28), pt(x - .25, y - .28), pt(x + .22, y), color=DUNKEL, stroke_width=5, fill_color=WHITE, fill_opacity=1), Line(pt(x + .24, y + .28), pt(x + .24, y - .28), color=DUNKEL, stroke_width=6), *[pfeil((x + d, y + .38), (x + d + .28, y + .72), DUNKEL, 4, .15) for d in (-.1, .18)])
        def knoten(*P): return VGroup(*[Dot(pt(*p), .09, color=DUNKEL) for p in P])
        def rahmen_(x0, y0, x1, y1): return leitung((x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0), (x0 + .01, y0), w=5)

        groessen(U=SPANNUNG, I=STROM, R=GRUEN)
        self.teil("Die Reihenschaltung")
        ra = rahmen_(-6, -1.3, -1.6, 1.3); bt = [quelle(-3.8, 1.3), widerstand(-4.9, -1.3, name="$R_1 = 30 Ω$", wo=DOWN), widerstand(-2.6, -1.3, name="$R_2 = 50 Ω$", wo=DOWN)]; uu = ph("$U = 16 V$", 34).move_to(pt(-3.8, .55)); w = pz("$R = R_1 + R_2$", "$R = 30 + 50 = 80$,  also $80 Ω$", "$I = 16 : 80 = 0,2$,  also $0,2 A$", "$U_1 = 30 · 0,2 = 6$,  also $6 V$", "$U_2 = 50 · 0,2 = 10$,  also $10 V$", x=-.7, y=1.8, d=.9, g=38)
        self.sag("Zwei Widerstände liegen hintereinander. Die Elektronen müssen durch beide.", [ra, *bt, uu])
        self.sag("Deshalb addierst du: zusammen achtzig Ohm.", w[0], w[1], unter="Deshalb addierst du: zusammen 80 Ohm.")
        self.sag("Der Strom ist überall gleich: sechzehn durch achtzig sind null Komma zwei Ampere.", w[2], unter="Der Strom ist überall gleich: 16 durch 80 sind 0,2 Ampere.")
        self.sag("Die Spannung teilt sich auf: sechs Volt und zehn Volt. Zusammen sind das wieder sechzehn.", w[3], w[4], unter="Die Spannung teilt sich auf: 6 Volt und 10 Volt. Zusammen sind das wieder 16.")
        self.teil("Spannung aufteilen")
        r = VGroup(Rectangle(width=2, height=.9, color=DUNKEL, stroke_width=4, fill_color=WHITE, fill_opacity=1).move_to(pt(-4.6, 1.3)), Rectangle(width=6, height=.9, color=DUNKEL, stroke_width=4, fill_color=HELL, fill_opacity=1).move_to(pt(-.6, 1.3))); nn = [ph(t, 36).move_to(pt(x, 1.3)) for t, x in (("$R_1$", -4.6), ("$R_2 = 3 · R_1$", -.6))]; w = pz("$U = 20 V$,  insgesamt $4$ gleiche Teile", "ein Teil:  $20 : 4 = 5$", "$U_1 = 5 V$,   $U_2 = 15 V$", x=-5.6, y=-.1, d=.95, g=42)
        self.sag("Das geht auch ohne Ohm. Der zweite Widerstand ist dreimal so groß wie der erste.", [r, *nn])
        self.sag("Dann liegt an ihm auch die dreifache Spannung. Das sind zusammen vier gleiche Teile.", w[0], unter="Dann liegt an ihm auch die dreifache Spannung. Das sind zusammen 4 gleiche Teile.")
        self.sag("Zwanzig durch vier ist fünf. Also fünf Volt und fünfzehn Volt.", w[1], w[2], unter="20 durch 4 ist 5. Also 5 Volt und 15 Volt.")
        self.teil("Die Parallelschaltung")
        ra = rahmen_(-6, -1.7, -1.4, 1.5); mi = Line(pt(-6, 0), pt(-1.4, 0), color=DUNKEL, stroke_width=5); bt = [quelle(-3.7, 1.5), widerstand(-3.7, 0, name="$R_1 = 20 Ω$", wo=DOWN), widerstand(-3.7, -1.7, name="$R_2 = 30 Ω$", wo=DOWN)]; kn = knoten((-6, 0), (-1.4, 0)); uu = ph("$U = 6 V$", 34).move_to(pt(-3.7, .75)); w = pz("$U$ ist an beiden gleich.", "$I_1 = 6 : 20 = 0,3$", "$I_2 = 6 : 30 = 0,2$", "$I = 0,3 + 0,2 = 0,5$,  also $0,5 A$", "$R = 6 : 0,5 = 12$,  also $12 Ω$", x=-.5, y=1.8, d=.9, g=38)
        self.sag("Jetzt liegen sie nebeneinander. Beide haben die vollen sechs Volt.", [ra, mi, *bt, kn, uu, w[0]], unter="Jetzt liegen sie nebeneinander. Beide haben die vollen 6 Volt.")
        self.sag("Durch den ersten fließen null Komma drei Ampere, durch den zweiten null Komma zwei.", w[1], w[2], unter="Durch den ersten fließen 0,3 Ampere, durch den zweiten 0,2.")
        self.sag("Zusammen sind es null Komma fünf Ampere. Der Gesamtwiderstand ist zwölf Ohm.", w[3], w[4], unter="Zusammen sind es 0,5 Ampere. Der Gesamtwiderstand ist 12 Ohm.")
        self.sag("Das ist weniger als jeder einzelne! Denn der Strom hat einen zusätzlichen Weg.")
        self.teil("Die Formel mit Kehrwerten")
        w = pz(r"$\dfrac{1}{R} = \dfrac{1}{R_1} + \dfrac{1}{R_2}$", r"$\dfrac{1}{R} = \dfrac{1}{20} + \dfrac{1}{30} = \dfrac{3}{60} + \dfrac{2}{60} = \dfrac{5}{60} = \dfrac{1}{12}$", "Kehrwert:  $R = 12 Ω$", x=-5.6, y=1.3, d=1.5, g=42, bis=5.2)
        self.sag("Ohne Spannung nimmst du die Kehrwerte und addierst sie.", w[0])
        self.sag("Ein Zwanzigstel plus ein Dreißigstel ist ein Zwölftel.", w[1])
        self.sag("Zum Schluss wieder den Kehrwert nehmen: zwölf Ohm. Diesen Schritt vergisst man leicht.", w[2], unter="Zum Schluss wieder den Kehrwert nehmen: 12 Ohm. Diesen Schritt vergisst man leicht.")
        self.heft("Zwei gleiche Widerstände", "Zwei Widerstände haben je $100 Ω$.", "(1)  Bestimme den Gesamtwiderstand in Reihe.", "(2)  Bestimme ihn parallel.", "(3)  Beide liegen parallel an $5 V$. Berechne $I$.")
        self.sag("Jetzt du: Halte das Video an und rechne in deinem Heft.")
        self.denkpause()
        L = pz("$100 + 100 = 200$,  also $200 Ω$", "parallel die Hälfte:  $50 Ω$", "$I = 5 : 50 = 0,1$,  also $0,1 A$", x=-5.6, y=-1.4, d=.68, g=36)
        self.sag("In Reihe sind es zweihundert Ohm.", L[0], unter="In Reihe sind es 200 Ohm.")
        self.sag("Zwei gleiche parallel ergeben die Hälfte: fünfzig Ohm.", L[1], unter="Zwei gleiche parallel ergeben die Hälfte: 50 Ohm.")
        self.sag("Dann fließen fünf durch fünfzig, also null Komma eins Ampere.", L[2], unter="Dann fließen 5 durch 50, also 0,1 Ampere.")
        k, m = self.kasten("Schaltungen von Widerständen", "Reihe:  $R = R_1 + R_2$,  $I$ gleich", r"Parallel:  $\frac{1}{R} = \frac{1}{R_1} + \frac{1}{R_2}$,  $U$ gleich", "Parallel ist $R$ kleiner als der kleinste.")
        self.sag("Merke: In Reihe addierst du die Widerstände, und der Strom ist überall gleich.", k, m[0])
        self.sag("Parallel addierst du die Kehrwerte, und die Spannung ist gleich.", m[1], m[2], pause=.8)
