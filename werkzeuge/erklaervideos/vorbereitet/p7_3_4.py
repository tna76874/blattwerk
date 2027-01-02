"""P7-3.4 Mond und Finsternisse"""
from physik import *


class P7_3_4(Physik):
    nummer, titel = "P7-3.4", "Mond und Finsternisse"
    kurz, code = "Sonne, Erde und Mond", "K9NEC"

    def inhalt(self):
        KUGEL = "#fff3c4"; halb = lambda x, y, r: VGroup(Circle(r, color=DUNKEL, stroke_width=3, fill_color=DUNKEL, fill_opacity=1).move_to(pt(x, y)), AnnularSector(0, r, PI, -PI / 2, fill_color=KUGEL, fill_opacity=1, stroke_width=0, arc_center=pt(x, y)), Circle(r, color=DUNKEL, stroke_width=3).move_to(pt(x, y)))
        erde = lambda x, y, r: VGroup(Circle(r, color=DUNKEL, stroke_width=3, fill_color=DUNKEL, fill_opacity=1).move_to(pt(x, y)), AnnularSector(0, r, PI, -PI / 2, fill_color="#7db4f0", fill_opacity=1, stroke_width=0, arc_center=pt(x, y)), Circle(r, color=DUNKEL, stroke_width=3).move_to(pt(x, y)))
        self.teil("Der Mond von oben")
        C_ = (-2.6, .1); e = erde(*C_, .42).set_z_index(2); ba = DashedVMobject(Circle(1.75, color=GRAU, stroke_width=3).move_to(pt(*C_)), num_dashes=40); so = VGroup(*[pfeil((2, y), (.9, y), GELB, 7) for y in (1.6, .6, -.4, -1.4)], ph("Sonnenlicht", 30).move_to(pt(1.5, 2.15))); mo = [halb(C_[0] + 1.75 * np.cos(w_), C_[1] + 1.75 * np.sin(w_), .27).set_z_index(3) for w_ in (0, PI / 2, PI, 3 * PI / 2)]; nr = [text(str(i + 1), 28, DUNKEL, True).move_to(pt(C_[0] + 2.3 * np.cos(w_), C_[1] + 2.3 * np.sin(w_))) for i, w_ in enumerate((0, PI / 2, PI, 3 * PI / 2))]; ne = ph("Erde", 28).move_to(pt(C_[0], -.55)); w = pz("1:  Neumond", "2:  zunehmend", "3:  Vollmond", "4:  abnehmend", x=2.8, y=1.5, d=.9, g=36) + pz("Eine Hälfte ist immer beleuchtet. (nicht maßstäblich)", x=-5.6, y=-2.7, g=32)
        self.sag("Der Mond leuchtet nicht selbst. Die Sonne beleuchtet immer eine Hälfte von ihm.", [e, ne, ba, so], [*mo, w[4]])
        self.sag("Er läuft in etwa einem Monat um die Erde. Dabei sehen wir verschieden viel von der hellen Hälfte.", [*nr])
        self.sag("An Stelle eins schaut uns die dunkle Hälfte an. Das ist Neumond.", [w[0], Indicate(mo[0], color=None, scale_factor=1.4)], unter="An Stelle 1 schaut uns die dunkle Hälfte an. Das ist Neumond.")
        self.sag("An Stelle drei sehen wir die ganze helle Hälfte. Das ist Vollmond.", [w[2], Indicate(mo[2], color=None, scale_factor=1.4)], unter="An Stelle 3 sehen wir die ganze helle Hälfte. Das ist Vollmond.")
        self.sag("Dazwischen siehst du den Halbmond, zunehmend an Stelle zwei und abnehmend an Stelle vier.", [w[1], w[3]], unter="Dazwischen siehst du den Halbmond, zunehmend an Stelle 2 und abnehmend an Stelle 4.")
        self.teil("So sieht es am Himmel aus")
        def ph_(x, hell): 
            g = VGroup(Circle(.95, color=DUNKEL, stroke_width=4, fill_color=KUGEL if hell == "voll" else DUNKEL, fill_opacity=1).move_to(pt(x, .8)))
            if hell in ("rechts", "links"): g.add(AnnularSector(0, .95, PI, -PI / 2 if hell == "rechts" else PI / 2, fill_color=KUGEL, fill_opacity=1, stroke_width=0, arc_center=pt(x, .8)), Circle(.95, color=DUNKEL, stroke_width=4).move_to(pt(x, .8)))
            return g
        ks = [[ph_(x, h_), ph(t, 32).move_to(pt(x, -.6))] for x, h_, t in ((-4.8, "neu", "Neumond"), (-1.6, "rechts", "zunehmend"), (1.6, "voll", "Vollmond"), (4.8, "links", "abnehmend"))]; w = pz("von Neumond zu Neumond:  etwa $29,5$ Tage", x=-5.6, y=-1.7, g=38)
        self.sag("Von Deutschland aus siehst du nach Neumond zuerst die rechte Seite hell. Der Mond nimmt zu.", ks[0], ks[1])
        self.sag("Nach Vollmond bleibt die linke Seite hell. Der Mond nimmt ab.", ks[2], ks[3])
        self.sag("Von einem Neumond zum nächsten dauert es etwa neunundzwanzig Komma fünf Tage.", w[0], unter="Von einem Neumond zum nächsten dauert es etwa 29,5 Tage.")
        self.teil("Sonnenfinsternis und Mondfinsternis")
        su = lambda y: Circle(.62, color=DUNKEL, stroke_width=3, fill_color=GELB, fill_opacity=1).move_to(pt(-5.2, y))
        A = [su(1.4), halb(.6, 1.4, .2).rotate(PI).set_z_index(3), erde(3, 1.4, .48).rotate(PI).set_z_index(2), Polygon(pt(.6, 1.6), pt(2.75, 1.45), pt(2.75, 1.35), pt(.6, 1.2), stroke_width=0, fill_color=GRAU, fill_opacity=.7), VGroup(Line(pt(-5.2, 2.02), pt(2.7, 1.45), color=ROT, stroke_width=3), Line(pt(-5.2, .78), pt(2.7, 1.35), color=ROT, stroke_width=3))]
        B = [su(-1.2), erde(.6, -1.2, .48).rotate(PI).set_z_index(3), Polygon(pt(.6, -.72), pt(4.6, -.85), pt(4.6, -1.55), pt(.6, -1.68), stroke_width=0, fill_color=GRAU, fill_opacity=.7), Circle(.2, color=DUNKEL, stroke_width=3, fill_color="#9a6a5a", fill_opacity=1).move_to(pt(3, -1.2)).set_z_index(4), VGroup(Line(pt(-5.2, -.58), pt(4.6, -.85), color=ROT, stroke_width=3), Line(pt(-5.2, -1.82), pt(4.6, -1.55), color=ROT, stroke_width=3))]
        nA = [ph(t, 28).move_to(pt(x, y)) for x, y, t in ((-5.2, .45, "Sonne"), (.6, .85, "Mond"), (3, .6, "Erde"))]; nB = [ph(t, 28).move_to(pt(x, y)) for x, y, t in ((-5.2, -2.15, "Sonne"), (.6, -2.0, "Erde"), (3, -1.95, "Mond"))]; w = [ph("nicht maßstäblich", 26).move_to(pt(-2.3, -2.75))]
        self.sag("Bei einer Sonnenfinsternis steht der Mond zwischen Sonne und Erde. Sein Schatten fällt auf die Erde. Das geht nur bei Neumond.", [A[0], A[1], A[2], *nA, w[0]], [Create(A[4]), FadeIn(A[3])])
        self.sag("Bei einer Mondfinsternis steht die Erde in der Mitte. Der Mond läuft durch ihren Schatten. Das geht nur bei Vollmond.", [B[0], B[1], B[3], *nB], [Create(B[4]), FadeIn(B[2])])
        self.sag("Schau nie ohne Schutzbrille in die Sonne, auch nicht bei einer Finsternis.")
        self.heft("Mondwissen", "(1)  Gib die Reihenfolge der Körper bei einer Mondfinsternis an.", "(2)  Beurteile: „Bei Neumond liegt der Mond", "im Schatten der Erde.“")
        self.sag("Jetzt du: Halte das Video an und schreibe in dein Heft.")
        self.denkpause()
        L = pz("Sonne,  Erde,  Mond", x=-5.6, y=-1.1) + pz("falsch:  Wir sehen nur seine dunkle Seite.", x=-5.6, y=-2, fett=True)
        self.sag("Die Erde steht in der Mitte: Sonne, Erde, Mond.", L[0])
        self.sag("Die Aussage ist falsch. Bei Neumond zeigt uns der Mond nur seine unbeleuchtete Seite.", L[1])
        k, m = self.kasten("Mond und Finsternisse", "Die Sonne beleuchtet immer eine Mondhälfte.", "Sonnenfinsternis:  Mond in der Mitte, Neumond", "Mondfinsternis:  Erde in der Mitte, Vollmond")
        self.sag("Merke: Mondphasen entstehen, weil wir die helle Hälfte verschieden gut sehen.", k, m[0])
        self.sag("Nur bei einer Finsternis geht es um Schatten.", m[1], m[2], pause=.8)
