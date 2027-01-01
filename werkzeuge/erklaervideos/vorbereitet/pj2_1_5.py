"""PJ2-1.5 Mikrowellen mit dem Lineal vermessen"""
from physik import *


class PJ2_1_5(Physik):
    nummer, titel = "PJ2-1.5", "Mikrowellen mit dem Lineal vermessen"
    kurz, code = "Abi-Training: Minima auswerten", "E7T9A"

    def inhalt(self):
        groessen(λ=LAENGE, x=FELD, c=STROM, f=ZWEI, k=M_, n=DUNKEL)
        self.teil("Der Versuch")
        se = VGroup(Rectangle(width=1, height=.8, color=DUNKEL, stroke_width=4, fill_color=HELL, fill_opacity=1).move_to(pt(-5.9, .8)), Polygon(pt(-5.4, 1), pt(-4.9, 1.4), pt(-4.9, .2), pt(-5.4, .6), color=DUNKEL, stroke_width=4, fill_color=WHITE, fill_opacity=1)); pl = Rectangle(width=.18, height=2, color=DUNKEL, stroke_width=3, fill_color="#8fa0b0", fill_opacity=1).move_to(pt(-1.2, .8)); st = [welle(-4.8, -1.3, .8, s * .55, 2, 0, Y_, 5) for s in (1, -1)]; di = VGroup(Line(pt(-3.05, .8), pt(-3.05, -.5), color=DUNKEL, stroke_width=4), Dot(pt(-3.05, .8), .12, color=M_)).set_z_index(4); nn = [text(t, 26).move_to(pt(*P)) for t, P in (("Sender", (-5.8, -.1)), ("Metallplatte", (-1.9, 2.15)), ("Empfänger", (-3.05, -.8)))]
        w = pz("Die Platte wirft die Welle zurück.", "Es entsteht eine stehende Welle.", "In den Knoten misst man ein Minimum.", "Abstand der Minima:  $\\dfrac{λ}{2}$", x=-.6, y=1.7, d=1, g=36)
        self.sag("Mikrowellen sieht man nicht. Trotzdem lässt sich ihre Wellenlänge mit einem Lineal bestimmen.", [se, pl, nn[0], nn[1]])
        self.sag("Die Metallplatte wirft die Welle zurück. Hin- und rücklaufende Welle bilden eine stehende Welle.", [w[0]], [*st, w[1]])
        self.sag("Verschiebt man einen Empfänger, findet man abwechselnd starke und schwache Stellen. Die Minima liegen in den Knoten.", [di, nn[2], w[2]], [di.animate.shift(RIGHT * .875), nn[2].animate.shift(RIGHT * .875)])
        self.sag("Ihr Abstand ist eine halbe Wellenlänge.", w[3])
        self.teil("Die Messreihe")
        R = [["Nummer $n$", "1", "2", "3", "4", "5"], ["$x$ in cm", "0,9", "2,5", "4,2", "5,7", "7,3"]]; G, Z = tabelle([[""] * 6] * 2, (-.5, 1.5), (2.8, 1.5), .85, 34, False); Z = [[ph(t if j == 0 else f"$<{'x' if i else '#17324d'}|{t}>$", 34).move_to(G[i * 6 + j]) for j, t in enumerate(r)] for i, r in enumerate(R)]
        w = pz("ein einzelner Abstand:  ungenau ablesbar", "alle Werte zusammen:  Ausgleichsgerade", "Wo die Skala beginnt, ist dabei egal.", x=-5.6, y=-.2, d=.95, g=38)
        self.sag("Man nummeriert die Minima und liest ihre Orte am Lineal ab.", [G, *Z[0], *Z[1]])
        self.sag("Ein einzelner Abstand ist ungenau, weil man das Minimum nicht scharf trifft.", w[0])
        self.sag("Besser ist es, alle Werte in ein Diagramm zu übertragen. Dann gleichen sich die Fehler aus.", w[1])
        self.sag("Sogar ein falscher Nullpunkt stört nicht. Er verschiebt die Gerade nur.", w[2])
        self.teil("Die Gerade auswerten")
        D = Diagramm((0, 6, 1), (-1, 9, 1), ("Nummer $n$", "$x$ in cm"), (-6, -2.2), 4.9, 4.4); kz = D.kreuze((1, 2, 3, 4, 5), (.9, 2.5, 4.2, 5.7, 7.3)); ge = D.gerade(1.6, -.68, M_, 0, 6)
        w = pz("Steigung  $k = \\dfrac{8 \\,'cm'}{5} = <k|1,6 cm>$", "$k = \\dfrac{λ}{2}$,   also   $λ = 2 · k = <λ|3,2 cm>$", "$f = \\dfrac{c}{λ} = \\dfrac{3 · 10^{8} m/s}{<λ|0,032 m>}$", "$f ≈ <f|9,4 · 10^{9} Hz> = 9,4 GHz$", x=-.1, y=1.9, d=1.25, g=36)
        self.sag("Die Punkte liegen auf einer Geraden. Zeichnen Sie eine Ausgleichsgerade.", [D, kz], Create(ge))
        self.sag("Ihre Steigung sagt, wie weit es von Minimum zu Minimum ist: ein Komma sechs Zentimeter.", w[0], unter="Ihre Steigung sagt, wie weit es von Minimum zu Minimum ist: 1,6 cm.")
        self.sag("Das ist eine halbe Wellenlänge. Die ganze beträgt drei Komma zwei Zentimeter.", w[1], unter="Das ist eine halbe Wellenlänge. Die ganze beträgt 3,2 cm.")
        self.sag("Mit der Lichtgeschwindigkeit erhalten Sie die Frequenz, etwa neun Komma vier Gigahertz.", w[2], w[3], unter="Mit der Lichtgeschwindigkeit erhalten Sie die Frequenz, etwa 9,4 GHz.")
        self.teil("Ein Gitter aus Metallstäben")
        gi = [VGroup(*[Line(pt(x, -.4), pt(x, 1.6), color=DUNKEL, stroke_width=8) for x in np.linspace(-5.9, -4.3, 6)]), VGroup(*[Line(pt(-3.3, y), pt(-1.3, y), color=DUNKEL, stroke_width=8) for y in np.linspace(-.2, 1.4, 6)])]; ee = [DoubleArrow(pt(x, -.3), pt(x, 1.5), buff=0, color=Y_, stroke_width=8, tip_length=.25, max_stroke_width_to_length_ratio=99).set_z_index(3) for x in (-5.1, -2.3)]; nt = [text(t, 28).move_to(pt(x, -1)) for t, x in (("kein Empfang", -5.1), ("Empfang", -2.3))]
        w = pz("Feld parallel zu den Stäben:", "Elektronen schwingen mit,", "die Welle wird zurückgeworfen.", "Gitter gedreht:  Welle geht durch.", "Mikrowellen sind transversal.", x=-.7, y=1.9, d=.88, g=36)
        self.sag("Stellt man ein Gitter in den Weg, hängt alles von seiner Richtung ab.", [gi[0], ee[0]], [nt[0], w[0]])
        self.sag("Schwingt das elektrische Feld längs der Stäbe, bewegen sich dort Elektronen mit und die Welle wird zurückgeworfen.", [w[1], w[2]])
        self.sag("Dreht man das Gitter um neunzig Grad, geht sie hindurch. Mikrowellen sind also polarisiert und damit transversal.", [gi[1], ee[1], nt[1], w[3]], w[4], unter="Dreht man das Gitter um 90 Grad, geht sie hindurch. Mikrowellen sind also polarisiert und damit transversal.")
        self.heft("Ein anderer Sender:  Steigung  $k = <k|2,5 cm>$", "(1)  Berechnen Sie Wellenlänge und Frequenz.", "(2)  Das Lineal lag $1 cm$ zu weit rechts.", "Beurteilen Sie, ob das Ergebnis falsch ist.")
        self.sag("Jetzt Sie: Denken Sie an den Faktor zwei. Halten Sie das Video dafür an.")
        self.denkpause()
        L = pz("$λ = 5 cm$,   $f = \\dfrac{3 · 10^{8} m/s}{<λ|0,05 m>} = <f|6 · 10^{9} Hz> = 6 GHz$", x=-5.6, y=-1, g=38) + pgut("Nein: Die Steigung ändert sich nicht.", y=-2.2)
        self.sag("Die Wellenlänge ist fünf Zentimeter, die Frequenz sechs Gigahertz.", L[0], unter="Die Wellenlänge ist 5 cm, die Frequenz 6 GHz.")
        self.sag("Alle Orte sind gleich weit verschoben. Die Steigung bleibt gleich, also stimmt auch das Ergebnis.", L[1])
        k, m = self.kasten("Stehende Mikrowellen", "Minima liegen in den Knoten.", "Steigung der Geraden  $= \\dfrac{λ}{2}$", "Gitterversuch:  Die Welle ist transversal.")
        self.sag("Merke: Die Steigung liefert die halbe Wellenlänge, genauer als jede Einzelmessung.", k, m[0], m[1])
        self.sag("Das Gitter zeigt, dass es Transversalwellen sind.", m[2], pause=.8)
