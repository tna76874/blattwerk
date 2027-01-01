"""PJ2-3.2 Materiewellen"""
from physik import *


class PJ2_3_2(Physik):
    nummer, titel = "PJ2-3.2", "Materiewellen"
    kurz, code = "Auch Elektronen können interferieren", "3FDH4"

    def inhalt(self):
        groessen(λ=LAENGE, p=STROM, v=STROM, m=FELD, U=ZWEI, h=DUNKEL, e=DUNKEL)
        self.teil("Ringe aus Elektronen")
        qu = VGroup(Rectangle(width=.9, height=.6, color=DUNKEL, stroke_width=4, fill_color=HELL, fill_opacity=1).move_to(pt(-6.2, .6)), text("Quelle", 26).move_to(pt(-6.1, -.05))); fo = VGroup(Rectangle(width=.14, height=1.2, color=DUNKEL, stroke_width=3, fill_color="#8fa0b0", fill_opacity=1).move_to(pt(-4.5, .6)), text("Graphit", 26).move_to(pt(-4.5, -.35))); be = [pfeil((-5.7, .6), (-4.65, .6), STROM, 5, .18), *[Line(pt(-4.4, .6), pt(-2.6, .6 + d), color=STROM, stroke_width=3) for d in (-.9, -.5, 0, .5, .9)]]; sc = Circle(1.25, color=DUNKEL, stroke_width=4, fill_color=DUNKEL, fill_opacity=1).move_to(pt(-1.9, .6)); ri = [Circle(r, color=GELB, stroke_width=7).move_to(pt(-1.9, .6)).set_z_index(3) for r in (.5, .9)] + [Dot(pt(-1.9, .6), .13, color=GELB).set_z_index(3)]
        w = pz("Elektronen treffen auf Graphit.", "Auf dem Schirm:  Ringe", "hell und dunkel:  Interferenz!", "Elektronen zeigen also", "Welleneigenschaften.", x=-.4, y=1.9, d=.92, g=36)
        self.sag("Elektronen werden beschleunigt und fliegen durch eine dünne Schicht Graphit.", [qu, fo, *be, w[0]])
        self.sag("Auf dem Leuchtschirm erscheinen Ringe. Kleine Kugeln würden nur einen verschwommenen Fleck ergeben.", [sc, *ri, w[1]])
        self.sag("Helle und dunkle Ringe kennen Sie von Wellen. Es ist ein Interferenzmuster.", w[2], [w[3], w[4]])
        self.teil("Die Idee von de Broglie")
        w = pz("$λ = \\dfrac{h}{p}$   mit dem Impuls   $p = m · v$", "gilt für Elektronen, Neutronen, Atome, Moleküle", "schneller oder schwerer:  kleinere Wellenlänge", "keine Welle aus Materie:  Sie sagt, wo man", "das Teilchen wahrscheinlich nachweist.", x=-5.6, y=1.9, d=.98, g=40)
        self.sag("De Broglie ordnete eintausendneunhundertvierundzwanzig jedem Teilchen eine Wellenlänge zu: Planck-Konstante durch Impuls.", w[0], w[1], unter="De Broglie ordnete 1924 jedem Teilchen eine Wellenlänge zu: Planck-Konstante durch Impuls.")
        self.sag("Je größer der Impuls, desto kleiner die Wellenlänge.", w[2])
        self.sag("Das Elektron zerfließt dabei nicht. Die Welle beschreibt nur, wo man es mit welcher Wahrscheinlichkeit findet.", [w[3], w[4]])
        self.teil("Ein Beispiel")
        w = pz("Elektron, mit $U = 100 V$ beschleunigt", "$v = \\sqrt{\\dfrac{2 · e · U}{m}} ≈ 5,9 · 10^{6} m/s$", "$p = m · v ≈ <p|5,4 · 10^{-24} \\;'Ns'>$", "$λ = \\dfrac{6,63 · 10^{-34} Js}{<p|5,4 · 10^{-24} \\;'Ns'>} ≈ <λ|1,2 · 10^{-10} m>$", x=-5.6, y=2, d=1.2, g=38)
        self.sag("Ein Elektron durchläuft einhundert Volt. Zuerst brauchen Sie die Geschwindigkeit, wie im elektrischen Feld.", w[0], w[1], unter="Ein Elektron durchläuft 100 V. Zuerst brauchen Sie die Geschwindigkeit, wie im elektrischen Feld.")
        self.sag("Masse mal Geschwindigkeit ergibt den Impuls.", w[2])
        self.sag("Die Wellenlänge liegt bei einem zehnmilliardstel Meter. So groß sind auch die Abstände der Atome in Graphit.", w[3])
        self.teil("Und ein Fußball?")
        R = [["Objekt", "Wellenlänge", "Interferenz"], ["Elektron, 100 V", "$<λ|1,2 · 10^{-10} m>$", "ja, an Kristallen"], ["langsames Neutron", "$<λ|2 · 10^{-10} m>$", "ja, an Kristallen"], ["Fußball", "$<λ|1,7 · 10^{-34} m>$", "nie beobachtbar"]]; G, Z = tabelle([[""] * 3] * 4, (-.4, .8), (4, 3.8, 3.8), .85, 34); Z = [[ph(t, 34, fett=i == 0).move_to(G[i * 3 + j]) for j, t in enumerate(r)] for i, r in enumerate(R)]; w = pz("Kein Spalt ist so eng. Im Alltag bleibt die Welle unsichtbar.", x=-5.6, y=-1.7, g=36)
        self.sag("Warum bemerken wir davon im Alltag nichts?", [G, *Z[0], *Z[1], *Z[2]])
        self.sag("Ein Fußball hat einen riesigen Impuls. Seine Wellenlänge ist unvorstellbar klein, viel kleiner als jeder Atomkern.", [*Z[3]], w[0])
        self.heft("Ein Neutron hat  $m = 1,67 · 10^{-27} kg$", "und  $v = 2000 m/s$.", "(1)  Berechnen Sie die Wellenlänge.", "(2)  Bei Elektronen wird $U$ vervierfacht.", "Geben Sie an, wie sich $λ$ ändert.")
        self.sag("Jetzt Sie: Bei der zweiten Frage hilft die Wurzel. Halten Sie das Video dafür an.")
        self.denkpause()
        L = pz("$λ = \\dfrac{6,63 · 10^{-34} Js}{<m|1,67 · 10^{-27} kg> · 2000 m/s} ≈ <λ|2 · 10^{-10} m>$", x=-5.6, y=-1.75, g=36) + pgut("$v$ verdoppelt sich, $λ$ halbiert sich.", y=-2.8, g=36)
        self.sag("Die Wellenlänge ist etwa zwei mal zehn hoch minus zehn Meter.", L[0], unter="Die Wellenlänge ist etwa 2 mal zehn hoch minus zehn Meter.")
        self.sag("Vierfache Spannung heißt doppelte Geschwindigkeit, also halbe Wellenlänge.", L[1])
        k, m = self.kasten("Materiewellen", "$λ = \\dfrac{h}{p} = \\dfrac{h}{m · v}$", "Interferenz ist der Beleg.", "großer Impuls:  winzige Wellenlänge")
        self.sag("Merke: Jedem Teilchen lässt sich eine Wellenlänge zuordnen.", k, m[0], m[1])
        self.sag("Im Alltag ist sie zu klein, um sie zu bemerken.", m[2], pause=.8)
