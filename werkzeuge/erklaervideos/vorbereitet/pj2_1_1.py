"""PJ2-1.1 Wellen beschreiben"""
from physik import *


class PJ2_1_1(Physik):
    nummer, titel = "PJ2-1.1", "Wellen beschreiben"
    kurz, code = "Wellenlänge, Frequenz, Geschwindigkeit", "DW3W4"

    def inhalt(self):
        groessen(s=FELD, λ=LAENGE, c=STROM, f=ZWEI, T=Y_, x=DUNKEL, t=DUNKEL)
        self.teil("Was wandert da?")
        u = ValueTracker(0); k = always_redraw(lambda: welle(-6, -1, .6, .8, 2, -u.get_value())); pu = always_redraw(lambda: Dot(pt(-4.125, .6 + .8 * np.sin(TAU * 2 * .375 - u.get_value())), .14, color=M_).set_z_index(3)); ri = pfeil((-4.6, 2), (-2.6, 2), DUNKEL, 6); au = pfeil((-4.125, -.7), (-4.125, -1.5), M_, 5); au = DoubleArrow(pt(-4.125, -.5), pt(-4.125, -1.7), buff=0, color=M_, stroke_width=5, tip_length=.18, max_stroke_width_to_length_ratio=99)
        w = pz("Die Form läuft nach rechts.", "Jedes Seilstück schwingt nur auf und ab.", "Die Welle transportiert Energie,", "aber kein Material.", x=-.3, y=1.7, d=.95, g=36)
        self.sag("Jemand bewegt ein Seilende regelmäßig auf und ab. Eine Welle läuft durch das Seil.", [k, ri], [fahre(u, 0, 2 * TAU), FadeIn(w[0])])
        self.sag("Achten Sie auf den roten Punkt. Er wandert nicht mit, sondern schwingt nur auf und ab.", [pu, au], [fahre(u, 2 * TAU, 4 * TAU), FadeIn(w[1])])
        self.sag("Eine Welle transportiert also Energie, aber kein Material.", w[2], w[3])
        self.teil("Zwei Diagramme, zwei Bedeutungen")
        D1 = Diagramm((0, 12, 2), (-3, 3, 1), ("$x$ in cm", "$s$ in cm"), (-6.1, -1.7), 5, 3.6); D2 = Diagramm((0, .6, .1), (-3, 3, 1), ("$t$ in s", "$s$ in cm"), (.7, -1.7), 5, 3.6); k1 = D1.kurve(lambda x: 2 * np.sin(TAU * x / 4), farbe=FELD); k2 = D2.kurve(lambda t: 2 * np.sin(TAU * t / .2), farbe=FELD)
        m1 = masse(D1.p(1, 2.15), D1.p(5, 2.15), "$λ$", UP, LAENGE, 32, .05); m2 = masse(D2.p(.05, 2.15), D2.p(.25, 2.15), "$T$", UP, Y_, 32, .05); t1, t2 = ph("viele Orte, ein Zeitpunkt", 32).move_to(pt(-3.6, -2.35)), ph("ein Ort, viele Zeitpunkte", 32).move_to(pt(3, -2.35))
        self.sag("Links sehen Sie ein Foto der Welle: die Auslenkung an allen Orten zu einem Zeitpunkt.", [D1, k1, t1])
        self.sag("Der Abstand zweier Wellenberge ist die Wellenlänge Lambda, hier vier Zentimeter.", m1, unter="Der Abstand zweier Wellenberge ist die Wellenlänge λ, hier 4 cm.")
        self.sag("Rechts sehen Sie die Bewegung eines einzigen Seilstücks im Lauf der Zeit.", [D2, k2, t2])
        self.sag("Hier ist der Abstand der Hochpunkte die Periodendauer. Lesen Sie deshalb immer zuerst die Achse.", m2)
        self.teil("Wie schnell läuft die Welle?")
        w = pz("In der Zeit $T$ läuft die Welle genau $λ$ weiter.", "$c = \\dfrac{λ}{T} = λ · f$", "$λ = 4 cm$,   $f = \\dfrac{1}{<T|0,2 s>} = 5 Hz$", "$c = <λ|4 cm> · 5 Hz = <c|20 \\;\\tfrac{'cm'}{'s'}>$", x=-5.6, y=1.9, d=1.25, g=40)
        self.sag("Während ein Seilstück einmal schwingt, läuft die Welle genau eine Wellenlänge weiter.", w[0])
        self.sag("Geschwindigkeit ist Weg durch Zeit, also Lambda durch T. Eins durch T ist die Frequenz.", w[1], unter="Geschwindigkeit ist Weg durch Zeit, also λ durch T. Eins durch T ist die Frequenz.")
        self.sag("Hier sind es vier Zentimeter mal fünf Hertz, zusammen zwanzig Zentimeter pro Sekunde.", w[2], w[3], unter="Hier sind es 4 cm mal 5 Hz, zusammen 20 Zentimeter pro Sekunde.")
        self.teil("Quer oder längs?")
        q1 = welle(-6, -1.2, 1.3, .6, 2); p1 = DoubleArrow(pt(-6.4, .7), pt(-6.4, 1.9), buff=0, color=M_, stroke_width=5, tip_length=.18, max_stroke_width_to_length_ratio=99); xs = [-6 + 4.8 * i / 47 for i in range(48)]; q2 = VGroup(*[Line(pt(x + .2 * np.sin(TAU * 2 * (x + 6) / 4.8), -1.5), pt(x + .2 * np.sin(TAU * 2 * (x + 6) / 4.8), -.5), color=FELD, stroke_width=4) for x in xs]); p2 = DoubleArrow(pt(-4.2, -1.95), pt(-3, -1.95), buff=0, color=M_, stroke_width=5, tip_length=.18, max_stroke_width_to_length_ratio=99)
        w = pz("transversal:  Schwingung quer zur Richtung", "Seilwelle, Licht, Radiowelle", "longitudinal:  Schwingung in der Richtung", "Schall in Luft", x=-.6, y=1.6, d=.9, g=34)
        self.sag("Beim Seil schwingt alles quer zur Ausbreitung. Solche Wellen heißen transversal. Auch Licht gehört dazu.", [q1, p1, w[0]], w[1])
        self.sag("Beim Schall schwingt die Luft in Ausbreitungsrichtung. Es entstehen dichte und dünne Stellen. Das heißt longitudinal.", [q2, p2, w[2]], w[3])
        self.sag("Nur Transversalwellen lassen sich polarisieren. Ein Filter wählt dann eine der vielen Querrichtungen aus.")
        self.heft("Wellenwanne von oben,  $f = 6 Hz$", "Vom ersten bis zum fünften Wellenberg sind es  $<λ|12 cm>$.", "(1)  Bestimmen Sie die Wellenlänge.", "(2)  Berechnen Sie die Geschwindigkeit.")
        self.sag("Jetzt Sie: Zählen Sie die Abstände, nicht die Berge. Halten Sie das Video dafür an.")
        self.denkpause()
        L = pz("$λ = <λ|12 cm> : 4 = <λ|3 cm>$", "$c = λ · f = <λ|3 cm> · 6 Hz = <c|18 \\;\\tfrac{'cm'}{'s'}>$", x=-5.6, y=-.9, d=1, g=38)
        self.sag("Zwischen fünf Bergen liegen vier Abstände. Die Wellenlänge ist drei Zentimeter.", L[0], unter="Zwischen fünf Bergen liegen vier Abstände. Die Wellenlänge ist 3 cm.")
        self.sag("Mal sechs Hertz ergibt achtzehn Zentimeter pro Sekunde.", L[1], unter="Mal 6 Hz ergibt 18 Zentimeter pro Sekunde.")
        k, m = self.kasten("Wellen", "Energie wandert, Material nicht.", "$c = λ · f$", "Foto: Abstand $λ$,   ein Ort: Abstand $T$")
        self.sag("Merke: Die Geschwindigkeit ist Wellenlänge mal Frequenz.", k, m[0], m[1])
        self.sag("Prüfen Sie bei jedem Diagramm, was auf der waagrechten Achse steht.", m[2], pause=.8)
