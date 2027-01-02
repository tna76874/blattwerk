"""P9-1.1 Energie speichern und übertragen"""
from physik import *


class P9_1_1(Physik):
    nummer, titel = "P9-1.1", "Energie speichern und übertragen"
    kurz, code = "Formen, Wege und Erhaltung", "J3P7H"

    def inhalt(self):
        def wagen(x, y, b=1.5, farbe=BLAUHELL): return VGroup(Rectangle(width=b, height=.55, color=DUNKEL, stroke_width=4, fill_color=farbe, fill_opacity=1).move_to(pt(x, y + .45)), *[Circle(.17, color=DUNKEL, stroke_width=4, fill_color=WHITE, fill_opacity=1).move_to(pt(x + d * b * .3, y + .17)) for d in (-1, 1)])
        def mensch(x, y, h=1.3, farbe=DUNKEL, dreh=0): e = h / 1.3; return VGroup(Circle(.17 * e, color=farbe, stroke_width=5, fill_color=WHITE, fill_opacity=1).move_to(pt(x, y + 1.13 * e)), *[Line(pt(x + a * e, y + b * e), pt(x + c * e, y + d * e), color=farbe, stroke_width=6) for a, b, c, d in ((0, .96, 0, .42), (0, .8, -.24, .5), (0, .8, .24, .5), (0, .42, -.18, 0), (0, .42, .18, 0))]).rotate(dreh * DEGREES, about_point=pt(x, y))
        def boden(x0, x1, y): return Line(pt(x0, y), pt(x1, y), color=GRAU, stroke_width=5)
        def ball(x, y, r=.17, farbe=BLAU): return Circle(r, color=DUNKEL, stroke_width=3, fill_color=farbe, fill_opacity=1).move_to(pt(x, y))

        def kasten_(x, y, t, b=2.5, h=.95, farbe=BLAUHELL, g=34): return VGroup(RoundedRectangle(width=b, height=h, corner_radius=.15, color=DUNKEL, stroke_width=5, fill_color=farbe, fill_opacity=1).move_to(pt(x, y)), ph(t, g).move_to(pt(x, y)))
        def weg_(a, b, y, t, farbe=ROT): return VGroup(pfeil((a, y), (b, y), farbe, 8, .28), ph(t, 30, farbe).move_to(pt((a + b) / 2, y + .4)))
        def fluss(x, y, b, teile):
            """Energieflussbild: links 100 %, rechts je Teil (Anteil, Farbe, Ziel-y). Höhe entspricht dem Anteil"""
            H = 2.4; G = VGroup(Rectangle(width=b * .35, height=H, stroke_width=0, fill_color=GELB, fill_opacity=1).move_to(pt(x + b * .175, y))); o = y + H / 2; X0, X1 = x + b * .35, x + b
            for a, f, z in teile:
                h = a * H; u = np.linspace(0, 1, 20); s = u * u * (3 - 2 * u); m0 = o - h / 2; oben = [pt(X0 + (X1 - X0) * k, m0 + (z - m0) * q + h / 2) for k, q in zip(u, s)]; unten = [p + DOWN * h for p in oben]; sp = pt(X1 + .35, z); G.add(Polygon(*oben, sp, *unten[::-1], stroke_width=0, fill_color=f, fill_opacity=1)); o -= h
            return G

        self.teil("Wo steckt Energie?")
        r = [["Energieform", "Beispiel"], ["Lageenergie", "Apfel oben am Baum"], ["Bewegungsenergie", "rollender Ball"], ["Spannenergie", "gedehntes Gummiband"], ["thermische Energie", "heiße Suppe"], ["chemische Energie", "Müsliriegel, Akku"]]; G, Z = tabelle(r, (0, .2), (4.6, 5.2), .78, 34)
        self.sag("Energie kannst du nicht sehen. Aber sie steckt in vielen Dingen.")
        self.sag("Ein Apfel hoch oben am Baum hat Lageenergie. Ein rollender Ball hat Bewegungsenergie.", [G, *Z[0]], [*Z[1]], [*Z[2]])
        self.sag("Ein gedehntes Gummiband speichert Spannenergie, eine heiße Suppe thermische Energie.", [*Z[3]], [*Z[4]])
        self.sag("In einem Müsliriegel und in einem Akku steckt chemische Energie.", [*Z[5]])
        self.teil("Vier Wege der Energie")
        r = [["Weg", "Beispiel"], ["mechanisch", "Hand schiebt Kiste"], ["elektrisch", "Kabel zum Föhn"], ["thermisch", "Herdplatte heizt Pfanne"], ["Strahlung", "Lagerfeuer wärmt Gesicht"]]; G, Z = tabelle(r, (0, .4), (3.8, 6.2), .85, 36)
        self.sag("Energie kann von einem Körper auf einen anderen übergehen. Dafür gibt es vier Wege.", [G, *Z[0]])
        self.sag("Mechanisch, mit Kraft und Bewegung. Elektrisch, durch ein Kabel.", [*Z[1]], [*Z[2]])
        self.sag("Thermisch, von warm nach kalt. Und durch Strahlung.", [*Z[3]], [*Z[4]])
        self.teil("Die Energiekette")
        a = [kasten_(-5.1, .8, "Akku"), kasten_(0, .8, "Motor"), kasten_(5.1, .8, "Ventilator", 2.6)]; b = [weg_(-3.7, -1.4, .8, "elektrisch"), weg_(1.4, 3.65, .8, "mechanisch")]; w = pz("Kasten:  Gerät oder Speicher", "Pfeil:  Weg der Energie", x=-5.6, y=-1, d=.9, g=40)
        self.sag("Eine Energiekette zeigt, woher die Energie kommt und wohin sie geht. Zum Beispiel beim Handventilator.", a[0], w[0])
        self.sag("Der Akku gibt Energie elektrisch an den Motor.", [b[0], a[1], w[1]])
        self.sag("Der Motor gibt sie mechanisch an den Ventilator weiter.", [b[1], a[2]])
        self.teil("Energie geht nicht verloren")
        bo = boden(-6.3, .6, -1.7); hg = VMobject(color=DUNKEL, stroke_width=6).set_points_smoothly([pt(-6, 1.3), pt(-5, .1), pt(-3.6, -1.3), pt(-2.2, -.9), pt(-.9, .2), pt(-.2, 1)]); B = [ball(-5.78, 1.32, .22, GELB), ball(-3.3, -1.12, .22, GELB), ball(-.72, .72, .22, GELB)]; nn = [text(t, 34, DUNKEL, True).move_to(pt(*p)) for t, p in (("A", (-5.3, 1.7)), ("B", (-3.1, -.65)), ("C", (-1.2, 1)))]; w = pz("A:  nur Lageenergie", "B:  viel Bewegungsenergie", "C:  wieder Lageenergie,", "etwas weniger hoch", "Der Rest ist jetzt", "thermische Energie.", x=1.2, y=1.9, d=.75, g=36)
        self.sag("Eine Kugel liegt am Hang. Oben hat sie nur Lageenergie.", [bo, hg, B[0], nn[0], w[0]])
        self.sag("Beim Rollen wird daraus Bewegungsenergie. Unten ist sie am größten.", [B[1], nn[1], w[1]])
        self.sag("Auf der anderen Seite wird sie wieder zu Lageenergie. Aber die Kugel kommt nicht ganz so hoch.", [B[2], nn[2], w[2], w[3]])
        self.sag("Ist Energie verschwunden? Nein. Durch Reibung sind Kugel und Bahn ein wenig wärmer geworden.", [w[4], w[5]])
        self.sag("Das ist die Energieerhaltung: Energie entsteht nicht und verschwindet nicht. Sie wird nur umgewandelt. Ihre Einheit ist das Joule.")
        self.heft("Auf dem Trampolin", "(1)  Nenne die Energieformen beim Trampolinspringen:", "ganz oben, kurz vor dem Tuch, ganz unten.", "(2)  Zeichne die Energiekette:", "Solarzelle, Motor, Spielzeugauto.")
        self.sag("Jetzt du: Halte das Video an und schreibe in dein Heft.")
        self.denkpause()
        L = pz("Lageenergie,  Bewegungsenergie,  Spannenergie", x=-5.6, y=-1.6, g=38) + pz("elektrisch zum Motor, mechanisch zum Auto", x=-5.6, y=-2.5, g=38)
        self.sag("Oben ist es Lageenergie, kurz vor dem Tuch vor allem Bewegungsenergie, ganz unten Spannenergie im Tuch.", L[0])
        self.sag("Die Solarzelle gibt die Energie elektrisch an den Motor, der Motor mechanisch an das Auto.", L[1])
        k, m = self.kasten("Energie", "Man kann sie speichern, übertragen, umwandeln.", "Wege:  mechanisch, elektrisch, thermisch, Strahlung", "Energieerhaltung:  Sie geht nie verloren.")
        self.sag("Merke: Energie kann man speichern, übertragen und umwandeln.", k, m[0], m[1])
        self.sag("Dabei geht sie nie verloren.", m[2], pause=.8)
