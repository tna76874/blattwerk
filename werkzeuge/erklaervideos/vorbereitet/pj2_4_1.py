"""PJ2-4.1 Linienspektren und Energieniveaus"""
from physik import *


class PJ2_4_1(Physik):
    nummer, titel = "PJ2-4.1", "Linienspektren und Energieniveaus"
    kurz, code = "Warum Atome nur bestimmte Farben senden", "H39C3"

    def inhalt(self):
        groessen(E=Y_, ΔE=STROM, λ=LAENGE, f=ZWEI, h=DUNKEL, c=DUNKEL, n=DUNKEL)
        def niveaus(x0, x1, y0, h, W, g=28):
            """Energiestufen [(Energie, Name, Anzeige)] im Bereich y0 … y0+h, Energie von min bis 0"""
            lo = min(e for e, _, _ in W); Y = lambda e: y0 + h * (e - lo) / (0 - lo) if lo else y0; return Y, VGroup(*[VGroup(Line(pt(x0, Y(e)), pt(x1, Y(e)), color=DUNKEL, stroke_width=5), ph(a, g).next_to(pt(x0, Y(e)), LEFT, buff=.12), ph(b, g).next_to(pt(x1, Y(e)), RIGHT, buff=.12)) for e, a, b in W])
        self.teil("Linien statt Regenbogen")
        def spektr(y, lin, t, dunkel=False): a, b = (GELB, DUNKEL) if dunkel else (DUNKEL, GELB); return VGroup(Rectangle(width=4.6, height=.7, color=DUNKEL, stroke_width=3, fill_color=a, fill_opacity=1).move_to(pt(-4, y)), *[Line(pt(-6.3 + 4.6 * (l - 400) / 300, y - .33), pt(-6.3 + 4.6 * (l - 400) / 300, y + .33), color=b, stroke_width=5).set_z_index(2) for l in lin], text(t, 26).next_to(pt(-4, y - .35), DOWN, buff=.12))
        S3 = [spektr(1.8, (), "Glühlampe", True), spektr(.3, (410, 434, 486, 656), "Wasserstoff leuchtet"), spektr(-1.2, (410, 434, 486, 656), "weißes Licht durch Wasserstoff", True)]
        w = pz("Glühlampe:  alle Farben", "leuchtendes Gas:  einzelne helle Linien", "Licht durch kaltes Gas:", "dunkle Linien, an denselben Stellen", x=-1.1, y=1.8, d=.95, g=36)
        self.sag("Eine Glühlampe sendet alle Farben aus. Leuchtender Wasserstoff dagegen nur einige wenige.", [S3[0], w[0]], [S3[1], w[1]])
        self.sag("Schickt man weißes Licht durch das Gas, fehlen genau diese Farben. Es entstehen dunkle Linien an denselben Stellen.", [S3[2], w[2], w[3]])
        self.sag("Jedes Element hat sein eigenes Linienmuster, wie einen Fingerabdruck.")
        self.teil("Energie auf Stufen")
        Y, N_ = niveaus(-5.6, -2.6, -1.7, 3.9, [(-4, "$E_1$", ""), (-1.4, "$E_2$", ""), (0, "$E_3$", "")]); a1 = pfeil((-4.9, Y(-4)), (-4.9, Y(-1.4)), ZWEI, 7); a2 = pfeil((-3.3, Y(-1.4)), (-3.3, Y(-4)), STROM, 7); wl = [welle(-6.6, -5.1, -.6, .12, 3, 0, ZWEI, 4), welle(-3.1, -1.9, -.6, .12, 3, 0, STROM, 4)]
        w = pz("Ein Atom hat nur bestimmte Energiewerte.", "Absorption:  Photon weg, Stufe höher", "Emission:  Stufe tiefer, Photon entsteht", "$ΔE = h · f$", x=-1.3, y=1.8, d=.98, g=36)
        self.sag("Ein Atom kann nicht jede beliebige Energie haben, sondern nur bestimmte Werte, wie Stufen einer Treppe.", [N_, w[0]])
        self.sag("Nimmt es ein passendes Photon auf, steigt es eine Stufe höher. Das heißt Absorption.", [wl[0], a1, w[1]])
        self.sag("Fällt es zurück, sendet es ein Photon aus. Das ist Emission.", [a2, wl[1], w[2]])
        self.sag("Die Energie des Photons ist genau der Unterschied der Stufen.", w[3])
        self.teil("Das Wasserstoffatom")
        Y, N_ = niveaus(-5.5, -3.4, -1.9, 4.2, [(-13.6, "$n = 1$", "$<E|-13,6 \\,'eV'>$"), (-3.4, "$n = 2$", "$<E|-3,40 \\,'eV'>$"), (-1.51, "$n = 3$", "$<E|-1,51 \\,'eV'>$"), (0, "ionisiert", "$<E|0 eV>$")], 26); N_[2].shift(DOWN * .05)
        w = pz("$E_n = -13,6 eV · \\dfrac{1}{n^{2}}$", "$n = 1$:  Grundzustand", "null:  Elektron ist vom Atom getrennt", "$13,6 eV$ nötig zum Ionisieren", x=-.9, y=1.7, d=1.05, g=36)
        self.sag("Für Wasserstoff gibt es eine einfache Formel. Nach oben rücken die Stufen immer enger zusammen.", [N_, w[0]])
        self.sag("Der tiefste Zustand heißt Grundzustand. Die Werte sind negativ, weil man Energie braucht, um das Elektron zu lösen.", w[1], w[2])
        self.sag("Aus dem Grundzustand sind es dreizehn Komma sechs Elektronenvolt.", w[3], unter="Aus dem Grundzustand sind es 13,6 eV.")
        self.teil("Von der Stufe zur Farbe")
        w = pz("Übergang von $n = 3$ nach $n = 2$", "$ΔE = -1,51 eV - (-3,40 \\,<E|'eV'>) = <ΔE|1,89 eV>$", "$λ = \\dfrac{h · c}{ΔE} = \\dfrac{1240 \\;'eV' · 'nm'}{<ΔE|1,89 eV>}$", "$λ ≈ 656 nm$:   rot", x=-5.6, y=1.8, d=1.2, g=40)
        self.sag("Das Elektron fällt von der dritten auf die zweite Stufe.", w[0])
        self.sag("Bilden Sie die Differenz. Achten Sie auf die beiden Minuszeichen.", w[1])
        self.sag("Mit dem Produkt aus h und c in passenden Einheiten geht es schnell: eintausendzweihundertvierzig geteilt durch die Energie in Elektronvolt.", w[2], unter="Mit dem Produkt aus h und c in passenden Einheiten geht es schnell: 1240 geteilt durch die Energie in Elektronvolt.")
        self.sag("Das ergibt sechshundertsechsundfünfzig Nanometer, die rote Linie des Wasserstoffs.", w[3], unter="Das ergibt 656 nm, die rote Linie des Wasserstoffs.")
        self.heft("Wasserstoff, Übergang von $n = 4$ nach $n = 2$", "(1)  Berechnen Sie $E_4$.", "(2)  Berechnen Sie die Wellenlänge.", "(3)  Geben Sie die Energie zum Ionisieren ab $n = 2$ an.")
        self.sag("Jetzt Sie: Gehen Sie genauso vor. Halten Sie das Video dafür an.")
        self.denkpause()
        L = pgut("$E_4 = -13,6 eV : 16 = -0,85 eV$", "$ΔE = 2,55 eV$,   $λ = 1240 : 2,55 \\,'nm' ≈ 486 nm$", "$3,40 eV$", y=-.95, d=.9, g=36)
        self.sag("Vier im Quadrat ist sechzehn. Die vierte Stufe liegt bei minus null Komma acht fünf Elektronenvolt.", L[0], unter="Vier im Quadrat ist 16. Die vierte Stufe liegt bei minus 0,85 eV.")
        self.sag("Die Differenz beträgt zwei Komma fünf fünf Elektronenvolt, das gibt vierhundertsechsundachtzig Nanometer, also türkis.", L[1], unter="Die Differenz beträgt 2,55 eV, das gibt 486 nm, also türkis.")
        self.sag("Von der zweiten Stufe bis null fehlen drei Komma vier Elektronenvolt.", L[2], unter="Von der zweiten Stufe bis null fehlen 3,4 eV.")
        k, m = self.kasten("Linienspektren", "Atome haben feste Energiestufen.", "$ΔE = h · f = \\dfrac{h · c}{λ}$", "gleiche Stufen:  helle und dunkle Linien am selben Ort")
        self.sag("Merke: Die Energie des Photons ist die Differenz zweier Stufen.", k, m[0], m[1])
        self.sag("Darum hat jedes Element sein eigenes Muster.", m[2], pause=.8)
