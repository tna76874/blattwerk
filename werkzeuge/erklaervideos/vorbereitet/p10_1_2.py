"""P10-1.2 Kennlinien"""
from physik import *


class P10_1_2(Physik):
    nummer, titel = "P10-1.2", "Kennlinien"
    kurz, code = "Bauteile am Diagramm erkennen", "CTF3M"

    def inhalt(self):
        groessen(U=SPANNUNG, I=STROM, R=GRUEN)
        self.teil("Zwei Widerstände")
        D = Diagramm((0, 10, 2), (0, .5, .1), ("$U$ in V", "$I$ in A"), (-5.8, -2.2), 6, 4.1); g1 = D.gerade(.05, 0, DUNKEL); g2 = D.gerade(.02, 0, DUNKEL, strich=True); nn = [text(t, 36, DUNKEL, True).move_to(D.p(x, y)) for t, x, y in (("1", 7, .41), ("2", 8.5, .22))]; w = pz("Ursprungsgerade:", "$R$ ist konstant", "$R_1 = 10 : 0,5 = 20$,", "also $20 Ω$", "$R_2 = 10 : 0,2 = 50$,", "also $50 Ω$", "steil:  kleines $R$", x=1.4, y=2, d=.72, g=36)
        self.sag("Eine Kennlinie zeigt, wie viel Strom bei welcher Spannung fließt. Hier sind zwei Widerstände.", [D, g1, g2, *nn])
        self.sag("Beide sind Geraden durch den Ursprung. Also ist der Widerstand konstant.", w[0], w[1])
        self.sag("Lies einen Punkt ab, der gut zu sehen ist. Bei zehn Volt fließen durch Nummer eins null Komma fünf Ampere, also zwanzig Ohm.", w[2], w[3], unter="Lies einen Punkt ab, der gut zu sehen ist. Bei 10 Volt fließen durch Nummer 1 0,5 Ampere, also 20 Ohm.")
        self.sag("Durch Nummer zwei fließen nur null Komma zwei Ampere. Das sind fünfzig Ohm.", w[4], w[5], unter="Durch Nummer 2 fließen nur 0,2 Ampere. Das sind 50 Ohm.")
        self.sag("Je steiler die Kennlinie, desto kleiner der Widerstand.", w[6])
        self.teil("Aus Messwerten zeichnen")
        D = Diagramm((0, 5, 1), (0, 100, 20), ("$U$ in V", "$I$ in mA"), (-5.8, -2.2), 6, 4.1); kr = D.kreuze([0, 1, 2, 3, 4], [0, 21, 39, 61, 79]); g = D.gerade(20, 0, GRUEN); w = pz("Messwerte:  Kreuze", "Ausgleichsgerade", "mitten hindurch", "bei $5 V$:  $100 mA$", "$R = 5 : 0,1 = 50$,", "also $50 Ω$", x=1.4, y=1.9, d=.8, g=36)
        self.sag("Zeichne deine Messwerte als Kreuze ein.", [D, kr, w[0]])
        self.sag("Lege dann eine Ausgleichsgerade mitten hindurch. Verbinde nie von Kreuz zu Kreuz.", [g, w[1], w[2]])
        self.sag("Lies auf der Geraden ab: bei fünf Volt einhundert Milliampere. Der Widerstand ist fünfzig Ohm.", w[3], w[4], w[5], unter="Lies auf der Geraden ab: bei 5 Volt 100 Milliampere. Der Widerstand ist 50 Ohm.")
        self.teil("Die Glühlampe")
        D = Diagramm((0, 6, 1), (0, .3, .1), ("$U$ in V", "$I$ in A"), (-5.8, -2.2), 6, 4.1); fL = lambda u: .3 * (u / 6) ** .5; ku = D.kurve(lambda s: fL(6 * (s / 6) ** 2), 0, 6, DUNKEL) if False else VMobject(color=DUNKEL, stroke_width=6).set_points_smoothly([D.p(6 * t * t, .3 * t) for t in np.linspace(0, 1, 60)]); pu = [Dot(D.p(1.5, .15), .1, color=ROT), Dot(D.p(6, .3), .1, color=ROT)]; w = pz("wird immer flacher", "$1,5 V$:  $0,15 A$", "$R = 1,5 : 0,15 = 10$", "$6 V$:  $0,3 A$", "$R = 6 : 0,3 = 20$", "heißer Draht:", "größerer Widerstand", x=1.4, y=2, d=.72, g=36)
        self.sag("Nicht jede Kennlinie ist gerade. Die einer Glühlampe wird immer flacher.", [D, ku, w[0]])
        self.sag("Bei eins Komma fünf Volt hat sie zehn Ohm.", [pu[0], w[1]], w[2], unter="Bei 1,5 Volt hat sie 10 Ohm.")
        self.sag("Bei sechs Volt sind es zwanzig Ohm, also doppelt so viel.", [pu[1], w[3]], w[4], unter="Bei 6 Volt sind es 20 Ohm, also doppelt so viel.")
        self.sag("Der Grund: Der Draht wird heiß. Seine Atome schwingen stärker und behindern die Elektronen.", w[5], w[6])
        self.teil("Die Diode")
        D = Diagramm((0, 1, .2), (0, .3, .1), ("$U$ in V", "$I$ in A"), (-5.8, -2.2), 6, 4.1); ku = D.kurve(lambda u: min(.3, .0008 * (np.exp(7.5 * max(0, u - .02)) - 1)) , 0, .81, DUNKEL); w = pz("bis etwa $0,6 V$:", "fast kein Strom", "danach sehr steil", "leitet nur in", "einer Richtung", "nicht ohmsch", x=1.4, y=1.9, d=.8, g=36)
        self.sag("Eine Diode sperrt zuerst. Bis etwa null Komma sechs Volt fließt fast nichts.", [D, ku, w[0], w[1]], unter="Eine Diode sperrt zuerst. Bis etwa 0,6 Volt fließt fast nichts.")
        self.sag("Danach steigt der Strom sehr steil an. Andersherum gepolt leitet sie gar nicht.", w[2], w[3], w[4])
        self.sag("Glühlampe und Diode sind also keine ohmschen Bauteile.", w[5])
        self.heft("Kennlinien lesen", "(1)  Eine Ursprungsgerade geht durch $(8 V | 0,4 A)$.", "Berechne $R$.", "(2)  Bei einer Lampe fließen $0,2 A$ bei $2 V$ und $0,4 A$ bei $8 V$.", "Entscheide, ob das Ohmsche Gesetz gilt.")
        self.sag("Jetzt du: Halte das Video an und rechne in deinem Heft.")
        self.denkpause()
        L = pz("$R = 8 : 0,4 = 20$,  also $20 Ω$", x=-5.6, y=-1.5, g=38) + pz("$2 : 0,2 = 10$,  aber  $8 : 0,4 = 20$:  nein", x=-5.6, y=-2.4, g=38, bis=5.2)
        self.sag("Acht durch null Komma vier ist zwanzig Ohm.", L[0], unter="8 durch 0,4 ist 20 Ohm.")
        self.sag("Einmal sind es zehn Ohm, einmal zwanzig. Der Widerstand ist nicht konstant, das Gesetz gilt nicht.", L[1], unter="Einmal sind es 10 Ohm, einmal 20. Der Widerstand ist nicht konstant, das Gesetz gilt nicht.")
        k, m = self.kasten("Kennlinien", "Ursprungsgerade:  ohmsch, $R$ konstant", "steil:  kleiner Widerstand", "Lampe:  wird flacher,   Diode:  erst ab $0,6 V$")
        self.sag("Merke: Eine Ursprungsgerade bedeutet konstanter Widerstand. Je steiler, desto kleiner ist er.", k, m[0], m[1])
        self.sag("Lampe und Diode haben krumme Kennlinien.", m[2], pause=.8)
