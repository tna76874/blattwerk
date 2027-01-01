"""PJ1-5.4 Wiegen in der Schwerelosigkeit"""
from physik import *


class PJ1_5_4(Physik):
    nummer, titel = "PJ1-5.4", "Wiegen in der Schwerelosigkeit"
    kurz, code = "Abi-Training: Eine Gerade liefert zwei Unbekannte", "DMW4F"

    def inhalt(self):
        groessen(m=FELD, mS=C_, T=Y_, D=ZWEI, k=M_)
        self.teil("Das Problem")
        ro = Line(pt(-6.4, 1.6), pt(-6.4, -.6), color=DUNKEL, stroke_width=8); f = [feder((-6.4, y), (-4.4, y), r=.18) for y in (1, 0)]; si = VGroup(Rectangle(width=.5, height=1.9, color=DUNKEL, stroke_width=4, fill_color=OCKERHELL, fill_opacity=1).move_to(pt(-4.15, .5)), Rectangle(width=1.5, height=.4, color=DUNKEL, stroke_width=4, fill_color=OCKERHELL, fill_opacity=1).move_to(pt(-3.2, -.25))); pe = VGroup(Circle(.33, color=DUNKEL, stroke_width=4, fill_color=BLAUFELD, fill_opacity=1).move_to(pt(-3.45, 1.55)), RoundedRectangle(width=.55, height=1.2, corner_radius=.2, color=DUNKEL, stroke_width=4, fill_color=BLAUFELD, fill_opacity=1).move_to(pt(-3.45, .6))); hh = pfeil((-4.3, -1), (-2.7, -1), GRAU, 5); hh = DoubleArrow(pt(-4.6, -1), pt(-2.6, -1), buff=0, color=GRAU, stroke_width=5, tip_length=.2, max_stroke_width_to_length_ratio=99)
        w = pz("Waage:  Person drückt nicht darauf.", "Aber Masse bleibt träge.", "Sitz an Federn schwingt:", "$T = 2π · \\sqrt{\\dfrac{<mS|m_S> + m}{D}}$", x=-1.2, y=1.8, d=1.05, g=36)
        self.sag("In einer Raumstation zeigt eine Waage nichts an. Person und Waage fallen gemeinsam um die Erde.", w[0])
        self.sag("Die Masse ist aber noch da und bleibt träge. Darum setzt man sich auf einen Sitz an Federn und lässt ihn schwingen.", [ro, *f, si, pe, hh, w[1]], w[2])
        self.sag("Es schwingen Person und Sitz zusammen. Die Masse des Sitzes und die Federkonstante sind unbekannt.", w[3])
        self.teil("Aus der Wurzel wird eine Gerade")
        w = pz("$T = 2π · \\sqrt{\\dfrac{m + <mS|m_S>}{D}}$", "$T^{2} = 4π^{2} · \\dfrac{m + <mS|m_S>}{D}$", "$T^{2} = <k|\\dfrac{4π^{2}}{D}> · m + <mS|\\dfrac{4π^{2}}{D} · m_S>$", "Gerade:  Steigung $<k|k>$,  Achsenabschnitt $<mS|c>$", x=-5.6, y=2, d=1.4, g=40)
        self.sag("Messen kann man nur m und T. Der Zusammenhang ist eine Wurzel, im Diagramm also eine Kurve.", w[0])
        self.sag("Quadrieren Sie beide Seiten, und multiplizieren Sie aus.", w[1], w[2])
        self.sag("Nun steht dort eine Geradengleichung. Waagrecht m, senkrecht T Quadrat.", w[3], unter="Nun steht dort eine Geradengleichung. Waagrecht m, senkrecht T².")
        self.teil("Die Messreihe")
        R = [["$m$ in kg", "0", "20", "40", "60"], ["$T$ in s", "0,90", "1,53", "1,99", "2,35"], ["$T^{2}$ in $<#17324d|'s'^{2}>$", "0,81", "2,34", "3,96", "5,52"]]; G, Z = tabelle([[""] * 5] * 3, (-.5, 1.4), (3, 1.7), .85, 34, False); Z = [[ph(t if j == 0 else f"$<{'T' if i else 'm'}|{t}>$", 34).move_to(G[i * 5 + j]) for j, t in enumerate(r)] for i, r in enumerate(R)]
        w = pz("bekannte Massen auflegen, $T$ messen", "zusätzliche Zeile:  $T^{2}$", x=-5.6, y=-.7, d=1, g=38)
        self.sag("Zur Kalibrierung legt man am Boden bekannte Massen auf den Sitz und misst die Periodendauer.", [G, *Z[0], *Z[1]], w[0])
        self.sag("Ergänzen Sie eine Zeile mit T Quadrat.", [*Z[2], w[1]], unter="Ergänzen Sie eine Zeile mit T².")
        self.teil("Zwei Unbekannte aus einer Geraden")
        D_ = Diagramm((0, 80, 20), (0, 7, 1), ("$m$ in kg", "$<T|T^{2}>$ in $<#17324d|'s'^{2}>$"), (-6, -2.2), 4.9, 4.2); kz = D_.kreuze((0, 20, 40, 60), (.81, 2.34, 3.96, 5.52)); ge = D_.gerade(.0789, .79, M_, 0, 78); ac = Dot(D_.p(0, .79), .11, color=C_)
        w = pz("$<k|k ≈ 0,079 \\;\\dfrac{'s'^{2}}{'kg'}>$,   $<mS|c ≈ 0,79 \\;'s'^{2}>$", "$D = \\dfrac{4π^{2}}{<k|k>} ≈ 500 N/m$", "$<mS|m_S = \\dfrac{c}{\\;<k|k>\\;} ≈ 10 \\;'kg'>$", x=.1, y=1.7, d=1.45, g=36)
        self.sag("Die Punkte liegen auf einer Geraden, aber nicht auf einer Ursprungsgeraden. Der leere Sitz schwingt ja auch.", [D_, kz], [Create(ge), FadeIn(ac)])
        self.sag("Lesen Sie Steigung und Achsenabschnitt ab.", w[0])
        self.sag("Aus der Steigung folgt die Federkonstante, etwa fünfhundert Newton pro Meter.", w[1], unter="Aus der Steigung folgt die Federkonstante, etwa 500 N/m.")
        self.sag("Teilt man den Achsenabschnitt durch die Steigung, bleibt die Masse des Sitzes übrig: etwa zehn Kilogramm.", w[2], unter="Teilt man den Achsenabschnitt durch die Steigung, bleibt die Masse des Sitzes übrig: etwa 10 kg.")
        self.heft("Im All misst eine Person  $T = 2,5 s$.", "Es gilt  $D = 500 N/m$  und  $<mS|m_S = 10 kg>$.", "(1)  Berechnen Sie die Masse der Person.", "(2)  Begründen Sie, dass das Gerät auch am Boden funktioniert.")
        self.sag("Jetzt Sie: Berechnen Sie zuerst die gesamte Masse. Halten Sie das Video dafür an.")
        self.denkpause()
        L = pz("$m + <mS|m_S> = \\dfrac{D · T^{2}}{4π^{2}} = \\dfrac{500 · 6,25}{4π^{2}} \\;<#17324d|'kg'> ≈ <#17324d|79 kg>$,   $m ≈ 69 kg$", x=-5.6, y=-1.1, g=38) + pgut("In der Formel steht keine Fallbeschleunigung.", y=-2.3)
        self.sag("Zusammen sind es etwa neunundsiebzig Kilogramm. Ohne den Sitz bleiben etwa neunundsechzig Kilogramm für die Person.", L[0], unter="Zusammen sind es etwa 79 kg. Ohne den Sitz bleiben etwa 69 kg für die Person.")
        self.sag("Die Periodendauer hängt nur von Masse und Federkonstante ab, nicht vom Ortsfaktor.", L[1])
        k, m = self.kasten("Auswerten mit zwei Unbekannten", "Formel umformen, bis eine Gerade entsteht", "Steigung und Achsenabschnitt deuten", "Die Periodendauer misst die träge Masse.")
        self.sag("Merke: Eine passend gewählte Gerade liefert zwei Größen auf einmal.", k, m[0], m[1])
        self.sag("Ein Federpendel misst Masse auch ohne Schwerkraft.", m[2], pause=.8)
