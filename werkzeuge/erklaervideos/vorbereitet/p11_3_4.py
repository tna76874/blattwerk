"""P11-3.4 Stöße"""
from physik import *


class P11_3_4(Physik):
    nummer, titel = "P11-3.4", "Stöße"
    kurz, code = "Elastisch oder inelastisch?", "4F3KM"

    def inhalt(self):
        groessen(p=KRAFT, m=ROT, v=GRUEN, u=GRUEN, E=BLAU)
        def wag(x, y, t, b=1.5): return VGroup(Rectangle(width=b, height=.7, color=DUNKEL, stroke_width=4, fill_color=HELL, fill_opacity=1).move_to(pt(x, y)), *[Circle(.15, color=DUNKEL, stroke_width=4, fill_color=WHITE, fill_opacity=1).move_to(pt(x + d * b * .3, y - .48)) for d in (-1, 1)], ph(t, 32).move_to(pt(x, y)))
        self.teil("Zusammen weiter")
        A = [wag(-5.3, 1.1, "$2 kg$"), wag(-2.3, 1.1, "$1 kg$")]; q = [pfeil((-5.3, 1.75), (-3.8, 1.75), GRUEN, 8, .28), pfeil((-3.3, -.55), (-2.3, -.55), GRUEN, 8, .28)]; B = VGroup(wag(-4.1, -1.2, "$2 kg$"), wag(-2.58, -1.2, "$1 kg$")); nn = [ph("$3 m/s$", 32).move_to(pt(-4.6, 2.1)), ph("ruht", 32).move_to(pt(-2.3, 1.75)), ph("$u$ = ?", 34).move_to(pt(-3.95, -.5))]; w = pz("inelastischer Stoß:", "bleiben zusammen", "vorher:  $p = 2 · 3 = 6$", "nachher:  $(2 + 1) · u = 6$", "$u = 2$,  also $2 m/s$", x=-.9, y=1.8, d=.9, g=38)
        self.sag("Ein Wagen fährt auf einen zweiten, der ruht. Sie haken sich ein und fahren zusammen weiter.", [*A, q[0], nn[0], nn[1]], [B, q[1], nn[2], w[0], w[1]])
        self.sag("Der Impuls bleibt erhalten. Vorher sind es sechs.", w[2], unter="Der Impuls bleibt erhalten. Vorher sind es 6.")
        self.sag("Nachher bewegen sich drei Kilogramm. Also fahren sie mit zwei Metern pro Sekunde.", w[3], w[4], unter="Nachher bewegen sich 3 Kilogramm. Also fahren sie mit 2 Metern pro Sekunde.")
        self.teil("Und die Energie?")
        w = pz(r"vorher:  $E = \dfrac{1}{2} · 2 · 3² = 9$,  also $9 J$", r"nachher:  $E = \dfrac{1}{2} · 3 · 2² = 6$,  also $6 J$", "$3 J$ werden zu Wärme und Verformung.", "Impuls bleibt, Bewegungsenergie nicht.", x=-5.6, y=1.7, d=1.3, g=42, bis=6)
        self.sag("Vergleiche die Bewegungsenergie. Vorher sind es neun Joule, nachher nur sechs.", w[0], w[1], unter="Vergleiche die Bewegungsenergie. Vorher sind es 9 Joule, nachher nur 6.")
        self.sag("Drei Joule sind zu Wärme und Verformung geworden.", w[2], unter="3 Joule sind zu Wärme und Verformung geworden.")
        self.sag("Beim inelastischen Stoß bleibt also nur der Impuls erhalten.", w[3])
        self.teil("Aufeinander zu")
        w = pz("Beide $2 kg$:  der eine $4 m/s$, der andere $-1 m/s$", "$p = 2 · 4 + 2 · (-1) = 6$", "$u = 6 : 4 = 1,5$,  also $1,5 m/s$", "Gegenrichtung:  Minus nicht vergessen!", x=-5.6, y=1.6, d=1.1, g=42, bis=6)
        self.sag("Fahren sie aufeinander zu, bekommt eine Geschwindigkeit ein Minus.", w[0])
        self.sag("Acht minus zwei sind sechs. Zusammen haben sie vier Kilogramm, also eins Komma fünf Meter pro Sekunde.", w[1], w[2], unter="8 minus 2 sind 6. Zusammen haben sie 4 Kilogramm, also 1,5 Meter pro Sekunde.")
        self.sag("Das Minus wird oft vergessen. Lege deshalb zuerst die positive Richtung fest.", w[3])
        self.teil("Der elastische Stoß")
        def kug(x, y, f_): return Circle(.38, color=DUNKEL, stroke_width=4, fill_color=f_, fill_opacity=1).move_to(pt(x, y))
        A = [kug(-5.3, 1.2, GELB), kug(-2.9, 1.2, WHITE), pfeil((-4.8, 1.2), (-3.6, 1.2), GRUEN, 8, .28)]; B = [kug(-3.8, -.9, GELB), kug(-2.9, -.9, WHITE), pfeil((-2.4, -.9), (-1.2, -.9), GRUEN, 8, .28)]; nn = [ph(t, 34).move_to(pt(-5.3 if y > 0 else -5.5, y)) for t, y in (("vorher", 2), ("nachher", -.9))]; w = pz("gleiche Massen:", "die Kugeln tauschen", "ihre Geschwindigkeit", "Impuls und Bewegungs-", "energie bleiben gleich", x=-.5, y=1.6, d=.85, g=40)
        self.sag("Bei Billardkugeln ist es anders. Die erste trifft die zweite genau in der Mitte.", [*A, nn[0]])
        self.sag("Sie bleibt stehen, und die zweite rollt mit ihrer Geschwindigkeit weiter.", [*B, nn[1], w[0], w[1], w[2]])
        self.sag("Hier bleiben Impuls und Bewegungsenergie erhalten. Das ist ein elastischer Stoß.", [w[3], w[4]])
        self.teil("Welcher Stoß ist das?")
        r = [["eher elastisch", "eher inelastisch"], ["Billardkugeln", "Auffahrunfall"], ["Magnete, die sich abstoßen", "Knete fällt auf den Boden"], ["Stahlkugeln am Pendel", "Güterwagen kuppeln an"]]; G, Z = tabelle(r, (0, .7), (6.2, 6), .9, 36); w = pz("Knautschzone:  nimmt Energie auf, schützt dich", x=-5.6, y=-1.9, g=42, bis=5.2)
        self.sag("Harte Kugeln und Magnete stoßen fast elastisch.", [G, *Z[0]], [Z[1][0], Z[2][0], Z[3][0]])
        self.sag("Bleibt etwas zusammen oder verformt sich, ist der Stoß inelastisch.", [Z[1][1], Z[2][1], Z[3][1]])
        self.sag("Beim Auto ist das gewollt: Die Knautschzone nimmt Energie auf, damit du sie nicht abbekommst.", w[0])
        self.heft("Auf dem Eis", "Ein Schlitten ($30 kg$, $4 m/s$) fährt auf einen ruhenden", "($50 kg$). Beide bleiben zusammen.", "(1)  Berechne die gemeinsame Geschwindigkeit.", "(2)  Berechne, wie viel Bewegungsenergie fehlt.")
        self.sag("Jetzt du: Halte das Video an und rechne in deinem Heft.")
        self.denkpause()
        L = pz("$u = 30 · 4 : 80 = 1,5$,  also $1,5 m/s$", "$240 J - 90 J = 150 J$", x=-5.6, y=-1.5, d=.85, g=38)
        self.sag("Der Impuls ist einhundertzwanzig. Durch achtzig Kilogramm sind das eins Komma fünf Meter pro Sekunde.", L[0], unter="Der Impuls ist 120. Durch 80 Kilogramm sind das 1,5 Meter pro Sekunde.")
        self.sag("Vorher sind es zweihundertvierzig Joule, nachher neunzig. Also werden einhundertfünfzig Joule umgewandelt.", L[1], unter="Vorher sind es 240 Joule, nachher 90. Also werden 150 Joule umgewandelt.")
        k, m = self.kasten("Stöße", "Impuls bleibt immer erhalten.", "inelastisch:  ein Teil von $E$ wird Wärme", "elastisch:  auch $E$ bleibt erhalten")
        self.sag("Merke: Bei jedem Stoß bleibt der Gesamtimpuls erhalten.", k, m[0])
        self.sag("Nur beim elastischen Stoß bleibt auch die Bewegungsenergie erhalten.", m[1], m[2], pause=.8)
