"""PJ1-5.2 Das Federpendel"""
from physik import *


class PJ1_5_2(Physik):
    nummer, titel = "PJ1-5.2", "Das Federpendel"
    kurz, code = "Warum es schwingt und wie schnell", "NTM3R"

    def inhalt(self):
        groessen(s=FELD, v=STROM, F=KRAFT, T=LAENGE, D=ZWEI, m="#17324d", f=LAENGE, E=DUNKEL)
        self.teil("Die rücktreibende Kraft")
        def bild(y, x): return VGroup(Line(pt(-6.3, y - .36), pt(-6.3, y + .5), color=DUNKEL, stroke_width=8), Line(pt(-6.3, y - .36), pt(-.9, y - .36), color=DUNKEL, stroke_width=4), feder((-6.3, y), (-3.6 + x - .35, y), r=.16), Square(.7, color=DUNKEL, stroke_width=4, fill_color=BLAUFELD, fill_opacity=1).move_to(pt(-3.6 + x, y)))
        b0, b1, b2 = bild(1.9, 0), bild(.3, 1.2), bild(-1.3, -1.2); ml = DashedLine(pt(-3.6, 2.5), pt(-3.6, -2), color=GRAU, stroke_width=4); f1 = vektor((-2.4, .3), (-1, 0), None, KRAFT).set_z_index(3); f2 = vektor((-4.8, -1.3), (1, 0), None, KRAFT).set_z_index(3)
        s1 = pfeil((-3.6, .98), (-2.4, .98), FELD, 5, .18); s2 = pfeil((-3.6, -.62), (-4.8, -.62), FELD, 5, .18)
        w = pz("Mitte:  keine Kraft", "rechts:  Kraft nach links", "links:  Kraft nach rechts", "doppelte Auslenkung, doppelte Kraft", "$F = -D · s$", x=-.3, y=1.8, d=.95, g=36)
        self.sag("Ein Wagen hängt an einer Feder und rollt ohne Reibung. In der Mitte ist die Feder entspannt.", [b0, ml, w[0]])
        self.sag("Zieht man ihn nach rechts, zieht die Feder nach links. Drückt man ihn nach links, schiebt sie nach rechts.", [b1, s1, f1, w[1]], [b2, s2, f2, w[2]])
        self.sag("Die Kraft zeigt immer zurück zur Mitte. Sie heißt rücktreibend.")
        self.sag("Außerdem ist sie proportional zur Auslenkung. Das Minus steht für die entgegengesetzte Richtung. D ist die Federkonstante.", w[3], w[4])
        self.sag("Immer wenn so ein lineares Kraftgesetz gilt, ist die Schwingung harmonisch.")
        self.teil("Warum hält er in der Mitte nicht an?")
        w = pz("Umkehrpunkt:  Kraft am größten,  $v = 0$", "auf dem Weg zur Mitte:  Der Wagen wird schneller.", "Mitte:  keine Kraft, aber  $v$ am größten", "Trägheit:  Er fährt weiter und wird wieder langsamer.", x=-5.6, y=1.7, d=1, g=40)
        self.sag("Im Umkehrpunkt ist die Kraft am größten. Sie macht den Wagen auf dem Weg zur Mitte schneller.", w[0], w[1])
        self.sag("In der Mitte wirkt keine Kraft mehr. Aber der Wagen ist jetzt am schnellsten und fährt wegen seiner Trägheit weiter.", w[2])
        self.sag("Danach bremst ihn die Feder, bis er auf der anderen Seite umkehrt.", w[3])
        self.teil("Die Periodendauer")
        w = pz("$T = 2π · \\sqrt{\\dfrac{m}{D}}$", "$m = 400 g = 0,4 kg$,   $D = 10 N/m$", "$T = 2π · \\sqrt{\\dfrac{0,4 kg}{10 N/m}} ≈ 1,26 s$", "Die Amplitude kommt nicht vor.", x=-5.6, y=1.8, d=1.3, g=40)
        self.sag("Mehr Masse macht das Pendel langsamer, eine härtere Feder macht es schneller. So lautet die Formel.", w[0])
        self.sag("Mit vierhundert Gramm und zehn Newton pro Meter ergibt sich eine Periodendauer von etwa eine Komma zwei sechs Sekunden. Rechnen Sie die Masse in Kilogramm um.", w[1], w[2], unter="Mit 400 g und 10 N/m ergibt sich eine Periodendauer von etwa 1,26 s. Rechnen Sie die Masse in Kilogramm um.")
        self.sag("Die Amplitude kommt nicht vor. Große und kleine Schwingungen dauern gleich lang.", w[3])
        self.teil("Energie wandert hin und her")
        D = Diagramm((0, 1, .25), (0, 1, 1), ("$t$", "$E$"), (-6, -1.9), 5.2, 3.6, gitter=False, zahlen=(False, False)); k1 = D.kurve(lambda t: .9 * np.cos(TAU * t) ** 2, 0, 1, ZWEI); k2 = D.kurve(lambda t: .9 * np.sin(TAU * t) ** 2, 0, 1, STROM, True); k3 = strecke(D.p(0, .9), D.p(1, .9), GRAU, 4); tt = [ph(q, 26).next_to(D.p(x, 0), DOWN, buff=.15) for q, x in (("$\\tfrac{T}{2}$", .5), ("$T$", 1))]
        w = pz(("Spannenergie  $<D|E_{sp} = \\tfrac{1}{2} · D · s^{2}>$"), "Bewegungsenergie  $<v|E_{kin} = \\tfrac{1}{2} · m · v^{2}>$", "Summe bleibt gleich (ohne Reibung)", "$\\tfrac{1}{2} · D · \\hat{s}^{2} = \\tfrac{1}{2} · m · \\hat{v}^{2}$", x=.1, y=1.7, d=1.05, g=34)
        self.sag("Im Umkehrpunkt steckt die ganze Energie in der gespannten Feder.", [D, *tt, k1, w[0]])
        self.sag("In der Mitte ist sie vollständig Bewegungsenergie. Die gestrichelte Kurve zeigt sie.", [k2, w[1]])
        self.sag("Ohne Reibung bleibt die Summe immer gleich. Damit können Sie die größte Geschwindigkeit berechnen.", [k3, w[2]], w[3])
        self.heft("Ein Federpendel schwingt reibungsfrei.", "Es gilt  $m = 200 g$  und  $D = 20 N/m$.", "(1)  Berechnen Sie die Periodendauer.", "(2)  Geben Sie $T$ bei vierfacher Masse an.", "(3)  Geben Sie $T$ bei doppelter Amplitude an.")
        self.sag("Jetzt Sie: Nur die erste Aufgabe braucht den Rechner. Halten Sie das Video dafür an.")
        self.denkpause()
        L = pgut("$T = 2π · \\sqrt{0,2 : 20} \\;'s' ≈ 0,63 s$", "doppelt so groß:  $1,26 s$", "unverändert  $0,63 s$", y=-1.5, d=.82, g=36)
        self.sag("Null Komma zwei durch zwanzig ist ein Hundertstel, die Wurzel daraus ein Zehntel. Mal zwei Pi ergibt etwa null Komma sechs drei Sekunden.", L[0], unter="0,2 durch 20 ist ein Hundertstel, die Wurzel daraus ein Zehntel. Mal zwei Pi ergibt etwa 0,63 s.")
        self.sag("Vierfache Masse: Die Wurzel aus vier ist zwei, also doppelte Periodendauer. Die Amplitude ändert nichts.", L[1], L[2])
        k, m = self.kasten("Federpendel", "$F = -D · s$:  harmonische Schwingung", "$T = 2π · \\sqrt{\\dfrac{m}{D}}$,  unabhängig von der Amplitude", "Spannenergie und Bewegungsenergie wechseln sich ab.")
        self.sag("Merke: Eine rücktreibende Kraft proportional zur Auslenkung führt zu einer harmonischen Schwingung.", k, m[0])
        self.sag("Masse und Federkonstante bestimmen die Periodendauer.", m[1], m[2], pause=.8)
