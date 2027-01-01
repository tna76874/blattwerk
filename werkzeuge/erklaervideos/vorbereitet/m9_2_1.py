"""M9-2.1 Wurzelziehen und Nullprodukt"""
from bausteine import *


class M9_2_1(Video):
    nummer, titel = "M9-2.1", "Wurzelziehen und Nullprodukt"
    kurz, code = "Quadratische Gleichungen ohne Formel", "3AW4X"

    def inhalt(self):
        self.teil("Wie viele Lösungen?")
        N = Netz((-4, 4), (-2, 6), .54, ort=(-3.8, -.2)); K0 = N.kurve(lambda x: x * x, -2.4, 2.4); G = [N.gerade(0, c, f, strich=True) for c, f in ((4, ROT), (-1, C_))]; p = [N.punkt(-2, 4, ROT), N.punkt(2, 4, ROT), N.punkt(0, 0, GRUEN)]; r = [satz(t, .1, y, g=40) for t, y in (("$x^{2} = 4$:   $x_{1} = -2$,   $x_{2} = 2$", 1.6), ("$x^{2} = 0$:   nur $x = 0$", .5), ("$x^{2} = -1$:   keine Lösung", -.6))]; [faerbe(q[:4 if i < 2 else 5], f) for i, (q, f) in enumerate(zip(r, (ROT, GRUEN, C_)))]
        self.sag("Welche Zahl ergibt quadriert vier? Schau, wo die Normalparabel die Höhe vier hat.", [N, K0], Create(G[0]), unter="Welche Zahl ergibt quadriert 4? Schau, wo die Normalparabel die Höhe 4 hat.")
        self.sag("An zwei Stellen: bei minus zwei und bei zwei. Vergiss die negative Lösung nicht.", [p[0], p[1]], r[0], unter="An zwei Stellen: bei −2 und bei 2. Vergiss die negative Lösung nicht.")
        self.sag("Bei null gibt es nur eine Lösung. Und minus eins erreicht die Parabel nie, denn ein Quadrat ist nicht negativ.", [p[2], r[1]], [Create(G[1]), FadeIn(r[2])], unter="Bei 0 gibt es nur eine Lösung. Und −1 erreicht die Parabel nie, denn ein Quadrat ist nicht negativ.")
        self.teil("Erst umformen, dann Wurzel ziehen")
        z = zl("$3x^{2} - 7 = 20$", "$3x^{2} = 27$", "$x^{2} = 9$", "$x_{1} = -3$,   $x_{2} = 3$", y=1.9, d=1, g=46); u = [text(t, 38, GRAU).move_to(pt(.6, 1.9 - i), aligned_edge=LEFT) for i, t in enumerate(("$|\\,{+}7$", "$|\\,{:}3$", "$|\\,\\sqrt{\\;\\;}$"))]
        self.sag("Kommt x nur als Quadrat vor, räumst du zuerst auf. Plus sieben, dann geteilt durch drei.", z[0], [u[0], z[1]], [u[1], z[2]], unter="Kommt x nur als Quadrat vor, räumst du zuerst auf. Plus 7, dann geteilt durch 3.")
        self.sag("Jetzt die Wurzel ziehen. Das gibt zwei Lösungen: minus drei und drei.", [u[2], z[3]], unter="Jetzt die Wurzel ziehen. Das gibt zwei Lösungen: −3 und 3.")
        self.teil("Ein Produkt wird null")
        z = zl(("$(x - 4) · (x + 1) = 0$", ("(x−4)", C_), ("(x+1)", Y_)), y=1.9, g=48); r = [satz("$x - 4 = 0$", -5.6, .5, g=42), satz("$x + 1 = 0$", -.6, .5, g=42), satz("$x_{1} = 4$", -5.6, -.5, g=42), satz("$x_{2} = -1$", -.6, -.5, g=42)]; faerbe(r[0][:3], C_); faerbe(r[1][:3], Y_); w = zl("Ein Produkt ist null, wenn ein Faktor null ist.", y=-1.8, g=38)
        self.sag("Hier steht ein Produkt, und es soll null ergeben. Multipliziere nicht aus!", z[0], unter="Hier steht ein Produkt, und es soll 0 ergeben. Multipliziere nicht aus!")
        self.sag("Ein Produkt ist nur dann null, wenn einer der Faktoren null ist.", w, unter="Ein Produkt ist nur dann 0, wenn einer der Faktoren 0 ist.")
        self.sag("Also schaust du dir jede Klammer einzeln an. Die Lösungen sind vier und minus eins.", [r[0], r[1]], r[2], r[3], unter="Also schaust du dir jede Klammer einzeln an. Die Lösungen sind 4 und −1.")
        self.teil("Ausklammern statt teilen")
        z = zl("$x^{2} = 6x$", "$x^{2} - 6x = 0$", "$x · (x - 6) = 0$", "$x_{1} = 0$,   $x_{2} = 6$", y=1.9, d=1, g=46); w = zl("Nie durch $x$ teilen: Die Lösung 0 geht verloren!", y=-2.1, g=36, farbe=ROT)
        self.sag("Hier möchte man gern durch x teilen. Aber x könnte null sein, und diese Lösung geht dann verloren.", z[0], w, unter="Hier möchte man gern durch x teilen. Aber x könnte 0 sein, und diese Lösung geht dann verloren.")
        self.sag("Besser: alles auf eine Seite bringen und x ausklammern.", z[1], z[2])
        self.sag("Jetzt hilft wieder das Nullprodukt: null und sechs.", z[3], unter="Jetzt hilft wieder das Nullprodukt: 0 und 6.")
        self.heft("Löse die Gleichungen.", "(1)  $2x^{2} + 5 = 37$     (2)  $(x + 7) · (x - 3) = 0$", "(3)  $4x^{2} - 20x = 0$")
        self.sag("Jetzt du: Löse alle drei Gleichungen. Halte das Video dafür an.")
        self.denkpause()
        L = gut("$x^{2} = 16$:   $x_{1} = -4$,   $x_{2} = 4$", "$x_{1} = -7$,   $x_{2} = 3$", "$4x · (x - 5) = 0$:   $x_{1} = 0$,   $x_{2} = 5$", y=0, d=1)
        self.sag("Die erste führt auf x Quadrat ist sechzehn, also minus vier und vier.", L[0], unter="Die erste führt auf x² = 16, also −4 und 4.")
        self.sag("Bei der zweiten liest du ab: minus sieben und drei. Bei der dritten klammerst du vier x aus: null und fünf.", L[1], L[2], unter="Bei der zweiten liest du ab: −7 und 3. Bei der dritten klammerst du 4x aus: 0 und 5.")
        k, m = self.kasten("Ohne Formel lösen", "Nur $x^{2}$: umformen und Wurzel ziehen", "Produkt gleich 0: jeden Faktor null setzen", "$x^{2}$ und $x$ ohne Zahl: ausklammern")
        self.sag("Merke: Kommt x nur als Quadrat vor, ziehst du die Wurzel. Denk an zwei Lösungen.", k, m[0])
        self.sag("Steht ein Produkt gleich null, setzt du jeden Faktor null. Fehlt die Zahl am Ende, klammerst du x aus.", m[1], m[2], pause=.8, unter="Steht ein Produkt gleich 0, setzt du jeden Faktor null. Fehlt die Zahl am Ende, klammerst du x aus.")
