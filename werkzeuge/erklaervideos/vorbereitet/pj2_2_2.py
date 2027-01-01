"""PJ2-2.2 Interferenz am Doppelspalt"""
from physik import *


class PJ2_2_2(Physik):
    nummer, titel = "PJ2-2.2", "Interferenz am Doppelspalt"
    kurz, code = "Streifen zählen, Wellenlänge bestimmen", "MJ39X"

    def inhalt(self):
        groessen(λ=LAENGE, g=ZWEI, e=DUNKEL, a=FELD, Δs=Y_, α=STROM, k=DUNKEL)
        self.teil("Zwei Spalte, viele Streifen")
        P1, P2 = (-5.4, .8), (-5.4, 0); wa = [Line(pt(-5.4, a), pt(-5.4, b), color=DUNKEL, stroke_width=10) for a, b in ((2.4, .95), (.65, .15), (-.15, -1.6))]; ew = [Line(pt(x, -1.3), pt(x, 2.1), color=GRAU, stroke_width=4) for x in (-6.6, -6.25, -5.9)]; bo = [Arc(r, -60 * DEGREES, 120 * DEGREES, arc_center=pt(*P), color=LAENGE, stroke_width=3) for P in (P1, P2) for r in (.45, .9, 1.35, 1.8)]; sc = Line(pt(-2.2, -1.9), pt(-2.2, 2.6), color=DUNKEL, stroke_width=6)
        st = [Rectangle(width=.5, height=.34, stroke_width=0, fill_color=GELB, fill_opacity=max(.25, 1 - abs(i) * .22)).move_to(pt(-1.85, .4 + i * .68)) for i in range(-3, 4)]; kn = [ph(f"$k = {abs(i)}$", 26).move_to(pt(-1.05, .4 + i * .68)) for i in range(0, 4)]
        w = pz("Jeder Spalt sendet eine Elementarwelle.", "hell:  Berg trifft Berg", "dunkel:  Berg trifft Tal", "$k$:  Ordnung des Maximums", x=-.2, y=1.7, d=.95, g=34)
        self.sag("Laserlicht trifft auf zwei sehr enge Spalte. Von jedem geht eine Kreiswelle aus.", [*ew, *wa], [*bo, w[0]])
        self.sag("Auf dem Schirm sehen Sie helle und dunkle Streifen. Hell ist es dort, wo Berg auf Berg trifft.", [sc, *st, w[1]], w[2])
        self.sag("In der Mitte sind beide Wege gleich lang. Von dort aus zählt man die hellen Streifen: nullte, erste, zweite Ordnung.", [*kn, w[3]])
        self.teil("Der Gangunterschied")
        A, B = pt(-5.6, 1.1), pt(-5.6, -.5); al = 24; rl = 4; r1, r2 = Line(A, polar(A, rl, al), color=LAENGE, stroke_width=4), Line(B, polar(B, rl + .3, al), color=LAENGE, stroke_width=4); H = polar(B, 1.6 * np.sin(al * DEGREES), al); lo = Line(A, H, color=DUNKEL, stroke_width=4); ds = Line(B, H, color=Y_, stroke_width=10); gg = masse((-5.6, -.5), (-5.6, 1.1), "$g$", LEFT, ZWEI, 34, .2); dn = ph("$Δs$", 34).move_to(pt(-4.85, -.65)); wk = Arc(.9, -90 * DEGREES, al * DEGREES, arc_center=A, color=STROM, stroke_width=4); an = ph("$α$", 30).move_to(polar(A, 1.15, -78)); sp = [Dot(q, .1, color=DUNKEL).set_z_index(3) for q in (A, B)]
        w = pz("Der untere Weg ist um $Δs$ länger.", "$\\sin(α) = \\dfrac{Δs}{g}$", "Maximum:  $Δs = k · λ$", "also   $\\sin(α_k) = \\dfrac{k · λ}{g}$", x=-.7, y=1.7, d=1.2, g=36)
        self.sag("Der Schirm ist weit weg. Die beiden Wege zu einem Streifen sind deshalb fast parallel.", [*sp, r1, r2, gg])
        self.sag("Der untere Weg ist etwas länger. Dieses Stück ist der Gangunterschied.", [lo, ds, dn, w[0]])
        self.sag("Im kleinen Dreieck gilt: Sinus Alpha gleich Gangunterschied durch Spaltabstand.", [wk, an, w[1]])
        self.sag("Hell ist es, wenn der Gangunterschied ein Vielfaches der Wellenlänge ist.", w[2], w[3])
        self.teil("Auf dem Schirm messen")
        M, O_, Pk = pt(-5.9, -.8), pt(-1.6, -.8), pt(-1.6, 1.2); gr = [Line(M, O_, color=DUNKEL, stroke_width=4), Line(M, Pk, color=LAENGE, stroke_width=4), Line(pt(-1.6, -1.4), pt(-1.6, 2), color=DUNKEL, stroke_width=6), masse(M, O_, "$e$", DOWN, DUNKEL, 34, .2), masse(O_, Pk, "$a_k$", RIGHT, FELD, 34, .2), Arc(1.1, 0, np.arctan(2 / 4.3), arc_center=M, color=STROM, stroke_width=4), ph("$α_k$", 30).move_to(polar(M, 1.5, 12)), Dot(Pk, .12, color=DUNKEL)]
        w = pz("$\\tan(α_k) = \\dfrac{a_k}{e}$", "kleine Winkel:  $\\sin ≈ \\tan$", "$\\dfrac{k · λ}{g} = \\dfrac{a_k}{e}$", "$λ = \\dfrac{a_k · g}{k · e}$", x=-.1, y=1.8, d=1.2, g=38)
        self.sag("Den Winkel misst man nicht direkt, sondern den Abstand a k von der Mitte und die Entfernung e zum Schirm.", gr, w[0])
        self.sag("Bei kleinen Winkeln sind Sinus und Tangens fast gleich. Dann dürfen Sie beide Gleichungen gleichsetzen.", w[1], w[2])
        self.sag("Umgestellt ergibt sich die Wellenlänge.", w[3])
        self.teil("Ein Beispiel")
        w = pz("$g = <g|0,5 mm>$,   $e = <e|2 m>$,   fünfter Streifen:  $a_5 = <a|12 mm>$", "$λ = \\dfrac{a_5 · g}{5 · e} = \\dfrac{<a|0,012 m> · <g|0,0005 m>}{5 · <e|2 m>}$", "$λ = 6 · 10^{-7} m = 600 nm$", "fünf Streifen statt einem:  kleinerer Ablesefehler", x=-5.6, y=1.8, d=1.25, g=38)
        self.sag("Der fünfte helle Streifen liegt zwölf Millimeter neben der Mitte. Wandeln Sie alles in Meter um.", w[0], w[1], unter="Der fünfte helle Streifen liegt 12 mm neben der Mitte. Wandeln Sie alles in Meter um.")
        self.sag("Die Wellenlänge beträgt sechshundert Nanometer, das ist oranges Licht.", w[2], unter="Die Wellenlänge beträgt 600 nm, das ist oranges Licht.")
        self.sag("Messen Sie immer über mehrere Streifen. Dann fällt der Ablesefehler weniger ins Gewicht.", w[3])
        self.heft("$g = <g|0,25 mm>$,   $e = <e|3 m>$,   $λ = 500 nm$", "(1)  Berechnen Sie $a_1$.", "(2)  Geben Sie $a_1$ bei doppeltem Spaltabstand an.", "(3)  Beschreiben Sie, was blaueres Licht ändert.")
        self.sag("Jetzt Sie: Stellen Sie die Gleichung nach dem Abstand um. Halten Sie das Video dafür an.")
        self.denkpause()
        L = pz("$a_1 = \\dfrac{λ · e}{g} = \\dfrac{5 · 10^{-7} m · <e|3 m>}{<g|2,5 · 10^{-4} m>} = <a|6 mm>$", x=-5.6, y=-1, g=36) + pgut("halb so groß:  $3 mm$", "kleinere Wellenlänge:  Streifen enger", y=-2, d=.75, g=36)
        self.sag("Der erste Streifen liegt sechs Millimeter neben der Mitte.", L[0], unter="Der erste Streifen liegt 6 mm neben der Mitte.")
        self.sag("Beim doppelten Spaltabstand sind es nur drei Millimeter. Und blaues Licht hat eine kleinere Wellenlänge, die Streifen rücken zusammen.", L[1], L[2], unter="Beim doppelten Spaltabstand sind es nur 3 mm. Und blaues Licht hat eine kleinere Wellenlänge, die Streifen rücken zusammen.")
        k, m = self.kasten("Doppelspalt", "Maximum:  $Δs = k · λ$", "$\\dfrac{k · λ}{g} = \\dfrac{a_k}{e}$   für kleine Winkel", "enge Spalte, großes $λ$:  Streifen weit auseinander")
        self.sag("Merke: Helle Streifen entstehen, wenn der Gangunterschied ein Vielfaches der Wellenlänge ist.", k, m[0], m[1])
        self.sag("Kleiner Spaltabstand heißt großer Streifenabstand.", m[2], pause=.8)
