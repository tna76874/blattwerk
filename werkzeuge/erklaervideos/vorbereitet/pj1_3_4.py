"""PJ1-3.4 Bahnen im Fadenstrahlrohr auswerten"""
from physik import *


class PJ1_3_4(Physik):
    nummer, titel = "PJ1-3.4", "Bahnen im Fadenstrahlrohr auswerten"
    kurz, code = "Abi-Training: Ist das wirklich proportional?", "CJP4A"

    def inhalt(self):
        groessen(B=FELD, v=STROM, F=KRAFT, FL=KRAFT, r=LAENGE, I=STROM, U=ZWEI)
        self.teil("Das Fadenstrahlrohr")
        M = pt(-4, .1); fe = feldraum(-6.3, -2.1, -1.7, 2.3, 6, 6, False, name="B").set_z_index(-1); ko = Circle(1.95, color=DUNKEL, stroke_width=4).move_to(M); ka = VGroup(Rectangle(width=.5, height=.36, color=DUNKEL, stroke_width=4, fill_color=WHITE, fill_opacity=1).move_to(pt(-4.35, -1.3))).set_z_index(4); c = Arc(1.3, -PI / 2 + .12, TAU - .3, arc_center=pt(-4, 0), color="#00787a", stroke_width=7); el = ladung(c.get_start(), r=.15); rr = [pfeil((-4, 0), polar(pt(-4, 0), 1.3, 35), LAENGE, 5, .2), unterlegt(ph("$r$", 34)).move_to(pt(-3.55, .62))]
        w = pz("Kanone: $U$ beschleunigt Elektronen", "Spulenpaar: homogenes Feld $B$", "$B$ proportional zum Strom $I$", "Leuchtspur: Radius $r$ messbar", x=-.95, y=1.6, d=1, g=36)
        self.sag("In einem Glaskolben beschleunigt eine Spannung Elektronen. Ein Spulenpaar erzeugt ein homogenes Feld, hier auf Sie zu.", [ko, ka, w[0]], [fe, w[1]])
        self.sag("Ein wenig Gas leuchtet, wo Elektronen fliegen. So sieht man die Bahn: Es ist ein Kreis.", [Create(c, rate_func=linear), MoveAlongPath(el, c, rate_func=linear)], [*rr, w[3]])
        self.sag("Das Feld ist proportional zum Strom I in den Spulen.", w[2])
        self.teil("Warum ein Kreis?")
        w = pz("$F_L$ steht immer senkrecht zu $v$.", "$v$ ändert nur die Richtung, nicht den Betrag.", "Also ist auch  $F_L = e · v · B$  immer gleich groß.", "$F_L$ zeigt zum Mittelpunkt:  Zentripetalkraft", x=-5.6, y=1.7, d=1.05, g=40)
        self.sag("In der Prüfung sollen Sie das oft begründen. Die Lorentzkraft steht immer senkrecht zur Geschwindigkeit.", w[0])
        self.sag("Deshalb ändert sich nur die Richtung, nicht der Betrag. Damit bleibt auch die Kraft gleich groß.", w[1], w[2])
        self.sag("Eine gleich große Kraft, die immer zum selben Punkt zeigt: Das ist die Zentripetalkraft einer Kreisbahn.", w[3])
        self.teil("Eine Vermutung prüfen")
        R = [["$I$ in A", "1,0", "1,25", "1,6", "2,0", "2,5"], ["$r$ in cm", "6,1", "4,7", "3,8", "3,0", "2,4"], ["$r · I$ in $<#17324d|'cm' · 'A'>$", "6,1", "5,9", "6,1", "6,0", "6,0"]]; G, Z = tabelle([[""] * 6] * 3, (-.3, 1.5), (3.6, 1.5), .8, 32, False); Z = [[ph(t if j == 0 else f"$<{'I' if i == 0 else 'r' if i == 1 else '#17324d'}|{t}>$", 32).move_to(G[i * 6 + j]) for j, t in enumerate(r)] for i, r in enumerate(R)]
        w = pz("größeres $I$, kleineres $r$:  nur „je – desto“", "$r · I$ ist fast immer gleich:", "$r$ ist antiproportional zu $I$,  also  $r ∼ \\dfrac{1}{I}$", x=-5.6, y=-.6, d=1, g=38)
        self.sag("Nun eine Messreihe bei fester Spannung. Mehr Strom, kleinerer Radius.", [G, *Z[0], *Z[1]], w[0])
        self.sag("Das allein sagt noch nicht, welcher Zusammenhang gilt. Prüfen Sie das Produkt aus Radius und Strom.", [*Z[2]])
        self.sag("Es ist im Rahmen der Messgenauigkeit konstant. Der Radius ist also antiproportional zum Strom.", w[1], w[2])
        self.teil("Mit einer Ursprungsgeraden belegen")
        D = Diagramm((0, 1.2, .2), (0, 7, 1), ("$\\dfrac{1}{I}$ in $\\dfrac{1}{'A'}$", "$r$ in cm"), (-5.9, -2.2), 5, 4.3); D[-2].next_to(D.p(1.2, 0), RIGHT, buff=.45).shift(UP * .25); kz = D.kreuze((1, .8, .625, .5, .4), (6.1, 4.7, 3.8, 3, 2.4)); ge = D.gerade(6, 0, ZWEI, 0, 1.15)
        w = pz("waagrecht $\\dfrac{1}{I}$ statt $I$ auftragen", "Ursprungsgerade:", "Vermutung bestätigt", x=1, y=1.7, d=1, g=36)
        self.sag("Im Diagramm geht das genauso. Tragen Sie waagrecht nicht I auf, sondern eins durch I. Das nennt man linearisieren.", [D, w[0]], kz)
        self.sag("Die Punkte liegen auf einer Ursprungsgeraden. Das bestätigt die Vermutung.", [Create(ge), FadeIn(w[1]), FadeIn(w[2])])
        self.heft("Bei festem Spulenstrom ändert man die Spannung:", "$100 V$:  $r = 3 cm$,     $400 V$:  $r = 6 cm$", "(1)  Begründen Sie, dass $r$ nicht proportional zu $U$ ist.", "(2)  Geben Sie eine Auftragung an,", "die eine Ursprungsgerade ergeben könnte.")
        self.sag("Jetzt Sie: Vergleichen Sie die Faktoren. Halten Sie das Video dafür an.")
        self.denkpause()
        L = pgut("$U$ vierfach, aber $r$ nur doppelt", "$r^{2}$ über $U$:   $9 : 100 = 36 : 400$", y=-1.7, d=.95)
        self.sag("Die Spannung ist viermal so groß, der Radius nur doppelt so groß. Das ist nicht proportional.", L[0])
        self.sag("Das Quadrat des Radius vervierfacht sich aber auch. Tragen Sie also r Quadrat über U auf.", L[1], unter="Das Quadrat des Radius vervierfacht sich aber auch. Tragen Sie also r² über U auf.")
        k, m = self.kasten("Zusammenhänge prüfen", "„Je – desto“ reicht nicht.", "Quotient konstant: proportional", "Produkt konstant: antiproportional", "passend auftragen, bis eine Ursprungsgerade entsteht")
        self.sag("Merke: Aus je größer, desto kleiner folgt noch kein bestimmter Zusammenhang.", k, m[0])
        self.sag("Prüfen Sie Quotient oder Produkt, oder linearisieren Sie.", [m[1], m[2]], m[3], pause=.8)
