"""P9-2.2 Strom, Spannung und Widerstand"""
from physik import *


class P9_2_2(Physik):
    nummer, titel = "P9-2.2", "Strom, Spannung und Widerstand"
    kurz, code = "Das Wassermodell und seine Grenzen", "WA7N7"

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

        groessen(I=STROM, U=SPANNUNG, R=GRUEN)
        self.teil("Was fließt da?")
        ra = rahmen_(-6, -1.4, -1.2, 1.3); bt = [quelle(-3.6, 1.3), lampe(-3.6, -1.4, True)]; el = [ladung(p, "−", .2) for p in ((-5.2, 1.3), (-2, 1.3), (-1.2, .5), (-1.2, -.6), (-2.2, -1.4), (-5, -1.4), (-6, -.6), (-6, .5))]; pf = [pfeil((-.8, .6), (-.8, -.7), STROM, 7, .26), pfeil((-6.4, -.7), (-6.4, .6), STROM, 7, .26)]; w = pz("Elektronen,", "negativ geladen", "vom Minuspol", "zum Pluspol", "überall gleichzeitig", x=.9, y=1.5, d=.85, g=38)
        self.sag("Im Draht gibt es winzige, bewegliche Teilchen: die Elektronen. Sie sind negativ geladen.", [ra, *bt], [*el, w[0], w[1]])
        self.sag("Die Batterie treibt sie an. Außen laufen sie vom Minuspol zum Pluspol.", [*pf, w[2], w[3]])
        self.sag("Sie setzen sich überall gleichzeitig in Bewegung, wie die Glieder einer Kette. Deshalb leuchtet die Lampe sofort.", w[4])
        self.teil("Das Wassermodell")
        r = [["Wasserkreislauf", "Stromkreis"], ["Pumpe", "Batterie"], ["Rohr", "Leitung"], ["Wasser pro Sekunde", "Stromstärke $I$"], ["Druckunterschied", "Spannung $U$"], ["enge Stelle", "Widerstand $R$"]]; G, Z = tabelle([["x"] * 2 for _ in r], (0, .2), (5.2, 5), .78, 36); Z = [[ph(a, 36, fett=i == 0).move_to(p) for a, p in zip(a_, b_)] for i, (a_, b_) in enumerate(zip(r, Z))]
        self.sag("Elektronen siehst du nicht. Deshalb hilft ein Modell: ein Kreislauf mit Wasser.", [G, *Z[0]])
        self.sag("Die Pumpe entspricht der Batterie, das Rohr der Leitung.", Z[1], Z[2])
        self.sag("Die Stromstärke sagt, wie viel in jeder Sekunde vorbeifließt.", Z[3])
        self.sag("Die Spannung ist der Antrieb. Sie entspricht dem Druckunterschied.", Z[4])
        self.sag("Eine enge Stelle hemmt das Wasser. Im Stromkreis ist das der Widerstand.", Z[5])
        self.teil("Wie hängen sie zusammen?")
        A = pz("$I$:  Stromstärke in Ampere (A)", "$U$:  Spannung in Volt (V)", "$R$:  Widerstand in Ohm ($'Ω'$)", x=-5.6, y=1.9, d=.9, g=42); B = pz("größere Spannung $U$:  größere Stromstärke $I$", "größerer Widerstand $R$:  kleinere Stromstärke $I$", x=-5.6, y=-1.1, d=1, g=42, bis=5.6)
        self.sag("Jede Größe hat ihre Einheit: Ampere, Volt und Ohm.", A)
        self.sag("Erhöhst du die Spannung, fließt mehr Strom.", B[0])
        self.sag("Erhöhst du den Widerstand, fließt weniger Strom.", B[1])
        self.teil("Große und kleine Werte")
        r = [["Spannung", "Wert", "Stromstärke", "Wert"], ["Knopfzelle", "$3 V$", "Taschenlampe", "$0,3 A$"], ["Autobatterie", "$12 V$", "Föhn", "$8 A$"], ["Steckdose", "$230 V$", "E-Auto am Schnelllader", "$400 A$"]]; G, Z = tabelle([["x"] * 4 for _ in r], (0, 1), (2.9, 2.1, 5, 2), .8, 34); Z = [[ph(a, 34, fett=i == 0).move_to(p) for a, p in zip(a_, b_)] for i, (a_, b_) in enumerate(zip(r, Z))]; w = pz("$1 A = 1000 mA$,   $0,3 A = 300 mA$", "$1 kV = 1000 V$,   $20 kV = 20000 V$", x=-5.6, y=-1.4, d=.95, g=42)
        self.sag("Diese Werte solltest du einordnen können. Die Steckdose mit zweihundertdreißig Volt ist lebensgefährlich.", [G, *Z[0]], [Z[i][j] for i in (1, 2, 3) for j in (0, 1)], unter="Diese Werte solltest du einordnen können. Die Steckdose mit 230 Volt ist lebensgefährlich.")
        self.sag("Auch Stromstärken sind sehr verschieden.", [Z[i][j] for i in (1, 2, 3) for j in (2, 3)])
        self.sag("Kleine Ströme gibt man in Milliampere an. Null Komma drei Ampere sind dreihundert Milliampere.", w[0], unter="Kleine Ströme gibt man in Milliampere an. 0,3 Ampere sind 300 Milliampere.")
        self.sag("Große Spannungen gibt man in Kilovolt an.", w[1])
        self.teil("Grenzen des Modells")
        w = pz("Loch im Rohr:  Wasser läuft aus.", "Lücke im Draht:  Nichts läuft aus,", "der Strom hört überall auf.", "Elektronen werden nicht verbraucht.", "Die Lampe wandelt Energie um.", x=-5.6, y=1.8, d=.95, g=42)
        self.sag("Kein Modell stimmt in allem. Hat ein Rohr ein Loch, läuft Wasser heraus.", w[0])
        self.sag("Aus einem durchgeschnittenen Draht läuft nichts heraus. Der Strom hört einfach überall auf.", w[1], w[2])
        self.sag("Und noch etwas: Die Lampe verbraucht keine Elektronen. Es kommen genauso viele heraus, wie hineingehen. Umgewandelt wird Energie.", w[3], w[4])
        self.heft("Denke mit dem Modell", "(1)  Gib an, was sich ändert: Du nimmst statt einer", "zwei Batterien hintereinander.", "(2)  Gib $0,05 A$ in mA an und $110 kV$ in V.")
        self.sag("Jetzt du: Halte das Video an und schreibe in dein Heft.")
        self.denkpause()
        L = pz("Die Spannung steigt, also auch die Stromstärke.", x=-5.6, y=-1.2, g=38) + pz("$0,05 A = 50 mA$,   $110 kV = 110000 V$", x=-5.6, y=-2.2, g=38)
        self.sag("Zwei Batterien treiben stärker an. Die Spannung ist größer, also fließt mehr Strom. Die Lampe leuchtet heller.", L[0])
        self.sag("Null Komma null fünf Ampere sind fünfzig Milliampere, einhundertzehn Kilovolt sind einhundertzehntausend Volt.", L[1], unter="0,05 Ampere sind 50 Milliampere, 110 Kilovolt sind 110000 Volt.")
        k, m = self.kasten("Strom und Spannung", "$I$:  Wie viel fließt pro Sekunde?", "$U$:  Wie stark ist der Antrieb?", "$R$:  Wie stark wird gehemmt?")
        self.sag("Merke: Die Stromstärke sagt, wie viel fließt. Die Spannung sagt, wie stark der Antrieb ist.", k, m[0], m[1])
        self.sag("Und der Widerstand hemmt den Strom.", m[2], pause=.8)
