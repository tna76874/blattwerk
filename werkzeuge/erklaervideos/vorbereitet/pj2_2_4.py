"""PJ2-2.4 Einen Doppelspalt vermessen"""
from physik import *


class PJ2_2_4(Physik):
    nummer, titel = "PJ2-2.4", "Einen Doppelspalt vermessen"
    kurz, code = "Abi-Training: Von der Messreihe zum Spaltabstand", "TEJ3H"

    def inhalt(self):
        groessen(λ=LAENGE, g=ZWEI, e=DUNKEL, a=FELD, m=M_, k=DUNKEL)
        self.teil("Die Aufgabe")
        R = [["Ordnung $k$", "1", "2", "3", "4", "5"], ["$a_k$ in mm", "6,4", "13,1", "19,4", "26,1", "32,6"]]; G, Z = tabelle([[""] * 6] * 2, (-.5, -.15), (2.8, 1.5), .85, 34, False); Z = [[ph(t if j == 0 else f"$<{'a' if i else 'k'}|{t}>$", 34).move_to(G[i * 6 + j]) for j, t in enumerate(r)] for i, r in enumerate(R)]
        w = pz("Laser:  $λ = 650 nm$,   Schirm:  $e = <e|2 m>$", "gesucht:  Spaltabstand $g$", x=-5.6, y=1.9, d=.8, g=38); w2 = pz("Ein Mikroskop ist nicht nötig. Die Streifen verraten $g$.", x=-5.6, y=-1.7, g=36)
        self.sag("Der Abstand zweier winziger Spalte ist unbekannt. Ein Laser und ein Maßband genügen, um ihn zu messen.", w[0], w[1])
        self.sag("Man misst, wie weit die hellen Streifen von der Mitte entfernt sind.", [G, *Z[0], *Z[1]], w2[0])
        self.teil("Welches Diagramm passt?")
        w = pz("$\\dfrac{k · λ}{g} = \\dfrac{a_k}{e}$   nach $a_k$ auflösen", "$a_k = <m|\\dfrac{λ · e}{g}> · k$", "Form:  $y = <m|m> · x$,   eine Ursprungsgerade", "waagrecht $k$,   senkrecht $a_k$", x=-5.6, y=1.8, d=1.2, g=40)
        self.sag("Lösen Sie die bekannte Gleichung nach der gemessenen Größe auf.", w[0], w[1])
        self.sag("Alles vor dem k ist konstant. Das ist eine Ursprungsgerade.", w[2])
        self.sag("Also tragen Sie waagrecht die Ordnung und senkrecht den Abstand auf.", w[3])
        self.teil("Die Gerade auswerten")
        D = Diagramm((0, 6, 1), (0, 40, 10), ("Ordnung $k$", "$a_k$ in mm"), (-6, -2), 4.9, 4.1); kz = D.kreuze((1, 2, 3, 4, 5), (6.4, 13.1, 19.4, 26.1, 32.6)); ge = D.gerade(6.5, 0, M_, 0, 6)
        w = pz("Steigung  $m = <m|6,5 mm>$", "$m = \\dfrac{λ · e}{g}$,   also   $g = \\dfrac{λ · e}{m}$", "$g = \\dfrac{<λ|6,5 · 10^{-7} m> · <e|2 m>}{<m|6,5 · 10^{-3} m>}$", "$g = <g|2 · 10^{-4} m> = <g|0,2 mm>$", x=-.1, y=2, d=1.3, g=36)
        self.sag("Die Punkte liegen auf einer Ursprungsgeraden. Das bestätigt die Gleichung.", [D, kz], Create(ge))
        self.sag("Die Steigung beträgt sechs Komma fünf Millimeter je Ordnung.", w[0], unter="Die Steigung beträgt 6,5 mm je Ordnung.")
        self.sag("Sie enthält den gesuchten Spaltabstand. Stellen Sie um und setzen Sie ein.", w[1], w[2])
        self.sag("Der Abstand beträgt null Komma zwei Millimeter.", w[3], unter="Der Abstand beträgt 0,2 mm.")
        self.teil("Wie genau ist das?")
        w = pz("Ablesefehler  $<a|0,5 mm>$:", "bei $k = 1$:  $0,5$ von $6,4$,  fast $8 %$", "bei $k = 5$:  $0,5$ von $32,6$,  etwa $1,5 %$", "weit außen messen, viele Werte nutzen", x=-5.6, y=1.7, d=1, g=40)
        self.sag("Jeder Streifen ist auf etwa einen halben Millimeter genau ablesbar.", w[0])
        self.sag("Beim ersten Streifen sind das fast acht Prozent, beim fünften nur etwa eineinhalb Prozent.", w[1], w[2])
        self.sag("Messen Sie also weit außen, und nutzen Sie möglichst viele Werte.", w[3])
        self.teil("Zwei beliebte Zusatzfragen")
        w = pz("Ein Spalt wird abgedeckt:", "Die feinen Streifen verschwinden.", "Weißes Licht statt Laser:", "Mitte weiß, daneben farbige Ränder", "blau innen, rot außen", x=-5.6, y=1.8, d=.9, g=40)
        self.sag("Deckt man einen Spalt ab, fehlt die zweite Welle. Ohne sie gibt es keine feinen Streifen mehr.", w[0], w[1])
        self.sag("Bei weißem Licht ist die Mitte weiß, denn dort ist der Gangunterschied für alle Farben null.", w[2], w[3])
        self.sag("Daneben trennen sich die Farben. Blau liegt innen, Rot außen.", w[4])
        self.heft("Anderer Doppelspalt:  $λ = 500 nm$,   $e = <e|2,4 m>$", "Die Steigung der Geraden beträgt $<m|4 mm>$.", "(1)  Berechnen Sie den Spaltabstand.", "(2)  Geben Sie an, wie sich die Steigung bei $e = <e|4,8 m>$ ändert.")
        self.sag("Jetzt Sie: Achten Sie auf die Zehnerpotenzen. Halten Sie das Video dafür an.")
        self.denkpause()
        L = pz("$g = \\dfrac{5 · 10^{-7} m · <e|2,4 m>}{<m|4 · 10^{-3} m>} = <g|3 · 10^{-4} m> = <g|0,3 mm>$", x=-5.6, y=-1.1, g=38) + pgut("Sie verdoppelt sich auf $8 mm$.", y=-2.3)
        self.sag("Der Spaltabstand beträgt null Komma drei Millimeter.", L[0], unter="Der Spaltabstand beträgt 0,3 mm.")
        self.sag("Der doppelte Schirmabstand verdoppelt alle Abstände, also auch die Steigung.", L[1])
        k, m = self.kasten("Messreihe auswerten", "Gleichung nach der gemessenen Größe auflösen", "Steigung  $m = \\dfrac{λ · e}{g}$", "weit außen messen:  kleinerer relativer Fehler")
        self.sag("Merke: Die Gleichung sagt Ihnen, welches Diagramm eine Gerade ergibt.", k, m[0], m[1])
        self.sag("Die Steigung liefert die gesuchte Größe.", m[2], pause=.8)
