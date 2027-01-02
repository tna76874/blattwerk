"""P10-2.1 Induktion und Generator"""
from physik import *


class P10_2_1(Physik):
    nummer, titel = "P10-2.1", "Induktion und Generator"
    kurz, code = "Strom aus Bewegung", "3A97X"

    def inhalt(self):
        groessen(U=SPANNUNG, N=BLAU)
        def spu(x, y, n=6, b=2.2, h=1.5):
            d = b / n; G = VGroup()
            for i in range(n): G.add(Ellipse(width=.42, height=h, color="#a05f00", stroke_width=7).move_to(pt(x - b / 2 + (i + .5) * d, y)))
            return G
        def messer(x, y, a): return VGroup(Circle(.6, color=DUNKEL, stroke_width=5, fill_color=WHITE, fill_opacity=1).move_to(pt(x, y)), Line(pt(x, y - .12), pt(x + .6 * np.sin(a), y - .12 + .6 * np.cos(a)), color=SPANNUNG, stroke_width=7), text("V", 26, DUNKEL, True).move_to(pt(x, y - .36)))
        def aufbau(y, xm, a): return VGroup(magnet((xm, y), 1.5, .5, g=28), spu(-2.6, y), leitung((-3.5, y - .75), (-3.5, y - 1.1), (-1.2, y - 1.1), w=4).set_opacity(0), messer(-.4, y, a), leitung((-1.5, y + .2), (-.98, y + .2)), leitung((-1.5, y - .2), (-.97, y - .2)))
        self.teil("Ein Magnet und eine Spule")
        A = [aufbau(1.5, -5.2, .7), aufbau(-.3, -2.6, 0), aufbau(-2.1, -5.2, -.7)]; pf = [pfeil((-5.7, 2.05), (-4.5, 2.05), ROT, 7, .26), pfeil((-4.6, -1.55), (-5.8, -1.55), ROT, 7, .26)]; w = pz("hinein:  Spannung", x=.8, y=1.5, g=38) + pz("in Ruhe:  keine", x=.8, y=-.3, g=38) + pz("heraus:  andere Richtung", x=.8, y=-1.8, g=36)
        self.sag("Schiebst du einen Magneten in eine Spule, schlägt der Spannungsmesser aus. Ganz ohne Batterie!", [A[0], pf[0], w[0]])
        self.sag("Liegt der Magnet still, passiert nichts.", [A[1], w[1]])
        self.sag("Ziehst du ihn heraus, zeigt der Zeiger in die andere Richtung.", [A[2], pf[1], w[2]])
        self.teil("Was steckt dahinter?")
        w = pz("Das Magnetfeld in der Spule ändert sich:", "Es entsteht eine Spannung.", "Das heißt elektromagnetische Induktion.", x=-5.6, y=1.8, d=.9, g=44); e = pz("mehr Spannung durch", "schnellere Bewegung,", "stärkeren Magneten,", "mehr Windungen", x=-5.6, y=-.8, d=.7, g=40)
        self.sag("Entscheidend ist nicht der Magnet allein. Das Magnetfeld in der Spule muss sich ändern.", w[0])
        self.sag("Dann entsteht eine Spannung. Das heißt elektromagnetische Induktion.", w[1], w[2])
        self.sag("Mehr Spannung bekommst du mit schnellerer Bewegung, einem stärkeren Magneten oder mehr Windungen.", e[0], e[1], e[2], e[3])
        self.teil("Der Generator")
        def gen(x, a, t): return VGroup((magnet((x, .7), 1.9, .6, g=28) if a == "x" else magnet((x, .7), .6, 1.9, nord=a, g=28)), Circle(1.15, color=GRAU, stroke_width=3).move_to(pt(x, .7)), VGroup(*[Ellipse(width=1.3, height=.3, color="#a05f00", stroke_width=6).move_to(pt(x, 2.05 + .17 * i)) for i in range(3)]), ph(t, 34).move_to(pt(x, -.85)))
        Q = [gen(-4.6, "oben", "Nordpol oben"), gen(0, "x", "quer"), gen(4.6, "unten", "Südpol oben")]; w = pz("Feld ändert sich ständig:  dauernd Spannung", "Pole wechseln:  Wechselspannung", x=-5.6, y=-1.7, d=.8, g=40, bis=5.2)
        self.sag("Im Generator dreht sich ein Magnet vor einer Spule.", Q[0], Q[1], Q[2])
        self.sag("So ändert sich das Feld in der Spule ständig, und es entsteht dauernd Spannung.", w[0])
        self.sag("Mal kommt der Nordpol vorbei, mal der Südpol. Deshalb wechselt die Spannung ihre Richtung.", w[1])
        self.teil("Die Wechselspannung")
        D = Diagramm((0, 40, 10), (-2, 2, 1), ("$t$ in ms", "$U$"), (-5.8, -2), 6, 3.9, zahlen=(True, False)); ku = D.kurve(lambda t: 1.6 * np.sin(TAU * t / 20), 0, 33, SPANNUNG); w = pz("eine Umdrehung:", "$20 ms$", "$50$ mal je Sekunde:", "$50 Hz$", "wie in der Steckdose", x=1.7, y=1.7, d=.85, g=38)
        self.sag("Die Spannung geht auf und ab, hier einmal in zwanzig Millisekunden.", [D, ku, w[0], w[1]], unter="Die Spannung geht auf und ab, hier einmal in 20 Millisekunden.")
        self.sag("Das sind fünfzig Schwingungen pro Sekunde, also fünfzig Hertz. So kommt der Strom aus der Steckdose.", w[2], w[3], w[4], unter="Das sind 50 Schwingungen pro Sekunde, also 50 Hertz. So kommt der Strom aus der Steckdose.")
        self.teil("Motor oder Generator?")
        r = [["Motor", "Generator"], ["macht Bewegung aus Strom", "macht Strom aus Bewegung"], ["Mixer, Waschmaschine", "Windrad, Fahrraddynamo"]]; G, Z = tabelle(r, (0, .9), (6, 6), .95, 34); w = pz("Energie kommt nie aus dem Nichts.", "Jemand muss den Generator drehen.", x=-5.6, y=-1.3, d=.85, g=42)
        self.sag("Ein Motor macht aus elektrischer Energie Bewegung. Ein Generator macht es genau umgekehrt.", [G, *Z[0]], [*Z[1]], [*Z[2]])
        self.sag("Energie aus dem Nichts liefert er nicht. Wind, Wasser oder deine Beine müssen ihn antreiben.", w[0], w[1])
        self.heft("Spannung oder nicht?", "Entscheide, ob in der Spule eine Spannung entsteht:", "(1)  Ein starker Magnet liegt ruhig daneben.", "(2)  Ein Elektromagnet daneben wird eingeschaltet.", "(3)  Nenne zwei Wege, mehr Spannung zu erzeugen.")
        self.sag("Jetzt du: Halte das Video an und schreibe in dein Heft.")
        self.denkpause()
        L = pz("keine Spannung, nichts ändert sich", "kurz eine Spannung, das Feld entsteht gerade", "schneller bewegen,  mehr Windungen", x=-5.6, y=-1.4, d=.68, g=36, bis=5.2)
        self.sag("Beim ruhenden Magneten ändert sich nichts, also keine Spannung.", L[0])
        self.sag("Beim Einschalten entsteht das Feld. Es ändert sich, und kurz ist eine Spannung da.", L[1])
        self.sag("Mehr Spannung gibt es, wenn sich der Magnet schneller bewegt oder die Spule mehr Windungen hat.", L[2])
        k, m = self.kasten("Induktion", "Magnetfeld in der Spule ändert sich:  Spannung", "schneller, stärker, mehr Windungen:  mehr", "Generator:  Bewegung wird elektrische Energie")
        self.sag("Merke: Ändert sich das Magnetfeld in einer Spule, entsteht eine Spannung.", k, m[0], m[1])
        self.sag("Das nutzt jeder Generator.", m[2], pause=.8)
