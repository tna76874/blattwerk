"""P7-4.2 Wie Wärme wandert"""
from physik import *


class P7_4_2(Physik):
    nummer, titel = "P7-4.2", "Wie Wärme wandert"
    kurz, code = "Leitung, Konvektion, Strahlung", "7FM9F"

    def inhalt(self):
        groessen(T=KRAFT)
        self.teil("Wärmeleitung")
        be = VGroup(Rectangle(width=2.6, height=1.5, stroke_width=0, fill_color=BLAU, fill_opacity=.3).move_to(pt(-4.2, -1.05)), VMobject(color=DUNKEL, stroke_width=6).set_points_as_corners([pt(-5.5, .3), pt(-5.5, -1.8), pt(-2.9, -1.8), pt(-2.9, .3)])); sb = Line(pt(-4.9, -1.6), pt(-3.1, 2), color=GRAU, stroke_width=15); ga = lambda a, b: np.array([(1 - f) * np.array(pt(-4.9, -1.6)) + f * np.array(pt(-3.1, 2)) for f in (a, b)]); wa_ = [Line(*ga(0, e), color=ROT, stroke_width=15) for e in (.45, .97)]; pu = VGroup(*[pfeil(ga(a, b)[0][:2] + np.array([.35, -.12]), ga(a, b)[1][:2] + np.array([.35, -.12]), ROT, 5, .2) for a, b in ((.48, .68), (.74, .94))])
        w = pz("Energie wandert", "durch den Löffel.", "Der Stoff bleibt am Platz.", "gut:  Kupfer, Eisen", "schlecht:  Holz, Kunststoff, Luft", x=-1.6, y=1.6, d=.92, g=36)
        self.sag("Ein Metalllöffel steht in heißem Tee. Nach kurzer Zeit wird auch der Griff heiß.", [be, sb], [Create(wa_[0])])
        self.sag("Die Energie wandert durch den Löffel nach oben. Das Metall selbst bleibt dabei am Platz. Das heißt Wärmeleitung.", [Create(wa_[1]), *[FadeIn(a) for a in (pu, w[0], w[1], w[2])]])
        self.sag("Metalle leiten gut. Holz, Kunststoff und Luft leiten schlecht.", w[3], w[4])
        self.teil("Konvektion")
        zi = Rectangle(width=6, height=3.9, color=DUNKEL, stroke_width=6).move_to(pt(-3, .3)); hz = VGroup(*[RoundedRectangle(width=.2, height=.9, corner_radius=.08, color=DUNKEL, stroke_width=3, fill_color=ROT, fill_opacity=.6).move_to(pt(-5.6 + .24 * i, -1.05)) for i in range(3)]); fe = Line(pt(-6, .1), pt(-6, 1.7), color=BLAU, stroke_width=13); ku = [CurvedArrow(pt(*a), pt(*b), angle=w_, color=c, stroke_width=7, tip_length=.25) for a, b, w_, c in (((-5.3, -.4), (-4.6, 1.7), -.6, ROT), ((-4.2, 1.85), (-1.1, 1.6), -.3, ROT), ((-.6, 1.2), (-.7, -1), -.5, BLAU), ((-1.2, -1.25), (-4.7, -1.3), -.2, BLAU))]; n = [ph(t, 28).move_to(pt(x, y)) for x, y, t in ((-2.9, .9, "warme Luft"), (-2.9, -.55, "kühlere Luft"))]
        w = pz("Warme Luft dehnt", "sich aus, wird leichter", "und steigt auf.", "Der Stoff strömt", "und nimmt Energie mit.", x=.6, y=1.7, d=.9, g=36)
        self.sag("Über einer Heizung wird die Luft warm. Sie dehnt sich aus, wird leichter und steigt auf.", [zi, hz, fe], [Create(ku[0]), FadeIn(w[0]), FadeIn(w[1]), FadeIn(w[2])])
        self.sag("An der Decke strömt sie weiter, kühlt ab und sinkt wieder nach unten.", [Create(ku[1]), FadeIn(n[0])], [Create(ku[2]), Create(ku[3]), FadeIn(n[1])])
        self.sag("Hier bewegt sich der Stoff und nimmt die Energie mit. Das nennt man Konvektion.", [w[3], w[4]])
        self.teil("Wärmestrahlung")
        so = Circle(.75, color=DUNKEL, stroke_width=4, fill_color=GELB, fill_opacity=1).move_to(pt(-5, .6)); er = Circle(.4, color=DUNKEL, stroke_width=4, fill_color=BLAU, fill_opacity=.6).move_to(pt(1.4, .6)); st = [pfeil((-4.0, y), (.8, y), ROT, 6) for y in (1, .6, .2)]; n = [ph(t, 30).move_to(pt(x, y)) for x, y, t in ((-5, -.5, "Sonne"), (1.4, -.15, "Erde"), (-1.6, 1.5, "leeres Weltall"))]
        w = pz("Energie kommt ohne Stoff an.", "Auch am Lagerfeuer spürst du Strahlung von der Seite.", x=-5.6, y=-1.4, d=.85, g=36)
        self.sag("Zwischen Sonne und Erde ist fast nichts, keine Luft. Trotzdem kommt Energie bei uns an.", [so, er, *n])
        self.sag("Das ist Wärmestrahlung. Sie braucht keinen Stoff.", [*st, w[0]])
        self.sag("Du kennst sie vom Lagerfeuer, wenn dein Gesicht warm wird.", w[1])
        self.teil("Immer von warm nach kalt")
        ks = [VGroup(RoundedRectangle(width=3, height=1.6, corner_radius=.16, color=DUNKEL, stroke_width=4, fill_color=WHITE, fill_opacity=1).move_to(pt(x, .9)), ph(a, 34).move_to(pt(x, 1.2)), ph(b, 36).move_to(pt(x, .6))) for x, a, b in ((-3.6, "Hand", "$33 °C$"), (2.6, "Türklinke", "$20 °C$"))]; p_ = pfeil((-1.95, .9), (.95, .9), ROT, 10, .32); n = text("Energie", 30, ROT).move_to(pt(-.5, 1.35)); w = pz("Metall fühlt sich kalt an,", "weil es die Energie der Hand schnell wegleitet.", x=-5.6, y=-1, d=.85, g=38)
        self.sag("Von allein geht Energie immer vom wärmeren zum kälteren Körper.", [*ks], [p_, n])
        self.sag("Eine Türklinke aus Metall fühlt sich kalt an. Dabei ist sie so warm wie die Holztür. Sie leitet nur die Energie deiner Hand schneller weg.", w[0], w[1])
        self.heft("Drei Wege", "(1)  Ordne zu: Eine Pfanne wird auf der Herdplatte heiß.", "Die Sonne wärmt dein Gesicht. Heißer Rauch steigt auf.", "(2)  Im Winter ist das Fenster offen. Begründe,", "warum keine „Kälte“ hereinkommt.")
        self.sag("Jetzt du: Halte das Video an und schreibe in dein Heft.")
        self.denkpause()
        L = pz("Wärmeleitung,  Strahlung,  Konvektion", x=-5.6, y=-1.6) + pz("Energie geht hinaus: Warme Luft strömt ins Freie.", x=-5.6, y=-2.5, g=34, fett=True)
        self.sag("Die Pfanne wird durch Leitung heiß, dein Gesicht durch Strahlung. Beim Rauch ist es Konvektion.", L[0])
        self.sag("Kälte kann nicht wandern. Die Energie geht mit der warmen Luft hinaus, und kühle Luft strömt nach.", L[1])
        k, m = self.kasten("Wie Wärme wandert", "Leitung:  durch den Stoff hindurch", "Konvektion:  der Stoff strömt mit", "Strahlung:  ganz ohne Stoff")
        self.sag("Merke: Wärme wandert durch Leitung, Konvektion oder Strahlung.", k, m[0], m[1], m[2])
        self.sag("Von allein geht sie immer vom Warmen zum Kalten.", pause=.8)
