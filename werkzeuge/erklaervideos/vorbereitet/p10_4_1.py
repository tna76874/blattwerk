"""P10-4.1 Aufbau der Atome"""
from physik import *


class P10_4_1(Physik):
    nummer, titel = "P10-4.1", "Aufbau der Atome"
    kurz, code = "Kern, Hülle, Isotope", "EPJ3C"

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

        groessen(Z=ROT, N=GRAU, A=GRUEN)
        self.teil("Was steckt im Atom?")
        hu = [Circle(a, color=GRAU, stroke_width=3).move_to(pt(-3.9, -.1)) for a in (1.1, 2)]; ke = kern(-3.9, -.1, 6, 6, .17); el = [elektron(-3.9 + a * np.cos(w_), -.1 + a * np.sin(w_)) for a, w_ in ((1.1, .6), (1.1, 3.74), (2, .2), (2, 1.9), (2, 3.3), (2, 5))]; w = pz("Kern:", "Protonen, positiv", "Neutronen, ungeladen", "Hülle:", "Elektronen, negativ", x=-1, y=1.8, d=.9, g=40)
        self.sag("Ein Atom hat in der Mitte einen winzigen Kern. Er besteht aus Protonen und Neutronen.", [ke, w[0]], [w[1], w[2]])
        self.sag("Außen ist die Hülle mit den Elektronen. Sie sind negativ.", [*hu, *el, w[3], w[4]])
        self.sag("Ein Atom hat gleich viele Protonen und Elektronen. Deshalb ist es nach außen neutral.")
        self.teil("Fast nur leerer Raum")
        ku = [Circle(1.9, color=GRAU, stroke_width=3).move_to(pt(-3.9, -.1)), Dot(pt(-3.9, -.1), .05, color=ROT)]; w = pz("Kern:  $100000$-mal kleiner", "Kern so groß wie eine Murmel, $1 cm$:", "$1 · 100000 = 100000$", "$100000 cm = 1 km$", "fast die ganze Masse im Kern", x=-1.3, y=1.8, d=.9, g=38)
        self.sag("In Wirklichkeit ist der Kern noch viel kleiner: ungefähr einhunderttausendmal kleiner als das Atom.", [*ku, w[0]], unter="In Wirklichkeit ist der Kern noch viel kleiner: ungefähr 100000-mal kleiner als das Atom.")
        self.sag("Wäre der Kern eine Murmel mit einem Zentimeter, wäre das Atom einen ganzen Kilometer groß!", w[1], w[2], w[3])
        self.sag("Trotzdem steckt fast die ganze Masse im Kern.", w[4])
        self.teil("Die Schreibweise")
        f = ph(r"$\kern{23}{11}{Na}$", 110).move_to(pt(-4.3, .3)); w = pz("Massenzahl $A = 23$:  alle Kernteilchen", "Kernladungszahl $Z = 11$:  Protonen", "Neutronen:  $23 - 11 = 12$", "Elektronen im Atom:  $11$", "kurz:  Na-23", x=-1.9, y=1.8, d=.9, g=38)
        self.sag("So schreibt man einen Kern auf, hier Natrium.", f)
        self.sag("Oben steht die Massenzahl: alle Protonen und Neutronen zusammen. Unten steht die Zahl der Protonen.", w[0], w[1])
        self.sag("Die Neutronen bekommst du durch Abziehen: dreiundzwanzig minus elf sind zwölf.", w[2], unter="Die Neutronen bekommst du durch Abziehen: 23 minus 11 sind 12.")
        self.sag("Die Zahl der Elektronen ist im neutralen Atom so groß wie die der Protonen.", w[3], w[4])
        self.teil("Isotope")
        I_ = [(-4.7, 1, 0, "H-1"), (-1.2, 1, 1, "H-2"), (2.3, 1, 2, "H-3")]; B = [VGroup(Circle(1.15, color=GRAU, stroke_width=3).move_to(pt(x, .8)), kern(x, .8, z, n, .24), elektron(x + 1.15 * np.cos(.7), .8 + 1.15 * np.sin(.7)), ph(t, 38, fett=True).move_to(pt(x, -.75))) for x, z, n, t in I_]; w = pz("gleich viele Protonen:  gleiches Element", "verschieden viele Neutronen:  Isotope", x=-5.6, y=-1.6, d=.8, g=42, bis=5.2)
        self.sag("Das ist Wasserstoff mit einem Proton.", B[0])
        self.sag("Diese beiden haben auch nur ein Proton, aber zusätzlich ein oder zwei Neutronen.", B[1], B[2])
        self.sag("Es bleibt Wasserstoff. Solche Kerne heißen Isotope.", w[0], w[1])
        self.sag("Ändert sich dagegen die Zahl der Protonen, ist es ein anderes Element.")
        self.teil("Aus Atomen werden Ionen")
        r = [["Art", "Protonen", "Elektronen", "Ladung"], ["Atom", "$11$", "$11$", "neutral"], ["Ion", "$11$", "$10$", "einfach positiv"], ["Ion", "$17$", "$18$", "einfach negativ"]]; G, Z = tabelle([["x"] * 4 for _ in r], (0, .7), (2, 2.9, 3, 4.3), .9, 38); Z = [[ph(a, 38, fett=i == 0).move_to(p) for a, p in zip(a_, b_)] for i, (a_, b_) in enumerate(zip(r, Z))]
        self.sag("Verliert ein Atom ein Elektron, überwiegt die positive Ladung. Es ist ein Ion.", [G, *Z[0]], [*Z[1]], [*Z[2]])
        self.sag("Nimmt es eines auf, ist es negativ geladen.", [*Z[3]])
        self.heft("Teilchen zählen", "(1)  Bestimme Protonen, Neutronen und Elektronen", "im Atom Al-27 ($Z = 13$).", "(2)  Vergleiche K-39 und K-40 ($Z = 19$).")
        self.sag("Jetzt du: Halte das Video an und schreibe in dein Heft.")
        self.denkpause()
        L = pz("$13$ Protonen,  $27 - 13 = 14$ Neutronen,  $13$ Elektronen", x=-5.6, y=-1.1, g=38, bis=6) + pz("beide $19$ Protonen,  aber $20$ und $21$ Neutronen:  Isotope", x=-5.6, y=-2, g=38, bis=5.2)
        self.sag("Aluminium hat dreizehn Protonen, vierzehn Neutronen und dreizehn Elektronen.", L[0], unter="Aluminium hat 13 Protonen, 14 Neutronen und 13 Elektronen.")
        self.sag("Beide Kaliumkerne haben neunzehn Protonen, aber zwanzig und einundzwanzig Neutronen. Es sind Isotope.", L[1], unter="Beide Kaliumkerne haben 19 Protonen, aber 20 und 21 Neutronen. Es sind Isotope.")
        k, m = self.kasten("Atombau", "Kern:  Protonen und Neutronen", "Hülle:  Elektronen", "Isotope:  gleiches $Z$, andere Neutronenzahl")
        self.sag("Merke: Der Kern besteht aus Protonen und Neutronen, die Hülle aus Elektronen.", k, m[0], m[1])
        self.sag("Isotope unterscheiden sich nur in der Zahl der Neutronen.", m[2], pause=.8)
