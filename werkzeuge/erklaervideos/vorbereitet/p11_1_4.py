"""P11-1.4 Zusammengesetzte Bewegungen und Wurf"""
from physik import *


class P11_1_4(Physik):
    nummer, titel = "P11-1.4", "Zusammengesetzte Bewegungen und Wurf"
    kurz, code = "Zwei Bewegungen gleichzeitig", "T99RE"

    def inhalt(self):
        groessen(v=GRUEN, x=LAENGE, y=ROT, t=BLAU, g=ROT)
        self.teil("Schwimmen im Fluss")
        uf = [Rectangle(width=6, height=.3, stroke_width=0, fill_color=GRUEN, fill_opacity=1).move_to(pt(-3.2, y)) for y in (-2.2, 2)]; wa = Rectangle(width=6, height=3.9, stroke_width=0, fill_color=BLAUHELL, fill_opacity=1).move_to(pt(-3.2, -.1)); p1 = pfeil((-4.8, -2), (-4.8, .4), GRUEN, 6, .28); p2 = pfeil((-4.8, .4), (-3, .4), GRUEN, 6, .28); p3 = pfeil((-4.8, -2), (-3, .4), GRUEN, 14, .42); nn = [ph("$1,2 m/s$", 32).move_to(pt(-5.55, -.8)), ph("$0,9 m/s$", 32).move_to(pt(-3.9, .8)), ph("$v$", 40).move_to(pt(-3.5, -1.1))]; w = pz("quer und mit dem Fluss", "rechter Winkel:  Pythagoras", r"$v = \sqrt{1,2² + 0,9²} = 1,5$", "also $1,5 m/s$", x=.2, y=1.6, d=1.05, g=38)
        self.sag("Du schwimmst quer durch einen Fluss. Gleichzeitig nimmt dich die Strömung mit.", [wa, *uf, p1, nn[0]], [p2, nn[1], w[0]])
        self.sag("Geschwindigkeiten haben eine Richtung. Setze die Pfeile aneinander, dann zeigt der neue Pfeil, wohin du wirklich schwimmst.", [p3, nn[2]])
        self.sag("Mit Pythagoras bekommst du eins Komma fünf Meter pro Sekunde.", w[1], w[2], w[3], unter="Mit Pythagoras bekommst du 1,5 Meter pro Sekunde.")
        self.teil("Die Bewegungen stören sich nicht")
        w = pz("Der Fluss ist $<y|36 m>$ breit.", "$t = 36 : 1,2 = 30$,  also $30 s$", "Abgetrieben:  $0,9 · 30 = 27$,  also $27 m$", "Die Strömung ändert die Zeit nicht.", x=-5.6, y=1.7, d=1.05, g=42, bis=6)
        self.sag("Der Fluss ist sechsunddreißig Meter breit. Für die Zeit zählt nur die Geschwindigkeit quer zum Ufer: dreißig Sekunden.", w[0], w[1], unter="Der Fluss ist 36 Meter breit. Für die Zeit zählt nur die Geschwindigkeit quer zum Ufer: 30 Sekunden.")
        self.sag("In dieser Zeit treibst du siebenundzwanzig Meter ab.", w[2], unter="In dieser Zeit treibst du 27 Meter ab.")
        self.sag("Mit mehr Strömung wärst du genauso schnell drüben, nur weiter unten.", w[3])
        self.teil("Der waagerechte Wurf")
        D = Diagramm((0, 8, 2), (-20, 0, 5), ("$x$ in m", "$y$ in m"), (-5.8, -2.3), 5.6, 4.1, zahlen=(False, True)); D.add(*[ph(f"${i}$", 26).move_to(D.p(i, 0) + pt(0, .25)) for i in (4, 6, 8)]); ts = [0, .5, 1, 1.5, 2]; wu = [Dot(D.p(4 * t, -4.905 * t * t), .12, color=DUNKEL) for t in ts]; fa = [Dot(D.p(0, -4.905 * t * t), .1, color=GRAU) for t in ts]; ve = [DashedLine(D.p(0, -4.905 * t * t), D.p(4 * t, -4.905 * t * t), color=GRAU, stroke_width=3) for t in ts[1:]]; ku = D.kurve(lambda x: -4.905 * (x / 4) ** 2, 0, 8, ROT); w = pz("zur Seite:  gleichförmig", "$x = v_0 · t$", "nach unten:  freier Fall", r"$y = \dfrac{1}{2} · g · t²$", "Bahn:  Parabel", x=1, y=1.8, d=.95, g=38)
        self.sag("Du wirfst einen Ball waagerecht mit vier Metern pro Sekunde. Zur Seite fliegt er gleichmäßig weiter.", [D, *wu, w[0]], w[1], unter="Du wirfst einen Ball waagerecht mit 4 Metern pro Sekunde. Zur Seite fliegt er gleichmäßig weiter.")
        self.sag("Nach unten fällt er wie jeder andere Körper. Der linke Ball wird nur losgelassen und ist immer auf gleicher Höhe.", [*fa, *ve, w[2]], w[3])
        self.sag("Zusammen entsteht eine Parabel.", [ku, w[4]])
        self.teil("Vom Tisch gerollt")
        w = pz("Höhe $<y|0,8 m>$,  Tempo $1,5 m/s$", r"$t = \sqrt{\dfrac{2 · 0,8}{9,81}} ≈ 0,40$,  also $0,40 s$", "$x = 1,5 · 0,40 = 0,60$,  also $0,60 m$", "doppeltes Tempo:  gleiche Zeit, doppelte Weite", x=-5.6, y=1.5, d=1.1, g=42, bis=6)
        self.sag("Eine Kugel rollt mit eins Komma fünf Metern pro Sekunde vom Tisch. Die Fallzeit hängt nur von der Höhe ab.", w[0], w[1], unter="Eine Kugel rollt mit 1,5 Metern pro Sekunde vom Tisch. Die Fallzeit hängt nur von der Höhe ab.")
        self.sag("In null Komma vier Sekunden kommt sie sechzig Zentimeter weit.", w[2], unter="In 0,4 Sekunden kommt sie 60 Zentimeter weit.")
        self.sag("Rollt sie doppelt so schnell, fällt sie genauso lange, landet aber doppelt so weit weg.", w[3])
        self.heft("Werfen und fliegen", "(1)  Ein Ball wird aus $<y|5 m>$ Höhe waagerecht mit $6 m/s$", "geworfen. Berechne Fallzeit und Wurfweite.", "(2)  Ein Vogel fliegt $12 m/s$ nach Norden, der Wind weht", "$5 m/s$ nach Osten. Berechne die Geschwindigkeit.")
        self.sag("Jetzt du: Halte das Video an und rechne in deinem Heft.")
        self.denkpause()
        L = pz(r"$t = \sqrt{10 : 9,81} ≈ 1,01$,   $x = 6 · 1,01 ≈ 6,1$,  also $6,1 m$", r"$v = \sqrt{12² + 5²} = 13$,  also $13 m/s$", x=-5.6, y=-1.5, d=.85, g=36, bis=5.2)
        self.sag("Der Ball fällt etwa eine Sekunde und kommt sechs Komma eins Meter weit.", L[0], unter="Der Ball fällt etwa eine Sekunde und kommt 6,1 Meter weit.")
        self.sag("Der Vogel ist mit dreizehn Metern pro Sekunde unterwegs.", L[1], unter="Der Vogel ist mit 13 Metern pro Sekunde unterwegs.")
        k, m = self.kasten("Zusammengesetzte Bewegung", "Pfeile aneinandersetzen", "waagerecht:  $x = v_0 · t$", r"senkrecht:  $y = \frac{1}{2} · g · t²$")
        self.sag("Merke: Geschwindigkeiten addierst du wie Pfeile.", k, m[0])
        self.sag("Beim waagerechten Wurf läuft der Körper gleichmäßig zur Seite und fällt dabei frei.", m[1], m[2], pause=.8)
