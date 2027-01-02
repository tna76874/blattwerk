"""PJ1-1.2 Elektrische Feldstärke"""
from physik import *


class PJ1_1_2(Physik):
    nummer, titel = "PJ1-1.2", "Elektrische Feldstärke"
    kurz, code = "Wie stark ist das Feld?", "HAH4K"

    def inhalt(self):
        groessen(E=FELD, F=KRAFT, q=STROM, U=SPANNUNG, d=LAENGE)
        self.teil("Kraft und Probeladung")
        X, Y = (2, 4, 6, 8), (.11, .19, .31, .39); D = Diagramm((0, 10, 2), (0, .5, .1), ("$q$ in nC", "$F$ in mN"), (-5.8, -2.2), 5, 4.3); kz = D.kreuze(X, Y); ge = D.gerade(.05, 0, FELD)
        w = pz("gleicher Ort im Feld,", "verschiedene Ladungen $q$", "Messpunkte nahe an einer", "Ursprungsgeraden:  $F ∼ q$", "$\\dfrac{F}{q}$  bleibt gleich.", x=.9, y=1.7, d=.9, g=36)
        self.sag("Wir bringen verschiedene Ladungen an denselben Ort eines Felds und messen jedes Mal die Kraft.", [D, w[0], w[1]], kz)
        self.sag("Die Punkte liegen nahe an einer Ursprungsgeraden. Kraft und Ladung sind proportional.", [Create(ge), FadeIn(w[2]), FadeIn(w[3])])
        self.sag("Der Quotient aus Kraft und Ladung ist also immer gleich. Er hängt nur vom Feld ab.", w[4])
        self.teil("Die Feldstärke")
        w = pz("$E = \\dfrac{F}{q}$", "Richtung:  Kraft auf eine positive Ladung", "$q = 4 nC$,   $F = 0,2 mN$", "$E = \\dfrac{0,2 · 10^{-3} N}{4 · 10^{-9} C} = 50\\,000 \\,\\dfrac{<F|'N'>}{<q|'C'>} = <E|50 \\;'kN/C'>$", x=-5.6, y=1.9, d=1.25, g=42)
        self.sag("Dieser Quotient heißt elektrische Feldstärke E. Sie sagt, wie viel Kraft auf jedes Coulomb wirkt.", w[0])
        self.sag("Ihre Richtung ist die der Kraft auf eine positive Ladung.", w[1])
        self.sag("Ein Beispiel: Auf vier Nanocoulomb wirken null Komma zwei Millinewton.", w[2])
        self.sag("Die Feldstärke beträgt fünfzigtausend Newton pro Coulomb.", w[3])
        self.sag("Eine doppelte Ladung erfährt am selben Ort die doppelte Kraft. Die Feldstärke bleibt dabei gleich.")
        self.teil("Zwischen zwei Platten")
        pl = lambda y, z: VGroup(Rectangle(width=3.8, height=.3, color=DUNKEL, stroke_width=4, fill_color=GELB if z == "+" else WHITE, fill_opacity=1).move_to(pt(-3.7, y)), *[text("$+$" if z == "+" else "$-$", 30, DUNKEL, True).move_to(pt(-5.2 + .75 * i, y)) for i in range(5)])
        fe = [pfeil((-5.3 + i * .64, 1.3), (-5.3 + i * .64, -1.3), FELD, 4, .2) for i in range(6)]; en = schild(ph("$E$", 34), GRUND).move_to(pt(-3.7, -.35)); md = masse((-1.55, -1.35), (-1.55, 1.35), "$d$", RIGHT, LAENGE, 34, .1); lt = [leitung((-5.6, 1.5), (-6.3, 1.5), (-6.3, .35)), leitung((-5.6, -1.5), (-6.3, -1.5), (-6.3, -.35))]; un = ph("$U$", 36).move_to(pt(-6.3, 0))
        w = pz("$E = \\dfrac{U}{d}$", "$U = 300 V$,   $d = 6 mm$", "$E = \\dfrac{300 V}{0,006 m} = 50 kV/m$", "$U$ doppelt:  $E$ doppelt", "$d$ doppelt:  $E$ halb so groß", x=-.2, y=1.9, d=1.05, g=36)
        self.sag("Im homogenen Feld zwischen zwei Platten geht es einfacher. Man braucht nur die Spannung und den Abstand.", [pl(1.5, "+"), pl(-1.5, "−"), *fe, en], [*lt, un, md, w[0]])
        self.sag("Zum Beispiel liegen dreihundert Volt an, der Abstand beträgt sechs Millimeter. Rechnen Sie ihn in Meter um.", w[1], unter="Zum Beispiel liegen 300 V an, der Abstand beträgt 6 mm. Rechnen Sie ihn in Meter um.")
        self.sag("Die Feldstärke ist fünfzig Kilovolt pro Meter.", w[2])
        self.sag("Volt pro Meter und Newton pro Coulomb sind dieselbe Einheit.")
        self.sag("Doppelte Spannung ergibt das doppelte Feld. Doppelter Abstand bei gleicher Spannung halbiert es.", w[3], w[4])
        self.heft("Zwei Platten:  $U = 2 kV$,   $d = 5 mm$", "(1)  Berechnen Sie die Feldstärke.", "(2)  Berechnen Sie die Kraft auf  $q = 3 nC$.", "(3)  $U$ doppelt, $d$ halb:  Geben Sie die Änderung von $E$ an.")
        self.sag("Jetzt Sie: Achten Sie auf die Vorsilben der Einheiten. Halten Sie das Video dafür an.")
        self.denkpause()
        L = pz("$E = \\dfrac{2000 V}{0,005 m} = 400 kV/m$", "$F = q · E = 3 · 10^{-9} C · 400\\,000 \\;<E|'V/m'> = 1,2 mN$", x=-5.6, y=-1.35, d=.9, g=34) + pgut("viermal so groß", y=-3.05)
        self.sag("Zweitausend Volt geteilt durch null Komma null null fünf Meter sind vierhundert Kilovolt pro Meter.", L[0])
        self.sag("Die Kraft ist Ladung mal Feldstärke, also eins Komma zwei Millinewton.", L[1])
        self.sag("Beide Änderungen verdoppeln das Feld. Zusammen ist es viermal so groß.", L[2])
        k, m = self.kasten("Elektrische Feldstärke", "$E = \\dfrac{F}{q}$,  unabhängig von der Probeladung", "Plattenfeld:  $E = \\dfrac{U}{d}$", "Einheit:  $1 \\;'N/C' = 1 \\;'V/m'$")
        self.sag("Merke: Die Feldstärke ist Kraft pro Ladung.", k, m[0])
        self.sag("Zwischen Platten ist sie Spannung durch Abstand.", m[1], m[2], pause=.8)
