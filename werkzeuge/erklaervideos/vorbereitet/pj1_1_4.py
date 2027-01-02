"""PJ1-1.4 Der Plattenkondensator"""
from physik import *


class PJ1_1_4(Physik):
    nummer, titel = "PJ1-1.4", "Der Plattenkondensator"
    kurz, code = "Ladung und Energie speichern", "KE9FF"

    def inhalt(self):
        groessen(C=LAENGE, Q=STROM, U=SPANNUNG, W=KRAFT)
        self.teil("Zwei Platten speichern Ladung")
        def platten(x, y, b=2.6, d=1.2, n=4): return VGroup(*[VGroup(Rectangle(width=b, height=.26, color=DUNKEL, stroke_width=4, fill_color=GELB if s > 0 else WHITE, fill_opacity=1).move_to(pt(x, y + s * d / 2)), *[text("$+$" if s > 0 else "$-$", 28, DUNKEL, True).move_to(pt(x - b / 2 + b * (i + .5) / n, y + s * d / 2)) for i in range(n)]) for s in (1, -1)])
        ko = platten(-3.4, 0); lt = [leitung((-3.4, .73), (-3.4, 1.9), (-5.9, 1.9), (-5.9, .2)), leitung((-3.4, -.73), (-3.4, -1.9), (-5.9, -1.9), (-5.9, -.2))]; ba = VGroup(Line(pt(-6.35, .2), pt(-5.45, .2), color=DUNKEL, stroke_width=5), Line(pt(-6.15, -.2), pt(-5.65, -.2), color=DUNKEL, stroke_width=10), text("$+$", 34, DUNKEL, True).move_to(pt(-6.45, .55)), text("$-$", 34, DUNKEL, True).move_to(pt(-6.45, -.55))); fe = [pfeil((-4.4 + i * .5, .43), (-4.4 + i * .5, -.43), FELD, 4, .16) for i in range(5)]
        w = pz("zwei Platten, dazwischen nichts Leitendes", "obere Platte: Ladung $Q$", "untere Platte: Ladung $-Q$", "Spannung doppelt:  $Q$ doppelt", x=-1.3, y=1.5, d=1, g=36)
        self.sag("Ein Kondensator besteht aus zwei Metallplatten, die sich nicht berühren.", [ko[0][0], ko[1][0], w[0]])
        self.sag("An der Batterie wandern Elektronen von der oberen Platte weg und zur unteren hin. Oben fehlen sie nun.", [*lt, ba], [*ko[0][1:], *ko[1][1:], *fe, w[1], w[2]])
        self.sag("Doppelte Spannung bringt die doppelte Ladung auf die Platten.", w[3])
        self.teil("Die Kapazität")
        w = pz("$C = \\dfrac{Q}{U}$,   also   $Q = C · U$", "Einheit Farad:   $1 F = 1 \\,\\dfrac{<Q|'C'>}{<U|'V'>}$", "$C = 100 μF$,   $U = 12 V$", "$Q = 100 · 10^{-6} F · 12 V = 1,2 mC$", x=-5.6, y=1.8, d=1.25, g=42)
        self.sag("Der Quotient aus Ladung und Spannung heißt Kapazität C. Sie gibt an, wie viel Ladung bei einem Volt gespeichert wird.", w[0])
        self.sag("Die Einheit ist Farad. Ein Farad ist sehr viel, oft sind es Mikrofarad.", w[1])
        self.sag("Ein Beispiel: Ein Kondensator mit einhundert Mikrofarad liegt an zwölf Volt.", w[2], unter="Ein Beispiel: Ein Kondensator mit 100 μF liegt an 12 V.")
        self.sag("Er speichert ein Komma zwei Millicoulomb.", w[3], unter="Er speichert 1,2 mC.")
        self.teil("Wovon hängt die Kapazität ab?")
        q = [platten(x, .7, b, d, n) for x, b, d, n in ((-4.8, 2.4, .8, 4), (0, 1.5, 1.4, 3), (4.6, 2.4, .8, 4))]; iso = Rectangle(width=2.4, height=.5, color=DUNKEL, stroke_width=3, fill_color=PETROLHELL, fill_opacity=1).move_to(pt(4.6, .7)); tx = [ph(t, 32).move_to(pt(x, y)) for x, y, t in ((-4.8, 2.1, "große Fläche"), (0, 2.1, "großer Abstand"), (4.6, 2.1, "Kunststoff dazwischen"), (-4.8, -.5, "$C$ größer"), (0, -.5, "$C$ kleiner"), (4.6, -.5, "$C$ größer"))]
        w = pz("$C = ε_0 · ε_r · \\dfrac{A}{d}$", "$ε_r$: Material,  Luft etwa $1$,  Kunststoff zum Beispiel $3$", x=-5.6, y=-1.6, d=1.2, g=38)
        self.sag("Große Platten haben mehr Platz für Ladung, die Kapazität ist größer.", [q[0], tx[0]], tx[3])
        self.sag("Ein größerer Abstand macht sie kleiner.", [q[1], tx[1]], tx[4])
        self.sag("Ein Kunststoff zwischen den Platten vergrößert sie.", [q[2], iso, tx[2]], tx[5])
        self.sag("Alles zusammen steht in dieser Formel: Fläche im Zähler, Abstand im Nenner, das Material als Faktor Epsilon r.", w[0], w[1])
        self.teil("Die gespeicherte Energie")
        D = Diagramm((0, 16, 2), (0, 1.4, .2), ("$U$ in V", "$Q$ in mC"), (-5.8, -2.2), 4.9, 4.3); dr = Polygon(D.p(0, 0), D.p(12, 0), D.p(12, 1.2), color=KRAFT, stroke_width=2, fill_color=KRAFT, fill_opacity=.2); ge = D.gerade(.1, 0, e=12); wn = ph("$W$", 38).move_to(D.p(8.6, .33))
        w = pz("Energie $W$:  Fläche unter der Geraden", "$W = \\dfrac{1}{2} · Q · U = \\dfrac{1}{2} · C · U^{2}$", "$W = \\dfrac{1}{2} · 1,2 mC · 12 V = 7,2 mJ$", x=.3, y=1.5, d=1.35, g=36)
        self.sag("Beim Laden steigt die Spannung mit der Ladung. Die Energie ist die Dreiecksfläche unter der Geraden.", [D, ge], [dr, wn, w[0]])
        self.sag("Darum steht in der Formel der Faktor ein halb.", w[1])
        self.sag("In unserem Beispiel sind es sieben Komma zwei Millijoule.", w[2], unter="In unserem Beispiel sind es 7,2 mJ.")
        self.sag("Die Spannung geht im Quadrat ein. Doppelte Spannung bedeutet vierfache Energie.")
        self.heft("Ein Kondensator hat  $C = 50 μF$  und liegt an  $20 V$.", "(1)  Berechnen Sie Ladung und Energie.", "(2)  Er wird abgetrennt. Dann verdoppelt man den Abstand.", "Geben Sie an, wie sich $Q$, $C$ und $U$ ändern.")
        self.sag("Jetzt Sie: Überlegen Sie bei der zweiten Aufgabe zuerst, was gleich bleiben muss. Halten Sie das Video dafür an.")
        self.denkpause()
        L = pz("$Q = 50 μF · 20 V = 1 mC$", "$W = \\dfrac{1}{2} · 1 mC · 20 V = 10 mJ$", x=-5.6, y=-.9, d=.95) + pgut("$Q$ bleibt,  $C$ halbiert sich,  $U$ verdoppelt sich", y=-2.9)
        self.sag("Die Ladung ist ein Millicoulomb, die Energie zehn Millijoule.", L[0], L[1], unter="Die Ladung ist 1 mC, die Energie 10 mJ.")
        self.sag("Ohne Batterie kann keine Ladung abfließen, sie bleibt gleich. Die halbe Kapazität führt zur doppelten Spannung.", L[2])
        k, m = self.kasten("Kondensator", "$Q = C · U$,   $W = \\dfrac{1}{2} · C · U^{2}$", "$C$ wächst mit der Fläche und sinkt mit dem Abstand.", "abgetrennt:  $Q$ bleibt,   an der Batterie:  $U$ bleibt")
        self.sag("Merke: Ladung ist Kapazität mal Spannung. Die Energie wächst mit dem Quadrat der Spannung.", k, m[0])
        self.sag("Große Fläche und kleiner Abstand ergeben eine große Kapazität.", m[1])
        self.sag("Fragen Sie immer: Ist die Batterie noch angeschlossen?", m[2], pause=.8)
