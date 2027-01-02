"""P9-1.4 Wirkungsgrad und Kraftwerke"""
from physik import *


class P9_1_4(Physik):
    nummer, titel = "P9-1.4", "Wirkungsgrad und Kraftwerke"
    kurz, code = "Wie viel Energie wird genutzt?", "CA43J"

    def inhalt(self):
        def kasten_(x, y, t, b=2.5, h=.95, farbe=BLAUHELL, g=34): return VGroup(RoundedRectangle(width=b, height=h, corner_radius=.15, color=DUNKEL, stroke_width=5, fill_color=farbe, fill_opacity=1).move_to(pt(x, y)), ph(t, g).move_to(pt(x, y)))
        def weg_(a, b, y, t, farbe=ROT): return VGroup(pfeil((a, y), (b, y), farbe, 8, .28), ph(t, 30, farbe).move_to(pt((a + b) / 2, y + .4)))
        def fluss(x, y, b, teile):
            """Energieflussbild: links 100 %, rechts je Teil (Anteil, Farbe, Ziel-y). Höhe entspricht dem Anteil"""
            H = 2.4; G = VGroup(Rectangle(width=b * .35, height=H, stroke_width=0, fill_color=GELB, fill_opacity=1).move_to(pt(x + b * .175, y))); o = y + H / 2; X0, X1 = x + b * .35, x + b
            for a, f, z in teile:
                h = a * H; u = np.linspace(0, 1, 20); s = u * u * (3 - 2 * u); m0 = o - h / 2; oben = [pt(X0 + (X1 - X0) * k, m0 + (z - m0) * q + h / 2) for k, q in zip(u, s)]; unten = [p + DOWN * h for p in oben]; sp = pt(X1 + .35, z); G.add(Polygon(*oben, sp, *unten[::-1], stroke_width=0, fill_color=f, fill_opacity=1)); o -= h
            return G

        groessen(E=KRAFT, η=GRUEN)
        self.teil("Genutzt und entwertet")
        g_ = fluss(-5, .1, 4.2, [(.4, GRUEN, 1.2), (.6, GRAU, -.75)]); nn = [ph("$100$ %", 30, fett=True).move_to(pt(-4.25, .1)), links(ph("$40$ %  Bewegung", 36, GRUEN), .1, 1.2), links(ph("$60$ %  entwertet", 36, GRAU), .1, -.75)]; w = pz("je breiter, desto mehr Energie", "entwertet:  als Wärme in der Umgebung", x=-5.6, y=-1.9, d=.8, g=38)
        self.sag("Ein Dieselmotor bekommt Energie aus dem Kraftstoff. Aber nicht alles wird zu Bewegung.", [g_[0], nn[0]])
        self.sag("Nur vierzig Prozent treiben das Auto an. Das zeigt ein Energieflussbild: Je breiter der Streifen, desto mehr Energie.", [g_[1], nn[1], w[0]], unter="Nur 40 Prozent treiben das Auto an. Das zeigt ein Energieflussbild: Je breiter der Streifen, desto mehr Energie.")
        self.sag("Sechzig Prozent gehen als Wärme in die Umgebung. Diese Energie ist nicht weg, aber kaum noch nutzbar. Man sagt: entwertet.", [g_[2], nn[2], w[1]], unter="60 Prozent gehen als Wärme in die Umgebung. Diese Energie ist nicht weg, aber kaum noch nutzbar. Man sagt: entwertet.")
        self.teil("Der Wirkungsgrad")
        f = pz(r"$η = \dfrac{E_{nutz}}{E_{zu}}$", x=-5.6, y=1.3, g=54); e = pz("$η$ (eta):  Wirkungsgrad", "$E_{nutz}$:  genutzte Energie", "$E_{zu}$:  zugeführte Energie", x=-.4, y=2, d=.8, g=38); w = pz("Ein Ventilator bekommt $500 J$ und nutzt $350 J$.", r"$η = \dfrac{350 J}{500 J} = 0,7 = 70$ %", "immer kleiner als $1$", x=-5.6, y=-.5, d=1.1, g=42)
        self.sag("Der Wirkungsgrad sagt, welcher Anteil genutzt wird. Sein Zeichen ist der griechische Buchstabe Eta.", [f[0], e[0], e[1], e[2]])
        self.sag("Ein Ventilator bekommt fünfhundert Joule und macht daraus dreihundertfünfzig Joule Bewegung.", w[0], unter="Ein Ventilator bekommt 500 Joule und macht daraus 350 Joule Bewegung.")
        self.sag("Dreihundertfünfzig durch fünfhundert ist null Komma sieben. Der Wirkungsgrad ist siebzig Prozent.", w[1], unter="350 durch 500 ist 0,7. Der Wirkungsgrad ist 70 Prozent.")
        self.sag("Er ist immer kleiner als eins, denn ein Teil wird immer entwertet.", w[2], unter="Er ist immer kleiner als 1, denn ein Teil wird immer entwertet.")
        self.teil("Energie gesucht")
        A = pz("$E_{nutz} = η · E_{zu}$", "LED mit $η = 0,4$,  zugeführt $300 J$", "$E_{nutz} = 0,4 · 300 = 120$,  also $120 J$ Licht", x=-5.6, y=1.9, d=.95, g=42); B = pz("$E_{zu} = E_{nutz} : η$", "Ein Motor mit $η = 0,8$ soll $400 J$ abgeben.", "$E_{zu} = 400 : 0,8 = 500$,  also $500 J$", x=-5.6, y=-.9, d=.95, g=42, bis=5)
        self.sag("Kennst du den Wirkungsgrad, findest du die genutzte Energie mit Mal.", A[0])
        self.sag("Eine LED macht aus dreihundert Joule einhundertzwanzig Joule Licht.", A[1], A[2], unter="Eine LED macht aus 300 Joule 120 Joule Licht.")
        self.sag("Suchst du die zugeführte Energie, teilst du. Sie muss größer sein als die genutzte.", B[0])
        self.sag("Der Motor braucht fünfhundert Joule, damit er vierhundert abgeben kann.", B[1], B[2], unter="Der Motor braucht 500 Joule, damit er 400 abgeben kann.")
        self.teil("Im Kraftwerk")
        a = [kasten_(-5.3, 1.3, "Kessel", 2.1), kasten_(-1.2, 1.3, "Turbine", 2.1), kasten_(2.9, 1.3, "Generator", 2.2)]; b = [weg_(-4.1, -2.4, 1.3, "Dampf"), weg_(0, 1.7, 1.3, "Drehung"), weg_(4.15, 6, 1.3, "elektrisch")]; w = pz("Gas, Biogas, Kohle:  chemische Energie", "Wasser:  Lageenergie", "Wind:  Bewegungsenergie", "Solarzelle:  Strahlung, ohne Turbine", x=-5.6, y=-.2, d=.8, g=38, bis=5)
        self.sag("In vielen Kraftwerken heizt ein Brennstoff Wasser. Der heiße Dampf treibt eine Turbine an.", [a[0], b[0], a[1]])
        self.sag("Die Turbine dreht den Generator, und der liefert elektrische Energie.", [b[1], a[2], b[2]])
        self.sag("Die Energie steckt vorher im Brennstoff.", w[0])
        self.sag("Bei Wasser und Wind treibt das Wasser oder die Luft die Turbine direkt an.", w[1], w[2])
        self.sag("Die Solarzelle braucht gar keine Turbine. Sie nutzt die Strahlung der Sonne.", w[3])
        self.heft("Gut genutzt?", "(1)  Eine Pumpe bekommt $800 J$ und gibt dem Wasser $600 J$.", "Berechne den Wirkungsgrad.", "(2)  Beurteile die Werbung: „Unser Gerät hat $120$ % Wirkungsgrad.“")
        self.sag("Jetzt du: Halte das Video an und rechne in deinem Heft.")
        self.denkpause()
        L = pz(r"$η = \dfrac{600 J}{800 J} = 0,75 = 75$ %", x=-5.6, y=-1.2, g=40) + pz("unmöglich:  Energie entsteht nicht von selbst", x=-5.6, y=-2.4, g=38, fett=True)
        self.sag("Sechshundert durch achthundert ist null Komma sieben fünf, also fünfundsiebzig Prozent.", L[0], unter="600 durch 800 ist 0,75, also 75 Prozent.")
        self.sag("Das ist unmöglich. Sonst käme mehr Energie heraus, als hineingeht.", L[1])
        k, m = self.kasten("Wirkungsgrad", "$η = E_{nutz} : E_{zu}$", "immer kleiner als $1$ oder $100$ %", "Der Rest wird entwertet, meist als Wärme.")
        self.sag("Merke: Der Wirkungsgrad ist genutzte durch zugeführte Energie.", k, m[0], m[1])
        self.sag("Der Rest ist nicht weg, aber entwertet.", m[2], pause=.8)
