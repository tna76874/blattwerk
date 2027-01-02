"""P9-2.3 Messen in Reihe und parallel"""
from physik import *


class P9_2_3(Physik):
    nummer, titel = "P9-2.3", "Messen in Reihe und parallel"
    kurz, code = "Wo teilt sich was?", "W4ERR"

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

        groessen(I=STROM, U=SPANNUNG)
        self.teil("Richtig messen")
        ra = rahmen_(-6, -1, -1.4, 1.5); bt = [quelle(-3.7, 1.5), lampe(-3.7, -1, True)]; am = geraet(-1.4, .25, "A", STROM); vl = leitung((-4.9, -1), (-4.9, -2.2), (-2.5, -2.2), (-2.5, -1), w=5); vm = geraet(-3.7, -2.2, "V", SPANNUNG); kn = knoten((-4.9, -1), (-2.5, -1)); w = pz("Stromstärke:", "in den Kreis einbauen", "(in Reihe)", "Spannung:", "neben das Bauteil", "(parallel)", x=.4, y=1.9, d=.72, g=38)
        self.sag("Wie misst du die Stromstärke? Der Strom muss durch das Messgerät hindurch.", [ra, *bt])
        self.sag("Du trennst den Kreis auf und baust das Gerät ein. Es liegt in Reihe.", [am, w[0], w[1], w[2]])
        self.sag("Die Spannung besteht zwischen zwei Punkten. Du legst das Gerät neben das Bauteil, also parallel.", [vl, vm, kn, w[3], w[4], w[5]])
        self.sag("Achtung: Ein Strommesser hat fast keinen Widerstand. Direkt an der Batterie gibt es einen Kurzschluss!")
        self.teil("Die Reihenschaltung")
        ra = rahmen_(-6.2, -1.3, -1, 1.3); bt = [quelle(-3.6, 1.3), lampe(-4.9, -1.3, True, name="$L_1$", wo=DOWN), lampe(-2.3, -1.3, True, name="$L_2$", wo=DOWN), geraet(-6.2, 0, "A", STROM)]; zz = [ph("$U = 9 V$", 34).move_to(pt(-3.6, .6)), ph("$U_1 = 5 V$", 34).move_to(pt(-4.7, -.6)), ph("$U_2 = 4 V$", 34).move_to(pt(-2.3, -.6))]; w = pz("nur ein Weg", "$I$ ist überall gleich.", "$U = U_1 + U_2$", "$9 V = 5 V + 4 V$", x=.3, y=1.5, d=.95, g=42)
        self.sag("In der Reihenschaltung liegen die Lampen hintereinander. Es gibt nur einen Weg.", [ra, *bt], w[0])
        self.sag("Deshalb ist die Stromstärke überall gleich groß.", w[1])
        self.sag("Die Spannung teilt sich auf. Alle Teilspannungen zusammen ergeben die Spannung der Batterie.", zz, [w[2], w[3]])
        self.sag("Drehst du eine Lampe heraus, ist der Kreis offen. Beide gehen aus.")
        self.teil("Die Parallelschaltung")
        ra = rahmen_(-6.2, -1.6, -.5, 1.6); mi = Line(pt(-6.2, .2), pt(-.5, .2), color=DUNKEL, stroke_width=5); bt = [quelle(-4.3, 1.6), lampe(-4.3, .2, True, name="$L_1$", wo=DOWN), lampe(-4.3, -1.6, True, name="$L_2$", wo=DOWN), knoten((-6.2, .2), (-.5, .2))]; zz = [ph("$I = 500 mA$", 32).move_to(pt(-2.1, 2)), ph("$I_1 = 200 mA$", 32).move_to(pt(-2.1, .6)), ph("$I_2 = 300 mA$", 32).move_to(pt(-2.1, -1.2))]; w = pz("zwei Wege", "$U$ ist überall gleich.", "$I = I_1 + I_2$", "$500 = 200 + 300$", x=.7, y=1.5, d=.95, g=42)
        self.sag("In der Parallelschaltung hat jede Lampe ihren eigenen Weg. Die Punkte zeigen, wo sich die Leitung teilt.", [ra, mi, *bt], w[0])
        self.sag("Beide Lampen sind direkt mit der Batterie verbunden. An beiden liegt die gleiche Spannung.", w[1])
        self.sag("Hier teilt sich der Strom. Die beiden Teilströme ergeben zusammen den gesamten Strom.", zz, [w[2], w[3]])
        self.sag("Drehst du eine Lampe heraus, leuchtet die andere weiter. So ist es auch bei dir zu Hause.")
        self.teil("Der Vergleich")
        r = [["", "in Reihe", "parallel"], ["Stromstärke", "überall gleich", "teilt sich auf"], ["Spannung", "teilt sich auf", "überall gleich"], ["eine Lampe fehlt", "alle aus", "andere bleiben an"]]; G, Z = tabelle([["x"] * 3 for _ in r], (0, .4), (4.1, 3.8, 4.3), .95, 38); Z = [[ph(a or "Schaltung", 38, fett=i == 0).move_to(p) for a, p in zip(a_, b_)] for i, (a_, b_) in enumerate(zip(r, Z))]
        self.sag("Im Vergleich siehst du: Strom und Spannung tauschen die Rollen.", [G, *Z[0]], Z[1], Z[2])
        self.sag("Und nur parallel sind die Lampen voneinander unabhängig.", Z[3])
        self.heft("Lichterkette und Flurlampe", "(1)  Drei gleiche Lämpchen in Reihe an $12 V$.", "Berechne die Spannung an jedem Lämpchen.", "(2)  Zwei Lampen parallel: gesamt $0,9 A$, durch eine $0,35 A$.", "Berechne die Stromstärke in der anderen.")
        self.sag("Jetzt du: Halte das Video an und rechne in deinem Heft.")
        self.denkpause()
        L = pz("$12 : 3 = 4$,  also je $4 V$", x=-5.6, y=-1.6, g=38) + pz("$I_2 = 0,9 A - 0,35 A = 0,55 A$", x=-5.6, y=-2.5, g=38)
        self.sag("Die zwölf Volt teilen sich gleichmäßig auf. Jedes Lämpchen bekommt vier Volt.", L[0], unter="Die 12 Volt teilen sich gleichmäßig auf. Jedes Lämpchen bekommt 4 Volt.")
        self.sag("Null Komma neun minus null Komma drei fünf ist null Komma fünf fünf. Durch die andere Lampe fließen null Komma fünf fünf Ampere.", L[1], unter="0,9 minus 0,35 ist 0,55. Durch die andere Lampe fließen 0,55 Ampere.")
        k, m = self.kasten("Reihe und parallel", "in Reihe:  $I$ gleich,  $U = U_1 + U_2$", "parallel:  $U$ gleich,  $I = I_1 + I_2$", "Strommesser in Reihe, Spannungsmesser parallel")
        self.sag("Merke: In Reihe ist die Stromstärke gleich, parallel die Spannung.", k, m[0], m[1])
        self.sag("Den Strommesser baust du in Reihe ein, den Spannungsmesser parallel.", m[2], pause=.8)
