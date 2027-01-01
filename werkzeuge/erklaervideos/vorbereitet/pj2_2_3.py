"""PJ2-2.3 Gitter und Spektren"""
from physik import *


class PJ2_2_3(Physik):
    nummer, titel = "PJ2-2.3", "Gitter und Spektren"
    kurz, code = "Viele Spalte, scharfe Linien", "AFA7D"

    def inhalt(self):
        groessen(λ=LAENGE, g=ZWEI, e=DUNKEL, a=FELD, Δs=Y_, α=STROM, k=DUNKEL)
        self.teil("Viele Spalte statt zwei")
        def inten(x, N, n=3.0): d = np.pi * x; return 1.0 if abs(np.sin(d)) < 1e-6 else (np.sin(N * d) / (N * np.sin(d))) ** 2
        DD = [Diagramm((-2.5, 2.5, 1), (0, 1, 1), ("$x$", "Helligkeit"), (-6.1, y), 4.7, 1.5, gitter=False, zahlen=(False, False)) for y in (.9, -1.7)]; kk = [VMobject(color=c, stroke_width=5).set_points_as_corners([D.p(x, inten(x, N)) for x in np.linspace(-2.5, 2.5, 700)]) for D, N, c in zip(DD, (2, 8), (LAENGE, STROM))]
        w = pz("oben:  Doppelspalt", "unten:  Gitter mit 8 Spalten", "Maxima an denselben Stellen,", "aber viel schmaler und heller", x=-.6, y=1.7, d=.95, g=38)
        self.sag("Ein optisches Gitter hat sehr viele Spalte im gleichen Abstand. Oben sehen Sie das Muster von zwei Spalten.", [DD[0], kk[0], w[0]])
        self.sag("Mit acht Spalten bleiben die Maxima an denselben Stellen, werden aber viel schmaler.", [DD[1], kk[1], w[1]], [w[2], w[3]])
        self.sag("Der Grund: Schon knapp daneben findet jede Welle eine andere, die sie auslöscht. Nur genau im Maximum helfen alle zusammen.")
        self.teil("Die Gitterkonstante")
        w = pz("$g$:  Abstand benachbarter Spalte", "500 Striche auf $<g|1 mm>$:", "$g = <g|1 mm> : 500 = <g|0,002 mm> = <g|2 μm>$", "$\\sin(α_k) = \\dfrac{k · λ}{g}$,   $\\tan(α_k) = \\dfrac{a_k}{e}$", "Winkel sind groß:  nicht gleichsetzen!", x=-5.6, y=1.9, d=.98, g=38)
        self.sag("Auf einem Gitter steht meist, wie viele Striche auf ein Millimeter kommen. Daraus berechnen Sie den Abstand g.", w[0], w[1], unter="Auf einem Gitter steht meist, wie viele Striche auf 1 mm kommen. Daraus berechnen Sie den Abstand g.")
        self.sag("Bei fünfhundert Strichen sind es zwei Mikrometer.", w[2], unter="Bei 500 Strichen sind es zwei Mikrometer.")
        self.sag("Die Gleichungen kennen Sie vom Doppelspalt. Aber Vorsicht: Die Winkel sind jetzt groß. Sinus und Tangens dürfen Sie nicht mehr gleichsetzen.", w[3], w[4])
        self.teil("Ein Beispiel")
        w = pz("$g = <g|2 μm>$,   $λ = 600 nm$,   $e = <e|1 m>$", "$\\sin(α_1) = \\dfrac{600 nm}{<g|2000 nm>} = 0,3$,   $α_1 ≈ 17,5°$", "$a_1 = e · \\tan(α_1) ≈ <a|0,31 m>$", "höchste Ordnung:  $k ≤ \\dfrac{g}{λ} ≈ 3,3$,   also  $k = 3$", x=-5.6, y=1.8, d=1.2, g=38)
        self.sag("Rechnen Sie in zwei Schritten. Zuerst der Winkel aus dem Sinus: etwa siebzehn Komma fünf Grad.", w[0], w[1], unter="Rechnen Sie in zwei Schritten. Zuerst der Winkel aus dem Sinus: etwa 17,5 Grad.")
        self.sag("Dann der Abstand auf dem Schirm mit dem Tangens: rund einunddreißig Zentimeter.", w[2], unter="Dann der Abstand auf dem Schirm mit dem Tangens: rund 31 cm.")
        self.sag("Der Sinus kann höchstens eins sein. Deshalb gibt es hier nur drei Ordnungen auf jeder Seite.", w[3])
        self.teil("Spektren lesen")
        def spektr(y, lin, t): return VGroup(Rectangle(width=4.6, height=.7, color=DUNKEL, stroke_width=3, fill_color=DUNKEL, fill_opacity=1).move_to(pt(-4, y)), *[Line(pt(-6.3 + 4.6 * (l - 400) / 300, y - .33), pt(-6.3 + 4.6 * (l - 400) / 300, y + .33), color=GELB, stroke_width=5).set_z_index(2) for l in lin], text(t, 28).next_to(pt(-4, y - .35), DOWN, buff=.12))
        S3 = [spektr(1.8, (633,), "Laser"), spektr(.3, (436, 546, 578, 612), "Energiesparlampe"), spektr(-1.2, np.linspace(403, 697, 62), "Glühlampe")]
        w = pz("Jede Farbe hat ihren eigenen Winkel.", "Laser:  eine Linie", "Lampe mit Gas:  einzelne Linien", "Glühlampe:  alle Farben, lückenlos", "Rot liegt außen, Blau innen.", x=-1.2, y=1.9, d=.9, g=36)
        self.sag("Das Maximum hängt von der Wellenlänge ab. Also sortiert ein Gitter Licht nach Farben.", w[0])
        self.sag("Ein Laser ergibt eine einzige Linie. Eine Energiesparlampe zeigt einzelne Linien.", [S3[0], w[1]], [S3[1], w[2]])
        self.sag("Die Glühlampe liefert ein lückenloses Band mit allen Farben. Rot hat die größte Wellenlänge und liegt außen.", [S3[2], w[3]], w[4])
        self.heft("Gitter mit 400 Strichen je Millimeter,  $λ = 450 nm$", "(1)  Berechnen Sie die Gitterkonstante.", "(2)  Berechnen Sie den Winkel $α_1$.", "(3)  Bestimmen Sie die höchste Ordnung.")
        self.sag("Jetzt Sie: Rechnen Sie alles in Nanometern. Halten Sie das Video dafür an.")
        self.denkpause()
        L = pgut("$g = 1 mm : 400 = 2500 nm$", "$\\sin(α_1) = 450 : 2500 = 0,18$,   $α_1 ≈ 10,4°$", "$2500 : 450 ≈ 5,6$,   also  $k = 5$", y=-.9, d=.9, g=36)
        self.sag("Ein Millimeter durch vierhundert sind zweitausendfünfhundert Nanometer.", L[0], unter="Ein Millimeter durch 400 sind 2500 nm.")
        self.sag("Der Sinus ist null Komma eins acht, der Winkel etwa zehn Komma vier Grad.", L[1], unter="Der Sinus ist 0,18, der Winkel etwa 10,4 Grad.")
        self.sag("Zweitausendfünfhundert durch vierhundertfünfzig ist etwa fünf Komma sechs. Die höchste sichtbare Ordnung ist die fünfte.", L[2], unter="2500 durch 450 ist etwa 5,6. Die höchste sichtbare Ordnung ist die fünfte.")
        k, m = self.kasten("Optisches Gitter", "$g$ = 1 mm geteilt durch die Zahl der Striche", "erst $\\sin(α_k) = \\dfrac{k · λ}{g}$,  dann $\\tan(α_k) = \\dfrac{a_k}{e}$", "Gitter trennt Farben:  Rot außen")
        self.sag("Merke: Viele Spalte machen die Maxima schmal und hell.", k, m[0], m[1])
        self.sag("So wird das Gitter zum Messgerät für Wellenlängen.", m[2], pause=.8)
