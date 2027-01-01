"""PJ1-2.4 Magnetfelder überlagern sich"""
from physik import *


class PJ1_2_4(Physik):
    nummer, titel = "PJ1-2.4", "Magnetfelder überlagern sich"
    kurz, code = "Abi-Training: Warum der Kompass falsch zeigt", "N4JCC"

    def inhalt(self):
        groessen(B=FELD, I=STROM, r=LAENGE, BE=FELD, BK=ZWEI, α=Y_)
        self.teil("Zwei Felder, ein Kompass")
        O = pt(-4.6, -1.2); nd = nadel((-4.6, -1.2), 90, .5); e1 = vektor(O, (0, 2.4), "B_E", FELD, LEFT); ka = vektor(O, (1.8, 0), "B_K", ZWEI, DOWN); rs = pfeil(O, O + pt(1.8, 2.4), DUNKEL, 8); h1 = strecke(O + pt(0, 2.4), O + pt(1.8, 2.4), GRAU, 4, True); h2 = strecke(O + pt(1.8, 0), O + pt(1.8, 2.4), GRAU, 4, True)
        w = pz("$B_E$: Feld der Erde, nach Norden", "$B_K$: Feld eines Kabels, nach Osten", "Felder addieren sich wie Kräfte.", "Die Nadel zeigt zum Gesamtfeld.", x=-1, y=1.6, d=1)
        self.sag("Ein Kompass zeigt nach Norden, in Richtung des Erdfelds. Daneben liegt ein Kabel mit Strom.", [nd, GrowArrow(e1[0]), e1[1], w[0]])
        self.sag("Auch das Kabel erzeugt ein Magnetfeld. Hier zeigt es nach Osten.", [GrowArrow(ka[0]), ka[1], w[1]])
        self.sag("Am selben Ort addieren sich beide Felder wie Kräfte, mit einem Parallelogramm. Das nennt man Superposition.", [h1, h2, w[2]], GrowArrow(rs))
        self.sag("Die Nadel dreht sich in die Richtung des Gesamtfelds. Der Kompass zeigt falsch.", [Rotate(nd, -np.arctan(.75), about_point=O), FadeIn(w[3])])
        self.teil("Wie stark ist das Feld des Kabels?")
        dr = kreuz((-4.4, -.3), False, STROM, .24, 5); kr = VGroup(*[VGroup(c := Circle(r, color=ZWEI, stroke_width=4).move_to(pt(-4.4, -.3)), spitze(c, .12, ZWEI)) for r in (.8, 1.7)]); ab = vektor((-4.4, -.3), (1.2, -1.2), None, LAENGE); rn = ph("$r$", 36).move_to(pt(-3.35, -.85))
        w = pz("$B_K = \\dfrac{μ_0 · I}{2π · r}$", "$μ_0 = 1,257 · 10^{-6} Vs/Am$", "$I = 3 A$,  $r = 4 cm$:", "$B_K = \\dfrac{1,257 · 10^{-6} Vs/Am · 3 A}{2π · 0,04 m} ≈ <BK|15 μT>$", x=-1.9, y=2, d=1.2)
        self.sag("Für ein langes gerades Kabel steht die Formel in der Merkhilfe oder im Material. r ist der Abstand vom Kabel.", [dr, kr], [ab, rn, w[0]], unter="Für ein langes gerades Kabel steht die Formel in der Merkhilfe oder im Material. r ist der Abstand vom Kabel.")
        self.sag("My null ist die magnetische Feldkonstante.", w[1], unter="μ₀ ist die magnetische Feldkonstante.")
        self.sag("Bei drei Ampere und vier Zentimeter Abstand ergibt das etwa fünfzehn Mikrotesla. Das ist fast so viel wie das Erdfeld.", w[2], w[3], unter="Bei 3 A und 4 cm Abstand ergibt das etwa 15 μT. Das ist fast so viel wie das Erdfeld.")
        self.teil("Der Winkel der Abweichung")
        O = pt(-5.4, -1.7); e1 = vektor(O, (0, 3.2), None, FELD); ka = vektor(O + pt(0, 3.2), (2.4, 0), None, ZWEI); rs = pfeil(O, O + pt(2.4, 3.2), DUNKEL, 8); wi = Winkel(O, O + UP, O + pt(2.4, 3.2), Y_, None, r=1.1); wn = ph("$α$", 34).move_to(O + pt(.33, .78)); t1 = ph("$20 μT$", 32).next_to(pt(-5.4, 0), LEFT, buff=.12); t2 = ph("$<BK|15 μT>$", 32).next_to(pt(-4.2, 1.5), UP, buff=.15)
        w = pz("$\\tan(α) = \\dfrac{B_K}{B_E} = \\dfrac{<BK|15 μT>}{20 μT} = 0,75$", "$α ≈ 36,9°$", "$B_{ges} = \\sqrt{(20 μT)^{2} + (<BK|15 μT>)^{2}} = <#17324d|25 μT>$", x=-2, y=1.5, d=1.5, g=40)
        self.sag("Das Erdfeld beträgt waagrecht etwa zwanzig Mikrotesla. Setzen Sie beide Pfeile aneinander, entsteht ein rechtwinkliges Dreieck.", [e1, t1], [ka, t2], GrowArrow(rs), unter="Das Erdfeld beträgt waagrecht etwa 20 μT. Setzen Sie beide Pfeile aneinander, entsteht ein rechtwinkliges Dreieck.")
        self.sag("Der Tangens des Winkels ist Gegenkathete durch Ankathete, also fünfzehn durch zwanzig. Der Kompass weicht um fast siebenunddreißig Grad ab.", [wi, wn, w[0]], w[1], unter="Der Tangens des Winkels ist Gegenkathete durch Ankathete, also 15 durch 20. Der Kompass weicht um fast 37° ab.")
        self.sag("Den Betrag des Gesamtfelds liefert der Satz des Pythagoras. Es sind fünfundzwanzig Mikrotesla.", w[2], unter="Den Betrag des Gesamtfelds liefert der Satz des Pythagoras. Es sind 25 μT.")
        self.teil("Kann man das herausrechnen?")
        w = pz("festes Feld, etwa eine magnetische Halterung:", "immer gleich groß, lässt sich abziehen ✓", "Feld eines Kabels:", "ändert sich mit dem Strom $I$,", "lässt sich nicht im Voraus abziehen ✗", x=-5.6, y=1.9, d=.9)
        self.sag("Ein Smartphone kann ein festes Störfeld beim Kalibrieren messen und danach abziehen.", w[0], w[1])
        self.sag("Beim Kabel geht das nicht. Sein Feld ändert sich mit dem Strom.", [w[2], w[3]], w[4])
        self.heft("Erdfeld $20 μT$ nach Norden, Kabelfeld  $<BK|20 μT>$  nach Osten.", "(1)  Bestimmen Sie den Winkel der Abweichung.", "(2)  Der Strom im Kabel verdoppelt sich.", "Berechnen Sie den neuen Winkel.")
        self.sag("Jetzt Sie: Zeichnen Sie zuerst die Pfeile. Halten Sie das Video dafür an.")
        self.denkpause()
        L = pgut("$\\tan(α) = 1$,   $α = 45°$", "$\\tan(α) = 40 : 20 = 2$,   $α ≈ 63,4°$", y=-1.1, d=1)
        self.sag("Beide Felder sind gleich groß, der Winkel ist fünfundvierzig Grad.", L[0], unter="Beide Felder sind gleich groß, der Winkel ist 45°.")
        self.sag("Bei doppeltem Strom verdoppelt sich das Feld des Kabels. Der Winkel wächst auf gut dreiundsechzig Grad, er verdoppelt sich also nicht.", L[1], unter="Bei doppeltem Strom verdoppelt sich das Feld des Kabels. Der Winkel wächst auf gut 63°, er verdoppelt sich also nicht.")
        k, m = self.kasten("Felder überlagern", "Felder am selben Ort als Pfeile addieren", "senkrecht zueinander: Tangens und Pythagoras", "gerades Kabel:  $B = \\dfrac{μ_0 · I}{2π · r}$")
        self.sag("Merke: Magnetfelder addieren sich als Vektoren.", k, m[0])
        self.sag("Stehen sie senkrecht aufeinander, helfen Tangens und Pythagoras.", m[1], m[2], pause=.8)
