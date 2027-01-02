"""P8-3.1 Bewegungen beschreiben"""
from physik import *


class P8_3_1(Physik):
    nummer, titel = "P8-3.1", "Bewegungen beschreiben"
    kurz, code = "Bahn, Richtung und Geschwindigkeit", "DX73K"

    def inhalt(self):
        def wagen(x, y, b=1.5, farbe=BLAUHELL): return VGroup(Rectangle(width=b, height=.55, color=DUNKEL, stroke_width=4, fill_color=farbe, fill_opacity=1).move_to(pt(x, y + .45)), *[Circle(.17, color=DUNKEL, stroke_width=4, fill_color=WHITE, fill_opacity=1).move_to(pt(x + d * b * .3, y + .17)) for d in (-1, 1)])
        def mensch(x, y, h=1.3, farbe=DUNKEL, dreh=0): e = h / 1.3; return VGroup(Circle(.17 * e, color=farbe, stroke_width=5, fill_color=WHITE, fill_opacity=1).move_to(pt(x, y + 1.13 * e)), *[Line(pt(x + a * e, y + b * e), pt(x + c * e, y + d * e), color=farbe, stroke_width=6) for a, b, c, d in ((0, .96, 0, .42), (0, .8, -.24, .5), (0, .8, .24, .5), (0, .42, -.18, 0), (0, .42, .18, 0))]).rotate(dreh * DEGREES, about_point=pt(x, y))
        def boden(x0, x1, y): return Line(pt(x0, y), pt(x1, y), color=GRAU, stroke_width=5)
        def ball(x, y, r=.17, farbe=BLAU): return Circle(r, color=DUNKEL, stroke_width=3, fill_color=farbe, fill_opacity=1).move_to(pt(x, y))

        self.teil("Bahn und Richtung")
        ba = [Line(pt(-4.6, 1.3), pt(-4.6, -.9), color=DUNKEL, stroke_width=6), Circle(1, color=DUNKEL, stroke_width=6).move_to(pt(0, .2)), VMobject(color=DUNKEL, stroke_width=6).set_points_smoothly([pt(3.1, -.5), pt(3.9, .7), pt(4.7, -.3), pt(5.5, .6), pt(6.1, .1)])]; pf = [pfeil((-4.2, .9), (-4.2, -.5), ROT, 7, .3), CurvedArrow(pt(-.75, .2), pt(0, .95), angle=-PI / 2, color=ROT, stroke_width=7, tip_length=.3), pfeil((6.1, .1), (6.5, -.55), ROT, 7, .3)]; nn = [ph(t, 36).move_to(pt(x, 1.9)) for t, x in (("geradlinig", -4.6), ("Kreis", 0), ("krumm", 4.6))]; bs = [ph(t, 32, GRAU).move_to(pt(x, -1.5)) for t, x in (("Stein fällt", -4.6), ("Karussell", 0), ("Fliege im Zimmer", 4.6))]
        self.sag("Wie beschreibst du eine Bewegung? Zuerst fragst du nach der Bahn. Das ist der Weg, den ein Körper nimmt.")
        self.sag("Ein fallender Stein bewegt sich geradlinig.", [ba[0], nn[0], bs[0]])
        self.sag("Beim Karussell ist die Bahn ein Kreis. Und eine Fliege fliegt auf einer krummen Bahn.", [ba[1], nn[1], bs[1]], [ba[2], nn[2], bs[2]])
        self.sag("Dazu gehört immer die Richtung. Du zeigst sie mit einem Pfeil.", pf)
        self.teil("Gleichförmig oder beschleunigt?")
        Y = (1.5, .2, -1.1); X = ([-5.8 + 1.1 * i for i in range(6)], [-5.8, -5.5, -4.9, -4, -2.8, -1.3], [-5.8, -4.3, -3.1, -2.2, -1.6, -1.3]); R = [VGroup(boden(-6.3, .2, y - .2), *[ball(x, y) for x in xs]) for y, xs in zip(Y, X)]; w = pz("gleiche Abstände:  gleichförmig", "Abstände wachsen:  schneller", "Abstände schrumpfen:  langsamer", x=.7, y=1.5, d=1.3, g=34); ri = [pfeil((-3.2, 2.35), (-1.8, 2.35), GRAU, 5), ph("Bewegungsrichtung", 28, GRAU).move_to(pt(-4.9, 2.35))]; u = pz("beides heißt in der Physik:  beschleunigt", x=-5.6, y=-2.3, g=38, fett=True)
        self.sag("Eine Kamera macht jede Sekunde ein Bild von einer Kugel. Alle Bilder liegen hier übereinander.", [R[0], *ri])
        self.sag("Die Abstände sind gleich. Die Kugel legt in gleichen Zeiten gleiche Strecken zurück. Das heißt gleichförmig.", w[0])
        self.sag("Hier werden die Abstände größer. Die Kugel wird schneller.", [R[1], w[1]])
        self.sag("Und hier wird sie langsamer.", [R[2], w[2]])
        self.sag("Immer wenn sich die Geschwindigkeit ändert, nennt man die Bewegung beschleunigt. Auch beim Bremsen.", u[0])
        self.teil("Bewegt oder in Ruhe?")
        zg = VGroup(Rectangle(width=5, height=2, color=DUNKEL, stroke_width=5, fill_color=BLAUHELL, fill_opacity=1).move_to(pt(-3.7, .4)), *[Circle(.25, color=DUNKEL, stroke_width=5, fill_color=WHITE, fill_opacity=1).move_to(pt(x, -.85)) for x in (-5.4, -4.6, -2.8, -2)]); gl = boden(-6.5, .9, -1.1); fa = mensch(-3.7, -.45); st = mensch(.3, -1.1); fp = pfeil((-1.1, .9), (.1, .9), ROT, 7, .28); nm = [ph("Ada", 32).move_to(pt(-4.5, .9)), ph("Ben", 32).move_to(pt(.3, .55))]
        w = pz("zum Zug:  Ada ruht", "zum Bahnsteig:", "Ada bewegt sich", "Bezugspunkt angeben!", x=1.5, y=1.5, d=.95, g=36)
        self.sag("Ada steht im fahrenden Zug. Ben wartet am Bahnsteig. Bewegt sich Ada?", [zg, gl, fa, fp, nm[0]], [st, nm[1]])
        self.sag("Verglichen mit dem Zug ist sie in Ruhe.", w[0])
        self.sag("Verglichen mit dem Bahnsteig bewegt sie sich.", [w[1], w[2]])
        self.sag("Beides stimmt. Deshalb gibst du immer an, womit du vergleichst. Das ist der Bezugspunkt.", w[3])
        self.teil("Geschwindigkeit als Pfeil")
        ps = [(1.3, 1.1, "Fußgängerin"), (-.1, 2.6, "Radfahrer"), (-1.5, 5.6, "Moped")]; na = [links(ph(n, 36), -6, y) for y, _, n in ps]; pv = [pfeil((-2.9, y), (-2.9 + l, y), ROT, 9, .3) for y, l, _ in ps]; w = pz("lang:  schnell", "kurz:  langsam", x=3.3, y=1.3, d=.95, g=36)
        self.sag("Auch die Geschwindigkeit kannst du zeichnen. Der Pfeil zeigt in die Bewegungsrichtung.", [na[0], pv[0]])
        self.sag("Je länger der Pfeil, desto schneller ist der Körper.", [na[1], pv[1]], [na[2], pv[2]], [w[0], w[1]])
        self.heft("Bewegungen im Alltag", "(1)  Gib die Bahn an: Riesenrad, Aufzug, Hund im Park.", "(2)  Entscheide: gleichförmig oder beschleunigt?", "Skilift in voller Fahrt, startendes Flugzeug, bremsender Bus")
        self.sag("Jetzt du: Halte das Video an und schreibe in dein Heft.")
        self.denkpause()
        L = pz("Kreis,  geradlinig,  krumm", x=-5.6, y=-1.3, g=38) + pz("Skilift gleichförmig, Flugzeug und Bus beschleunigt", x=-5.6, y=-2.3, g=36, bis=5)
        self.sag("Das Riesenrad dreht sich im Kreis, der Aufzug fährt geradlinig, der Hund läuft krumm.", L[0])
        self.sag("Der Skilift fährt gleichförmig. Flugzeug und Bus ändern ihre Geschwindigkeit, also beschleunigt.", L[1])
        k, m = self.kasten("Bewegungen", "Beschreibe Bahn, Richtung und Geschwindigkeit.", "gleichförmig:  gleiche Zeiten, gleiche Strecken", "beschleunigt:  Die Geschwindigkeit ändert sich.")
        self.sag("Merke: Zu einer Bewegung gehören Bahn, Richtung und Geschwindigkeit.", k, m[0])
        self.sag("Gleichförmig heißt: in gleichen Zeiten gleiche Strecken. Sonst ist sie beschleunigt.", m[1], m[2], pause=.8)
