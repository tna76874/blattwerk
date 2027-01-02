"""PJ1-2.2 Kraft auf Leiter und Flussdichte"""
from physik import *


class PJ1_2_2(Physik):
    nummer, titel = "PJ1-2.2", "Kraft auf Leiter und Flussdichte"
    kurz, code = "Drei Finger und eine Formel", "4J4AD"

    def inhalt(self):
        groessen(B=FELD, I=STROM, F=KRAFT, s=LAENGE)
        self.teil("Ein Draht im Magnetfeld")
        fe = feldraum(-6, -1.6, -2, 1.9, 5, 4, name="B"); dr = Line(pt(-4, -2.9), pt(-4, 2.5), color=DUNKEL, stroke_width=9); ip = vektor((-4, -2.9), (0, .9), "I", STROM, RIGHT); fp = vektor((-4, .15), (1.25, 0), "F", KRAFT, UP, grund=BLAUHELL); mp = [text("$-$", 40, DUNKEL, True).move_to(pt(-4.45, -2.7)), text("$+$", 40, DUNKEL, True).move_to(pt(-4.45, 2.35))]
        w = pz("Feld $B$: in die Ebene hinein", "Strom $I$: Elektronen nach oben", "Kraft $F$: nach rechts", "Kein Strom, keine Kraft.", x=-.6, y=1.5, d=1)
        self.sag("Ein Draht führt durch ein Magnetfeld. Die Kreuze bedeuten: Das Feld zeigt in das Bild hinein.", [fe, w[0]], dr)
        self.sag("Schaltet man den Strom ein, fließen Elektronen vom Minuspol zum Pluspol. Auf den Draht wirkt nun eine Kraft. Sie steht senkrecht auf dem Draht und senkrecht auf den Feldlinien.", [ip, *mp, w[1]], [GrowArrow(fp[0]), fp[1], w[2]])
        self.sag("Ohne Strom gibt es keine Kraft.", w[3])
        self.teil("Die Drei-Finger-Regel")
        ha = hand((-4.3, -.5), e=.74); w = pz("linke Hand, physikalische Stromrichtung", "Daumen:  Ursache, die Elektronen ($I$)", "Zeigefinger:  Vermittlung, das Feld $B$", "Mittelfinger:  Wirkung, die Kraft $F$", x=-.5, y=1.6, d=1, g=34)
        self.sag("Die Richtung der Kraft finden Sie mit der linken Hand. Spreizen Sie drei Finger so, dass sie senkrecht aufeinander stehen.", [ha[0], w[0]])
        self.sag("Der Daumen zeigt, wohin die Elektronen fließen, also von Minus nach Plus. Das ist die Ursache.", [*ha[1], w[1]])
        self.sag("Der Zeigefinger zeigt in Feldrichtung. Das Feld vermittelt.", [*ha[2], w[2]])
        self.sag("Der Mittelfinger zeigt dann die Kraft an. Das ist die Wirkung.", [*ha[3], w[3]])
        self.sag("Liegt der Draht parallel zu den Feldlinien, wirkt keine Kraft.")
        self.teil("Wovon hängt die Kraft ab?")
        G, Z = tabelle([["geändert", "Kraft $F$"], ["Strom $I$ doppelt", "doppelt"], ["Länge $s$ im Feld doppelt", "doppelt"], ["stärkerer Magnet", "größer"]], (-3, .6), (5, 2), .85, 32)
        Z = [[ph(t, 32, fett=i == 0).move_to(q) for t, q in zip(r, z)] for i, (r, z) in enumerate(zip([["geändert", "Kraft $F$"], ["Strom $I$ doppelt", "doppelt"], ["Länge $s$ im Feld doppelt", "doppelt"], ["stärkerer Magnet", "größer"]], Z))]
        w = pz("$F ∼ I$  und  $F ∼ s$", "$\\dfrac{F}{I · s}$  ist immer gleich.", "$B = \\dfrac{F}{I · s}$", "$1 T = 1 \\,\\dfrac{<F|'N'>}{<I|'A'> · <s|'m'>}$", x=1, y=2.1, d=1.5, g=40)
        self.sag("Messungen zeigen: Doppelter Strom, doppelte Kraft. Doppelte Länge im Feld, doppelte Kraft.", [G, *Z[0], *Z[1]], [*Z[2], w[0]])
        self.sag("Teilt man die Kraft durch Strom und Länge, kommt deshalb immer derselbe Wert heraus. Er hängt nur noch vom Feld ab.", w[1])
        self.sag("Dieser Wert heißt magnetische Flussdichte B. Ein stärkerer Magnet hat ein größeres B.", [*schick([w[1]], w[2]), *[FadeIn(q) for q in Z[3]]])
        self.sag("Die Einheit ist Tesla, also Newton pro Ampere und Meter.", w[3])
        self.teil("Mit der Formel rechnen")
        w = pz("Gegeben:  $B = 0,2 T$,  $I = 3 A$,  $s = 5 cm = 0,05 m$", "$F = B · I · s$", "$F = 0,2 T · 3 A · 0,05 m$", "$F = 0,03 N = 30 mN$", x=-5.6, y=1.9, d=1.1, g=42)
        self.sag("Umgestellt heißt die Formel: F ist B mal I mal s. Sie gilt, wenn der Draht senkrecht zu den Feldlinien liegt.", w[1], unter="Umgestellt heißt die Formel: F = B · I · s. Sie gilt, wenn der Draht senkrecht zu den Feldlinien liegt.")
        self.sag("Ein Beispiel: Auf fünf Zentimeter Länge liegt der Draht in einem Feld von null Komma zwei Tesla. Es fließen drei Ampere.", w[0], unter="Ein Beispiel: Auf 5 cm Länge liegt der Draht in einem Feld von 0,2 T. Es fließen 3 A.")
        self.sag("Setzen Sie die Länge in Metern ein.", [*schick([teil(w[0], "0,2T")], teil(w[2], "0,2T")), *schick([teil(w[0], "3A")], teil(w[2], "3A")), *schick([teil(w[0], "0,05m")], teil(w[2], "0,05m")), FadeIn(ohne(w[2], *teil(w[2], "0,2T"), *teil(w[2], "3A"), *teil(w[2], "0,05m")))])
        self.sag("Die Kraft beträgt null Komma null drei Newton, das sind dreißig Millinewton.", w[3], unter="Die Kraft beträgt 0,03 N, das sind 30 mN.")
        self.heft("Auf $6 cm$ Draht wirkt bei $1,5 A$ die Kraft $18 mN$.", "(1)  Berechnen Sie die Flussdichte $B$.", "(2)  Geben Sie $F$ an, wenn $I$ verdoppelt und $s$ halbiert wird.", "(3)  Der Draht liegt parallel zum Feld. Geben Sie $F$ an.")
        self.sag("Jetzt Sie: Achten Sie auf die Einheiten. Halten Sie das Video dafür an.")
        self.denkpause()
        L = pz("$B = \\dfrac{F}{I · s} = \\dfrac{0,018 N}{1,5 A · 0,06 m} = 0,2 T$", x=-5.6, y=-1.1, g=40) + pgut("weiter $18 mN$", "$F = 0$", y=-2.3, d=.85)
        self.sag("Aus achtzehn Millinewton werden null Komma null eins acht Newton, aus sechs Zentimeter werden null Komma null sechs Meter. Die Flussdichte ist null Komma zwei Tesla.", L[0], unter="Aus 18 mN werden 0,018 N, aus 6 cm werden 0,06 m. Die Flussdichte ist 0,2 T.")
        self.sag("Doppelt und halb gleichen sich aus, die Kraft bleibt. Parallel zum Feld wirkt keine Kraft.", L[1], L[2])
        k, m = self.kasten("Kraft auf einen Leiter", "linke Hand: Daumen $I$, Zeigefinger $B$, Mittelfinger $F$", "$F = B · I · s$,  wenn Leiter und Feld senkrecht stehen", "$B$ beschreibt die Stärke des Felds, Einheit Tesla")
        self.sag("Merke: Drei Finger der linken Hand liefern die Richtung.", k, m[0])
        self.sag("Die Formel F ist B mal I mal s liefert den Betrag.", m[1], m[2], pause=.8, unter="Die Formel F = B · I · s liefert den Betrag.")
