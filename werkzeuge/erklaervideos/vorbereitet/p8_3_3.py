"""P8-3.3 Diagramme lesen und zeichnen"""
from physik import *


class P8_3_3(Physik):
    nummer, titel = "P8-3.3", "Diagramme lesen und zeichnen"
    kurz, code = "Zeit nach rechts, Ort nach oben", "J7JAH"

    def inhalt(self):
        groessen(s=LAENGE, t=BLAU, v=KRAFT)
        self.teil("Das Diagramm lesen")
        D = Diagramm((0, 14, 2), (0, 50, 10), ("$t$ in s", "$s$ in m"), (-5.8, -2.2), 6, 4.1); z = [D.zug(a, b, farbe=DUNKEL) for a, b in (((0, 0), (4, 40)), ((4, 40), (7, 40)), ((7, 40), (12, 0)))]; bu = [text(t, 36, DUNKEL, True).move_to(D.p(x, y)) for t, x, y in (("A", 1.3, 23), ("B", 5.5, 44.5), ("C", 10.3, 23))]; w = pz("nach rechts:  Zeit $t$", "nach oben:  Ort $s$", "A:  entfernt sich", "B:  steht still", "C:  kommt zurück", x=1.5, y=1.8, d=.9, g=36)
        self.sag("In diesem Diagramm steht nach rechts die Zeit und nach oben der Ort.", [D, w[0], w[1]])
        self.sag("Ein Hund läuft los. In Abschnitt A steigt die Gerade. Er entfernt sich vom Start.", [Create(z[0]), FadeIn(bu[0]), FadeIn(w[2])])
        self.sag("In Abschnitt B ist sie waagerecht. Die Zeit vergeht, aber der Ort bleibt gleich. Er steht.", [Create(z[1]), FadeIn(bu[1]), FadeIn(w[3])])
        self.sag("In Abschnitt C fällt sie. Er kommt zum Start zurück.", [Create(z[2]), FadeIn(bu[2]), FadeIn(w[4])])
        self.teil("Geschwindigkeit ablesen")
        D = Diagramm((0, 14, 2), (0, 50, 10), ("$t$ in s", "$s$ in m"), (-5.8, -2.2), 6, 4.1); z = D.zug((0, 0), (4, 40), (7, 40), (12, 0)); dr = [Line(D.p(0, 0), D.p(4, 0), color=BLAU, stroke_width=10), Line(D.p(4, 0), D.p(4, 40), color=LAENGE, stroke_width=10)]; w = pz("Abschnitt A:", r"$v = \dfrac{40 m}{4 s} = 10 m/s$", "Abschnitt C:", r"$v = \dfrac{40 m}{5 s} = 8 m/s$", x=1.5, y=1.9, d=1.05, g=38)
        self.sag("Wie schnell läuft er in Abschnitt A? Dafür brauchst du zwei Längen aus dem Diagramm.", [D, z, w[0]])
        self.sag("In vier Sekunden kommt er vierzig Meter weit. Das sind zehn Meter pro Sekunde.", dr[0], dr[1], w[1], unter="In 4 Sekunden kommt er 40 Meter weit. Das sind 10 Meter pro Sekunde.")
        self.sag("Zurück braucht er für vierzig Meter fünf Sekunden. Da ist er langsamer: acht Meter pro Sekunde.", [w[2], w[3]], unter="Zurück braucht er für 40 Meter 5 Sekunden. Da ist er langsamer: 8 Meter pro Sekunde.")
        self.sag("Das siehst du auch ohne Rechnung: Je steiler die Gerade, desto schneller die Bewegung.")
        self.teil("Vom Text zum Diagramm")
        D = Diagramm((0, 12, 2), (0, 20, 5), ("$t$ in s", "$s$ in m"), (-5.8, -2.2), 6, 4.1); q = [(0, 0), (5, 15), (8, 15), (12, 19)]; z = [D.zug(a, b) for a, b in zip(q, q[1:])]; du = [Dot(D.p(*a), .09, color=DUNKEL) for a in q[1:]]; w = pz("$5 s$ mit $3 m/s$", "$3 s$ Pause", "$4 s$ mit $1 m/s$ weiter", "Punkte:  $(5|15)$", "$(8|15)$", "$(12|19)$", x=1.5, y=2, d=.82, g=34)
        self.sag("Jetzt andersherum. Ole läuft fünf Sekunden lang mit drei Meter pro Sekunde, macht drei Sekunden Pause und geht dann vier Sekunden mit einem Meter pro Sekunde weiter.", [D, w[0], w[1], w[2]], unter="Jetzt andersherum. Ole läuft 5 Sekunden lang mit 3 m/s, macht 3 Sekunden Pause und geht dann 4 Sekunden mit einem Meter pro Sekunde weiter.")
        self.sag("Nach fünf Sekunden ist er bei fünfzehn Metern.", [w[3], du[0]], Create(z[0]), unter="Nach 5 Sekunden ist er bei 15 Metern.")
        self.sag("In der Pause bleibt er dort. Die Linie ist waagerecht.", [w[4], du[1]], Create(z[1]))
        self.sag("Danach kommen noch vier Meter dazu. Die Gerade ist jetzt flacher, denn er geht langsamer.", [w[5], du[2]], Create(z[2]), unter="Danach kommen noch 4 Meter dazu. Die Gerade ist jetzt flacher, denn er geht langsamer.")
        self.teil("Von Messwerten zur Geraden")
        D = Diagramm((0, 6, 1), (0, 15, 3), ("$t$ in s", "$s$ in m"), (-5.8, -2.2), 6, 4.1); X, Y = [0, 1, 2, 3, 4, 5], [0, 2.6, 4.8, 7.7, 9.8, 12.6]; kr = D.kreuze(X, Y); g = D.gerade(2.5, 0, GRUEN); w = pz("Messwerte:  Kreuze", "Ausgleichsgerade:", "mitten hindurch,", "nicht von Kreuz zu Kreuz", r"$v ≈ \dfrac{15 m}{6 s} = 2,5 m/s$", x=1.5, y=1.9, d=.95, g=36)
        self.sag("Echte Messwerte liegen nie ganz genau. Du trägst sie als Kreuze ein.", [D, w[0]], kr)
        self.sag("Dann zeichnest du mit dem Lineal eine Gerade mitten hindurch. Verbinde die Kreuze nicht einzeln.", Create(g), [w[1], w[2], w[3]])
        self.sag("Aus der Geraden liest du die Geschwindigkeit ab: etwa zwei Komma fünf Meter pro Sekunde.", w[4], unter="Aus der Geraden liest du die Geschwindigkeit ab: etwa 2,5 Meter pro Sekunde.")
        self.heft("Die Schildkröte", "(1)  Sie kriecht $20 s$ lang mit $0,2 m/s$ und ruht dann $10 s$.", "Zeichne das Diagramm.", "(2)  Beurteile: „Eine steigende Gerade heißt: Es geht bergauf.“")
        self.sag("Jetzt du: Halte das Video an und zeichne in dein Heft.")
        self.denkpause()
        L = pz("Gerade von $(0|0)$ bis $(20|4)$,  dann waagerecht bis $(30|4)$", x=-5.6, y=-1.2, g=38) + pz("falsch:  Nach oben steht der Ort, nicht die Höhe.", x=-5.6, y=-2.2, g=38, bis=5, fett=True)
        self.sag("Zwanzig mal null Komma zwei ist vier. Die Gerade steigt bis vier Meter und verläuft dann waagerecht.", L[0], unter="20 mal 0,2 ist 4. Die Gerade steigt bis 4 Meter und verläuft dann waagerecht.")
        self.sag("Die Aussage ist falsch. Das Diagramm zeigt, wie weit sie vom Start weg ist, nicht wie hoch.", L[1])
        k, m = self.kasten("Ort und Zeit im Diagramm", "steigt:  entfernt sich,   fällt:  kommt zurück", "waagerecht:  steht", "je steiler, desto schneller")
        self.sag("Merke: Steigt die Linie, entfernt sich der Körper. Fällt sie, kommt er zurück.", k, m[0])
        self.sag("Waagerecht heißt Stillstand. Und je steiler, desto schneller.", m[1], m[2], pause=.8)
