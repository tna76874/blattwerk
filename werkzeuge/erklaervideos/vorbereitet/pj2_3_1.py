"""PJ2-3.1 Der Fotoeffekt"""
from physik import *


class PJ2_3_1(Physik):
    nummer, titel = "PJ2-3.1", "Der Fotoeffekt"
    kurz, code = "Licht kommt in Portionen", "7FH7E"

    def inhalt(self):
        groessen(f=ZWEI, E=Y_, EA=LAENGE, Ekin=STROM, λ=LAENGE, h=DUNKEL, c=DUNKEL)
        self.teil("Ein überraschender Versuch")
        def platte(x, n): return VGroup(Rectangle(width=2.2, height=.5, color=DUNKEL, stroke_width=4, fill_color="#b8c4cf", fill_opacity=1).move_to(pt(x, -.6)), text(n, 28).move_to(pt(x, -1.25)))
        p1, p2 = platte(-5.2, "Zink"), platte(-2.3, "Zink"); li = [VGroup(*[Line(pt(x + d - .9, 1.9), pt(x + d - .15, -.3), color=c, stroke_width=w) for d in (-.3, .1, .5)], text(t, 28).move_to(pt(x - .2, 2.3))) for x, c, w, t in ((-5.2, ROT, 9, "rot, sehr hell"), (-2.3, Y_, 4, "UV, schwach"))]; el = [ladung((-2.3 + d, -.3), r=.16) for d in (-.1, .3, .7)]
        w = pz("negativ geladene Zinkplatte", "helles rotes Licht:  nichts geschieht", "schwaches UV-Licht:", "Elektronen treten sofort aus", x=-.6, y=1.7, d=.95, g=36)
        self.sag("Eine negativ geladene Zinkplatte wird beleuchtet. Zuerst mit sehr hellem roten Licht: Nichts geschieht.", [p1, w[0]], [li[0], w[1]])
        self.sag("Dann mit schwachem ultravioletten Licht. Sofort verlassen Elektronen die Platte.", [p2, li[1], *el, w[2]], [*[q.animate.shift(RIGHT * .5 + UP * (1 + .25 * i)) for i, q in enumerate(el)], FadeIn(w[3])])
        self.sag("Das ist der Fotoeffekt. Im Wellenmodell ist er rätselhaft: Helles Licht müsste doch genug Energie liefern.")
        self.teil("Einsteins Idee: Photonen")
        w = pz("Licht gibt Energie nur in Portionen ab:  Photonen", "$E = h · f$", "$h = 6,63 · 10^{-34} Js = 4,14 · 10^{-15} eVs$", "hohe Frequenz:  große Portion", "helleres Licht:  mehr Portionen, nicht größere", x=-5.6, y=1.9, d=.95, g=40)
        self.sag("Einstein erklärte es so: Licht gibt seine Energie nur in Portionen ab, den Photonen.", w[0])
        self.sag("Wie groß eine Portion ist, hängt nur von der Frequenz ab. h ist die Planck-Konstante.", w[1], w[2])
        self.sag("UV-Licht hat große Portionen, rotes Licht kleine. Helleres Licht liefert nur mehr davon.", w[3], w[4])
        self.teil("Die Energiebilanz")
        ba = [Rectangle(width=1, height=3.5, color=DUNKEL, stroke_width=3, fill_color=LILAHELL, fill_opacity=1).move_to(pt(-5.3, 0)), Rectangle(width=1, height=2.6, color=DUNKEL, stroke_width=3, fill_color=OCKERHELL, fill_opacity=1).move_to(pt(-3.4, -.45)), Rectangle(width=1, height=.9, color=DUNKEL, stroke_width=3, fill_color=ROTHELL, fill_opacity=1).move_to(pt(-3.4, 1.3))]; bn = [ph("$h · f$", 34).move_to(pt(-5.3, 2.1)), ph("$E_A$", 34).move_to(pt(-2.4, -.45)), ph("$E_{kin}$", 34).move_to(pt(-2.3, 1.3))]
        w = pz("Ein Elektron nimmt ein Photon auf.", "Austrittsenergie $E_A$:", "nötig, um das Metall zu verlassen", "Der Rest wird Bewegung:", "$E_{kin} = h · f - E_A$", x=-1.1, y=1.9, d=.92, g=36)
        self.sag("Jedes Elektron nimmt genau ein Photon auf.", [ba[0], bn[0], w[0]])
        self.sag("Ein Teil der Energie ist nötig, um das Metall zu verlassen. Das ist die Austrittsenergie.", [ba[1], bn[1], w[1]], w[2])
        self.sag("Der Rest wird zu Bewegungsenergie. Das ist die größte Energie, die ein Elektron haben kann.", [ba[2], bn[2], w[3]], w[4])
        self.sag("Reicht die Portion nicht für den Austritt, geschieht nichts, egal wie hell es ist.")
        self.teil("Ein Beispiel")
        w = pz("UV-Licht  $f = 1,2 · 10^{15} Hz$,   Zink  $E_A = <EA|4,3 eV>$", "$E = h · f = 4,14 · 10^{-15} eVs · 1,2 · 10^{15} Hz ≈ 5,0 eV$", "$E_{kin} = 5,0 eV - <EA|4,3 eV> = <Ekin|0,7 eV>$", "rotes Licht:  $E ≈ 1,9 eV$,  weniger als $<EA|4,3 eV>$", x=-5.6, y=1.8, d=1.05, g=38)
        self.sag("Rechnen Sie in Elektronvolt, das gibt handliche Zahlen.", w[0])
        self.sag("Das UV-Photon bringt etwa fünf Elektronenvolt mit.", w[1], unter="Das UV-Photon bringt etwa 5 eV mit.")
        self.sag("Davon kostet der Austritt vier Komma drei Elektronenvolt. Es bleiben null Komma sieben Elektronenvolt.", w[2], unter="Davon kostet der Austritt 4,3 eV. Es bleiben 0,7 eV.")
        self.sag("Ein rotes Photon hat nur ein Komma neun Elektronenvolt. Das genügt bei Zink nie.", w[3], unter="Ein rotes Photon hat nur 1,9 eV. Das genügt bei Zink nie.")
        self.teil("Die Einstein-Gerade")
        D = Diagramm((0, 12, 2), (-3, 3, 1), ("$f$ in $<f|10^{14} \\,'Hz'>$", "$<Ekin|E_{kin}>$ in $<#17324d|'eV'>$"), (-6, -2.3), 5, 4.5); g1 = D.gerade(.414, -1.9, STROM, 4.59, 11.6); g2 = D.gerade(.414, -1.9, STROM, 0, 4.59, True); g0 = Dot(D.p(4.59, 0), .11, color=ZWEI); ga = Dot(D.p(0, -1.9), .11, color=LAENGE)
        w = pz("Metall Caesium", "Steigung:  $h$, für alle Metalle gleich", "Nullstelle:  Grenzfrequenz $f_G$", "Achsenabschnitt:  $-E_A$", x=.1, y=1.6, d=1, g=36)
        self.sag("Misst man die größte Energie bei vielen Frequenzen, liegen die Werte auf einer Geraden.", [D, Create(g1), FadeIn(w[0])])
        self.sag("Ihre Steigung ist die Planck-Konstante. Sie ist bei jedem Metall gleich.", w[1])
        self.sag("Unterhalb der Grenzfrequenz treten keine Elektronen aus. Verlängert man die Gerade, liest man die Austrittsenergie ab.", [g0, w[2]], [g2, ga, w[3]])
        self.heft("Natrium:  $E_A = <EA|2,3 eV>$,   Licht:  $f = 8 · 10^{14} Hz$", "(1)  Berechnen Sie die Energie eines Photons.", "(2)  Berechnen Sie $E_{kin}$.", "(3)  Beschreiben Sie, was doppelte Helligkeit ändert.")
        self.sag("Jetzt Sie: Nehmen Sie h in Elektronvoltsekunden. Halten Sie das Video dafür an.")
        self.denkpause()
        L = pgut("$E = 4,14 · 10^{-15} · 8 · 10^{14} \\,'eV' ≈ 3,3 eV$", "$E_{kin} = 3,3 eV - 2,3 eV = 1,0 eV$", "mehr Elektronen, gleiche Energie", y=-.9, d=.9, g=36)
        self.sag("Ein Photon hat etwa drei Komma drei Elektronenvolt.", L[0], unter="Ein Photon hat etwa 3,3 eV.")
        self.sag("Abzüglich der Austrittsenergie bleibt ein Elektronvolt.", L[1])
        self.sag("Doppelte Helligkeit bedeutet doppelt so viele Photonen, also mehr Elektronen. Ihre Energie bleibt gleich.", L[2])
        k, m = self.kasten("Fotoeffekt", "Photon:  $E = h · f$", "$E_{kin} = h · f - E_A$", "Helligkeit bestimmt die Anzahl, Frequenz die Energie.")
        self.sag("Merke: Licht überträgt Energie nur in Portionen.", k, m[0], m[1])
        self.sag("Die Frequenz entscheidet, ob Elektronen austreten.", m[2], pause=.8)
