"""P9-3.2 Wärme- und Magnetwirkung"""
from physik import *


class P9_3_2(Physik):
    nummer, titel = "P9-3.2", "Wärme- und Magnetwirkung"
    kurz, code = "Was Strom alles kann", "HNC79"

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

        def spule_(x, y, n, b=3, kern=False, h=1.3):
            G = VGroup(); d = b / n
            if kern: G.add(Rectangle(width=b + 1, height=.62, color=DUNKEL, stroke_width=4, fill_color=GRAU, fill_opacity=1).move_to(pt(x, y)))
            for i in range(n): a = x - b / 2 + i * d; G.add(Line(pt(a + d * .1, y - h / 2), pt(a + d * .6, y + h / 2), color="#a05f00", stroke_width=9))
            for i in range(n - 1): a = x - b / 2 + i * d; G.add(DashedLine(pt(a + d * .6, y + h / 2), pt(a + d * 1.1, y - h / 2), color="#a05f00", stroke_width=3, dash_length=.1))
            return G
        self.teil("Strom macht warm")
        ra = rahmen_(-6, -1.3, -1.6, 1.3); bt = [quelle(-3.8, 1.3)]; dn = VGroup(maske(-3.8, -1.3, 2, .3), VMobject(color=ROT, stroke_width=4).set_points_as_corners([pt(-4.8, -1.3)] + [pt(-4.7 + .2 * i, -1.3 + (.2 if i % 2 else -.2)) for i in range(10)] + [pt(-2.8, -1.3)])); gl = [Line(pt(x, -.95), pt(x, -.5), color=ROT, stroke_width=4) for x in (-4.4, -3.8, -3.2)]; w = pz("dicke Leitung:  bleibt kühl", "dünner Draht:  wird heiß", "Toaster, Föhn, Herd", "Schmelzsicherung", x=-.7, y=1.5, d=1, g=40)
        self.sag("Strom erwärmt jeden Leiter. Hier ist ein Stück ganz dünner Draht eingebaut.", [ra, *bt, dn])
        self.sag("Durch alle Teile fließt der gleiche Strom. Trotzdem glüht nur der dünne Draht, denn er hat den größeren Widerstand.", [*gl, w[0], w[1]])
        self.sag("Das nutzen Toaster, Föhn und Herd.", w[2])
        self.sag("Auch eine Schmelzsicherung: Wird der Strom zu groß, schmilzt ihr Draht und der Kreis ist offen.", w[3])
        self.teil("Strom macht ein Magnetfeld")
        def probe(x, g_, s): return VGroup(nadel((x, 0), g_, .75), Line(pt(x, -1.8), pt(x, 1.8), color="#a05f00", stroke_width=9), *([pfeil((x + 1.15, -.8), (x + 1.15, .8), ROT, 7, .28)] if s else []))
        A, B = probe(-5, 90, False), probe(-1.8, 30, True); nn = [ph(t, 34).move_to(pt(x, 2.2)) for t, x in (("ohne Strom", -5), ("mit Strom", -1.8))]; w = pz("Um jeden Strom ist", "ein Magnetfeld.", "Pfeil:  Elektronen", x=.9, y=1.2, d=.95, g=40)
        self.sag("Ein Draht liegt über einem Kompass. Die Nadel zeigt nach Norden.", [A, nn[0]])
        self.sag("Jetzt fließt Strom. Die Nadel dreht sich zur Seite!", [B, nn[1], w[2]])
        self.sag("Um jeden Strom entsteht also ein Magnetfeld. Das hat Hans Christian Ørsted achtzehnhundertzwanzig entdeckt.", [w[0], w[1]])
        self.teil("Der Elektromagnet")
        Sp = [spule_(-4.3, 1.5, 5), spule_(-4.3, -.2, 5, kern=True), spule_(-4.3, -1.9, 10, kern=True)]; w = pz("$5$ Windungen:  schwach", "mit Eisenkern:  viel stärker", "$10$ Windungen:  noch stärker", x=-1.2, y=1.5, d=1.7, g=40, bis=5.2); u = pz("auch mehr Strom macht ihn stärker", x=-1.2, y=-2.6, g=34)
        self.sag("Wickelst du den Draht zu einer Spule, wird das Feld stärker.", Sp[0], w[0])
        self.sag("Mit einem Kern aus Eisen ist es viel stärker. Das ist ein Elektromagnet.", Sp[1], w[1])
        self.sag("Mehr Windungen helfen auch.", Sp[2], w[2])
        self.sag("Und mehr Strom. Vertauschst du die Pole der Batterie, tauschen auch Nordpol und Südpol.", u[0])
        self.teil("An und aus")
        r = [["Gerät", "Wirkung", "Warum?"], ["Schrottkran", "Magnet", "lässt sich abschalten"], ["Türöffner", "Magnet", "zieht den Riegel zurück"], ["Wasserkocher", "Wärme", "Heizdraht im Boden"], ["Elektromotor", "Magnet", "Spule dreht sich"]]; G, Z = tabelle(r, (0, .4), (3.3, 2.6, 5.8), .85, 36)
        self.sag("Der große Vorteil: Ein Elektromagnet lässt sich abschalten. So lässt ein Kran den Schrott wieder fallen.", [G, *Z[0]], [*Z[1]])
        self.sag("Auch im Türöffner und im Elektromotor arbeitet die Magnetwirkung.", [*Z[2]], [*Z[4]])
        self.sag("Im Wasserkocher ist es die Wärmewirkung.", [*Z[3]])
        self.heft("Bau einen Elektromagneten", "(1)  Du hast Draht, einen Nagel und eine Batterie.", "Beschreibe, wie du einen Elektromagneten baust.", "(2)  Nenne zwei Wege, ihn stärker zu machen.")
        self.sag("Jetzt du: Halte das Video an und schreibe in dein Heft.")
        self.denkpause()
        L = pz("isolierten Draht um den Nagel wickeln,", "Enden kurz an die Batterie halten", x=-5.6, y=-1, d=.75, g=36) + pz("mehr Windungen,  größere Stromstärke", x=-5.6, y=-2.5, g=36)
        self.sag("Wickle isolierten Draht um den Nagel. Halte die Enden nur kurz an die Batterie, denn der Draht wird warm.", L[0], L[1])
        self.sag("Stärker wird er mit mehr Windungen oder mit mehr Strom.", L[2])
        k, m = self.kasten("Wirkungen des Stroms", "Wärmewirkung:  dünne Drähte werden heiß", "Magnetwirkung:  Feld um jeden Strom", "Elektromagnet:  Spule mit Eisenkern")
        self.sag("Merke: Strom erwärmt Leiter und erzeugt ein Magnetfeld.", k, m[0], m[1])
        self.sag("Spule und Eisenkern zusammen ergeben einen Elektromagneten.", m[2], pause=.8)
