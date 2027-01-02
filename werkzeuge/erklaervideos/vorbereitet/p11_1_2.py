"""P11-1.2 Bewegungsdiagramme"""
from physik import *


class P11_1_2(Physik):
    nummer, titel = "P11-1.2", "Bewegungsdiagramme"
    kurz, code = "Steigung und Fläche", "W9MP9"

    def inhalt(self):
        groessen(a=ROT, v=GRUEN, s=LAENGE, t=BLAU)
        self.teil("Eine Fahrt mit der Straßenbahn")
        D = Diagramm((0, 24, 4), (0, 16, 4), ("$t$ in s", "$v$ in m/s"), (-5.8, -2.2), 6, 4.1); q = [(0, 0), (6, 12), (16, 12), (20, 0)]; z = [D.zug(a, b) for a, b in zip(q, q[1:])]; bu = [text(t, 36, DUNKEL, True).move_to(D.p(x, y)) for t, x, y in (("A", 2, 7), ("B", 11, 13.3), ("C", 19.4, 7))]; w = pz("A:  wird schneller", "B:  konstant $12 m/s$", "C:  bremst bis $0$", x=1.4, y=1.6, d=1.1, g=40)
        self.sag("Das Diagramm zeigt die Geschwindigkeit einer Straßenbahn.", D)
        self.sag("In A steigt der Graph. Sie wird schneller.", [z[0], bu[0]], w[0])
        self.sag("In B verläuft er waagerecht. Sie steht nicht, sondern fährt gleichmäßig weiter!", [z[1], bu[1]], w[1])
        self.sag("In C bremst sie bis zum Stillstand.", [z[2], bu[2]], w[2])
        self.teil("Steigung ist Beschleunigung")
        D = Diagramm((0, 24, 4), (0, 16, 4), ("$t$ in s", "$v$ in m/s"), (-5.8, -2.2), 6, 4.1); z = D.zug(*q); dr = [Line(D.p(0, 0), D.p(6, 0), color=BLAU, stroke_width=10), Line(D.p(6, 0), D.p(6, 12), color=GRUEN, stroke_width=10)]; w = pz("A:  $a = 12 : 6 = 2$,", "also $2 m/s²$", "B:  $a = 0$", "C:  $a = -12 : 4 = -3$,", "also $-3 m/s²$", x=1.4, y=1.8, d=.9, g=40)
        self.sag("Die Steigung ist die Beschleunigung. In A kommen in sechs Sekunden zwölf Meter pro Sekunde dazu.", [D, z], dr, [w[0], w[1]], unter="Die Steigung ist die Beschleunigung. In A kommen in 6 Sekunden 12 Meter pro Sekunde dazu.")
        self.sag("In B ist die Steigung null, also auch die Beschleunigung.", w[2], unter="In B ist die Steigung 0, also auch die Beschleunigung.")
        self.sag("In C fällt der Graph. Die Beschleunigung ist negativ.", w[3], w[4])
        self.teil("Die Fläche ist der Weg")
        D = Diagramm((0, 24, 4), (0, 16, 4), ("$t$ in s", "$v$ in m/s"), (-5.8, -2.2), 6, 4.1); z = D.zug(*q); fl = [Polygon(*[D.p(*p) for p in e], stroke_width=3, color=DUNKEL, fill_color=f, fill_opacity=.45) for e, f in ((((0, 0), (6, 12), (6, 0)), GELB), (((6, 0), (6, 12), (16, 12), (16, 0)), HELL), (((16, 0), (16, 12), (20, 0)), GELB))]; zz = [text(t, 36, DUNKEL, True).move_to(D.p(x, y)) for t, x, y in (("1", 4.3, 3.5), ("2", 11, 6), ("3", 17.3, 3.5))]; w = pz("1:  $6 · 12 : 2 = 36$", "2:  $10 · 12 = 120$", "3:  $4 · 12 : 2 = 24$", "zusammen:", "$s = 180 m$", x=1.4, y=1.8, d=.9, g=40)
        self.sag("Die Fläche unter dem Graphen ist der Weg. Zerlege sie in Dreiecke und Rechtecke.", [D, *fl, z, *zz])
        self.sag("Das erste Dreieck ergibt sechsunddreißig Meter, das Rechteck einhundertzwanzig, das letzte Dreieck vierundzwanzig.", w[0], w[1], w[2], unter="Das erste Dreieck ergibt 36 Meter, das Rechteck 120, das letzte Dreieck 24.")
        self.sag("Zusammen ist die Bahn einhundertachtzig Meter gefahren.", w[3], w[4], unter="Zusammen ist die Bahn 180 Meter gefahren.")
        self.teil("Das Weg-Zeit-Diagramm")
        def sw(t): return t * t if t <= 6 else 36 + 12 * (t - 6) if t <= 16 else 156 + 12 * (t - 16) - 1.5 * (t - 16) ** 2
        D = Diagramm((0, 24, 4), (0, 200, 50), ("$t$ in s", "$s$ in m"), (-5.8, -2.2), 6, 4.1); ku = D.kurve(sw, 0, 20, LAENGE); w = pz("Steigung:", "Geschwindigkeit", "krumm:  $v$ ändert sich", "gerade:  $v$ konstant", "Ende flach:  steht", x=1.4, y=1.8, d=.9, g=38)
        self.sag("Dieselbe Fahrt als Weg-Zeit-Diagramm. Hier ist die Steigung die Geschwindigkeit.", [D, ku, w[0], w[1]])
        self.sag("Am Anfang wird die Kurve steiler, in der Mitte ist sie gerade.", w[2], w[3])
        self.sag("Zum Schluss wird sie flach. Die Bahn steht.", w[4])
        self.heft("Ein Aufzug", "Ein Aufzug wird in $2 s$ von $0$ auf $3 m/s$ schneller, fährt", "$5 s$ konstant und bremst in $1 s$ bis $0$.", "(1)  Berechne die drei Beschleunigungen.", "(2)  Bestimme den Weg aus der Fläche.")
        self.sag("Jetzt du: Halte das Video an, zeichne das Diagramm und rechne.")
        self.denkpause()
        L = pz("$1,5 m/s²$,   $0$,   $-3 m/s²$", "$3 + 15 + 1,5 = 19,5$,  also $19,5 m$", x=-5.6, y=-1.5, d=.9, g=38)
        self.sag("Die Beschleunigungen sind eins Komma fünf, dann null, dann minus drei.", L[0], unter="Die Beschleunigungen sind 1,5, dann 0, dann minus 3.")
        self.sag("Die Flächen sind drei, fünfzehn und eins Komma fünf. Zusammen neunzehn Komma fünf Meter.", L[1], unter="Die Flächen sind 3, 15 und 1,5. Zusammen 19,5 Meter.")
        k, m = self.kasten("Bewegungsdiagramme", "$t$-$v$-Diagramm:  Steigung ist $a$", "$t$-$v$-Diagramm:  Fläche ist $s$", "$t$-$s$-Diagramm:  Steigung ist $v$")
        self.sag("Merke: Im Diagramm der Geschwindigkeit ist die Steigung die Beschleunigung und die Fläche der Weg.", k, m[0], m[1])
        self.sag("Im Diagramm des Wegs ist die Steigung die Geschwindigkeit.", m[2], pause=.8)
