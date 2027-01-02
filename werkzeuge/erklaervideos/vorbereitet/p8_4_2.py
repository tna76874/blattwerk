"""P8-4.2 Kräfte messen mit der Feder"""
from physik import *


class P8_4_2(Physik):
    nummer, titel = "P8-4.2", "Kräfte messen mit der Feder"
    kurz, code = "Das Hookesche Gesetz", "93A7M"

    def inhalt(self):
        groessen(s=LAENGE, F=KRAFT, D=GRUEN)
        def haengt(x, s, n): u = 1.1 - s; return VGroup(Line(pt(x - .5, 2.3), pt(x + .5, 2.3), color=DUNKEL, stroke_width=9), feder((x, 2.3), (x, u), 9, .2), *[Rectangle(width=.7, height=.3, color=DUNKEL, stroke_width=4, fill_color=GRAU, fill_opacity=1).move_to(pt(x, u - .17 - .32 * i)) for i in range(n)])
        self.teil("Eine Feder wird gedehnt")
        X = (-5.8, -4.3, -2.8, -1.3); H = [haengt(x, .6 * i, i) for i, x in enumerate(X)]; nu = DashedLine(pt(-6.4, 1.1), pt(-.3, 1.1), color=GRAU, stroke_width=3); ms = [DoubleArrow(pt(x + .5, 1.1), pt(x + .5, 1.1 - .6 * i), buff=0, color=LAENGE, stroke_width=4, tip_length=.15, max_stroke_width_to_length_ratio=99, max_tip_length_to_length_ratio=.4) for i, x in enumerate(X) if i]; nn = [ph(f"${i} N$", 32).move_to(pt(x, -2.3)) for i, x in enumerate(X)]
        r = [["$F$ in N", "$s$ in cm"], ["$1$", "$4,1$"], ["$2$", "$7,9$"], ["$3$", "$12,1$"]]; G, Z = tabelle(r, (3.6, .9), (2.1, 2.1), .7, 34); Z = [[ph(a, 34, fett=i == 0).move_to(p) for a, p in zip(a_, b_)] for i, (a_, b_) in enumerate(zip(r, Z))]
        self.sag("An einer Feder hängen Gewichtsstücke. Jedes zieht mit ein Newton.", [H[0], nn[0]], [H[1], nn[1], nu, ms[0]], unter="An einer Feder hängen Gewichtsstücke. Jedes zieht mit 1 Newton.")
        self.sag("Gemessen wird die Verlängerung s. Das ist nur das Stück, um das die Feder länger wird.", [G, *Z[0], *Z[1]])
        self.sag("Mit jedem weiteren Gewichtsstück wird sie um etwa vier Zentimeter länger.", [H[2], nn[2], ms[1], *Z[2]], [H[3], nn[3], ms[2], *Z[3]], unter="Mit jedem weiteren Gewichtsstück wird sie um etwa 4 Zentimeter länger.")
        self.teil("Das Diagramm")
        Dg = Diagramm((0, 16, 4), (0, 4, 1), ("$s$ in cm", "$F$ in N"), (-5.8, -2.2), 6, 4.1); kr = Dg.kreuze([4.1, 7.9, 12.1, 15.9], [1, 2, 3, 4]); g = Dg.gerade(.25, 0, GRUEN); w = pz("Gerade durch den Ursprung:", "proportional", "$F = D · s$", "$D$:  Federkonstante", r"$D = \dfrac{F}{s} = \dfrac{4 N}{16 cm} = 0,25 N/cm$", x=1.2, y=2, d=.82, g=36)
        self.sag("Trage die Werte in ein Diagramm ein: nach rechts die Verlängerung, nach oben die Kraft.", Dg, kr)
        self.sag("Die Kreuze liegen fast auf einer Geraden durch den Ursprung. Kraft und Verlängerung sind also proportional.", Create(g), [w[0], w[1]])
        self.sag("Das ist das Hookesche Gesetz: Kraft gleich Federkonstante mal Verlängerung.", [w[2], w[3]])
        self.sag("Von der Geraden liest du ab: vier Newton bei sechzehn Zentimetern. Die Federkonstante ist null Komma zwei fünf Newton pro Zentimeter.", w[4], unter="Von der Geraden liest du ab: 4 Newton bei 16 Zentimetern. Die Federkonstante ist 0,25 Newton pro Zentimeter.")
        self.teil("Mit dem Gesetz rechnen")
        A = pz("Feder mit $D = 0,25 N/cm$, gedehnt um $6 cm$", "$F = D · s = 0,25 · 6 = 1,5$,  also $1,5 N$", x=-5.6, y=1.9, d=1.05, g=42); B = pz("Harte Feder mit $D = 2 N/cm$, Kraft $9 N$", r"$s = \dfrac{F}{D} = \dfrac{9}{2} = 4,5$,  also $4,5 cm$", "großes $D$:  harte Feder", x=-5.6, y=-.4, d=1.15, g=42)
        self.sag("Unsere Feder wird um sechs Zentimeter gedehnt. Wie groß ist die Kraft?", A[0], unter="Unsere Feder wird um 6 Zentimeter gedehnt. Wie groß ist die Kraft?")
        self.sag("Null Komma zwei fünf mal sechs ist eins Komma fünf. Es sind eins Komma fünf Newton.", A[1], unter="0,25 mal 6 ist 1,5. Es sind 1,5 Newton.")
        self.sag("Suchst du die Verlängerung, teilst du die Kraft durch die Federkonstante.", B[0], B[1])
        self.sag("Je größer die Federkonstante, desto härter ist die Feder.", B[2])
        self.teil("Die Grenze des Gesetzes")
        Dg = Diagramm((0, 16, 4), (0, 4, 1), ("$s$ in cm", "$F$ in N"), (-5.8, -2.2), 6, 4.1, zahlen=(False, False)); g1 = Dg.gerade(.25, 0, GRUEN, 0, 8); g2 = Dg.kurve(lambda s: 2 + 1.1 * (1 - np.exp(-(s - 8) * .25 / 1.1)), 8, 15.5, ROT, True); pu = Dot(Dg.p(8, 2), .1, color=DUNKEL); w = pz("gerade:  Das Gesetz gilt.", "gekrümmt:  überdehnt,", "die Feder bleibt verbogen", "Gummiband:", "von Anfang an gekrümmt", x=1.2, y=1.7, d=.8, g=36)
        self.sag("Das Gesetz gilt nicht für jede Kraft.", [Dg, g1, w[0]])
        self.sag("Ziehst du zu stark, wird die Linie krumm. Die Feder ist überdehnt und geht nicht mehr ganz zurück.", [pu, w[1], w[2]], Create(g2))
        self.sag("Bei einem Gummiband ist die Linie sogar von Anfang an krumm.", [w[3], w[4]])
        self.heft("Die Feder im Kuli", "(1)  $6 N$ drücken eine Feder um $2 cm$ zusammen.", "Berechne die Federkonstante.", "(2)  Berechne, wie weit $4,5 N$ sie zusammendrücken.")
        self.sag("Jetzt du: Halte das Video an und rechne in deinem Heft.")
        self.denkpause()
        L = pz(r"$D = \dfrac{6 N}{2 cm} = 3 N/cm$", x=-5.6, y=-1.15, g=40) + pz("$s = 4,5 : 3 = 1,5$,  also $1,5 cm$", x=-5.6, y=-2.35, g=40)
        self.sag("Sechs durch zwei ist drei. Die Federkonstante ist drei Newton pro Zentimeter.", L[0], unter="6 durch 2 ist 3. Die Federkonstante ist 3 Newton pro Zentimeter.")
        self.sag("Vier Komma fünf durch drei ist eins Komma fünf. Die Feder wird eins Komma fünf Zentimeter kürzer.", L[1], unter="4,5 durch 3 ist 1,5. Die Feder wird 1,5 Zentimeter kürzer.")
        k, m = self.kasten("Hookesches Gesetz", "$F = D · s$", "doppelte Kraft, doppelte Verlängerung", "gilt nur, solange die Feder nicht überdehnt ist")
        self.sag("Merke: Die Kraft ist Federkonstante mal Verlängerung.", k, m[0], m[1])
        self.sag("Das gilt, solange du die Feder nicht überdehnst.", m[2], pause=.8)
