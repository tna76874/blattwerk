"""MJ1-1.5 Umkehrfunktionen"""
from bausteine import *


class MJ1_1_5(Video):
    nummer, titel = "MJ1-1.5", "Umkehrfunktionen"
    kurz, code = "Den Weg zurückgehen", "XWE49"

    def inhalt(self):
        self.teil("Hin und zurück")
        z = zl("$x = 3$   mal 2, plus 4   ergibt $10$", "$10$   minus 4, durch 2   ergibt $3$", "$y = 2x + 4$", "$x = \\frac{1}{2}(y - 4)$", "Umkehrfunktion:   $y = \\frac{1}{2}(x - 4)$", y=1.9, d=.97, g=42)
        self.sag("Eine Funktion macht aus drei die zehn. Die Umkehrfunktion bringt Sie von zehn zurück zur drei.", z[0], z[1], unter="Eine Funktion macht aus 3 die 10. Die Umkehrfunktion bringt Sie von 10 zurück zur 3.")
        self.sag("Den Term finden Sie so: Lösen Sie die Gleichung nach x auf.", z[2], z[3])
        self.sag("Dann tauschen Sie x und y. Fertig ist die Umkehrfunktion.", z[4])
        self.teil("Spiegeln an der Winkelhalbierenden")
        N = Netz((-4, 4), (-4, 4), .6, ort=(-3.9, -.2)); K1 = N.kurve(lambda x: np.exp(x) - 1, -4, 1.609, ROT); K2 = N.kurve(lambda x: np.log(x + 1), -.9817, 4, BLAU); g_ = N.gerade(1, 0, GRAU, strich=True); n = [N.schild(text("$f$", 34, ROT), 1.2, 3.1, LEFT), N.schild(text("$y = x$", 28, GRAU), -2.9, -2.9, RIGHT)]; r = zl("$f$:   $y = e^{x} - 1$", "$y + 1 = e^{x}$", "$x = \\ln(y + 1)$", "Umkehrfunktion:  $y = \\ln(x + 1)$", x=.1, y=1.9, d=1, g=38); faerbe(r[3], BLAU)
        self.sag("Nehmen wir e hoch x minus eins. Auflösen heißt hier: plus eins, dann logarithmieren.", [N, K1, n[0]], r[0], r[1], r[2], unter="Nehmen wir e hoch x minus 1. Auflösen heißt hier: plus 1, dann logarithmieren.")
        self.sag("Nach dem Tauschen steht da der Logarithmus von x plus eins.", r[3], unter="Nach dem Tauschen steht da der Logarithmus von x plus 1.")
        self.sag("Weil x und y die Rollen tauschen, wird der Graph an der Geraden y gleich x gespiegelt.", [g_, n[1]], Create(K2))
        self.teil("Auch die Mengen tauschen")
        G, Z = tabelle([["", "$x$-Werte", "$y$-Werte"], ["$y = e^{x} - 1$", "alle", "größer als $-1$"], ["$y = \\ln(x + 1)$", "größer als $-1$", "alle"]], (-1, .9), (3.6, 3.4), .9, 36)
        w = zl("waagrechte Asymptote $y = -1$  wird senkrecht:  $x = -1$", y=-1.5, g=36)
        self.sag("Für die Funktion sind alle x erlaubt. Heraus kommen nur Werte über minus eins.", [G, *Z[0]], [*Z[1]], unter="Für die Funktion sind alle x erlaubt. Heraus kommen nur Werte über −1.")
        self.sag("Bei der Umkehrfunktion ist es genau umgekehrt.", [*Z[2]])
        self.sag("Auch die Asymptote wird gespiegelt. Aus einer waagrechten wird eine senkrechte.", w[0])
        self.teil("Nicht jede ist umkehrbar")
        N = Netz((-3, 3), (-1, 5), .66, ort=(-4.2, -.2)); K1 = N.kurve(lambda x: x * x, -2.236, 0, GRAU); K2 = N.kurve(lambda x: x * x, 0, 2.236, ROT); K3 = N.kurve(np.sqrt, 0, 3, BLAU); h_ = N.kurve(lambda x: 4, -3, 3, C_, strich=True); p = [N.punkt(-2, 4, C_), N.punkt(2, 4, C_)]; r = zl(("$y = x^{2}$:   $4$ kommt zweimal vor", ("x2", X_)), "nicht umkehrbar", "nur für $x ≥ 0$:   umkehrbar", "Umkehrfunktion:  $y = \\sqrt{x}$", x=-.9, y=1.8, d=1, g=38); faerbe(r[1], ROT); faerbe(r[3], BLAU)
        self.sag("Bei x Quadrat geht es schief. Zur vier gehören zwei x-Werte: minus zwei und zwei. Welcher soll es sein?", [N, K1, K2], [h_, *p, r[0]], r[1], unter="Bei x² geht es schief. Zur 4 gehören zwei x-Werte: −2 und 2. Welcher soll es sein?")
        self.sag("Nehmen Sie nur den rechten Ast. Dort steigt der Graph überall, und jeder Wert kommt nur einmal vor.", [r[2], FadeOut(K1), FadeOut(p[0]), FadeOut(h_)])
        self.sag("Die Umkehrfunktion ist die Wurzel. Streng monotone Funktionen sind immer umkehrbar.", [Create(K3), FadeIn(r[3])])
        self.heft("Bestimmen Sie die Umkehrfunktion.", "(1)  $y = 5x - 10$     (2)  $y = e^{x} + 3$     (3)  $y = x^{3} - 2$", "Welche $x$-Werte sind bei (2) für die Umkehrfunktion erlaubt?")
        self.sag("Jetzt Sie: Bestimmen Sie die drei Umkehrfunktionen. Halten Sie das Video dafür an.")
        self.denkpause()
        L = gut("$y = \\frac{1}{5}(x + 10)$", "$y = \\ln(x - 3)$   für $x > 3$", "$y = \\sqrt[3]{x + 2}$", y=-.1, d=1.05)
        self.sag("Nach x auflösen und tauschen. Bei der zweiten muss x größer als drei sein.", L[0], L[1], unter="Nach x auflösen und tauschen. Bei der zweiten muss x größer als 3 sein.")
        self.sag("Bei der dritten hilft die dritte Wurzel. Hier sind alle x erlaubt.", L[2])
        k, m = self.kasten("Umkehrfunktion", "Nach $x$ auflösen, dann $x$ und $y$ tauschen", "Graph an $y = x$ spiegeln, Mengen tauschen", "Streng monoton: umkehrbar")
        self.sag("Merke: Die Umkehrfunktion macht die Funktion rückgängig.", k, m[0], m[1])
        self.sag("Das geht nur, wenn jeder y-Wert genau einmal vorkommt.", m[2], pause=.8)
