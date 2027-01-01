"""M9-6.2 Stochastische Unabhängigkeit"""
from bausteine import *


class M9_6_2(Video):
    nummer, titel = "M9-6.2", "Stochastische Unabhängigkeit"
    kurz, code = "Ändert das eine das andere?", "X9RJA"

    def inhalt(self):
        rolle(A=X_, B=C_, G=X_, M=C_)
        self.teil("Ändert sich die Wahrscheinlichkeit?")
        r = zl("$P(M) = 110 : 200 = 0,55$", "$P_{G}(M) = 90 : 120 = 0,75$", "$0,75 \\neq 0,55$:   abhängig", "gleich groß:   unabhängig", y=1.9, d=1, g=44); faerbe(r[2], ROT); faerbe(r[3], GRUEN)
        self.sag("In der Schule essen einhundertzehn von zweihundert Jugendlichen in der Mensa. Das sind fünfundfünfzig Prozent.", r[0], unter="In der Schule essen 110 von 200 Jugendlichen in der Mensa. Das sind 55 %.")
        self.sag("Im Ganztag sind es fünfundsiebzig Prozent. Der Ganztag ändert also die Wahrscheinlichkeit.", r[1], unter="Im Ganztag sind es 75 %. Der Ganztag ändert also die Wahrscheinlichkeit.")
        self.sag("Dann heißen die Ereignisse abhängig. Wären beide Werte gleich, wären sie unabhängig.", r[2], r[3])
        self.teil("Die Probe mit dem Produkt")
        def wf(y, A, B):
            V = VGroup()
            for i in range(1, 7): q = Square(.7, color=DUNKEL, stroke_width=4, fill_color=WHITE, fill_opacity=1).move_to(pt(-6.2 + i * .85, y)); V.add(q, text(str(i), 32).move_to(q)); V.add(*[Line(q.get_corner(DL) + DOWN * (.12 + .13 * j), q.get_corner(DR) + DOWN * (.12 + .13 * j), color=f, stroke_width=8) for j, (E_, f) in enumerate(((A, X_), (B, C_))) if i in E_])
            return V
        W1 = wf(1.5, (2, 4, 6), (1, 2)); W2 = wf(-.9, (2, 4, 6), (4, 5, 6)); r = zl("$A$: gerade,  $B$: höchstens 2", "$P(A) · P(B) = \\frac{1}{2} · \\frac{1}{3} = \\frac{1}{6}$", "beides: nur die 2,  also $\\frac{1}{6}$  ✓", x=-.2, y=2, d=.85, g=36); s_ = zl("$A$: gerade,  $B$: größer als 3", "$P(A) · P(B) = \\frac{1}{2} · \\frac{1}{2} = \\frac{1}{4}$", "beides: 4 und 6,  also $\\frac{1}{3}$  ✗", x=-.2, y=-.5, d=.85, g=36, bis=5.3); faerbe(r[2], GRUEN); faerbe(s_[2], ROT)
        self.sag("Es gibt eine schnelle Probe. Ein Würfel: A heißt gerade, B heißt höchstens zwei.", W1, r[0], unter="Es gibt eine schnelle Probe. Ein Würfel: A heißt gerade, B heißt höchstens 2.")
        self.sag("Multipliziere die Wahrscheinlichkeiten: ein Sechstel. Beides zusammen ist nur die zwei, auch ein Sechstel. Unabhängig!", r[1], r[2], unter="Multipliziere die Wahrscheinlichkeiten: ein Sechstel. Beides zusammen ist nur die 2, auch ein Sechstel. Unabhängig!")
        self.sag("Jetzt ist B: größer als drei. Das Produkt ist ein Viertel.", W2, s_[0], s_[1], unter="Jetzt ist B: größer als 3. Das Produkt ist ein Viertel.")
        self.sag("Beides trifft auf vier und sechs zu, das ist ein Drittel. Also abhängig.", s_[2], unter="Beides trifft auf 4 und 6 zu, das ist ein Drittel. Also abhängig.")
        self.teil("Mit und ohne Zurücklegen")
        ku = lambda y, n: VGroup(*[kugel("", pt(-5.9 + i * .62, y), X_ if i < n else C_, r=.25) for i in range(5)]); k1, k2 = ku(1.5, 3), ku(-.5, 3); r = zl("mit Zurücklegen", "2. Zug blau: wieder $\\frac{3}{5}$,  unabhängig", x=-2.4, y=1.9, d=.85, g=38); s_ = zl("ohne Zurücklegen", "nach blau nur noch $\\frac{2}{4}$,  abhängig", x=-2.4, y=-.1, d=.85, g=38); faerbe(r[1][-10:], GRUEN); faerbe(s_[1][-9:], ROT)
        self.sag("In einer Urne sind drei blaue und zwei orange Kugeln. Du ziehst zweimal.", k1, r[0])
        self.sag("Legst du die Kugel zurück, ist alles wie vorher. Der zweite Zug ist unabhängig vom ersten.", r[1])
        self.sag("Ohne Zurücklegen fehlt eine Kugel. Dann hängt der zweite Zug vom ersten ab.", k2, s_[0], [s_[1], k2[2].animate.set_opacity(.15)])
        self.teil("Eine Tafel ergänzen")
        G, Z = tabelle([["", "$B$", "nicht $B$", ""], ["$A$", "0,14", "0,56", "0,7"], ["nicht $A$", "0,06", "0,24", "0,3"], ["", "0,2", "0,8", "1"]], (-2.6, .8), (2.1, 1.7, 2.1, 1.7), .8, 34); w = zl("unabhängig:   $0,7 · 0,2 = 0,14$", y=-1.7, g=40)
        self.sag("Weißt du, dass A und B unabhängig sind, reichen zwei Werte: null Komma sieben und null Komma zwei.", [G, *Z[0], Z[1][0], Z[2][0]], Z[1][3], Z[3][1], Z[3][3], unter="Weißt du, dass A und B unabhängig sind, reichen zwei Werte: 0,7 und 0,2.")
        self.sag("Das Feld für beides ist das Produkt: null Komma eins vier.", [w[0], Z[1][1]], unter="Das Feld für beides ist das Produkt: 0,14.")
        self.sag("Alle anderen Felder ergänzt du über die Summen.", Z[1][2], Z[2][1], Z[2][3], [Z[3][2], Z[2][2]])
        self.heft("Prüfe auf Unabhängigkeit.", "(1)  $P(A) = 0,3$,  $P(B) = 0,6$,  beides: $0,18$", "(2)  Würfel:  $A$: gerade,  $B$: kleiner als 5")
        self.sag("Jetzt du: Prüfe beide Fälle mit dem Produkt. Halte das Video dafür an.")
        self.denkpause()
        L = gut("$0,3 · 0,6 = 0,18$:   unabhängig", "$\\frac{1}{2} · \\frac{2}{3} = \\frac{1}{3}$,   beides: 2 und 4, also $\\frac{1}{3}$:   unabhängig", y=-.2, d=1.1, g=38)
        self.sag("Null Komma drei mal null Komma sechs ist genau null Komma eins acht. Die Ereignisse sind unabhängig.", L[0], unter="0,3 mal 0,6 ist genau 0,18. Die Ereignisse sind unabhängig.")
        self.sag("Beim Würfel ist das Produkt ein Drittel. Zwei und vier sind auch ein Drittel. Wieder unabhängig.", L[1], unter="Beim Würfel ist das Produkt ein Drittel. 2 und 4 sind auch ein Drittel. Wieder unabhängig.")
        k, m = self.kasten("Unabhängigkeit", "$A$ und $B$ unabhängig: $P_{A}(B) = P(B)$", "Probe:  $P(A) · P(B)$ = Wahrscheinlichkeit für beides")
        self.sag("Merke: Unabhängig heißt, das eine ändert die Wahrscheinlichkeit des anderen nicht.", k, m[0])
        self.sag("Prüfen kannst du es mit dem Produkt.", m[1], pause=.8)
