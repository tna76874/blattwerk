"""PJ2-4.3 Das Spektrum des Wasserstoffs auswerten"""
from physik import *


class PJ2_4_3(Physik):
    nummer, titel = "PJ2-4.3", "Das Spektrum des Wasserstoffs auswerten"
    kurz, code = "Abi-Training: Gitter und Energiestufen verbinden", "94XFE"

    def inhalt(self):
        groessen(λ=LAENGE, g=ZWEI, e=DUNKEL, a=FELD, E=Y_, ΔE=STROM, α=STROM, n=DUNKEL, h=DUNKEL, c=DUNKEL)
        self.teil("Zwei Themen in einer Aufgabe")
        w = pz("Messung:  Gitter mit 500 Strichen je Millimeter", "Schirm:  $e = <e|40 cm>$,  Abstände $a_1$ der Linien", "Plan:", "$a_1$  ergibt Winkel,  Winkel ergibt $λ$,", "$λ$ ergibt Energie,  Energie ergibt Übergang", x=-5.6, y=1.9, d=.95, g=38)
        self.sag("Abituraufgaben verbinden oft mehrere Themen. Hier sind es das Gitter und die Energiestufen.", w[0], w[1])
        self.sag("Machen Sie zuerst einen Plan. Aus dem Abstand folgt der Winkel, daraus die Wellenlänge, daraus die Energie.", w[2], [w[3], w[4]])
        self.teil("Schritt 1: Wellenlänge")
        w = pz("$g = <g|1 mm> : 500 = <g|2000 nm>$,   rote Linie:  $a_1 = <a|13,9 cm>$", "$\\tan(α) = \\dfrac{a_1}{e} = \\dfrac{<a|13,9>}{40}$,   $α ≈ 19,2°$", "$λ = g · \\sin(α) = <g|2000 nm> · 0,328 ≈ 657 nm$", "erst Tangens, dann Sinus", x=-5.6, y=1.8, d=1.15, g=38)
        self.sag("Die rote Linie liegt dreizehn Komma neun Zentimeter neben der Mitte.", w[0], unter="Die rote Linie liegt 13,9 cm neben der Mitte.")
        self.sag("Der Tangens liefert den Winkel, etwa neunzehn Grad.", w[1], unter="Der Tangens liefert den Winkel, etwa 19 Grad.")
        self.sag("In erster Ordnung ist die Wellenlänge Gitterkonstante mal Sinus: rund sechshundertsiebenundfünfzig Nanometer.", w[2], unter="In erster Ordnung ist die Wellenlänge Gitterkonstante mal Sinus: rund 657 nm.")
        self.sag("Runden Sie den Winkel nicht zu früh. Lassen Sie ihn im Rechner stehen.", w[3])
        self.teil("Schritt 2: Energie")
        R = [["Linie", "rot", "türkis", "violett"], ["$a_1$ in cm", "13,9", "10,0", "8,9"], ["$λ$ in nm", "657", "485", "434"], ["$<ΔE|ΔE>$ in eV", "1,89", "2,56", "2,86"]]; F4 = ("", "a", "λ", "ΔE"); G, Z = tabelle([[""] * 4] * 4, (-.5, .9), (3.2, 2.4), .85, 34, False); Z = [[ph(t if j == 0 or i == 0 else f"$<{F4[i]}|{t}>$", 34).move_to(G[i * 4 + j]) for j, t in enumerate(r)] for i, r in enumerate(R)]
        w = pz("$ΔE = \\dfrac{1240 \\;'eV' · 'nm'}{λ}$", x=-5.6, y=-1.65, g=38)
        self.sag("Genauso gehen Sie bei den anderen Linien vor.", [G, *Z[0], *Z[1]], [*Z[2]])
        self.sag("Teilen Sie eintausendzweihundertvierzig durch die Wellenlänge in Nanometern, dann haben Sie die Energie in Elektronvolt.", w[0], [*Z[3]], unter="Teilen Sie 1240 durch die Wellenlänge in Nanometern, dann haben Sie die Energie in Elektronvolt.")
        self.teil("Schritt 3: Übergänge zuordnen")
        V = [(-3.4, 2), (-1.51, 3), (-.85, 4), (-.54, 5)]; Y = lambda e: -1.7 + 3.9 * (e + 3.4) / 2.86; N_ = VGroup(*[VGroup(Line(pt(-5.5, Y(e)), pt(-2.3, Y(e)), color=DUNKEL, stroke_width=5), ph(f"$n = {n}$", 28).next_to(pt(-5.5, Y(e)), LEFT, buff=.12)) for e, n in V]); pf = [pfeil((x, Y(e)), (x, Y(-3.4)), STROM, 6) for x, e in ((-4.9, -1.51), (-3.9, -.85), (-2.9, -.54))]; pn = [schild(ph(f"$<ΔE|{t}>$", 28), GRUND).move_to(pt(x, -.6)) for x, t in ((-4.9, "1,89"), (-3.9, "2,55"), (-2.9, "2,86"))]
        w = pz("$E_n = -13,6 eV · \\dfrac{1}{n^{2}}$", "Alle sichtbaren Linien enden bei $n = 2$.", "rot:  von 3 nach 2", "türkis:  von 4 nach 2", "violett:  von 5 nach 2", x=-1.4, y=1.9, d=.9, g=36)
        self.sag("Berechnen Sie die Stufen und ihre Abstände zur zweiten Stufe.", [N_, w[0]], w[1])
        self.sag("Die rote Linie passt zum Sprung von drei nach zwei, die türkise zu vier nach zwei, die violette zu fünf nach zwei.", [pf[0], pn[0], w[2]], [pf[1], pn[1], w[3]], [pf[2], pn[2], w[4]])
        self.sag("Kleine Abweichungen sind normal. Sie stammen vom Ablesen der Linien.")
        self.teil("Warum nur diese Linien?")
        w = pz("Übergänge nach $n = 1$:  mindestens $<ΔE|10,2 eV>$", "$λ = 1240 : 10,2 \\,'nm' ≈ 122 nm$:  Ultraviolett", "Übergänge nach $n = 3$:  höchstens $<ΔE|1,51 eV>$", "$λ ≥ 821 nm$:  Infrarot", x=-5.6, y=1.7, d=1, g=38)
        self.sag("Wohin gehören die Sprünge in die unterste Stufe? Sie liefern so viel Energie, dass ultraviolettes Licht entsteht.", w[0], w[1])
        self.sag("Sprünge nach drei liefern zu wenig. Ihr Licht ist infrarot. Sichtbar ist nur, was auf der zweiten Stufe endet.", w[2], w[3])
        self.heft("Übergang von $n = 6$ nach $n = 2$", "(1)  Berechnen Sie $ΔE$.", "(2)  Berechnen Sie die Wellenlänge.", "(3)  Beurteilen Sie, ob man die Linie sehen kann.")
        self.sag("Jetzt Sie: Sichtbar ist Licht ab etwa dreihundertachtzig Nanometer. Halten Sie das Video dafür an.", unter="Jetzt Sie: Sichtbar ist Licht ab etwa 380 nm. Halten Sie das Video dafür an.")
        self.denkpause()
        L = pgut("$E_6 ≈ -0,38 eV$,   $ΔE ≈ 3,02 eV$", "$λ = 1240 : 3,02 \\,'nm' ≈ 410 nm$", "gerade noch sichtbar, violett", y=-.95, d=.9, g=36)
        self.sag("Die sechste Stufe liegt bei minus null Komma drei acht Elektronenvolt, die Differenz ist drei Komma null zwei Elektronenvolt.", L[0], unter="Die sechste Stufe liegt bei minus 0,38 eV, die Differenz ist 3,02 eV.")
        self.sag("Die Wellenlänge beträgt etwa vierhundertzehn Nanometer.", L[1], unter="Die Wellenlänge beträgt etwa 410 nm.")
        self.sag("Das ist größer als dreihundertachtzig Nanometer. Man sieht die Linie, wenn auch schwach.", L[2], unter="Das ist größer als 380 nm. Man sieht die Linie, wenn auch schwach.")
        k, m = self.kasten("Spektren auswerten", "Abstand, Winkel, Wellenlänge, Energie, Übergang", "$λ = g · \\sin(α)$,   $ΔE = \\dfrac{h · c}{λ}$", "sichtbare Linien enden bei $n = 2$")
        self.sag("Merke: Machen Sie bei langen Aufgaben zuerst einen Plan.", k, m[0], m[1])
        self.sag("Prüfen Sie am Ende, ob Farbe und Energie zusammenpassen.", m[2], pause=.8)
