"""P8-4.3 Masse und Gewichtskraft"""
from physik import *


class P8_4_3(Physik):
    nummer, titel = "P8-4.3", "Masse und Gewichtskraft"
    kurz, code = "Kilogramm oder Newton?", "NWW3H"

    def inhalt(self):
        groessen(m=ROT, F=KRAFT, g=BLAU)
        self.teil("Zwei verschiedene Dinge")
        ba = VGroup(Polygon(pt(-5.2, -1.3), pt(-4, -1.3), pt(-4.6, 1.1), color=DUNKEL, stroke_width=4, fill_color=GRAU, fill_opacity=1), Line(pt(-6.1, 1.1), pt(-3.1, 1.1), color=DUNKEL, stroke_width=8), *[Line(pt(x, 1.1), pt(x + d, .1), color=DUNKEL, stroke_width=3) for x in (-6, -3.2) for d in (-.45, .45)], *[Line(pt(x - .5, .1), pt(x + .5, .1), color=DUNKEL, stroke_width=7) for x in (-6, -3.2)], Circle(.25, color=DUNKEL, stroke_width=4, fill_color=GELB, fill_opacity=1).move_to(pt(-6, .38)), Rectangle(width=.5, height=.45, color=DUNKEL, stroke_width=4, fill_color=GRAU, fill_opacity=1).move_to(pt(-3.2, .36)))
        fm = VGroup(Line(pt(.5, 1.9), pt(1.5, 1.9), color=DUNKEL, stroke_width=9), feder((1, 1.9), (1, .4), 9, .2), Circle(.25, color=DUNKEL, stroke_width=4, fill_color=GELB, fill_opacity=1).move_to(pt(1, .15))); fp = pfeil((1, .15), (1, -1.1), KRAFT, 9, .3)
        a = pz("Masse $m$ in kg", "überall gleich", x=-6.3, y=-1.9, d=.75, g=36); b = pz("Gewichtskraft $F_G$ in N", "hängt vom Ort ab", x=.2, y=-1.9, d=.75, g=36, bis=5)
        self.sag("Im Alltag sagst du: Ich wiege fünfzig Kilogramm. In der Physik sind das zwei verschiedene Dinge.", unter="Im Alltag sagst du: Ich wiege 50 Kilogramm. In der Physik sind das zwei verschiedene Dinge.")
        self.sag("Die Masse misst du mit einer Balkenwaage. Sie vergleicht mit bekannten Massen.", [ba, a[0]])
        self.sag("Die Masse ist überall gleich, auf der Erde und auf dem Mond.", a[1])
        self.sag("Die Gewichtskraft misst du mit einem Kraftmesser. Mit ihr zieht die Erde den Apfel nach unten.", [fm, fp, b[0]])
        self.sag("Sie ist nicht überall gleich groß.", b[1])
        self.teil("Der Ortsfaktor")
        f = pz("$F_G = m · g$", x=-5.6, y=1.8, g=54); e = pz("$F_G$:  Gewichtskraft", "$m$:  Masse", "$g$:  Ortsfaktor", x=.8, y=2, d=.8, g=36); w = pz("in Deutschland:  $g = 9,81 N/kg$", "zum Rechnen oft:  $g ≈ 10 N/kg$", "An jedem Kilogramm zieht die Erde mit etwa $10 N$.", x=-5.6, y=-.5, d=1, g=42)
        self.sag("Masse und Gewichtskraft hängen über den Ortsfaktor g zusammen.", [f[0], e[0], e[1], e[2]])
        self.sag("In Deutschland ist er neun Komma acht eins Newton pro Kilogramm. Zum Rechnen genügt oft zehn.", w[0], w[1], unter="In Deutschland ist er 9,81 Newton pro Kilogramm. Zum Rechnen genügt oft 10.")
        self.sag("An jedem Kilogramm zieht die Erde also mit etwa zehn Newton.", w[2], unter="An jedem Kilogramm zieht die Erde also mit etwa 10 Newton.")
        self.teil("Rechnen")
        A = pz("Ein Hund hat die Masse $7 kg$.", "$F_G = m · g = 7 · 10 = 70$,  also $70 N$", x=-5.6, y=1.9, d=1.05, g=42); B = pz("Eine Kiste hat die Gewichtskraft $45 N$.", r"$m = \dfrac{F_G}{g} = \dfrac{45}{10} = 4,5$,  also $4,5 kg$", x=-5.6, y=-.5, d=1.2, g=42)
        self.sag("Ein Hund hat sieben Kilogramm. Wie groß ist seine Gewichtskraft?", A[0], unter="Ein Hund hat 7 Kilogramm. Wie groß ist seine Gewichtskraft?")
        self.sag("Sieben mal zehn ist siebzig, also siebzig Newton.", A[1], unter="7 mal 10 ist 70, also 70 Newton.")
        self.sag("Andersherum: Suchst du die Masse, teilst du die Gewichtskraft durch den Ortsfaktor.", B[0], B[1])
        self.teil("Ein Rucksack auf Reisen")
        r = [["Ort", "$g$ in N/kg", "Masse", "Gewichtskraft"], ["Erde", "<g|$9,8$>", "$5 kg$", "$49 N$"], ["Mond", "<g|$1,6$>", "$5 kg$", "$8 N$"], ["Mars", "<g|$3,7$>", "$5 kg$", "$18,5 N$"]]; r = [[c.replace("<g|$", "$<g|").replace("$>", ">$") for c in z] for z in r]; G, Z = tabelle([["x"] * 4 for _ in r], (0, .8), (2.1, 2.8, 2.3, 4), .8, 36); Z = [[ph(a, 36, fett=i == 0).move_to(p) for a, p in zip(a_, b_)] for i, (a_, b_) in enumerate(zip(r, Z))]; w = pz("Die Masse bleibt.  Die Gewichtskraft ändert sich.", x=-5.6, y=-1.9, g=40, fett=True)
        self.sag("Ein Rucksack mit fünf Kilogramm fliegt mit. Auf der Erde zieht es mit neunundvierzig Newton an ihm.", [G, *Z[0]], Z[1], unter="Ein Rucksack mit 5 Kilogramm fliegt mit. Auf der Erde zieht es mit 49 Newton an ihm.")
        self.sag("Auf dem Mond ist der Ortsfaktor viel kleiner. Dort sind es nur acht Newton.", Z[2], unter="Auf dem Mond ist der Ortsfaktor viel kleiner. Dort sind es nur 8 Newton.")
        self.sag("Auf dem Mars sind es achtzehn Komma fünf Newton.", Z[3], unter="Auf dem Mars sind es 18,5 Newton.")
        self.sag("Die Masse ist überall gleich geblieben. Nur die Gewichtskraft hat sich geändert.", w[0])
        self.heft("Schwer oder leicht?", "(1)  Berechne die Gewichtskraft einer Katze mit $4 kg$", "auf der Erde ($g ≈ 10 N/kg$) und auf dem Mond ($g ≈ 1,6 N/kg$).", "(2)  Beurteile: „Auf dem Mond hast du weniger Masse.“")
        self.sag("Jetzt du: Halte das Video an und rechne in deinem Heft.")
        self.denkpause()
        L = pz("Erde:  $4 · 10 = 40$, also $40 N$,   Mond:  $4 · 1,6 = 6,4$, also $6,4 N$", x=-5.6, y=-1.1, g=38) + pz("falsch:  Nur die Gewichtskraft ist kleiner.", x=-5.6, y=-2.2, g=38, fett=True)
        self.sag("Auf der Erde sind es vierzig Newton, auf dem Mond sechs Komma vier Newton.", L[0], unter="Auf der Erde sind es 40 Newton, auf dem Mond 6,4 Newton.")
        self.sag("Die Aussage ist falsch. Die Masse bleibt gleich, nur die Gewichtskraft ist kleiner.", L[1])
        k, m = self.kasten("Masse und Gewichtskraft", "Masse $m$ in kg:  überall gleich", "Gewichtskraft:  $F_G = m · g$ in Newton", "Der Ortsfaktor $g$ hängt vom Ort ab.")
        self.sag("Merke: Die Masse ist überall gleich.", k, m[0])
        self.sag("Die Gewichtskraft ist Masse mal Ortsfaktor und hängt vom Ort ab.", m[1], m[2], pause=.8)
