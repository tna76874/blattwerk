"""P8-1.2 Magnetfeld und Kompass"""
from physik import *


class P8_1_2(Physik):
    nummer, titel = "P8-1.2", "Magnetfeld und Kompass"
    kurz, code = "Feldlinien zeichnen und nutzen", "HR7DW"

    def inhalt(self):
        self.teil("Feldlinien")
        mg = magnet((-2.8, 0), 2.2, .7); pole = [(-1.9, 0, 1), (-3.7, 0, -1)]; ra = (-6.6, -2.7, .9, 2.6); fl = VGroup(*feldlinien(pole, [30, 62, 95, 130, -30, -62, -95, -130], rand=ra), *feldlinien(pole, [150, 118, -150, -118], rand=ra, von=1)); w = pz("Außen laufen sie vom", "Nordpol zum Südpol.", "dicht:  starkes Feld", "Sie kreuzen sich nie.", x=1.4, y=1.5, d=.95, g=36)
        self.sag("Im Raum um einen Magneten wirkt sein Magnetfeld. Sehen kannst du es nicht, aber zeichnen.", mg)
        self.sag("Dafür gibt es Feldlinien. Außen laufen sie vom Nordpol zum Südpol.", [Create(fl), FadeIn(w[0]), FadeIn(w[1])])
        self.sag("Wo die Linien dicht liegen, ist das Feld stark. Das ist an den Polen.", w[2])
        self.sag("Feldlinien kreuzen sich nie. Sonst müsste eine Kompassnadel dort in zwei Richtungen zeigen.", w[3])
        self.teil("Kompassnadeln im Feld")
        mg = magnet((-2.8, 0), 2.4, .8); nd = [nadel(p, g_, .45) for p, g_ in (((-.4, 0), 0), ((-5.2, 0), 0), ((-2.8, 1.6), 180), ((-2.8, -1.6), 180))]; w = pz("Spitze der Nadel: ihr Nordpol", "Sie zeigt entlang der", "Feldlinie.", "rechts:  weg vom Nordpol", "links:  hin zum Südpol", x=.9, y=1.7, d=.9, g=34)
        self.sag("Eine Kompassnadel ist selbst ein kleiner Magnet. Ihre Spitze ist der Nordpol.", [mg, w[0]])
        self.sag("Sie stellt sich entlang der Feldlinie. Rechts zeigt sie vom Nordpol weg, links zum Südpol hin.", [nd[0], nd[1]], [w[1], w[2], w[3], w[4]])
        self.sag("Über und unter dem Magneten zeigt sie genau andersherum, denn dort laufen die Linien zurück zum Südpol.", [nd[2], nd[3]])
        self.teil("Die Erde ist ein Magnet")
        M = pt(-3.6, 0); er = Circle(1.75, color=DUNKEL, stroke_width=5, fill_color="#cfe2fb", fill_opacity=1).move_to(M); mg = magnet((-3.6, 0), .6, 2, "unten", 30); nn = [ph(t, 32).move_to(pt(-3.6, y)) for t, y in (("Norden", 2.15), ("Süden", -2.15))]; nd = [nadel((-1.2, 0), 90, .42), nadel((-6, 0), 90, .42)]; w = pz("Die Nadelspitze zeigt", "nach Norden.", "Ein Nordpol wird von", "einem Südpol angezogen:", "Im Norden liegt ein", "magnetischer Südpol.", x=.4, y=1.9, d=.8, g=36)
        self.sag("Auch die Erde hat ein Magnetfeld. Es ähnelt dem Feld eines riesigen Stabmagneten.", [er, *nn])
        self.sag("Die Spitze der Kompassnadel zeigt nach Norden.", [*nd, w[0], w[1]])
        self.sag("Die Spitze ist ein Nordpol, und der wird von einem Südpol angezogen.", [w[2], w[3]])
        self.sag("Im Norden der Erde liegt also ein magnetischer Südpol. Das überrascht viele.", [mg, w[4], w[5]])
        self.teil("Der Hufeisenmagnet")
        hf = VGroup(Rectangle(width=3, height=.8, color=DUNKEL, stroke_width=4, fill_color=DUNKEL, fill_opacity=1).move_to(pt(-3, 1.3)), Rectangle(width=3, height=.8, color=DUNKEL, stroke_width=4, fill_color=WHITE, fill_opacity=1).move_to(pt(-3, -1.3)), Rectangle(width=.8, height=3.4, color=DUNKEL, stroke_width=4, fill_color=GRAU, fill_opacity=1).move_to(pt(-4.9, 0)), text("N", 40, WHITE, True).move_to(pt(-2, 1.3)), text("S", 40, DUNKEL, True).move_to(pt(-2, -1.3))); li = [pfeil((x, .88), (x, -.86), FELD, 5, .22) for x in (-4, -3.5, -3, -2.5, -2)]; w = pz("Zwischen den Schenkeln:", "parallel und gleich dicht", "überall gleich stark", x=-.2, y=.9, d=.95, g=38)
        self.sag("Beim Hufeisenmagneten liegen die Pole einander gegenüber.", hf)
        self.sag("Zwischen den Schenkeln laufen die Feldlinien fast parallel vom Nordpol zum Südpol.", [*li, w[0], w[1]])
        self.sag("Sie sind gleich dicht. Das Feld ist dort überall gleich stark.", w[2])
        self.heft("Mit dem Kompass unterwegs", "(1)  Erkläre, wie du mit dem Kompass Osten findest.", "(2)  Neben einem Kühlschrank zeigt die Nadel", "nicht nach Norden. Erkläre das.")
        self.sag("Jetzt du: Halte das Video an und schreibe in dein Heft.")
        self.denkpause()
        L = pz("Blick nach Norden:  Osten ist rechts.", x=-5.6, y=-1.1) + pz("Eisen und Magnete im Kühlschrank ändern das Feld.", x=-5.6, y=-2, g=36)
        self.sag("Halte den Kompass waagerecht. Schaust du nach Norden, dann ist Osten rechts von dir.", L[0])
        self.sag("Im Kühlschrank stecken Eisen und Magnete. Die Nadel folgt dem gesamten Feld an ihrem Ort.", L[1])
        k, m = self.kasten("Das Magnetfeld", "Feldlinien laufen außen vom Nordpol zum Südpol.", "Je dichter die Linien, desto stärker das Feld", "Kompassnadeln richten sich entlang der Linien aus.")
        self.sag("Merke: Außen laufen die Feldlinien vom Nordpol zum Südpol.", k, m[0], m[1])
        self.sag("Eine Kompassnadel stellt sich immer entlang dieser Linien.", m[2], pause=.8)
