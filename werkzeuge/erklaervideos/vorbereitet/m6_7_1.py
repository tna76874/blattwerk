"""M6-7.1 Relative Häufigkeit und Diagramme"""
from bausteine import *


class M6_7_1(Video):
    nummer, titel = "M6-7.1", "Relative Häufigkeit und Diagramme"
    kurz, code = "Anteile vergleichen und zeichnen", "F7MHC"

    def inhalt(self):
        self.teil("Absolut und relativ")
        G, Z = tabelle([["", "Rad", "Bus", "zu Fuß", "Auto"], ["Anzahl", "10", "8", "5", "2"], ["Anteil", "$\\frac{10}{25}$", "$\\frac{8}{25}$", "$\\frac{5}{25}$", "$\\frac{2}{25}$"], ["Prozent", "40 %", "32 %", "20 %", "8 %"]], (-.3, .8), (2, 1.9), .85, 34, farben={1: X_, 2: C_, 3: Y_, 4: GRUEN}); r = zl("25 Kinder:   $\\frac{10}{25} = \\frac{40}{100} = 0,40 = 40$ %", y=-1.9, g=40)
        self.sag("Fünfundzwanzig Kinder einer Klasse: So kommen sie zur Schule. Die Anzahl heißt absolute Häufigkeit.", [G, *Z[0], *[z[0] for z in Z[1:]]], Z[1][1:], unter="25 Kinder einer Klasse: So kommen sie zur Schule. Die Anzahl heißt absolute Häufigkeit.")
        self.sag("Der Anteil an allen heißt relative Häufigkeit. Du teilst die Anzahl durch die Gesamtzahl.", Z[2][1:])
        self.sag("Erweiterst du auf Hundertstel, kannst du Prozent ablesen. Zusammen sind es einhundert Prozent.", r[0], Z[3][1:], unter="Erweiterst du auf Hundertstel, kannst du Prozent ablesen. Zusammen sind es 100 %.")
        self.teil("Wer trifft besser?")
        z = zl("Ali:  12 Treffer bei 20 Würfen", "Jana:  7 Treffer bei 10 Würfen", y=1.9, d=.85, g=40); e = [satz("Ali:  $\\dfrac{12}{20} = 60$ %", -5.6, -.3, g=44), satz("Jana:  $\\dfrac{7}{10} = 70$ %", -.6, -.3, g=44)]; w = zl("Bei verschiedenen Gesamtzahlen: Anteile vergleichen", y=-2, g=36)
        self.sag("Ali hat öfter getroffen. Ist Ali deshalb besser?", z[0], z[1])
        self.sag("Nein, denn Ali hat auch öfter geworfen. Vergleiche die Anteile: sechzig Prozent gegen siebzig Prozent.", e[0], e[1], unter="Nein, denn Ali hat auch öfter geworfen. Vergleiche die Anteile: 60 % gegen 70 %.")
        self.sag("Jana trifft besser. Darum braucht man die relative Häufigkeit.", w)
        self.teil("Ein Streifendiagramm")
        A = []; x = -6
        for p, t, f, h in ((40, "Rad", BLAUFELD, X_), (32, "Bus", OCKERHELL, C_), (20, "zu Fuß", LILAHELL, Y_), (8, "Auto", PETROLHELL, GRUEN)): b = p * .11; A.append(VGroup(Rectangle(width=b, height=1, color=DUNKEL, stroke_width=4, fill_color=f, fill_opacity=1).move_to(pt(x + b / 2, 1)), text(t, 32).move_to(pt(x + b / 2, 1)) if p > 10 else text(t, 30).move_to(pt(x + b / 2 + .1, 1.85)), text(f"{p} %".replace(".", ","), 30, h).move_to(pt(x + b / 2, .15)))); x += b
        r = zl("Streifen 10 cm lang:   1 % ist 1 mm", ("40 % sind 40 mm, also 4 cm", ("40%", X_)), y=-1, d=.9, g=38)
        self.sag("Im Streifendiagramm siehst du alle Anteile am Ganzen. Der Streifen steht für einhundert Prozent.", *A, unter="Im Streifendiagramm siehst du alle Anteile am Ganzen. Der Streifen steht für 100 %.")
        self.sag("Nimm einen Streifen von zehn Zentimeter. Dann ist jedes Prozent ein Millimeter lang.", r[0], r[1], unter="Nimm einen Streifen von 10 cm. Dann ist jedes Prozent 1 mm lang.")
        self.teil("Ein Kreisdiagramm aus Prozenten")
        M = pt(-4.2, -.2); a = 90; S = []
        for t, p, f in (("Rad", 40, BLAUFELD), ("Bus", 32, OCKERHELL), ("zu Fuß", 20, LILAHELL), ("Auto", 8, PETROLHELL)): g = p * 3.6; S.append(VGroup(Sector(radius=1.9, start_angle=(a - g) * DEGREES, angle=g * DEGREES, arc_center=M, fill_color=f, fill_opacity=1, stroke_color=DUNKEL, stroke_width=4), text(t, 28).move_to(polar(M, 1.2 if p > 10 else 2.3, a - g / 2)))); a -= g
        r = zl("100 %  sind  360°", "1 %  ist  3,6°", ("Rad:  $40 · 3,6° = 144°$", ("144°", X_)), "Probe: alle Winkel zusammen 360°", x=-1.1, y=1.5, d=.95, g=38)
        self.sag("Im Kreisdiagramm sind einhundert Prozent der ganze Kreis. Also ist ein Prozent ein Winkel von drei Komma sechs Grad.", r[0], r[1], unter="Im Kreisdiagramm sind 100 % der ganze Kreis. Also ist 1 % ein Winkel von 3,6°.")
        self.sag("Für das Rad sind das vierzig mal drei Komma sechs Grad, also einhundertvierundvierzig Grad. So geht es mit allen weiter.", [S[0], r[2]], S[1], S[2], S[3], unter="Für das Rad sind das 40 · 3,6°, also 144°. So geht es mit allen weiter.")
        self.sag("Zur Probe addierst du die Winkel. Es müssen dreihundertsechzig Grad sein.", r[3], unter="Zur Probe addierst du die Winkel. Es müssen 360° sein.")
        self.heft("(1)  9 von 20 Losen gewinnen: Wie viel Prozent?", "(2)  200 Kinder, 35 % fahren Bus. Wie viele sind das?", "(3)  Welcher Winkel gehört zu 25 %?")
        self.sag("Jetzt du: Löse die drei Aufgaben. Halte das Video dafür an.")
        self.denkpause()
        L = gut("$\\frac{9}{20} = \\frac{45}{100} = 45$ %", "$200 : 100 · 35 = 70$", "$25 · 3,6° = 90°$", y=-.1, d=1)
        self.sag("Erweitere mit fünf: fünfundvierzig Prozent. Von zweihundert Kindern ist ein Prozent genau zwei, also sind fünfunddreißig Prozent siebzig Kinder.", L[0], L[1], unter="Erweitere mit 5: 45 %. Von 200 Kindern ist 1 % genau 2, also sind 35 % 70 Kinder.")
        self.sag("Fünfundzwanzig Prozent sind ein Viertel, also neunzig Grad.", L[2], unter="25 % sind ein Viertel, also 90°.")
        k, m = self.kasten("Häufigkeiten", "Absolut: wie oft etwas vorkommt", "Relativ: Anzahl durch Gesamtzahl", "Streifen: 1 % ist 1 mm     Kreis: 1 % ist 3,6°")
        self.sag("Merke: Die absolute Häufigkeit zählt, die relative gibt den Anteil an.", k, m[0], m[1])
        self.sag("Im Diagramm zeichnest du die Anteile, im Kreis mit drei Komma sechs Grad für jedes Prozent.", m[2], pause=.8, unter="Im Diagramm zeichnest du die Anteile, im Kreis mit 3,6° für jedes Prozent.")
