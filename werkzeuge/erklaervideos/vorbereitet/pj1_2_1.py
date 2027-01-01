"""PJ1-2.1 Struktur magnetischer Felder"""
from physik import *


class PJ1_2_1(Physik):
    nummer, titel = "PJ1-2.1", "Struktur magnetischer Felder"
    kurz, code = "Feldlinien lesen und zeichnen", "HX97R"

    def inhalt(self):
        groessen(B=FELD, I=STROM)
        self.teil("Ein Magnet wirkt auf Abstand")
        mg = magnet((-3.3, 0), 2.2, .7); pole = [(-2.4, 0, 1), (-4.2, 0, -1)]
        n = [nadel(p, richtung(ORIGIN, pt(*polfeld(pole, np.array(p))))) for p in ((-3.3, 1.7), (-1.2, .9), (-5.4, .9), (-3.3, -1.7), (-1.2, -.9), (-5.4, -.9))]
        w = pz("Magnete wirken auch ohne Berührung.", "Kompassnadeln drehen sich.", "Im Raum ist ein Magnetfeld.", x=.1, y=1.3, d=1)
        self.sag("Ein Magnet lenkt eine Kompassnadel ab, ohne sie zu berühren.", [mg, w[0]], [n[0], n[1], w[1]])
        self.sag("An jeder Stelle zeigt die Nadel in eine bestimmte Richtung. Den Raum um den Magneten durchsetzt ein Magnetfeld.", [*n[2:]], w[2])
        self.teil("Das Modell: Feldlinien")
        mg = magnet((-3.3, 0), 2.2, .7); ra = (-6.9, -2.9, .1, 2.9); fl = VGroup(*feldlinien(pole, [30, 62, 95, 130, -30, -62, -95, -130], rand=ra), *feldlinien(pole, [150, 118, -150, -118], rand=ra, von=1)); nd = nadel((-3.3, 1.45), 180, .34)
        w = pz("außen von N nach S, geschlossen", "Pfeil: Richtung des Nordpols", "Feldlinien schneiden sich nie.", "dicht: starkes Feld", x=.5, y=1.6, d=1, g=36)
        self.sag("Feldlinien beschreiben dieses Feld. Außerhalb des Magneten verlaufen sie vom Nordpol zum Südpol, innen zurück. Sie sind geschlossen.", mg, [Create(q[0]) for q in fl], [*[q[1] for q in fl], w[0]])
        self.sag("Der Pfeil gibt an, wohin der Nordpol einer Kompassnadel zeigt.", [nd, w[1]])
        self.sag("Feldlinien schneiden sich nie. Denn an jeder Stelle hat das Feld nur eine Richtung.", w[2])
        self.sag("Wo sie dicht liegen, ist das Feld stark. Beim Stabmagneten ist das an den Polen.", w[3])
        self.sag("Feldlinien sind ein Modell. Es gibt sie nicht wirklich, auch zwischen den Linien ist ein Feld.")
        self.teil("Auch Strom erzeugt ein Magnetfeld")
        dr = kreuz((-3.6, 0), False, STROM, .26, 5); kr = VGroup(*[VGroup(c := Circle(r, color=FELD, stroke_width=4).move_to(pt(-3.6, 0)), spitze(c, .12), spitze(c, .62)) for r in (.7, 1.25, 2.05)])
        w = pz("Draht von vorn: $I$ kommt auf Sie zu.", "Feldlinien: Kreise um den Draht", "Rechte-Faust-Regel:", "Daumen: Stromrichtung $I$", "Finger: Richtung von $B$", x=-.6, y=1.9, d=.95)
        self.sag("Um einen geraden Draht mit Strom liegen die Feldlinien als Kreise. Hier kommt der Strom aus dem Bild heraus auf Sie zu.", [dr, w[0]], [*[Create(q[0]) for q in kr], w[1]])
        self.sag("Die Richtung liefert die rechte Faust. Der Daumen zeigt in die technische Stromrichtung, die Finger zeigen die Richtung des Felds.", [w[2], w[3]], [*[q[1:] for q in kr], w[4]])
        self.sag("Nach außen werden die Abstände der Kreise größer, denn das Feld wird schwächer.")
        self.teil("Viele Windungen: die Spule")
        sp = spule((-3.5, 0), 4.2, 1.5, 7); inn = VGroup(*[pfeil((-5.4, y), (-1.6, y), FELD, 5, .2) for y in (-.38, 0, .38)])
        bo = VGroup(*[VGroup(c := VMobject(color=FELD, stroke_width=4).set_points_smoothly([pt(-3.5 + s * 2.1 * np.cos(t) * (1 + .12 * np.sin(t)), v * (.38 + 1.8 * np.sin(t))) for t in np.linspace(0, PI, 40)]), spitze(c, .5)) for v in (1, -1) for s in (1,)])
        pn = [text("N", 40, DUNKEL, True).move_to(pt(-.75, 0)), text("S", 40, DUNKEL, True).move_to(pt(-6.3, 0))]
        w = pz("$I$: oben heraus, unten hinein", "innen: parallele Feldlinien,", "gleicher Abstand:  homogen", "außen: wie ein Stabmagnet", x=.3, y=1.5, d=.95)
        self.sag("Wickelt man den Draht zu einer Spule, überlagern sich die Felder der Windungen. Das Bild zeigt die Spule im Längsschnitt.", [sp, w[0]])
        self.sag("Im Inneren liegen die Feldlinien parallel und im gleichen Abstand. Das Feld ist dort überall gleich stark und gleich gerichtet. Das heißt homogen.", [inn, w[1]], w[2])
        self.sag("Außen sieht es aus wie bei einem Stabmagneten. Umfassen Sie die Spule mit der rechten Hand in Stromrichtung: Dann zeigt der Daumen zum Nordpol.", [bo, w[3]], pn)
        self.teil("Die Erde als Magnet")
        M = pt(-3.5, 0); er = Circle(1.35, color=DUNKEL, stroke_width=5, fill_color=PETROLHELL, fill_opacity=1).move_to(M); mg = magnet((-3.5, 0), .5, 1.5, "unten", 26)
        ra = (-6.9, -2.9, -.2, 2.9); q = [(-3.5, -.55, 1), (-3.5, .55, -1)]; fl = VGroup(*feldlinien(q, [-35, -5, -62, 215, 185, 242], rand=ra), *feldlinien(q, [62, 118], rand=ra, von=1)); [q.set_z_index(-1) for q in fl]
        w = pz("geographischer Nordpol:", "dort liegt ein magnetischer Südpol.", "Bei uns zeigen die Feldlinien", "schräg nach unten.", x=.2, y=1.5, d=.9)
        self.sag("Auch die Erde hat ein Magnetfeld, ungefähr wie ein Stabmagnet.", [er, mg], [Create(q[0]) for q in fl])
        self.sag("Der Nordpol der Kompassnadel zeigt nach Norden. Also muss dort ein magnetischer Südpol liegen, denn ungleiche Pole ziehen sich an.", [*[q[1] for q in fl], w[0]], w[1])
        self.sag("In Deutschland verlaufen die Feldlinien schräg in den Boden hinein. Eine frei drehbare Nadel kippt deshalb nach unten.", w[2], w[3])
        self.heft("In einem geraden Draht fließt der Strom", "von Ihnen weg in die Zeichenebene hinein.", "(1)  Skizzieren Sie drei Feldlinien mit Richtung.", "(2)  Geben Sie an, wohin eine Nadel rechts vom Draht zeigt.")
        self.sag("Jetzt Sie: Skizzieren Sie das Feld. Halten Sie das Video dafür an.")
        self.denkpause()
        Z = pt(3.6, -1.9); dr = kreuz(Z, True, STROM, .22, 5); kr = VGroup(*[VGroup(c := Circle(r, color=FELD, stroke_width=4).move_to(Z).flip(UP), spitze(c, .1), spitze(c, .6)) for r in (.45, .85, 1.45)]); nd = nadel((4.45, -1.9), -90, .3)
        L = pgut("Kreise im Uhrzeigersinn", "Nadel zeigt nach unten", y=-1.3, d=1.1)
        self.sag("Der Daumen der rechten Hand zeigt in das Bild hinein. Die Finger laufen dann im Uhrzeigersinn.", [dr, kr], L[0])
        self.sag("Rechts vom Draht zeigt das Feld nach unten, also auch der Nordpol der Nadel.", [nd, L[1]])
        k, m = self.kasten("Magnetische Felder", "außen von N nach S, immer geschlossen", "dichte Linien: starkes Feld,  parallele: homogen", "Strom erzeugt ein Magnetfeld: rechte Faust")
        self.sag("Merke: Feldlinien zeigen Richtung und Stärke eines Magnetfelds.", k, m[0], m[1])
        self.sag("Die rechte Faust liefert die Richtung bei Draht und Spule.", m[2], pause=.8)
