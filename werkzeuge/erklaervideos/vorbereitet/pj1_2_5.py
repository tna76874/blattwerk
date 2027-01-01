"""PJ1-2.5 Kräfte messen mit der Stromwaage"""
from physik import *


class PJ1_2_5(Physik):
    nummer, titel = "PJ1-2.5", "Kräfte messen mit der Stromwaage"
    kurz, code = "Abi-Training: Eine Messreihe auswerten", "W74HH"

    def inhalt(self):
        groessen(B=FELD, I=STROM, F=KRAFT, b=LAENGE, s=LAENGE, k=ZWEI)
        self.teil("Der Versuch")
        fe = feldraum(-6.1, -2.2, -2.1, -.4, 6, 2, name="B").set_z_index(-1); ra = VGroup(Rectangle(width=2.2, height=2.5, color=DUNKEL, stroke_width=8).move_to(pt(-4.1, -.05))); wa = VGroup(Rectangle(width=1.8, height=.7, color=DUNKEL, stroke_width=4, fill_color=WHITE, fill_opacity=1).move_to(pt(-4.1, 2.35)), text("Kraftmesser", 22).move_to(pt(-4.1, 2.35)), Line(pt(-4.1, 2), pt(-4.1, 1.2), color=DUNKEL, stroke_width=4))
        ip = pfeil((-3.5, -1.3), (-4.7, -1.3), STROM, 8); il = ph("$I$", 34).move_to(pt(-4.1, -1)); fp = vektor((-4.1, -1.35), (0, -1.35), "F", KRAFT, RIGHT); bm = masse((-5.2, -2.25), (-3, -2.25), "$b$", DOWN, LAENGE, 32, .1)
        w = pz("Rähmchen mit $n$ Windungen", "Nur die untere Kante zählt:", "Die Kräfte auf die Seiten heben sich auf.", "Länge im Feld:  $s = n · b$", "$F = B · I · n · b$", x=-1.2, y=1.9, d=.95, g=36)
        self.sag("Ein Drahträhmchen hängt an einem Kraftmesser. Seine untere Kante steckt in einem Magnetfeld.", [wa, ra, w[0]], fe)
        self.sag("Fließt Strom, zieht eine Kraft die untere Kante nach unten. Die Kräfte auf die beiden Seiten heben sich auf.", [ip, il, w[1]], [fp[0], fp[1], w[2]])
        self.sag("Jede der n Windungen trägt die Breite b bei. So lautet die Formel: F ist B mal I mal n mal b.", w[3], w[4], unter="Jede der n Windungen trägt die Breite b bei. So lautet die Formel: F = B · I · n · b.")
        self.teil("Messwerte ins Diagramm")
        I_, Fm = (.2, .4, .6, .8, 1.0), (52, 86, 124, 158, 196); D = Diagramm((0, 1.2, .2), (0, 240, 40), ("$I$ in A", "$F$ in mN"), (-5.9, -2.2), 5.2, 4.3); kz = D.kreuze(I_, Fm); ge = D.gerade(180, 15, ZWEI)
        w = pz("Punkte nicht verbinden!", "Ausgleichsgerade zeichnen:", "etwa gleich viele Punkte", "darüber und darunter", x=.6, y=1.5, d=.9)
        self.sag("Die Messwerte kommen als Kreuze ins Diagramm. Verbinden Sie die Punkte nicht.", D, [kz, w[0]])
        self.sag("Die Punkte liegen fast auf einer Geraden. Zeichnen Sie eine Ausgleichsgerade. Sie gleicht kleine Messfehler aus.", [Create(ge), FadeIn(w[1])], [w[2], w[3]])
        self.teil("Warum nicht durch den Ursprung?")
        D = Diagramm((0, 1.2, .2), (0, 240, 40), ("$I$ in A", "$F$ in mN"), (-5.9, -2.2), 5.2, 4.3); kz = D.kreuze(I_, Fm); ge = D.gerade(180, 15, ZWEI); u = D.gerade(180, 0, GRAU, strich=True); ac = Dot(D.p(0, 15), .11, color=ROT)
        w = pz("Achsenabschnitt: etwa $15 mN$", "auch ohne Strom eine Anzeige", "Der Kraftmesser war nicht", "auf null gestellt.", "systematischer Fehler", x=.6, y=1.8, d=.9)
        self.sag("Die Gerade beginnt nicht im Ursprung. Bei null Ampere zeigt das Gerät schon etwa fünfzehn Millinewton an.", [D, kz, ge], [ac, w[0], w[1]], unter="Die Gerade beginnt nicht im Ursprung. Bei null Ampere zeigt das Gerät schon etwa 15 mN an.")
        self.sag("Wahrscheinlich war der Kraftmesser nicht auf null gestellt. So ein Fehler heißt systematisch. Er verschiebt alle Werte gleich weit.", [w[2], w[3]], [u, w[4]])
        self.sag("Zieht man ihn ab, ist F proportional zu I.")
        self.teil("Aus der Steigung die Flussdichte")
        D = Diagramm((0, 1.2, .2), (0, 240, 40), ("$I$ in A", "$F$ in mN"), (-5.9, -2.2), 5.2, 4.3); ge = D.gerade(180, 15, ZWEI); d1 = [strecke(D.p(.2, 51), D.p(1, 51), STROM, 5), strecke(D.p(1, 51), D.p(1, 195), KRAFT, 5)]; dn = [unterlegt(ph("$ΔI$", 30)).move_to(D.p(.6, 28)), unterlegt(ph("$ΔF$", 30)).move_to(D.p(1.11, 110))]
        w = pz("$k = \\dfrac{ΔF}{ΔI} = \\dfrac{144 mN}{0,8 A} = 180 mN/A$", "$F = B · n · b · I$,  also  $k = B · n · b$", "$n = 60$,   $b = 4 cm$", "$B = \\dfrac{0,18 N/A}{60 · 0,04 m} = 75 mT$", x=.2, y=2, d=1.25, g=34)
        self.sag("Lesen Sie die Steigung an zwei weit entfernten Stellen der Geraden ab, nicht an Messpunkten.", [D, ge], [*d1, *dn])
        self.sag("Die Kraft wächst um einhundertvierundvierzig Millinewton, der Strom um null Komma acht Ampere. Das sind einhundertachtzig Millinewton pro Ampere.", w[0], unter="Die Kraft wächst um 144 mN, der Strom um 0,8 A. Das sind 180 mN pro Ampere.")
        self.sag("Vergleichen Sie mit der Formel: Die Steigung k ist B mal n mal b.", w[1])
        self.sag("Mit sechzig Windungen und vier Zentimeter Breite ergibt sich eine Flussdichte von fünfundsiebzig Millitesla.", w[2], w[3], unter="Mit 60 Windungen und 4 cm Breite ergibt sich eine Flussdichte von 75 mT.")
        self.heft("Ein Rähmchen hat $n = 50$ Windungen und $b = 3 cm$.", "Die Ausgleichsgerade hat die Steigung  $k = 90 mN/A$.", "(1)  Berechnen Sie die Flussdichte $B$.", "(2)  Begründen Sie, dass ein Nullpunktfehler $B$ nicht ändert.")
        self.sag("Jetzt Sie: Rechnen Sie mit der Steigung. Halten Sie das Video dafür an.")
        self.denkpause()
        L = pz("$B = \\dfrac{k}{n · b} = \\dfrac{0,09 N/A}{50 · 0,03 m} = 60 mT$", x=-5.6, y=-1.2, g=40) + pgut("Die Gerade verschiebt sich, ihre Steigung bleibt.", y=-2.4)
        self.sag("Null Komma null neun geteilt durch eins Komma fünf ergibt null Komma null sechs Tesla, also sechzig Millitesla.", L[0], unter="0,09 geteilt durch 1,5 ergibt 0,06 T, also 60 mT.")
        self.sag("Der Nullpunktfehler verschiebt die Gerade nur nach oben oder unten. Die Steigung bleibt gleich und damit auch B.", L[1])
        k, m = self.kasten("Messreihen auswerten", "Kreuze zeichnen, Ausgleichsgerade statt Zickzack", "Steigung ablesen und mit der Formel vergleichen", "Achsenabschnitt: Hinweis auf systematischen Fehler")
        self.sag("Merke: Werten Sie die Steigung der Ausgleichsgeraden aus, nicht einzelne Messwerte.", k, m[0], m[1])
        self.sag("Ein Achsenabschnitt deutet auf einen systematischen Fehler hin.", m[2], pause=.8)
