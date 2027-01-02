"""P8-4.1 Kräfte erkennen und Trägheit"""
from physik import *


class P8_4_1(Physik):
    nummer, titel = "P8-4.1", "Kräfte erkennen und Trägheit"
    kurz, code = "Was Kräfte tun und was ohne sie passiert", "RRF4J"

    def inhalt(self):
        def wagen(x, y, b=1.5, farbe=BLAUHELL): return VGroup(Rectangle(width=b, height=.55, color=DUNKEL, stroke_width=4, fill_color=farbe, fill_opacity=1).move_to(pt(x, y + .45)), *[Circle(.17, color=DUNKEL, stroke_width=4, fill_color=WHITE, fill_opacity=1).move_to(pt(x + d * b * .3, y + .17)) for d in (-1, 1)])
        def mensch(x, y, h=1.3, farbe=DUNKEL, dreh=0): e = h / 1.3; return VGroup(Circle(.17 * e, color=farbe, stroke_width=5, fill_color=WHITE, fill_opacity=1).move_to(pt(x, y + 1.13 * e)), *[Line(pt(x + a * e, y + b * e), pt(x + c * e, y + d * e), color=farbe, stroke_width=6) for a, b, c, d in ((0, .96, 0, .42), (0, .8, -.24, .5), (0, .8, .24, .5), (0, .42, -.18, 0), (0, .42, .18, 0))]).rotate(dreh * DEGREES, about_point=pt(x, y))
        def boden(x0, x1, y): return Line(pt(x0, y), pt(x1, y), color=GRAU, stroke_width=5)
        def ball(x, y, r=.17, farbe=BLAU): return Circle(r, color=DUNKEL, stroke_width=3, fill_color=farbe, fill_opacity=1).move_to(pt(x, y))

        groessen(F=KRAFT)
        self.teil("Woran erkennst du Kräfte?")
        b1 = [ball(-5.4, 1.2, .3), pfeil((-5, 1.2), (-4, 1.2), KRAFT, 9, .3)]; b2 = VGroup(VMobject(color=DUNKEL, stroke_width=5).set_points_smoothly([pt(-6, -.5), pt(-5, .1), pt(-4.4, -.5)]), ball(-4.35, -.65, .25), pfeil((-5, .1), (-5, -.6), KRAFT, 9, .3)); b3 = VGroup(Ellipse(width=1.5, height=.6, color=DUNKEL, stroke_width=4, fill_color=GELB, fill_opacity=1).move_to(pt(-5, -2)), pfeil((-5, -1.05), (-5, -1.66), KRAFT, 9, .26)); w = pz("Sie machen schneller oder langsamer.", "Sie ändern die Richtung.", "Sie verformen.", x=-2.6, y=1.2, d=1.6, g=40)
        self.sag("Kräfte kannst du nicht sehen. Du erkennst sie nur an dem, was sie bewirken.")
        self.sag("Ein Schuss macht den Ball schneller. Der Torwart macht ihn langsamer.", b1, w[0])
        self.sag("Eine Kraft kann auch die Richtung ändern, zum Beispiel wenn der Ball nach unten gelenkt wird.", b2, w[1])
        self.sag("Und sie kann einen Körper verformen, zum Beispiel Knete.", b3, w[2])
        self.teil("Eine Kraft zeichnen")
        kl = Rectangle(width=1.8, height=1.2, color=DUNKEL, stroke_width=5, fill_color=BLAUHELL, fill_opacity=1).move_to(pt(-4.9, .3)); q = Dot(pt(-4, .3), .1, color=DUNKEL); vp = pfeil((-4, .3), (-1, .3), KRAFT, 10, .34); ms = masse((-4, -.35), (-1, -.35), "3 Kästchen", DOWN, GRAU, 30, .1); nf = ph("$F = 3 N$", 40).move_to(pt(-2.5, .85)); w = pz("Anfang:  Angriffspunkt", "Spitze:  Richtung", "Länge:  Betrag", "Einheit:  Newton (N)", "hier:  ein Kästchen für $1 N$", x=.5, y=1.7, d=.8, g=36)
        self.sag("Eine Kraft zeichnest du als Pfeil. Er beginnt dort, wo sie angreift.", [kl, q, vp, w[0]])
        self.sag("Die Spitze zeigt die Richtung, die Länge den Betrag.", [w[1], w[2]])
        self.sag("Gemessen wird in Newton. Steht ein Kästchen für ein Newton, ist der Pfeil für drei Newton drei Kästchen lang.", [w[3], w[4], nf, ms], unter="Gemessen wird in Newton. Steht ein Kästchen für 1 Newton, ist der Pfeil für 3 Newton 3 Kästchen lang.")
        self.teil("Das Trägheitsprinzip")
        Y = (1.3, -.6); el = [VGroup(boden(-6.2, .4, y - .2), *[Rectangle(width=.55, height=.3, color=DUNKEL, stroke_width=4, fill_color=GELB, fill_opacity=1).move_to(pt(x, y)) for x in xs]) for y, xs in zip(Y, ([-5.7, -4.6, -3.65, -2.85, -2.2, -1.6], [-5.7, -4.4, -3.1, -1.8, -.5]))]; nn = [links(ph(t, 32, GRAU), -6.1, y + .65) for t, y in zip(("Puck auf Asphalt", "Puck auf glattem Eis"), Y)]; w = pz("Reibung bremst.", "Fast keine Kraft:", "Er gleitet weiter.", x=1.2, y=1.3, d=1, g=38); w[1].shift(DOWN * .55); w[2].shift(DOWN * .35); u = pz("Ohne Kraft:  Ruhe oder gleichförmig geradeaus", x=-5.6, y=-2.2, g=40, fett=True)
        self.sag("Ein Puck rutscht über Asphalt. Nach kurzer Zeit liegt er still. Aber nicht von selbst: Die Reibung bremst ihn.", [el[0], nn[0], w[0]])
        self.sag("Auf glattem Eis ist fast keine Reibung. Dort gleitet er einfach weiter.", [el[1], nn[1], w[1], w[2]])
        self.sag("Das ist das Trägheitsprinzip: Ohne Kraft bleibt ein Körper in Ruhe, oder er bewegt sich gleichförmig geradeaus weiter.", u[0])
        self.teil("Im Bus")
        def bus(x, d): return VGroup(Rectangle(width=4.2, height=2.3, color=DUNKEL, stroke_width=5, fill_color=BLAUHELL, fill_opacity=1).move_to(pt(x, .5)), *[Circle(.3, color=DUNKEL, stroke_width=5, fill_color=WHITE, fill_opacity=1).move_to(pt(x + a, -.75)) for a in (-1.2, 1.2)], mensch(x, -.5, 1.5, DUNKEL, d))
        B = [bus(-4.2, 18), bus(1.1, -18)]; gl = [boden(-6.5, -1.9, -1.06), boden(-1.2, 3.4, -1.06)]; nn = [ph(t, 36, fett=True).move_to(pt(x, 2.2)) for t, x in (("Bus fährt an", -4.2), ("Bus bremst", 1.1))]; w = [ph(t, 34).move_to(pt(x, -1.7)) for t, x in (("Du kippst nach hinten.", -4.2), ("Du kippst nach vorn.", 1.1))]; ri = [pfeil((-5, 1.9), (-3.4, 1.9), ROT, 6, .24), ph("Fahrtrichtung", 28, GRAU).move_to(pt(5.2, .9)), pfeil((4.4, .5), (6, .5), GRAU, 6, .24)]
        self.sag("Das spürst du im Bus. Er fährt nach rechts los.", [B[0], gl[0], nn[0], ri[1], ri[2]])
        self.sag("Deine Füße fahren mit. Dein Oberkörper ist träge und bleibt zurück. Du kippst nach hinten.", w[0])
        self.sag("Beim Bremsen ist es umgekehrt.", [B[1], gl[1], nn[1]])
        self.sag("Die Füße werden langsamer, der Oberkörper bewegt sich weiter. Du kippst nach vorn. Deshalb gibt es im Auto den Sicherheitsgurt.", w[1])
        self.heft("Träge Sachen", "(1)  Gib die Wirkung der Kraft an: Bogen spannen,", "Ball prallt an die Wand, Fahrrad bremst.", "(2)  Ein Buch liegt auf dem Autodach. Das Auto fährt los.", "Erkläre, warum das Buch hinten herunterfällt.")
        self.sag("Jetzt du: Halte das Video an und schreibe in dein Heft.")
        self.denkpause()
        L = pz("verformt,  Richtung geändert,  langsamer", x=-5.6, y=-1.7, g=36) + pz("Das Buch ist träge und bleibt zurück.", x=-5.6, y=-2.6, g=36)
        self.sag("Der Bogen wird verformt. Der Ball ändert seine Richtung. Das Fahrrad wird langsamer.", L[0])
        self.sag("Das Auto fährt unter dem Buch weg. Das Buch ist träge und bleibt fast an seinem Ort.", L[1])
        k, m = self.kasten("Kraft und Trägheit", "Kräfte ändern die Bewegung oder verformen.", "Kraftpfeil:  Angriffspunkt, Richtung, Betrag", "Ohne Kraft ändert sich die Bewegung nicht.")
        self.sag("Merke: Eine Kraft ändert die Bewegung oder die Form eines Körpers.", k, m[0], m[1])
        self.sag("Wirkt keine Kraft, bleibt die Bewegung, wie sie ist.", m[2], pause=.8)
