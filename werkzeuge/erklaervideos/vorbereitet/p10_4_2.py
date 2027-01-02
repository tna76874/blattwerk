"""P10-4.2 Radioaktive Strahlung"""
from physik import *


class P10_4_2(Physik):
    nummer, titel = "P10-4.2", "Radioaktive Strahlung"
    kurz, code = "Alpha, Beta, Gamma", "DR7E4"

    def inhalt(self):
        def proton(x, y, r=.2): return VGroup(Circle(r, color=DUNKEL, stroke_width=3, fill_color=ROT, fill_opacity=1).move_to(pt(x, y)), text("+", 26, WHITE, True).move_to(pt(x, y)))
        def neutron(x, y, r=.2): return Circle(r, color=DUNKEL, stroke_width=3, fill_color=WHITE, fill_opacity=1).move_to(pt(x, y))
        def elektron(x, y, r=.17): return VGroup(Circle(r, color=DUNKEL, stroke_width=3, fill_color=BLAU, fill_opacity=1).move_to(pt(x, y)), text("$-$", 26, WHITE, True).move_to(pt(x, y)))
        def kern(x, y, z, n, r=.2):
            """z Protonen, n Neutronen, dicht gepackt und gemischt"""
            N_ = z + n; G = VGroup(); k = 0
            if N_ < 5:
                L_ = {1: [(0, 0)], 2: [(-1, 0), (1, 0)], 3: [(0, .87), (-1, -.87), (1, -.87)], 4: [(-1, 1), (1, 1), (1, -1), (-1, -1)]}[N_]; art = [1, 0, 1, 0] if z == 2 else [1, 0, 0, 0]
                return VGroup(*[(proton if art[i] else neutron)(x + a * r, y + b * r, r) for i, (a, b) in enumerate(L_)])
            for i in range(N_):
                a = i * 2.39996; d = r * 1.18 * np.sqrt(i) if N_ > 1 else 0; p = (x + d * np.cos(a), y + d * np.sin(a)); ist = (i + 1) * z // N_ > k; k += ist; G.add(proton(*p, r) if ist else neutron(*p, r))
            return G

        groessen(Z=ROT, A=GRUEN)
        self.teil("Kerne, die sich umwandeln")
        w = pz("Manche Kerne sind instabil.", "Sie wandeln sich von selbst um.", "Dabei senden sie Strahlung aus.", "Wann, ist Zufall. Niemand kann es vorhersagen.", x=-5.6, y=1.7, d=1.05, g=42, bis=6)
        self.sag("Manche Atomkerne sind instabil. Irgendwann wandeln sie sich von selbst um.", w[0], w[1])
        self.sag("Dabei senden sie Strahlung aus. Das heißt Radioaktivität.", w[2])
        self.sag("Wann ein einzelner Kern an der Reihe ist, ist reiner Zufall. Auch Hitze ändert daran nichts.", w[3])
        self.teil("Drei Arten")
        a_ = kern(-5, 1.5, 2, 2, .24); b_ = elektron(-5, .1, .22); c_ = welle(-5.9, -4.1, -1.3, .25, 5, farbe=KRAFT); w = [*pz("Alpha:  Heliumkern", "schwer, wenige Zentimeter weit", x=-3.2, y=1.8, d=.65, g=38), *pz("Beta:  schnelles Elektron", "leicht, einige Meter weit", x=-3.2, y=.4, d=.65, g=38), *pz("Gamma:  elektromagnetische Strahlung", "wie Licht, nur viel energiereicher", x=-3.2, y=-1, d=.65, g=38)]
        self.sag("Alphastrahlung besteht aus Heliumkernen: zwei Protonen, zwei Neutronen. In Luft kommt sie nur wenige Zentimeter weit.", [a_, w[0], w[1]])
        self.sag("Betastrahlung sind schnelle Elektronen. Sie kommen aus dem Kern, nicht aus der Hülle.", [b_, w[2], w[3]])
        self.sag("Gammastrahlung ist elektromagnetische Strahlung, wie Licht, aber mit viel mehr Energie.", [c_, w[4], w[5]])
        self.teil("Was hält sie auf?")
        ws = [VGroup(Rectangle(width=b, height=3.6, color=DUNKEL, stroke_width=3, fill_color=f, fill_opacity=1).move_to(pt(x, -.1)), ph(t, 36).move_to(pt(x, 2.05))) for x, b, f, t in ((-2.6, .12, WHITE, "Papier"), (.2, .35, HELL, "Aluminium"), (3.2, 1, GRAU, "Blei"))]; nn = [ph(t, 36).move_to(pt(-5.3, y + .35)) for t, y in (("Alpha", 1.1), ("Beta", -.1), ("Gamma", -1.3))]; ps = [pfeil((-6, 1.1), (-2.7, 1.1), ROT, 9, .3), pfeil((-6, -.1), (.02, -.1), BLAU, 7, .28), VGroup(Line(pt(-6, -1.3), pt(2.7, -1.3), color=KRAFT, stroke_width=8), pfeil((3.7, -1.3), (5.4, -1.3), KRAFT, 3, .2))]; [q.set_z_index(3) for q in ps]
        self.sag("Alphastrahlung bleibt schon in einem Blatt Papier stecken.", [*ws, nn[0], ps[0]])
        self.sag("Beta wird von einigen Millimetern Aluminium aufgehalten.", [nn[1], ps[1]])
        self.sag("Gamma schwächt erst dickes Blei deutlich. Ganz aufhalten lässt es sich nicht.", [nn[2], ps[2]])
        self.teil("Was wird aus dem Kern?")
        w = pz("Alpha:  $A$ sinkt um $4$,  $Z$ um $2$", r"$\kern{226}{88}{Ra}$  wird zu  $\kern{222}{86}{Rn}$", "Beta:  ein Neutron wird zum Proton", "$A$ bleibt,  $Z$ steigt um $1$", r"$\kern{131}{53}{I}$  wird zu  $\kern{131}{54}{Xe}$", x=-5.6, y=1.8, d=.9, g=42)
        self.sag("Beim Alphazerfall verliert der Kern zwei Protonen und zwei Neutronen.", w[0], unter="Beim Alphazerfall verliert der Kern 2 Protonen und 2 Neutronen.")
        self.sag("Aus Radium wird so Radon.", w[1])
        self.sag("Beim Betazerfall wird ein Neutron zu einem Proton und einem Elektron. Das Elektron fliegt weg.", w[2], w[3])
        self.sag("Die Massenzahl bleibt gleich. Aus Iod wird Xenon.", w[4])
        self.teil("Strahlung ist überall")
        w = pz("Gestein, Radon in der Luft, Weltall, Nahrung", "Zählrohr ohne Präparat:  $25$ in der Minute", "mit Präparat:  $310$ in der Minute", "vom Präparat:  $310 - 25 = 285$", x=-5.6, y=1.6, d=1.05, g=42, bis=6)
        self.sag("Ein wenig Strahlung gibt es überall: aus Gestein, aus der Luft, aus dem Weltall, sogar aus Bananen.", w[0])
        self.sag("Ein Zählrohr knackt deshalb immer. Das ist der Nulleffekt.", w[1])
        self.sag("Zieh ihn bei Messungen ab. Hier bleiben zweihundertfünfundachtzig Impulse in der Minute.", w[2], w[3], unter="Zieh ihn bei Messungen ab. Hier bleiben 285 Impulse in der Minute.")
        self.heft("Kerne umwandeln", r"(1)  $\kern{210}{84}{Po}$ sendet Alphastrahlung aus. Bestimme $A$ und $Z$ danach.", "(2)  C-14 ($Z = 6$) sendet Betastrahlung aus. Bestimme $A$ und $Z$.", "(3)  Gib an, welche Strahlung durch Papier geht.")
        self.sag("Jetzt du: Halte das Video an und schreibe in dein Heft.")
        self.denkpause()
        L = pz("$A = 206$,  $Z = 82$:  Blei", "$A = 14$,  $Z = 7$:  Stickstoff", "Beta und Gamma", x=-5.6, y=-.9, d=.8, g=38)
        self.sag("Zweihundertzehn minus vier sind zweihundertsechs, vierundachtzig minus zwei sind zweiundachtzig. Das ist Blei.", L[0], unter="210 minus 4 sind 206, 84 minus 2 sind 82. Das ist Blei.")
        self.sag("Beim Betazerfall bleibt die vierzehn, aus sechs wird sieben. Das ist Stickstoff.", L[1], unter="Beim Betazerfall bleibt die 14, aus 6 wird 7. Das ist Stickstoff.")
        self.sag("Durch Papier kommen Beta und Gamma.", L[2])
        k, m = self.kasten("Radioaktivität", "Alpha:  Heliumkern, Papier genügt", "Beta:  Elektron, Aluminium", "Gamma:  Strahlung, dickes Blei schwächt")
        self.sag("Merke: Instabile Kerne wandeln sich zufällig um und senden Strahlung aus.", k, m[0], m[1])
        self.sag("Gammastrahlung ist am schwersten abzuschirmen.", m[2], pause=.8)
