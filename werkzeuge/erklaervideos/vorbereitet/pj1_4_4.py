"""PJ1-4.4 Ein Magnet fällt durch eine Spule"""
from physik import *


class PJ1_4_4(Physik):
    nummer, titel = "PJ1-4.4", "Ein Magnet fällt durch eine Spule"
    kurz, code = "Abi-Training: Ein Spannungsverlauf wird erklärt", "KCA3A"

    def inhalt(self):
        groessen(B=FELD, U=SPANNUNG, Φ=Y_, v=STROM, t=DUNKEL, h=LAENGE)
        ab, zh = .035, .12
        def zt(t): return 4.905 * t * t - zh
        def phi(t): return (1 + (zt(t) / ab) ** 2) ** -1.5
        def us(t): return -(phi(t + 1e-4) - phi(t - 1e-4)) / 2e-4
        gr = max(abs(us(x)) for x in np.linspace(.05, .27, 300))
        self.teil("Der Versuch")
        sp = VGroup(*[ellipse(pt(-4.6, y), 1, farbe=LAENGE, w=6) for y in (-.72, -.6, -.48)]); mg = magnet((-4.6, 2), .5, 1, "unten", 26); vp = vektor((-4, 2.3), (0, -1), "v", STROM, RIGHT); me = VGroup(Circle(.34, color=DUNKEL, stroke_width=4, fill_color=WHITE, fill_opacity=1).move_to(pt(-2.4, -.6)), ph("$<U|'V'>$", 32).move_to(pt(-2.4, -.6))); lt = [leitung((-3.6, -.48), (-3.1, -.3), (-2.4, -.3), (-2.4, -.26)), leitung((-3.6, -.72), (-3.1, -1.1), (-2.4, -1.1), (-2.4, -.94))]
        w = pz("Magnet fällt durch eine flache Spule.", "Gemessen wird $U(t)$.", "Wie sieht die Kurve aus?", x=-1.2, y=1.5, d=1, g=36)
        self.sag("Ein kleiner Magnet fällt durch eine Spule. Ein Messgerät zeichnet die Spannung auf.", [sp, me, *lt, mg, w[0]], [vp, w[1]])
        self.sag("Überlegen Sie kurz selbst: Wie sieht die Kurve aus?", w[2])
        self.sag("Gehen Sie in zwei Schritten vor. Erst der Fluss, dann seine Änderung.", [FadeOut(vp), mg.animate(rate_func=rate_functions.ease_in_quad).move_to(pt(-4.6, -2.6))])
        self.teil("Schritt 1: Der Fluss")
        D1 = Diagramm((.08, .24, .04), (0, 1, 1), ("$t$", "$Φ$"), (-6.1, -1.5), 5.2, 3, gitter=False, zahlen=(False, False)); k1 = D1.kurve(phi, .08, .24, Y_); mm = strecke(D1.p((2 * zh / 9.81) ** .5, 0), D1.p((2 * zh / 9.81) ** .5, 1), GRAU, 4, True)
        w = pz("kommt näher:  $Φ$ wächst", "Mitte der Spule:  $Φ$ am größten", "fällt weiter:  $Φ$ nimmt ab", "schneller geworden:", "fällt steiler als er stieg", x=.1, y=1.7, d=.9, g=36)
        self.sag("Kommt der Magnet näher, gehen immer mehr Feldlinien durch die Spule. Der Fluss wächst.", [D1], [Create(k1, rate_func=linear), FadeIn(w[0])])
        self.sag("In der Mitte ist er am größten. Danach nimmt er wieder ab.", [mm, w[1]], w[2])
        self.sag("Der Magnet wird beim Fallen immer schneller. Darum fällt die Kurve steiler, als sie gestiegen ist.", [w[3], w[4]])
        self.teil("Schritt 2: Die Änderung des Flusses")
        D2 = Diagramm((.08, .24, .04), (-1, 1, 1), ("$t$", "$U$"), (-6.1, -2.2), 5.2, 4.2, gitter=False, zahlen=(False, False)); k2 = D2.kurve(lambda t: us(t) / gr * .95, .08, .24, SPANNUNG, n=220)
        w = pz("$U_{ind} = -n · \\dfrac{ΔΦ}{Δt}$", "$Φ$ wächst:  $U$ negativ", "$Φ$ am größten:  $U = 0$", "$Φ$ nimmt ab:  $U$ positiv", "zweiter Ausschlag:  höher, schmaler", x=-.1, y=2.1, d=.92, g=36)
        self.sag("Die Spannung hängt von der Änderung des Flusses ab. Solange er wächst, ist sie negativ.", [D2, w[0]], [Create(k2, rate_func=linear), FadeIn(w[1])])
        self.sag("In der Mitte ändert sich der Fluss einen Moment lang nicht. Die Spannung ist null.", w[2])
        self.sag("Danach wird sie positiv. Der zweite Ausschlag ist höher und schmaler, denn der Magnet ist schneller.", w[3], w[4])
        self.teil("Ein genauer Blick auf die Flächen")
        D2 = Diagramm((.08, .24, .04), (-1, 1, 1), ("$t$", "$U$"), (-6.1, -2.2), 5.2, 4.2, gitter=False, zahlen=(False, False)); k2 = D2.kurve(lambda t: us(t) / gr * .95, .08, .24, SPANNUNG, n=220); tm = (2 * zh / 9.81) ** .5
        fa = [Polygon(*[D2.p(t, us(t) / gr * .95) for t in np.linspace(a, b, 80)], D2.p(b, 0), D2.p(a, 0), stroke_width=0, fill_color=PETROLHELL, fill_opacity=1).set_z_index(-1) for a, b in ((.08, tm), (tm, .24))]
        w = pz("Beide Flächen sind gleich groß.", "Der Fluss wächst genau so viel,", "wie er danach wieder abnimmt.", x=-.1, y=1.5, d=.95, g=36)
        self.sag("Die Flächen unter beiden Ausschlägen sind gleich groß.", [D2, k2], [*fa, w[0]])
        self.sag("Denn der Fluss wächst genau so viel, wie er danach wieder abnimmt. Hoch und schmal gleicht flach und breit aus.", w[1], w[2])
        self.teil("Die Spule wird kurzgeschlossen")
        w = pz("Jetzt fließt ein Induktionsstrom.", "Lenz:  Er wirkt der Ursache entgegen.", "Der Magnet wird gebremst, vor und hinter der Spule.", "Bewegungsenergie wird zu thermischer Energie.", x=-5.6, y=1.7, d=1, g=38)
        self.sag("Verbindet man die Enden der Spule, fließt ein Strom. Nach Lenz wirkt er der Ursache entgegen.", w[0], w[1])
        self.sag("Der Magnet wird gebremst, beim Annähern und beim Entfernen. In einem dicken Kupferrohr schwebt er fast.", w[2])
        self.sag("Die Energie geht nicht verloren. Sie erwärmt die Spule.", w[3])
        self.heft("Der Versuch wird verändert.", "Beschreiben Sie jeweils den neuen Verlauf von $U(t)$.", "(1)  Der Magnet fällt aus größerer Höhe.", "(2)  Der Magnet wird umgedreht: Südpol unten.")
        self.sag("Jetzt Sie: Denken Sie wieder in zwei Schritten. Halten Sie das Video dafür an.")
        self.denkpause()
        L = pgut("beide Ausschläge höher und schmaler", "Vorzeichen vertauscht: erst positiv, dann negativ", y=-1.1, d=1)
        self.sag("Der Magnet ist schneller, also ändert sich der Fluss schneller. Beide Ausschläge werden höher und schmaler.", L[0])
        self.sag("Umgedreht kehrt sich das Vorzeichen des Flusses um. Damit tauschen auch die Ausschläge ihr Vorzeichen.", L[1])
        k, m = self.kasten("Verläufe erklären", "erst den Fluss $Φ(t)$ skizzieren", "dann seine Steigung ablesen: $U ∼ -\\dfrac{ΔΦ}{Δt}$", "schneller:  höher und schmaler, gleiche Fläche")
        self.sag("Merke: Skizzieren Sie zuerst den Fluss. Seine Steigung liefert die Spannung.", k, m[0], m[1])
        self.sag("Wer schneller fällt, erzeugt höhere, aber kürzere Ausschläge.", m[2], pause=.8)
