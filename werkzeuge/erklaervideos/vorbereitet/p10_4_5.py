"""P10-4.5 Kernspaltung und Kernfusion"""
from physik import *


class P10_4_5(Physik):
    nummer, titel = "P10-4.5", "Kernspaltung und Kernfusion"
    kurz, code = "Energie aus Atomkernen", "9M9WF"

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

        self.teil("Ein Kern wird gespalten")
        def gr(x, y, r, t, f=HELL): return VGroup(Circle(r, color=DUNKEL, stroke_width=4, fill_color=f, fill_opacity=1).move_to(pt(x, y)), text(t, 32, DUNKEL, True).move_to(pt(x, y)))
        n0 = [neutron(-6, .3, .17), pfeil((-5.75, .3), (-5, .3), DUNKEL, 6, .22)]; U = gr(-4, .3, .9, "U-235"); pf = pfeil((-2.9, .3), (-2, .3), DUNKEL, 8, .28); tr = [gr(-.9, 1.3, .62, "Ba"), gr(-.9, -.8, .55, "Kr")]; nn = [VGroup(neutron(.7, y, .17), pfeil((.95, y), (1.7, y + d), DUNKEL, 5, .2)) for y, d in ((1, .25), (.3, 0), (-.4, -.25))]; w = pz("3 Neutronen", "und viel Energie", x=2.1, y=.7, d=.75, g=38)
        self.sag("Ein langsames Neutron trifft einen Kern aus Uran-zweihundertfünfunddreißig.", [*n0, U], unter="Ein langsames Neutron trifft einen Kern aus Uran-235.")
        self.sag("Der Kern zerbricht in zwei mittlere Kerne, zum Beispiel Barium und Krypton.", [pf, *tr])
        self.sag("Dabei werden zwei bis drei Neutronen frei und sehr viel Energie. Das ist Kernspaltung.", [*nn, w[0], w[1]], unter="Dabei werden 2 bis 3 Neutronen frei und sehr viel Energie. Das ist Kernspaltung.")
        self.teil("Die Kettenreaktion")
        G_ = [[(-5.2, 0)], [(-2.6, 1.1), (-2.6, -1.1)], [(0, 1.7), (0, .6), (0, -.6), (0, -1.7)]]; P_ = [[gr(x, y, .36, "U") for x, y in g] for g in G_]; V_ = [[pfeil((G_[s][i // 2][0] + .42, G_[s][i // 2][1]), (x - .42, y), DUNKEL, 5, .2) for i, (x, y) in enumerate(G_[s + 1])] for s in (0, 1)]; w = pz("$1$,  $2$,  $4$,  $8$, ...", "jede löst zwei neue aus", "nach $10$ Schritten:", "$2^{10} = 1024$", x=1, y=1.5, d=.95, g=40)
        self.sag("Die freien Neutronen können weitere Kerne spalten.", P_[0], [*V_[0], *P_[1]])
        self.sag("Löst jede Spaltung zwei neue aus, verdoppelt sich die Zahl jedes Mal.", [*V_[1], *P_[2], w[0], w[1]])
        self.sag("Nach zehn Schritten sind es schon über eintausend. Das nennt man Kettenreaktion.", w[2], w[3], unter="Nach 10 Schritten sind es schon über 1000. Das nennt man Kettenreaktion.")
        self.teil("Im Kernkraftwerk")
        st = ["Reaktor", "Dampf", "Turbine", "Generator"]; ka = [VGroup(Rectangle(width=2.5, height=1, color=DUNKEL, stroke_width=4, fill_color=WHITE, fill_opacity=1).move_to(pt(-5.1 + 3.4 * i, 1.4)), ph(t, 36).move_to(pt(-5.1 + 3.4 * i, 1.4))) for i, t in enumerate(st)]; pq = [pfeil((-3.8 + 3.4 * i, 1.4), (-3 + 3.4 * i, 1.4), DUNKEL, 7, .25) for i in range(3)]; w = pz("Steuerstäbe fangen Neutronen ein:", "nur ein Neutron je Spaltung spaltet weiter", "Moderator bremst die Neutronen.", "Kühlmittel führt die Energie ab.", x=-5.6, y=.2, d=.75, g=38, bis=5.2)
        self.sag("Im Reaktor erhitzt die Kernspaltung Wasser. Der Dampf treibt Turbine und Generator an.", ka[0], [pq[0], ka[1]], [pq[1], ka[2], pq[2], ka[3]])
        self.sag("Steuerstäbe fangen überzählige Neutronen ein. So bleibt die Reaktion gleichmäßig.", w[0], w[1])
        self.sag("Ein Moderator bremst die Neutronen, das Kühlmittel transportiert die Energie ab.", w[2], w[3])
        self.teil("Was dafür und dagegen spricht")
        r = [["dafür", "dagegen"], ["kaum $'CO'_2$", "radioaktiver Abfall"], ["wenig Uran nötig", "Endlager noch gesucht"], ["unabhängig vom Wetter", "Risiko schwerer Unfälle"]]; G, Z = tabelle([["x"] * 2 for _ in r], (0, .7), (6, 5.8), .9, 38); Z = [[ph(a, 38, fett=i == 0).move_to(p) for a, p in zip(a_, b_)] for i, (a_, b_) in enumerate(zip(r, Z))]; w = pz("Deutschland:  seit April $2023$ kein Betrieb mehr", x=-5.6, y=-1.9, g=40, bis=5.2)
        self.sag("Kernkraftwerke stoßen kaum Kohlenstoffdioxid aus und laufen bei jedem Wetter.", [G, *Z[0]], [Z[1][0], Z[2][0], Z[3][0]])
        self.sag("Aber der Abfall strahlt sehr lange, ein Endlager wird noch gesucht, und schwere Unfälle sind möglich.", [Z[1][1], Z[2][1], Z[3][1]])
        self.sag("Die Länder entscheiden verschieden. In Deutschland gingen die letzten drei im April zweitausenddreiundzwanzig vom Netz.", w[0])
        self.teil("Kerne verschmelzen")
        A = [kern(-5.3, 1, 1, 1, .26), kern(-5.3, -.7, 1, 2, .26)]; nn = [ph("H-2", 36).move_to(pt(-4.2, 1)), ph("H-3", 36).move_to(pt(-4.2, -.7))]; pf = pfeil((-3.4, .15), (-2.4, .15), DUNKEL, 8, .28); B = [kern(-1.4, .15, 2, 2, .26), neutron(.2, .15, .26)]; n2 = [ph("He-4", 36).move_to(pt(-1.4, -.9)), ph("Neutron", 36).move_to(pt(.3, -.45))]; w = pz("Kernfusion:", "in der Sonne und", "in Versuchsanlagen", "Millionen Grad nötig", x=1.8, y=1.6, d=.85, g=38)
        self.sag("Es geht auch andersherum: Zwei leichte Kerne verschmelzen. Das heißt Kernfusion.", [*A, *nn], [pf, *B, *n2, w[0]])
        self.sag("So entsteht die Energie der Sonne. Dort wird Wasserstoff zu Helium.", [w[1]])
        self.sag("Auf der Erde braucht man dafür viele Millionen Grad. Bisher gibt es nur Versuchsanlagen.", [w[2], w[3]])
        self.heft("Spaltung oder Fusion?", "(1)  Ordne zu:  Uran,  Sonne,  Steuerstäbe,  Helium entsteht.", "(2)  Jede Spaltung löst zwei weitere aus. Bestimme die Zahl", "nach $6$ Schritten, wenn es mit einer beginnt.")
        self.sag("Jetzt du: Halte das Video an und schreibe in dein Heft.")
        self.denkpause()
        L = pz("Spaltung:  Uran, Steuerstäbe", "Fusion:  Sonne, Helium entsteht", "$2^{6} = 64$", x=-5.6, y=-1, d=.78, g=38)
        self.sag("Uran und Steuerstäbe gehören zur Spaltung, Sonne und Helium zur Fusion.", L[0], L[1])
        self.sag("Sechsmal verdoppeln ergibt vierundsechzig Spaltungen.", L[2], unter="Sechsmal verdoppeln ergibt 64 Spaltungen.")
        k, m = self.kasten("Kernenergie", "Spaltung:  schwerer Kern zerbricht", "Kettenreaktion durch freie Neutronen", "Fusion:  leichte Kerne verschmelzen")
        self.sag("Merke: Bei der Spaltung zerbricht ein schwerer Kern, und freie Neutronen spalten weitere.", k, m[0], m[1])
        self.sag("Bei der Fusion verschmelzen leichte Kerne.", m[2], pause=.8)
