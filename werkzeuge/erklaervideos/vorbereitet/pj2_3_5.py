"""PJ2-3.5 Die Planck-Konstante mit Leuchtdioden"""
from physik import *


class PJ2_3_5(Physik):
    nummer, titel = "PJ2-3.5", "Die Planck-Konstante mit Leuchtdioden"
    kurz, code = "Abi-Training: Eine Naturkonstante für wenige Cent", "XMN74"

    def inhalt(self):
        groessen(f=ZWEI, U=FELD, E=Y_, λ=LAENGE, h=STROM, m=STROM, e=DUNKEL, c=DUNKEL)
        self.teil("Der Versuch")
        kr = [leitung((-5.8, .75), (-5.8, 1.9), (-4.9, 1.9)), leitung((-3.7, 1.9), (-2.2, 1.9), (-2.2, .95)), leitung((-2.2, .25), (-2.2, -.7), (-5.8, -.7), (-5.8, .45)), Rectangle(width=1.2, height=.42, color=DUNKEL, stroke_width=4, fill_color=WHITE, fill_opacity=1).move_to(pt(-4.3, 1.9)), Line(pt(-6.2, .75), pt(-5.4, .75), color=DUNKEL, stroke_width=5), Line(pt(-6, .45), pt(-5.6, .45), color=DUNKEL, stroke_width=9), ph("$+$", 30).move_to(pt(-6.4, 1)), ph("$-$", 30).move_to(pt(-6.4, .2))]
        led = VGroup(Polygon(pt(-2.5, .9), pt(-1.9, .9), pt(-2.2, .32), color=DUNKEL, stroke_width=4, fill_color=WHITE, fill_opacity=1), Line(pt(-2.5, .3), pt(-1.9, .3), color=DUNKEL, stroke_width=6), *[pfeil((-1.85, y), (-1.4, y + .3), DUNKEL, 3, .13) for y in (.4, .65)]); ln = text("LED", 26).move_to(pt(-3, .6))
        w = pz("Spannung langsam erhöhen", "Schwelle $U$:  LED beginnt zu leuchten", "Ein Elektron gibt ein Photon ab:", "$e · U = h · f$", x=-.9, y=1.7, d=.95, g=36)
        self.sag("Leuchtdioden gibt es in vielen Farben. Mit ihnen lässt sich eine Naturkonstante bestimmen.", [*kr, led, ln])
        self.sag("Man erhöht langsam die Spannung und notiert, wann die Diode gerade zu leuchten beginnt.", w[0], w[1])
        self.sag("Dann gibt ein Elektron, vereinfacht gesagt, seine ganze Energie an ein Photon ab.", w[2], w[3])
        self.sag("Es ist der Fotoeffekt rückwärts.")
        self.teil("Welches Diagramm?")
        w = pz("$e · U = h · f$", "$U = <m|\\dfrac{h}{e}> · f$", "Ursprungsgerade mit Steigung  $m = \\dfrac{h}{e}$", "waagrecht $f$,  senkrecht $U$", x=-5.6, y=1.8, d=1.2, g=40)
        self.sag("Lösen Sie nach der gemessenen Größe auf, der Spannung.", w[0], w[1])
        self.sag("Das ergibt eine Ursprungsgerade. In der Steigung steckt die Planck-Konstante.", w[2], w[3])
        self.teil("Die Messreihe")
        R = [["LED", "infrarot", "rot", "gelb", "blau"], ["$λ$ in nm", "910", "640", "577", "469"], ["$f$ in $<f|10^{14} \\,'Hz'>$", "3,3", "4,7", "5,2", "6,4"], ["$U$ in V", "1,35", "1,96", "2,14", "2,66"]]; G, Z = tabelle([[""] * 5] * 4, (-.5, .9), (3.2, 1.9), .85, 34, False); Z = [[ph(t if j == 0 or i == 0 else f"$<{'#λfU'[i]}|{t}>$", 34).move_to(G[i * 5 + j]) for j, t in enumerate(r)] for i, r in enumerate(R)]
        w = pz("Umrechnen:  $f = \\dfrac{c}{λ}$", x=-5.6, y=-1.6, g=38)
        self.sag("Gegeben ist meist die Wellenlänge. Für das Diagramm brauchen Sie aber die Frequenz.", [G, *Z[0], *Z[1], *Z[3]])
        self.sag("Rechnen Sie um: Lichtgeschwindigkeit durch Wellenlänge.", w[0], [*Z[2]])
        self.sag("Schon hier sehen Sie: Blaue Photonen brauchen mehr Spannung als rote.")
        self.teil("Die Gerade auswerten")
        D = Diagramm((0, 7, 1), (0, 3, 1), ("$f$ in $<f|10^{14} \\,'Hz'>$", "$U$ in V"), (-6, -2), 4.9, 4); kz = D.kreuze((3.3, 4.7, 5.2, 6.4), (1.35, 1.96, 2.14, 2.66)); ge = D.gerade(.414, 0, STROM, 0, 7)
        w = pz("$m = \\dfrac{<U|2,9 V>}{<f|7 · 10^{14} Hz>} ≈ <m|4,14 · 10^{-15} Vs>$", "$h = m · e$", "$h = <m|4,14 · 10^{-15} Vs> · 1,6 · 10^{-19} C$", "$h ≈ <h|6,6 · 10^{-34} Js>$ ✓", x=-.1, y=1.8, d=1.1, g=36)
        self.sag("Die Punkte liegen auf einer Ursprungsgeraden.", [D, kz], Create(ge))
        self.sag("Lesen Sie die Steigung an einem weit entfernten Punkt ab. Denken Sie an die Zehnerpotenz auf der Achse.", w[0])
        self.sag("Mal Elementarladung ergibt die Planck-Konstante. Der Literaturwert ist sechs Komma sechs drei mal zehn hoch minus vierunddreißig.", w[1], [w[2], w[3]], unter="Mal Elementarladung ergibt die Planck-Konstante. Der Literaturwert ist 6,63 mal zehn hoch minus 34.")
        self.teil("Das Ergebnis beurteilen")
        w = pz("Abweichungen entstehen, weil", "man den Beginn des Leuchtens schlecht erkennt,", "LEDs nicht nur eine Wellenlänge aussenden,", "das Modell vereinfacht ist.", "Weiße LED:  blaue LED mit Leuchtstoff", x=-5.6, y=1.9, d=.95, g=40)
        self.sag("Im Abitur sollen Sie das Ergebnis auch beurteilen. Nennen Sie konkrete Gründe für Abweichungen.", w[0], w[1])
        self.sag("Eine Diode sendet zum Beispiel einen ganzen Bereich von Wellenlängen aus, nicht nur eine.", w[2], w[3])
        self.sag("Und eine weiße Diode ist in Wahrheit eine blaue mit einer Leuchtschicht. Darum hat sie dieselbe Schwelle.", w[4])
        self.heft("Eine grüne LED hat  $λ = 500 nm$.", "(1)  Berechnen Sie die Frequenz.", "(2)  Bestimmen Sie die erwartete Schwellenspannung.", "(3)  Begründen Sie, dass eine UV-LED mehr braucht.")
        self.sag("Jetzt Sie: Nutzen Sie die Steigung aus dem Video. Halten Sie das Video dafür an.")
        self.denkpause()
        L = pgut("$f = 3 · 10^{8} : (5 · 10^{-7}) \\,'Hz' = 6 · 10^{14} Hz$", "$U = 4,14 · 10^{-15} · 6 · 10^{14} \\,'V' ≈ 2,5 V$", "höhere Frequenz, mehr Energie je Photon", y=-.9, d=.9, g=36)
        self.sag("Die Frequenz ist sechs mal zehn hoch vierzehn Hertz.", L[0], unter="Die Frequenz ist 6 mal zehn hoch 14 Hertz.")
        self.sag("Mal Steigung ergibt etwa zwei Komma fünf Volt.", L[1], unter="Mal Steigung ergibt etwa 2,5 V.")
        self.sag("UV-Photonen haben eine höhere Frequenz, also mehr Energie. Dafür muss die Spannung größer sein.", L[2])
        k, m = self.kasten("Planck-Konstante messen", "$e · U = h · f$", "Steigung im $U$-$f$-Diagramm:  $\\dfrac{h}{e}$", "Ergebnis mit dem Literaturwert vergleichen")
        self.sag("Merke: Aus der Schwellenspannung und der Frequenz folgt die Planck-Konstante.", k, m[0], m[1])
        self.sag("Beurteilen Sie am Ende immer die Genauigkeit.", m[2], pause=.8)
