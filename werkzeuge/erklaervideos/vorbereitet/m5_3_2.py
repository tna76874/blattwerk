"""M5-3.2 Koordinatensystem und Vierecke"""
from bausteine import *


class M5_3_2(Video):
    nummer, titel = "M5-3.2", "Koordinatensystem und Vierecke"
    kurz, code = "Punkte finden und Vierecke beim Namen nennen", "MRJ7M"

    def inhalt(self):
        self.teil("Erst nach rechts, dann nach oben")
        N = Netz((0, 7), (0, 5), .78, ort=(-3.5, -.1)); w = [N.pfeil((0, 0), (5, 0), X_), N.pfeil((5, 0), (5, 3), Y_)]; P = N.punkt(5, 3, DUNKEL); s = N.schild(text("$P(5|3)$", 34), 5, 3, UR, .08); r = zl(("$P(5\\,|\\,3)$", "P(5|3)", ("5", X_), ("3", Y_)), ("5 nach rechts:  x-Koordinate", ("5", X_)), ("3 nach oben:  y-Koordinate", ("3", Y_)), x=.8, y=1.8, d=1, g=38)
        self.sag("Mit zwei Zahlen findest du jeden Punkt. Du startest im Ursprung, wo sich die Achsen treffen.", N, hebe(Dot(N.p(0, 0), .12, color=DUNKEL), 2))
        self.sag("Die erste Zahl sagt: fünf nach rechts. Die zweite sagt: drei nach oben.", [GrowArrow(w[0]), r[1]], [GrowArrow(w[1]), r[2]], unter="Die erste Zahl sagt: 5 nach rechts. Die zweite sagt: 3 nach oben.")
        self.sag("Das ist der Punkt P fünf drei. Zuerst kommt immer x, dann y, wie im Alphabet.", [P, s], r[0], unter="Das ist der Punkt P(5|3). Zuerst kommt immer x, dann y, wie im Alphabet.")
        self.teil("Die Familie der Vierecke")
        q = lambda x, y, *Q, f=BLAUFELD: vieleck(*[(x + a, y + b) for a, b in Q], farbe=f); F = [q(-5.4, 1.3, (-.7, -.7), (.7, -.7), (.7, .7), (-.7, .7)), q(-1.9, 1.3, (-1.1, -.6), (1.1, -.6), (1.1, .6), (-1.1, .6)), q(2, 1.3, (-1, 0), (0, -.65), (1, 0), (0, .65)), q(-5.2, -1.3, (-1.1, -.6), (.6, -.6), (1.1, .6), (-.6, .6), f=OCKERHELL), q(-1.7, -1.3, (-1.1, -.6), (1.1, -.6), (.5, .6), (-.6, .6), f=OCKERHELL), q(2, -1.3, (0, -1), (.7, .25), (0, .7), (-.7, .25), f=OCKERHELL)]; n = [text(t, 32).move_to(pt(x, y)) for t, x, y in (("Quadrat", -5.4, .2), ("Rechteck", -1.9, .2), ("Raute", 2, .2), ("Parallelogramm", -5.2, -2.4), ("Trapez", -1.7, -2.4), ("Drachen", 2, -2.65))]
        self.sag("Vierecke haben Namen. Ein Rechteck hat vier rechte Winkel. Sind auch alle Seiten gleich lang, ist es ein Quadrat.", [F[1], n[1]], [F[0], n[0]])
        self.sag("Die Raute hat vier gleich lange Seiten, aber nicht unbedingt rechte Winkel.", [F[2], n[2]])
        self.sag("Beim Parallelogramm sind gegenüberliegende Seiten parallel. Beim Trapez reicht ein Paar paralleler Seiten.", [F[3], n[3]], [F[4], n[4]])
        self.sag("Der Drachen ist symmetrisch zu einer Diagonalen.", [F[5], n[5]])
        self.teil("Ein Quadrat ist vieles zugleich")
        Q = vieleck((-5.9, -1.3), (-2.9, -1.3), (-2.9, 1.7), (-5.9, 1.7)); z = zl("✓ vier rechte Winkel:  Rechteck", "✓ vier gleiche Seiten:  Raute", "✓ parallele Seiten:  Parallelogramm", "Ein Quadrat ist ein besonderes Rechteck.", x=-1.7, y=1.5, d=.95, g=36)
        for i in range(3): farbig(z[i], GRUEN, 0)
        self.sag("Ein Quadrat ist auch ein Rechteck. Es hat ja vier rechte Winkel.", Q, z[0])
        self.sag("Es ist auch eine Raute und ein Parallelogramm. Umgekehrt gilt das nicht.", z[1], z[2])
        self.sag("Gesucht ist meistens der Name, der am genauesten passt.", z[3])
        self.teil("Der vierte Punkt")
        N = Netz((0, 8), (0, 5), .72, ort=(-3.3, -.1)); A, B, C, D = (1, 1), (5, 2), (7, 4), (3, 3); pk = [N.punkt(*p) for p in (A, B, C)]; nm = [N.schild(text(f"${t}$", 34), *p, d, .1) for t, p, d in zip("ABC", (A, B, C), (LEFT, DR, UR))]; kan = [Line(N.p(*A), N.p(*B), color=DUNKEL, stroke_width=6), Line(N.p(*B), N.p(*C), color=ROT, stroke_width=7)]; v = [N.pfeil(B, (7, 2), ROT), N.pfeil((7, 2), C, ROT), N.pfeil(A, (3, 1), ROT), N.pfeil((3, 1), D, ROT)]; d = VGroup(N.punkt(*D, GRUEN), N.schild(text("$D$", 34, GRUEN), *D, UL, .1)); fl = Polygon(*[N.p(*p) for p in (A, B, C, D)], color=DUNKEL, stroke_width=6, fill_color=BLAUFELD, fill_opacity=.4).set_z_index(-1); r = zl("Parallelogramm $ABCD$", ("von $B$ nach $C$:  2 rechts, 2 hoch", ("2", ROT), ("2", ROT, 1)), "von $A$ genauso:", ("$D(3\\,|\\,3)$", "D(3|3)", ("3", X_), ("3", Y_, 1)), x=.4, y=1.8, d=.9, g=36)
        self.sag("A, B und C sind drei Ecken eines Parallelogramms. Wo liegt D?", [N, *pk, *nm, r[0]], kan)
        self.sag("Von B nach C geht es zwei nach rechts und zwei nach oben.", [GrowArrow(v[0]), GrowArrow(v[1]), r[1]], unter="Von B nach C geht es 2 nach rechts und 2 nach oben.")
        self.sag("Die gegenüberliegende Seite ist parallel und gleich lang. Also gehst du von A denselben Weg und landest bei D.", [GrowArrow(v[2]), GrowArrow(v[3]), r[2]], [d, r[3]], fl)
        self.heft("$A(2|1)$, $B(6|1)$ und $C(6|4)$", "sind Ecken eines Rechtecks $ABCD$.", "Bestimme den Punkt $D$.")
        self.sag("Jetzt du: Zeichne die drei Punkte in ein Koordinatensystem. Ergänze D, sodass ein Rechteck entsteht. Halte das Video dafür an.")
        self.denkpause()
        N = Netz((0, 7), (0, 5), .5, ort=(1.6, -1.15), g=20); fl = Polygon(*[N.p(*p) for p in ((2, 1), (6, 1), (6, 4), (2, 4))], color=DUNKEL, stroke_width=5, fill_color=BLAUFELD, fill_opacity=.5); L = gut("$D(2|4)$", y=-.9, g=46)
        self.sag("D liegt genau über A und genauso hoch wie C.", N, [fl, N.punkt(2, 4, GRUEN)])
        self.sag("Das ist der Punkt D zwei vier.", L[0], unter="Das ist der Punkt D(2|4).")
        k, m = self.kasten("Koordinaten und Vierecke", ("Punkt $P(x|y)$: erst nach rechts, dann nach oben"), "Rechteck: vier rechte Winkel", "Raute: vier gleiche Seiten,  Quadrat: beides")
        self.sag("Merke: Erst nach rechts, dann nach oben.", k, m[0])
        self.sag("Ein Viereck erkennst du an rechten Winkeln, gleich langen und parallelen Seiten.", m[1], m[2], pause=.8)
