"""M5-3.4 Körper, Netze und Schrägbilder"""
from bausteine import *


class M5_3_4(Video):
    nummer, titel = "M5-3.4", "Körper, Netze und Schrägbilder"
    kurz, code = "Vom Körper zum Netz und zurück", "3X494"

    def inhalt(self):
        self.teil("Flächen, Kanten, Ecken")
        Q = quader((-6, -1.1), 3.4, 2.4, 2); o = pt(-6, -1.1); v = np.array([2.4 * .36, 2.4 * .36, 0]); E_ = [o, o + RIGHT * 3.4, o + pt(3.4, 2), o + UP * 2]; ec = VGroup(*[Dot(p, .11, color=ROT) for p in E_ + [p + v for p in E_]]); ka = VGroup(*[Line(a, b, color=C_, stroke_width=8) for a, b in [(E_[i], E_[(i + 1) % 4]) for i in range(4)] + [(E_[i] + v, E_[(i + 1) % 4] + v) for i in range(4)] + [(e, e + v) for e in E_]]); r = zl(("6 Flächen", ("6", X_)), ("12 Kanten", ("12", C_)), ("8 Ecken", ("8", ROT)), x=-.2, y=1.5, d=1, g=42)
        self.sag("Ein Quader wird von Flächen begrenzt. Es sind sechs: vorn, hinten, links, rechts, oben und unten.", Q, r[0], unter="Ein Quader wird von Flächen begrenzt. Es sind 6: vorn, hinten, links, rechts, oben und unten.")
        self.sag("Wo zwei Flächen zusammenstoßen, ist eine Kante. Ein Quader hat zwölf davon.", [Create(ka), r[1]], unter="Wo zwei Flächen zusammenstoßen, ist eine Kante. Ein Quader hat 12 davon.")
        self.sag("Kanten treffen sich in Ecken. Das sind acht.", [ec, r[2]], unter="Kanten treffen sich in Ecken. Das sind 8.")
        self.teil("Andere Körper")
        P = VGroup(vieleck((-6.2, -.6), (-4.6, -.6), (-3.9, .1), (-5.1, 1.6), farbe=BLAUFELD), Line(pt(-4.6, -.6), pt(-5.1, 1.6), color=DUNKEL, stroke_width=5), *[DashedLine(pt(*a), pt(*b), color=DUNKEL, stroke_width=3, dash_length=.1) for a, b in (((-6.2, -.6), (-5.5, .1)), ((-5.5, .1), (-3.9, .1)), ((-5.5, .1), (-5.1, 1.6)))]); W = [P, Zylinder(pt(-2, -.5), .8, 2), Kegel(pt(.9, -.5), .85, 2.1), Kugel(pt(3.9, .55), 1.05)]; n = [text(t, 34).move_to(pt(x, -1.4)) for t, x in (("Pyramide", -5), ("Zylinder", -2), ("Kegel", .9), ("Kugel", 3.9))]
        self.sag("Es gibt auch andere Körper. Die Pyramide läuft oben spitz zu.", [W[0], n[0]])
        self.sag("Zylinder, Kegel und Kugel haben gekrümmte Flächen. Eine Kugel hat weder Ecken noch Kanten.", [W[1], n[1]], [W[2], n[2]], [W[3], n[3]])
        self.teil("Aufklappen: das Netz")
        e = .62; x, y = -5.9, -.9; T2 = [((x + 1.5 * e, y + e), 3 * e, 2 * e, BLAUFELD), ((x + 1.5 * e, y + 2.5 * e), 3 * e, e, OCKERHELL), ((x + 1.5 * e, y - .5 * e), 3 * e, e, OCKERHELL), ((x + 1.5 * e, y + 4 * e), 3 * e, 2 * e, BLAUFELD), ((x - .5 * e, y + e), e, 2 * e, LILAHELL), ((x + 3.5 * e, y + e), e, 2 * e, LILAHELL)]; F = [feld(*q[:3], q[3]) for q in T2]; r = zl("3 cm lang, 2 cm breit, 1 cm hoch", "2-mal Boden und Deckel", "2-mal vorn und hinten", "2-mal links und rechts", x=-1.9, y=1.7, d=.9, g=38); [farbig(r[i], f, 0) for i, f in ((1, X_), (2, C_), (3, Y_))]
        self.sag("Schneidet man eine Schachtel auf und klappt sie flach, entsteht ihr Netz.", [F[0], r[0]])
        self.sag("In der Mitte liegt der Boden, oben noch einmal dieselbe Fläche als Deckel.", [F[3], r[1]])
        self.sag("Dazu kommen vorn und hinten, links und rechts. Gegenüberliegende Flächen sind immer gleich groß.", [F[1], F[2], r[2]], [F[4], F[5], r[3]])
        self.teil("Das Schrägbild")
        g = gitter((-6.3, -2), 10, 8, .5, GRUND); [q.set_stroke(NETZ, 2) for q in g]; A, B, C, D = (pt(-5.8, -1.5), pt(-2.8, -1.5), pt(-2.8, .5), pt(-5.8, .5)); w = pt(1, 1); vo = Polygon(A, B, C, D, color=DUNKEL, stroke_width=6, fill_color=BLAUFELD, fill_opacity=.6); sch = [Line(p, p + w, color=C_, stroke_width=6) for p in (B, C, D)]; hi = VGroup(Line(B + w, C + w, color=DUNKEL, stroke_width=6), Line(C + w, D + w, color=DUNKEL, stroke_width=6)); ver = VGroup(*[DashedLine(a, b, color=DUNKEL, stroke_width=4, dash_length=.14) for a, b in ((A, A + w), (A + w, B + w), (A + w, D + w))]); r = zl("1.  Vorderseite zeichnen", ("2.  Tiefe schräg nach hinten:", ("Tiefe", C_)), ("     1 cm = 1 Kästchendiagonale", ("1Kästchendiagonale", C_)), "3.  Hinten verbinden", "4.  Verdecktes stricheln", x=-.7, y=1.8, d=.85, g=36)
        self.sag("Ein Schrägbild zeigt einen Körper räumlich. Zuerst zeichnest du die Vorderseite in echter Größe.", g, [vo, r[0]])
        self.sag("Die Kanten nach hinten zeichnest du schräg. Für ein Zentimeter Tiefe nimmst du eine Kästchendiagonale.", [*[Create(q) for q in sch], r[1], r[2]], unter="Die Kanten nach hinten zeichnest du schräg. Für 1 Zentimeter Tiefe nimmst du eine Kästchendiagonale.")
        self.sag("Dann verbindest du die hinteren Ecken. Was man nicht sieht, wird gestrichelt.", [hi, r[3]], [ver, r[4]])
        self.heft("Ein Quader ist 6 cm lang, 4 cm breit", "und 3 cm hoch. Berechne, wie viel Draht man", "für alle Kanten zusammen braucht.")
        self.sag("Jetzt du: Wie viel Draht brauchst du für alle Kanten dieses Quaders? Halte das Video dafür an.")
        self.denkpause()
        L = zl("jede Länge kommt 4-mal vor", y=-.1) + gut("$4 · (6 + 4 + 3)\\,$cm = 52 cm", y=-1.2, g=44)
        self.sag("Ein Quader hat zwölf Kanten, und jede Länge kommt viermal vor.", L[0], unter="Ein Quader hat 12 Kanten, und jede Länge kommt 4-mal vor.")
        self.sag("Sechs plus vier plus drei ist dreizehn, und vier mal dreizehn ist zweiundfünfzig. Du brauchst zweiundfünfzig Zentimeter Draht.", L[1], unter="6 + 4 + 3 = 13, und 4 · 13 = 52. Du brauchst 52 Zentimeter Draht.")
        k, m = self.kasten("Körper", "Quader: 6 Flächen, 12 Kanten, 8 Ecken", "Netz: alle Flächen aufgeklappt", "Schrägbild: vorn echt, Tiefe als Kästchendiagonale")
        self.sag("Merke: Ein Quader hat sechs Flächen, zwölf Kanten und acht Ecken. Aufgeklappt ergibt er sein Netz.", k, m[0], m[1], unter="Merke: Ein Quader hat 6 Flächen, 12 Kanten und 8 Ecken. Aufgeklappt ergibt er sein Netz.")
        self.sag("Im Schrägbild gehen die Kanten nach hinten schräg, und Verdecktes wird gestrichelt.", m[2], pause=.8)
