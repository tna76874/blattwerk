"""P9-2.1 Stromkreis und Schaltplan"""
from physik import *


class P9_2_1(Physik):
    nummer, titel = "P9-2.1", "Stromkreis und Schaltplan"
    kurz, code = "Geschlossen, gezeichnet, geprüft", "4TT3R"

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

        self.teil("Wann leuchtet die Lampe?")
        def kreis(x, zu, an): return VGroup(rahmen_(x - 1.7, -1, x + 1.7, 1.3), quelle(x, 1.3), lampe(x, -1, an), schalter(x + 1.7, .15, zu).rotate(-90 * DEGREES, about_point=pt(x + 1.7, .15)))
        A, B = kreis(-4.2, False, False), kreis(.6, True, True); nn = [ph(t, 36, fett=True).move_to(pt(x, 2.2)) for t, x in (("offen", -4.2), ("geschlossen", .6))]; w = pz("Nur im geschlossenen", "Kreis fließt Strom.", x=3, y=.8, d=.85, g=36)
        self.sag("Eine Batterie, eine Lampe, ein Schalter. Der Schalter ist offen, die Lampe bleibt dunkel.", [A, nn[0]])
        self.sag("Du schließt den Schalter. Jetzt leuchtet sie.", [B, nn[1]])
        self.sag("Strom fließt nur, wenn der Kreis ohne Lücke geschlossen ist.", [w[0], w[1]])
        self.teil("Die Schaltzeichen")
        P_ = [(-5, 1.3), (-1.2, 1.3), (2.6, 1.3), (-5, -1), (-1.2, -1), (2.6, -1)]; zk = [Line(pt(x - 1.1, y), pt(x + 1.1, y), color=DUNKEL, stroke_width=5) for x, y in P_]; zs = [quelle(*P_[0]), lampe(*P_[1]), schalter(*P_[2]), widerstand(*P_[3]), geraet(*P_[4], "A"), led(*P_[5])]; zn = [ph(t, 34).move_to(pt(x, y - .8)) for t, (x, y) in zip(("Quelle (Batterie)", "Lampe", "Schalter, offen", "Widerstand", "Strommesser", "Leuchtdiode (LED)"), P_)]; Zg = [VGroup(a, b, c) for a, b, c in zip(zk, zs, zn)]
        self.sag("Damit alle denselben Plan verstehen, gibt es genormte Zeichen. Bei der Batterie ist der lange Strich der Pluspol.", Zg[0])
        self.sag("Die Lampe ist ein Kreis mit Kreuz. So sieht ein offener Schalter aus.", Zg[1], Zg[2])
        self.sag("Der Widerstand ist ein Rechteck, ein Messgerät ein Kreis mit Buchstabe.", Zg[3], Zg[4])
        self.sag("Die Leuchtdiode lässt den Strom nur in einer Richtung durch. Deshalb hat sie eine Spitze.", Zg[5])
        self.teil("Einen Schaltplan zeichnen")
        ra = rahmen_(-5.8, -1.5, -.8, 1.3); bt = [quelle(-3.3, 1.3), VGroup(schalter(-4.6, -1.5)), lampe(-2.2, -1.5)]; w = pz("1.  Rechteck für die Leitung", "2.  Bauteile auf die Leitung", "3.  rechte Winkel, keine Lücke", "4.  der Reihe nach prüfen", x=.3, y=1.5, d=1, g=36)
        self.sag("Zeichne zuerst mit dem Lineal ein Rechteck. Das ist die Leitung.", ra, w[0])
        self.sag("Dann setzt du die Bauteile hinein: Batterie, Schalter, Lampe.", bt, w[1])
        self.sag("Leitungen laufen gerade und mit rechten Winkeln. Nur der offene Schalter darf eine Lücke sein.", w[2])
        self.sag("Zum Schluss fährst du mit dem Finger einmal herum: von einem Pol durch alle Bauteile zum anderen.", w[3])
        self.teil("Vorsicht, Kurzschluss")
        ra = rahmen_(-5.8, -1.3, -1.8, 1.3); bt = [quelle(-3.8, 1.3), lampe(-3.8, -1.3)]; ks = Line(pt(-5.8, 0), pt(-1.8, 0), color=ROT, stroke_width=10); kn = knoten((-5.8, 0), (-1.8, 0)); w = pz("Der Strom nimmt den", "Weg ohne Widerstand.", "Die Lampe bleibt dunkel.", "Leitung und Batterie", "werden sehr heiß.", x=-.4, y=1.5, d=.9, g=38)
        self.sag("Hier verbindet ein zusätzliches Kabel die beiden Seiten direkt. Was passiert?", [ra, *bt], [ks, kn])
        self.sag("Fast der ganze Strom fließt durch das Kabel, denn dort hemmt ihn nichts. Die Lampe bleibt dunkel.", [w[0], w[1], w[2]])
        self.sag("Das ist ein Kurzschluss. Der Strom wird sehr groß, und alles wird heiß. Das kann brennen.", [w[3], w[4]])
        self.heft("Selbst geplant", "(1)  Zeichne den Schaltplan: Batterie, offener Schalter,", "zwei Lampen hintereinander.", "(2)  Entscheide: Leiter oder Nichtleiter?", "Kupferdraht, Glas, Löffel aus Stahl, Radiergummi")
        self.sag("Jetzt du: Halte das Video an und zeichne in dein Heft.")
        self.denkpause()
        ra = rahmen_(-5.4, -2.9, -1.4, -1.55); L = [VGroup(ra, quelle(-3.4, -1.55), schalter(-4.7, -2.9), lampe(-3.3, -2.9, r=.28), lampe(-2.2, -2.9, r=.28))] + pz("Leiter:  Kupfer, Stahl", "Nichtleiter:  Glas, Gummi", x=-.4, y=-1.8, d=.75, g=36)
        self.sag("Vergleiche deinen Plan. Alle Teile liegen auf einer Leitung ohne Abzweigung.", L[0])
        self.sag("Metalle leiten gut, also Kupfer und Stahl. Glas und Gummi leiten fast nicht.", L[1], L[2])
        k, m = self.kasten("Stromkreis", "Strom fließt nur im geschlossenen Kreis.", "Schaltplan:  genormte Zeichen, rechte Winkel", "Kurzschluss:  gefährlich")
        self.sag("Merke: Strom fließt nur im geschlossenen Kreis.", k, m[0], m[1])
        self.sag("Und verbinde nie die beiden Pole direkt.", m[2], pause=.8)
