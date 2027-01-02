"""P11-3.2 Der Energieerhaltungssatz"""
from physik import *


class P11_3_2(Physik):
    nummer, titel = "P11-3.2", "Der Energieerhaltungssatz"
    kurz, code = "Nichts geht verloren", "43WAP"

    def inhalt(self):
        groessen(E=KRAFT, m=ROT, v=GRUEN, h=LAENGE, g=ROT)
        self.teil("Auf der Schaukel")
        M = (-3.7, 2.1); R_ = 3.6; an = 42 * DEGREES; bo = Arc(radius=R_, start_angle=-PI / 2 - an, angle=2 * an, color=GRAU, stroke_width=3).move_arc_center_to(pt(*M)); S_ = [(M[0] + R_ * np.sin(a), M[1] - R_ * np.cos(a)) for a in (-an, 0, an)]; ku = [VGroup(Line(pt(*M), pt(*p), color=DUNKEL, stroke_width=4), Circle(.24, color=DUNKEL, stroke_width=3, fill_color=GELB, fill_opacity=1).move_to(pt(*p))) for p in S_]; nn = [ph(t, 32).move_to(pt(*p)) for t, p in (("oben", (-6.1, -1.1)), ("unten", (-3.7, -2.05)))]; w = pz("oben:  nur Lageenergie", "unten:  nur Bewegungsenergie", "dazwischen:  beides", "Summe immer gleich", x=-.6, y=1.5, d=1.05, g=40)
        self.sag("Ein Kind schaukelt. Ganz oben steht es kurz still. Es hat nur Lageenergie.", [bo, ku[0], nn[0], w[0]])
        self.sag("Unten ist es am schnellsten. Die Lageenergie ist zu Bewegungsenergie geworden.", [ku[1], nn[1], w[1]])
        self.sag("Ohne Reibung ist die Summe immer gleich. Deshalb kommt es auf der anderen Seite genauso hoch.", [ku[2], w[2]], w[3])
        self.teil("Das Energiekonto")
        st = [("oben", 1), ("drei Viertel", .75), ("halbe Höhe", .5), ("unten", 0)]; ba = [VGroup(*([Rectangle(width=1.4, height=3 * a, color=DUNKEL, stroke_width=3, fill_color=KRAFT, fill_opacity=1).move_to(pt(-5.1 + 2.3 * i, -1.7 + 1.5 * a))] if a else []), *([Rectangle(width=1.4, height=3 * (1 - a), color=DUNKEL, stroke_width=3, fill_color=WHITE, fill_opacity=1).move_to(pt(-5.1 + 2.3 * i, 1.3 - 1.5 * (1 - a)))] if a < 1 else []), ph(t, 28).move_to(pt(-5.1 + 2.3 * i, -2.1))) for i, (t, a) in enumerate(st)]; w = pz("dunkel:  Lage", "weiß:  Bewegung", "gleich hoch:", "Summe bleibt", x=3.3, y=1.1, d=.8, g=34)
        self.sag("Stell dir ein Konto vor. Oben liegt alles auf dem Konto Lage.", [ba[0], w[0]])
        self.sag("Auf halber Höhe ist die Hälfte umgebucht, unten alles.", [ba[1], w[1]], ba[2], ba[3])
        self.sag("Die Säulen sind immer gleich hoch. Es geht nichts verloren.", [w[2], w[3]])
        self.teil("So rechnest du")
        w = pz("Achterbahn:  Start aus der Ruhe, $20 m$ hoch", "1.  Zustände:  oben und unten,  unten $h = 0$", r"2.  Gleichsetzen:  $m · g · h = \dfrac{1}{2} · m · v²$", r"3.  Auflösen:  $v = \sqrt{2 · g · h}$", r"$v = \sqrt{2 · 9,81 · 20} ≈ 19,8$,  also $19,8 m/s$", x=-5.6, y=1.9, d=1, g=42, bis=6)
        self.sag("Ein Wagen startet in zwanzig Metern Höhe aus der Ruhe. Wie schnell ist er unten?", w[0], unter="Ein Wagen startet in 20 Metern Höhe aus der Ruhe. Wie schnell ist er unten?")
        self.sag("Wähle zwei Zustände und lege fest, wo die Höhe null ist.", w[1])
        self.sag("Setze die Energien gleich. Die Masse steht auf beiden Seiten und fällt weg.", w[2])
        self.sag("Löse nach v auf und setze ein: etwa neunzehn Komma acht Meter pro Sekunde.", w[3], w[4], unter="Löse nach v auf und setze ein: etwa 19,8 Meter pro Sekunde.")
        self.teil("Und in Wirklichkeit?")
        w = pz("Reibung und Luft:", "ein Teil wird thermische Energie", "Die gesamte Energie bleibt trotzdem gleich.", "Start:  $500 J$,  unten $v$ nur für $420 J$", "$500 - 420 = 80$,  also $80 J$ Wärme", x=-5.6, y=1.8, d=.95, g=42, bis=6)
        self.sag("In Wirklichkeit gibt es Reibung. Ein Teil der Energie wird zu Wärme, und die Schaukel schwingt immer weniger.", w[0], w[1])
        self.sag("Verschwunden ist sie nicht. Sie ist nur nicht mehr mechanisch.", w[2])
        self.sag("Fehlen unten achtzig Joule, sind sie in Wärme umgewandelt.", w[3], w[4], unter="Fehlen unten 80 Joule, sind sie in Wärme umgewandelt.")
        self.heft("Hoch hinaus", "Du wirfst einen Ball mit $12 m/s$ senkrecht nach oben.", "(1)  Berechne die Höhe ohne Luftwiderstand.", "(2)  Gib an, wie schnell er in $0 m$ Höhe wieder ankommt.")
        self.sag("Jetzt du: Halte das Video an und rechne in deinem Heft.")
        self.denkpause()
        L = pz(r"$h = \dfrac{v²}{2 · g} = \dfrac{144}{19,62} ≈ 7,3$,  also $7,3 m$", "wieder mit $12 m/s$", x=-5.6, y=-1.2, d=1.05, g=38, bis=5.2)
        self.sag("Diesmal wird Bewegungsenergie zu Lageenergie. Der Ball steigt etwa sieben Komma drei Meter hoch.", L[0], unter="Diesmal wird Bewegungsenergie zu Lageenergie. Der Ball steigt etwa 7,3 Meter hoch.")
        self.sag("Unten hat er wieder die gleiche Energie, also wieder zwölf Meter pro Sekunde.", L[1], unter="Unten hat er wieder die gleiche Energie, also wieder 12 Meter pro Sekunde.")
        k, m = self.kasten("Energieerhaltung", "ohne Reibung:  Summe bleibt gleich", "$m · g · h = \\frac{1}{2} · m · v²$", "mit Reibung:  Teil wird zu Wärme")
        self.sag("Merke: Ohne Reibung bleibt die Summe der mechanischen Energien gleich.", k, m[0], m[1])
        self.sag("Mit Reibung wird ein Teil zu Wärme. Verloren geht nichts.", m[2], pause=.8)
