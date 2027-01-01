"""PJ1-4.1 Induktion im bewegten Leiter"""
from physik import *


class PJ1_4_1(Physik):
    nummer, titel = "PJ1-4.1", "Induktion im bewegten Leiter"
    kurz, code = "Spannung durch Bewegung", "MD4W3"

    def inhalt(self):
        groessen(B=FELD, v=STROM, F=KRAFT, FL=KRAFT, Fel=KRAFT, d=LAENGE, U=SPANNUNG)
        self.teil("Ein Draht bewegt sich")
        fe = feldraum(-6.3, -2, -1.5, 2, 6, 5, name="B"); st = Rectangle(width=.5, height=3, color=DUNKEL, stroke_width=4, fill_color="#dfe5ea", fill_opacity=1).move_to(pt(-5, 0)); le = [ladung((-5, y), r=.16) for y in (1, .2, -.6)]; vp = vektor((-4.7, 1.2), (1.2, 0), "v", STROM, RIGHT, grund=BLAUHELL); fp = vektor((-5, .03), (0, -.45), None, KRAFT)
        w = pz("Kein Strom, nur ein Draht", "Die Elektronen bewegen sich mit.", "Lorentzkraft:  hier nach unten", "unten negativ, oben positiv", "Zwischen den Enden: Spannung $U$", x=-.3, y=1.8, d=.88, g=36)
        self.sag("Ein Draht wird durch ein Magnetfeld gezogen. Es ist keine Batterie angeschlossen.", [fe, st, w[0]], [*le, vp, w[1]])
        self.sag("Im Draht gibt es bewegliche Elektronen. Sie werden mitbewegt, also wirkt auf sie die Lorentzkraft. Mit der linken Hand: nach unten.", [fp, w[2]])
        pl, mi = text("$+$", 44, DUNKEL, True).move_to(pt(-5, 1.25)).set_z_index(5), text("$-$", 44, DUNKEL, True).move_to(pt(-5.45, -1.3)).set_z_index(5)
        self.sag("Die Elektronen sammeln sich am unteren Ende. Dort wird der Draht negativ, oben fehlen Elektronen.", [FadeOut(fp), *[q.animate.move_to(pt(-5 + (i - 1) * .02, -1.3 + i * .36)) for i, q in enumerate(le)], FadeIn(pl), FadeIn(w[3])])
        self.sag("Zwischen den Enden entsteht eine Spannung. Das nennt man Induktion.", w[4])
        self.teil("Wann hört die Trennung auf?")
        w = pz("Lorentzkraft:   $F_L = e · v · B$", "Kraft durch die getrennten Ladungen:   $F_{el} = e · \\dfrac{U}{d}$", "Gleichgewicht:   $e · \\dfrac{U}{d} = e · v · B$", "$U = B · d · v$", x=-5.6, y=2, d=1.25, g=40)
        self.sag("Je mehr Elektronen unten sitzen, desto stärker stoßen sie weitere ab. Es wirkt auch eine elektrische Kraft, und zwar nach oben.", w[0], w[1])
        self.sag("Nach sehr kurzer Zeit sind beide Kräfte gleich groß. Dann verschiebt sich nichts mehr.", w[2])
        self.sag("Die Elementarladung kürzt sich weg. Die Induktionsspannung ist B mal d mal v.", [*schick([w[2]], w[3])])
        self.sag("D ist die Länge des Drahts im Feld. Draht, Feld und Bewegung stehen dabei senkrecht aufeinander.", [hebe(teil(w[3], "d"))], unter="d ist die Länge des Drahts im Feld. Draht, Feld und Bewegung stehen dabei senkrecht aufeinander.")
        self.teil("Ein Stab auf Schienen")
        fe = VGroup(feldraum(-5, -1.3, -1.3, 1.3, 5, 4), ph("$B$", 34).move_to(pt(-1.5, 1.6))); sc = [Line(pt(-5.3, y), pt(-1.1, y), color=DUNKEL, stroke_width=6) for y in (1, -1)]; st = Line(pt(-3.2, 1.25), pt(-3.2, -1.25), color=DUNKEL, stroke_width=12); vp = vektor((-3.1, 0), (1.1, 0), "v", STROM, UP, grund=BLAUHELL); me = VGroup(Circle(.34, color=DUNKEL, stroke_width=4, fill_color=WHITE, fill_opacity=1).move_to(pt(-5.9, 0)), ph("$<U|'V'>$", 32).move_to(pt(-5.9, 0))); lt = [leitung((-5.3, 1), (-5.9, 1), (-5.9, .34)), leitung((-5.3, -1), (-5.9, -1), (-5.9, -.34))]; md = masse((-1.05, -1), (-1.05, 1), "$d$", RIGHT, LAENGE, 34, .12)
        w = pz("$B = 0,5 T$,   $d = 20 cm$", "$v = 3 m/s$", "$U = B · d · v$", "$U = 0,5 T · 0,2 m · 3 m/s$", "$U = 0,3 V$", x=.5, y=1.9, d=.95, g=36)
        self.sag("Ein Metallstab gleitet auf zwei Schienen durch ein Feld. Dazwischen hängt ein Spannungsmesser.", [fe, *sc, st, me, *lt, md], [vp, w[0], w[1]])
        self.sag("Das Feld beträgt null Komma fünf Tesla, der Abstand zwanzig Zentimeter, die Geschwindigkeit drei Meter pro Sekunde. Setzen Sie ein.", w[2], w[3], unter="Das Feld beträgt 0,5 T, der Abstand 20 cm, die Geschwindigkeit 3 m/s. Setzen Sie ein.")
        self.sag("Die Spannung ist null Komma drei Volt.", w[4], unter="Die Spannung ist 0,3 V.")
        self.sag("Ruht der Stab, ist die Spannung null. Denn ohne Bewegung gibt es keine Lorentzkraft.")
        self.heft("Ein $15 cm$ langer Draht bewegt sich senkrecht zum Feld.", "Es gilt  $B = 80 mT$.  Man misst  $24 mV$.", "(1)  Berechnen Sie die Geschwindigkeit.", "(2)  Der Draht bewegt sich nun entlang der Feldlinien.", "Geben Sie die Spannung an.")
        self.sag("Jetzt Sie: Stellen Sie die Formel nach v um. Halten Sie das Video dafür an.")
        self.denkpause()
        L = pz("$v = \\dfrac{U}{B · d} = \\dfrac{0,024 V}{0,08 T · 0,15 m} = 2 m/s$", x=-5.6, y=-1.85, g=36) + pgut("$U = 0$,  keine Lorentzkraft", y=-2.85)
        self.sag("Null Komma null zwei vier geteilt durch null Komma null eins zwei ergibt zwei Meter pro Sekunde.", L[0], unter="0,024 geteilt durch 0,012 ergibt 2 m/s.")
        self.sag("Entlang der Feldlinien wirkt keine Lorentzkraft, also entsteht keine Spannung.", L[1])
        k, m = self.kasten("Bewegter Leiter", "Lorentzkraft trennt die Ladungen im Draht.", "$U = B · d · v$,  wenn alles senkrecht steht", "keine Bewegung quer zum Feld:  keine Spannung")
        self.sag("Merke: Bewegt man einen Leiter quer zum Magnetfeld, entsteht eine Spannung.", k, m[0], m[1])
        self.sag("Schuld daran ist die Lorentzkraft auf die Elektronen.", m[2], pause=.8)
