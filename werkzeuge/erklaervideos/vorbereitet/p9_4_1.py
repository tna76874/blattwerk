"""P9-4.1 Ausdehnung, Dichte und Kelvin"""
from physik import *


class P9_4_1(Physik):
    nummer, titel = "P9-4.1", "Ausdehnung, Dichte und Kelvin"
    kurz, code = "Was beim Erwärmen passiert", "PA9KT"

    def inhalt(self):
        groessen(m=ROT, V=BLAU, ρ=GRUEN, T=KRAFT, l=LAENGE)
        self.teil("Warm braucht mehr Platz")
        def teil_(x, a): return VGroup(Square(2.4, color=DUNKEL, stroke_width=5, fill_color=WHITE, fill_opacity=1).move_to(pt(x, .2)), *[Circle(.17, color=DUNKEL, stroke_width=3, fill_color=BLAU, fill_opacity=1).move_to(pt(x + a * (i - 1.5), .2 + a * (j - 1.5))) for i in range(4) for j in range(4)])
        A, B = teil_(-4.9, .42), teil_(-1.7, .6); nn = [ph(t, 36).move_to(pt(x, 1.85)) for t, x in (("kalt", -4.9), ("warm", -1.7))]; w = pz("Teilchen bewegen", "sich stärker,", "Abstände werden größer", "Gase:  stark", "Flüssigkeiten:  mittel", "feste Stoffe:  wenig", x=.4, y=1.9, d=.76, g=38)
        self.sag("Alle Stoffe bestehen aus Teilchen, die sich ständig bewegen.", [A, nn[0]])
        self.sag("Erwärmst du den Stoff, bewegen sie sich stärker. Sie brauchen mehr Platz, und der Stoff dehnt sich aus.", [B, nn[1], w[0], w[1], w[2]])
        self.sag("Gase dehnen sich stark aus, Flüssigkeiten weniger, feste Stoffe nur wenig.", w[3], w[4], w[5])
        self.teil("Die Brücke im Sommer")
        br = [VGroup(Rectangle(width=b, height=.4, color=DUNKEL, stroke_width=4, fill_color=GRAU, fill_opacity=1).move_to(pt(x + b / 2, y)), Rectangle(width=1, height=1, color=DUNKEL, stroke_width=4, fill_color=HELL, fill_opacity=1).move_to(pt(-6, y - .2)), Rectangle(width=1, height=1, color=DUNKEL, stroke_width=4, fill_color=HELL, fill_opacity=1).move_to(pt(2.4, y - .2))) for x, b, y in ((-5.4, 6.9, 1.7), (-5.4, 7.2, .1))]; nn = [links(ph(t, 30), 3.15, y) for t, y in (("Winter: große Fuge", 1.6), ("Sommer: kleine Fuge", 0))]; w = pz("$1 m$ Stahl wird bei $1 K$ um $0,012 mm$ länger.", "$200 m$ und $40 K$:  $0,012 · 200 · 40 = 96$,  also $96 mm$", x=-5.6, y=-1.3, d=.95, g=40, bis=6.4)
        self.sag("Auch Brücken dehnen sich aus. Deshalb haben sie Lücken, die Dehnungsfugen.", [br[0], nn[0]])
        self.sag("Im Sommer ist die Brücke länger und die Fuge schmaler.", [br[1], nn[1]])
        self.sag("Ein Meter Stahl wird bei jedem Grad nur null Komma null eins zwei Millimeter länger.", w[0], unter="Ein Meter Stahl wird bei jedem Grad nur 0,012 Millimeter länger.")
        self.sag("Bei zweihundert Metern und vierzig Grad Unterschied sind es aber fast zehn Zentimeter!", w[1], unter="Bei 200 Metern und 40 Grad Unterschied sind es aber fast 10 Zentimeter!")
        self.teil("Die Kelvin-Skala")
        def skala(x, n, zs, f): return VGroup(Line(pt(x, -2.4), pt(x, 1.9), color=DUNKEL, stroke_width=7), ph(n, 38, fett=True).move_to(pt(x, 2.3)), *[Line(pt(x - .15, y), pt(x + .15, y), color=DUNKEL, stroke_width=5) for _, y in zs], *[ph(f"${t}$", 34, f).next_to(pt(x, y), LEFT if x < -4 else RIGHT, buff=.3) for t, y in zs])
        Y = [-2.2, .2, 1.5]; C_s = skala(-4.6, "°C", list(zip(("-273", "0", "100"), Y)), DUNKEL); Ks = skala(-3.1, "K", list(zip(("0", "273", "373"), Y)), KRAFT); ve = [DashedLine(pt(-4.45, y), pt(-3.25, y), color=GRAU, stroke_width=3) for y in Y]; w = pz("tiefste Temperatur:", "$-273$ °C $= 0 K$", "°C in K:  $+ 273$", "K in °C:  $- 273$", "$25$ °C $= 298 K$", x=-.3, y=1.7, d=.9, g=42)
        self.sag("Je kälter, desto langsamer die Teilchen. Bei minus zweihundertdreiundsiebzig Grad Celsius ist Schluss. Kälter geht es nicht.", [C_s, w[0]], unter="Je kälter, desto langsamer die Teilchen. Bei minus 273 Grad Celsius ist Schluss. Kälter geht es nicht.")
        self.sag("Dort beginnt die Kelvin-Skala. Deshalb gibt es keine negativen Kelvin.", [Ks, *ve, w[1]])
        self.sag("Zu Celsius addierst du zweihundertdreiundsiebzig, dann hast du Kelvin. Zurück subtrahierst du.", w[2], w[3], unter="Zu Celsius addierst du 273, dann hast du Kelvin. Zurück subtrahierst du.")
        self.sag("Fünfundzwanzig Grad Celsius sind zweihundertachtundneunzig Kelvin. Die Schritte sind gleich groß.", w[4], unter="25 Grad Celsius sind 298 Kelvin. Die Schritte sind gleich groß.")
        self.teil("Die Dichte")
        f = pz(r"$ρ = \dfrac{m}{V}$", x=-5.6, y=1.3, g=54); e = pz("$ρ$ (rho):  Dichte", "$m$:  Masse", "$V$:  Volumen", x=-.6, y=2, d=.8, g=38); w = pz("$540 g$ und $200$ cm³:", r"$ρ = \dfrac{540}{200} = 2,7$,  also $2,7 g/cm³$:  Aluminium", "warme Luft:  größeres $V$, gleiches $m$, kleineres $ρ$", x=-5.6, y=-.5, d=1.05, g=42, bis=6)
        self.sag("Die Dichte sagt, wie viel Masse in einem bestimmten Volumen steckt: Masse durch Volumen.", [f[0], e[0], e[1], e[2]])
        self.sag("Fünfhundertvierzig Gramm in zweihundert Kubikzentimetern ergeben zwei Komma sieben Gramm pro Kubikzentimeter. Das ist Aluminium.", w[0], w[1], unter="540 Gramm in 200 Kubikzentimetern ergeben 2,7 Gramm pro Kubikzentimeter. Das ist Aluminium.")
        self.sag("Beim Erwärmen bleibt die Masse gleich, aber das Volumen wächst. Die Dichte wird kleiner. Deshalb steigt warme Luft auf.", w[2])
        self.heft("Heiß und kalt", "(1)  Gib in der anderen Einheit an:  $-10$ °C  und  $350 K$.", "(2)  Ein Stein hat $390 g$ und $150$ cm³. Berechne die Dichte.")
        self.sag("Jetzt du: Halte das Video an und rechne in deinem Heft.")
        self.denkpause()
        L = pz("$-10 + 273 = 263$,  also $263 K$,   $350 - 273 = 77$,  also $77$ °C", x=-5.6, y=-.9, g=38, bis=6.6) + pz("$ρ = 390 : 150 = 2,6$,  also $2,6 g/cm³$", x=-5.6, y=-2, g=38)
        self.sag("Minus zehn plus zweihundertdreiundsiebzig sind zweihundertdreiundsechzig Kelvin. Dreihundertfünfzig minus zweihundertdreiundsiebzig sind siebenundsiebzig Grad Celsius.", L[0], unter="Minus 10 plus 273 sind 263 Kelvin. 350 minus 273 sind 77 Grad Celsius.")
        self.sag("Dreihundertneunzig durch einhundertfünfzig ist zwei Komma sechs. Der Stein hat zwei Komma sechs Gramm pro Kubikzentimeter.", L[1], unter="390 durch 150 ist 2,6. Der Stein hat 2,6 Gramm pro Kubikzentimeter.")
        k, m = self.kasten("Erwärmen", "Stoffe dehnen sich aus, Gase am stärksten.", "Kelvin gleich Celsius plus $273$", "$ρ = m : V$,  warm heißt kleinere Dichte")
        self.sag("Merke: Beim Erwärmen dehnen sich fast alle Stoffe aus.", k, m[0], m[1])
        self.sag("Dabei wird ihre Dichte kleiner.", m[2], pause=.8)
