"""P8-2.3 Farben und unsichtbares Licht"""
from physik import *


class P8_2_3(Physik):
    nummer, titel = "P8-2.3", "Farben und unsichtbares Licht"
    kurz, code = "Was im weißen Licht steckt", "K3PW7"

    def inhalt(self):
        def spiegel(A, B, d): A, B, d = pt(*A), pt(*B), np.array([*d, 0]); n = int(np.linalg.norm(B - A) / .25); return VGroup(Line(A, B, color=DUNKEL, stroke_width=8), *[Line(A + (B - A) * (i + .5) / n, A + (B - A) * (i + .5) / n + d, color=GRAU, stroke_width=3) for i in range(n)])
        def strahl(A, B, farbe=ROT, w=6, wo=.55): A, B = pt(*A[:2]), pt(*B[:2]); return VGroup(Line(A, B, color=farbe, stroke_width=w), pfeil(A + (B - A) * wo - .42 * (B - A) / np.linalg.norm(B - A), A + (B - A) * wo, farbe, w, .28))
        def winkel_(P, a, b, farbe, r=.9): return Arc(r, a * DEGREES, (b - a) * DEGREES, arc_center=pt(*P), color=farbe, stroke_width=6)

        FA = [("Rot", "#d62f1f"), ("Orange", "#ee8413"), ("Gelb", "#f2c81e"), ("Grün", "#3a9a3f"), ("Blau", "#2563c9"), ("Violett", "#7a35a8")]
        self.teil("Weißes Licht wird bunt")
        pr = Polygon(pt(-3.6, 1.5), pt(-5, -1), pt(-2.2, -1), color=DUNKEL, stroke_width=6, fill_color=BLAU, fill_opacity=.15); ws = strahl((-6.6, -.55), (-4.35, .15), DUNKEL, 7); E0 = pt(-4.35, .15); A0 = [pt(-2.95 + .03 * i, .33 - .055 * i) for i in range(6)]; Z0 = [pt(1, .85 - .46 * i) for i in range(6)]; inn = [Line(E0, a, color=f_, stroke_width=3) for a, (_, f_) in zip(A0, FA)]; aus = [Line(a, z, color=f_, stroke_width=8) for a, z, (_, f_) in zip(A0, Z0, FA)]; sc = Line(pt(1.08, 1.4), pt(1.08, -2), color=DUNKEL, stroke_width=8); fn = [links(ph(t, 32), 1.4, .85 - .46 * i) for i, (t, _) in enumerate(FA)]; n = ph("weißes Licht", 30).move_to(pt(-5.7, -1.55))
        w = pz("Spektrum", "Rot:  am wenigsten", "gebrochen", "Violett:  am stärksten", x=3.2, y=1.2, d=.8, g=32)
        self.sag("Weißes Licht fällt auf ein Prisma aus Glas.", [pr, n], Create(ws))
        self.sag("Dahinter erscheint ein buntes Band, das Spektrum.", [*[Create(q) for q in (*inn, *aus)], FadeIn(sc), *[FadeIn(f_) for f_ in fn], FadeIn(w[0])])
        self.sag("Das Prisma färbt das Licht nicht. Die Farben stecken schon im weißen Licht. Rot wird am wenigsten gebrochen, Violett am stärksten.", [w[1], w[2]], w[3])
        self.sag("Führst du alle Farben wieder zusammen, entsteht Weiß.")
        self.teil("Der Regenbogen")
        tr = Circle(1.45, color=DUNKEL, stroke_width=5, fill_color=BLAU, fill_opacity=.18).move_to(pt(-3, .1)); C_ = pt(-3, .1); q = lambda g_: polar(C_, 1.45, g_); e = strahl(pt(-6.4, q(130)[1]), q(130), DUNKEL, 6); rv = [VGroup(Line(q(130), q(a), color=f_, stroke_width=5), Line(q(a), q(b), color=f_, stroke_width=5), strahl(q(b), q(b) + np.array([-2.2, d_, 0]), f_, 6, .8)) for a, b, d_, f_ in ((-12, -130, -1.95, FA[0][1]), (-4, -122, -1.35, FA[5][1]))]; n = [ph("Regentropfen", 30).move_to(pt(-3, 1.85)), ph("Sonnenlicht", 30).move_to(pt(-5.6, .85)), ph("Rot", 30).move_to(pt(-4.9, -2.75)), ph("Violett", 30).move_to(pt(-6.1, -1.65))]
        w = pz("Tropfen bricht das Licht,", "spiegelt es innen", "und bricht es noch einmal.", "Die Sonne steht hinter dir.", x=-.6, y=1.3, d=.95, g=36)
        self.sag("Bei Regen und Sonne übernehmen die Wassertropfen die Aufgabe des Prismas.", [tr, n[0]], [Create(e), FadeIn(n[1])])
        self.sag("Das Licht wird beim Eintritt gebrochen, innen gespiegelt und beim Austritt noch einmal gebrochen.", [*[Create(v) for v in rv]], [n[2], n[3], w[0], w[1], w[2]])
        self.sag("Dabei trennen sich die Farben. Siehst du einen Regenbogen, steht die Sonne hinter dir.", w[3])
        self.teil("Licht, das du nicht siehst")
        bx = [Rectangle(width=.8, height=1, stroke_width=0, fill_color=f_, fill_opacity=1).move_to(pt(-2 + .8 * i, 1.2)) for i, (_, f_) in enumerate(reversed(FA))]; ra = Rectangle(width=4.8, height=1, color=DUNKEL, stroke_width=5).move_to(pt(0, 1.2)); uv, ir = [Rectangle(width=3.2, height=1, color=DUNKEL, stroke_width=5, fill_color=WHITE, fill_opacity=1).move_to(pt(x, 1.2)) for x in (-4, 4)]; n = [text(t, 32, DUNKEL, True).move_to(pt(x, 1.2)) for x, t in ((-4, "Ultraviolett"), (4, "Infrarot"))]; ns = ph("sichtbares Licht", 32).move_to(pt(0, 2.15)); bs = [[ph(t, 32).move_to(pt(x, .2 - .6 * i)) for i, t in enumerate(z)] for x, z in ((-4, ("Sonnenbrand", "macht Wasser keimfrei")), (4, ("Wärmebildkamera", "Fernbedienung")))]
        self.sag("Das sichtbare Licht ist nur ein kleiner Ausschnitt.", [*bx, ra, ns])
        self.sag("Neben dem Violett liegt das Ultraviolett. Davon bekommst du Sonnenbrand.", [uv, n[0]], [*bs[0]])
        self.sag("Neben dem Rot liegt das Infrarot. Du spürst es als Wärme, und Fernbedienungen senden damit.", [ir, n[1]], [*bs[1]])
        self.teil("Warum ist ein Pullover rot?")
        pu = VMobject(color=DUNKEL, stroke_width=5, fill_color=FA[0][1], fill_opacity=.85).set_points_as_corners([pt(*c) for c in ((-4.1, 1), (-3.5, .8), (-2.9, 1), (-1.9, .5), (-2.2, -.3), (-2.7, -.1), (-2.7, -1.6), (-4.3, -1.6), (-4.3, -.1), (-4.8, -.3), (-5.1, .5), (-4.1, 1))]); ei = [pfeil((-6.1 + .3 * i, 2.4), (-4.35 + .28 * i, .55), f_, 5, .2) for i, (_, f_) in enumerate(FA)]; rf = pfeil((-2.9, .4), (-.9, 2.2), FA[0][1], 9, .3); w = pz("weißes Licht trifft auf:", "alle Farben", "zurück kommt vor allem Rot", "Die anderen Farben", "werden absorbiert.", x=-.4, y=1.2, d=.85, g=36)
        self.sag("Auf den Pullover fällt weißes Licht mit allen Farben.", [pu], [*ei, w[0], w[1]])
        self.sag("Er wirft vor allem das rote Licht zurück. Die anderen Farben schluckt er.", [rf, w[2]], [w[3], w[4]])
        self.heft("Farbenquiz", "(1)  Schreibe die Farben des Spektrums auf,", "von Rot bis Violett.", "(2)  Beurteile: „Unter Wolken bekommt man", "keinen Sonnenbrand.“")
        self.sag("Jetzt du: Halte das Video an und schreibe in dein Heft.")
        self.denkpause()
        L = pz("Rot, Orange, Gelb, Grün, Blau, Violett", x=-5.6, y=-1.6) + pz("falsch:  Wolken lassen Ultraviolett durch.", x=-5.6, y=-2.5, g=36, fett=True)
        self.sag("Die Reihenfolge ist Rot, Orange, Gelb, Grün, Blau, Violett.", L[0])
        self.sag("Die Aussage ist falsch. Ein Teil der ultravioletten Strahlung geht durch die Wolken. Creme dich also ein.", L[1])
        k, m = self.kasten("Farben", "Weißes Licht ist ein Gemisch vieler Farben.", "Violett wird am stärksten gebrochen, Rot am wenigsten.", "unsichtbar:  Ultraviolett und Infrarot")
        self.sag("Merke: Weißes Licht ist ein Gemisch aus vielen Farben.", k, m[0], m[1])
        self.sag("Daneben gibt es Licht, das du nicht siehst: Ultraviolett und Infrarot.", m[2], pause=.8)
