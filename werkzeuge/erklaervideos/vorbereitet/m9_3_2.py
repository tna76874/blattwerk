"""M9-3.2 Ähnliche Figuren"""
from bausteine import *


class M9_3_2(Video):
    nummer, titel = "M9-3.2", "Ähnliche Figuren"
    kurz, code = "Gleiche Form, andere Größe", "ATH4K"

    def inhalt(self):
        rolle(k=M_, a=X_, h=GRUEN)
        self.teil("Gleiche Form, andere Größe")
        t3 = lambda o, k, **q: Dreieck(pt(*o), pt(o[0] + 3 * k, o[1]), pt(o[0] + .9 * k, o[1] + 1.7 * k), ecken=None, **q); D1 = t3((-6, -.8), .9, seiten=("4", "3", "5")); D2 = t3((-2.4, -.8), 1.35, seiten=("6", "4,5", "7,5")); r = zl("Faktor  $k = 1,5$", "$3 · 1,5 = 4,5$", "$4 · 1,5 = 6$", "$5 · 1,5 = 7,5$", x=2.7, y=1.7, d=.85, g=38); [faerbe(q[:1], f) for q, f in zip(r[1:], (Y_, X_, C_))]; W = [D1.winkel(0, r=.5), D2.winkel(0, r=.5)]; [q.bogen.set_color(GRUEN) for q in W]; [q.feld.set_fill(GRUEN) for q in W]; w = zl("gleiche Winkel, alle Seiten mal $k$", y=-2, g=38)
        self.sag("Diese beiden Dreiecke haben dieselbe Form, aber nicht dieselbe Größe.", D1, D2)
        self.sag("Jede Seite wurde mit demselben Faktor gestreckt: hier mit eins Komma fünf.", r[0], r[1:], unter="Jede Seite wurde mit demselben Faktor gestreckt: hier mit 1,5.")
        self.sag("Die Winkel sind gleich geblieben. Solche Figuren heißen ähnlich.", [W[0], W[1]], w[0])
        self.teil("Zwei Winkel reichen")
        z = zl("Dreieck 1:  40° und 75°", "dritter Winkel:  $180° - 40° - 75° = 65°$", "Dreieck 2:  65° und 75°", "dritter Winkel:  $180° - 65° - 75° = 40°$", "gleiche Winkel, also ähnlich  ✓", y=2, d=.9, g=40); faerbe(z[4], GRUEN)
        self.sag("Sind diese Dreiecke ähnlich? Auf den ersten Blick passen die Winkel nicht.", z[0], z[2])
        self.sag("Berechne jeweils den dritten Winkel. Alle drei zusammen sind einhundertachtzig Grad.", z[1], z[3], unter="Berechne jeweils den dritten Winkel. Alle drei zusammen sind 180°.")
        self.sag("Jetzt siehst du: Die Winkel stimmen überein. Zwei gleiche Winkel genügen also.", z[4])
        self.teil("Oder alle Seitenverhältnisse")
        z = [satz("Seiten 4, 6, 9  und  6, 9, 13,5", -5.6, 2, g=40), satz("$\\dfrac{6}{4} = 1,5$", -5.6, .6, g=44), satz("$\\dfrac{9}{6} = 1,5$", -2.3, .6, g=44), satz("$\\dfrac{13,5}{9} = 1,5$", 1, .6, g=44)]; w = zl("dreimal derselbe Faktor: ähnlich  ✓", "Kleinste zu kleinster, größte zu größter Seite!", y=-1, d=.95, g=38); faerbe(w[0], GRUEN)
        self.sag("Kennst du nur die Seiten, ordne sie der Größe nach.", z[0])
        self.sag("Teile immer die entsprechenden Seiten: kleinste durch kleinste, größte durch größte.", z[1], z[2], z[3])
        self.sag("Kommt dreimal dasselbe heraus, sind die Dreiecke ähnlich.", w[0], w[1])
        self.teil("Wie hoch ist der Baum?")
        y = -1.3; B = [Line(pt(-6.3, y), pt(1.6, y), color=DUNKEL, stroke_width=4), vieleck((-2.6, y), (1.2, y), (1.2, y + 2.85), farbe=OCKERHELL), vieleck((-6, y), (-4.8, y), (-4.8, y + .9), farbe=BLAUFELD), Line(pt(1.2, y), pt(1.2, y + 2.85), color=GRUEN, stroke_width=10), Line(pt(-4.8, y), pt(-4.8, y + .9), color=Y_, stroke_width=10)]; n = [text(t, 30).move_to(pt(a, b)) for t, a, b in (("2 m", -5.4, y - .35), ("1,5 m", -4.2, y + .5), ("12 m", -.7, y - .35), ("$h$", 1.55, y + 1.4))]; r = zl("gleicher Sonnenstand:", "gleiche Winkel", "$k = 12 : 2 = 6$", "$h = 6 · 1,5 = 9$ (m)", x=2.2, y=1.7, d=.9, g=36)
        self.sag("Ein Stab von ein Komma fünf Meter wirft zwei Meter Schatten. Der Schatten eines Baums ist zwölf Meter lang.", [B[0], B[2], B[4], n[0], n[1]], [B[1], B[3], n[2], n[3]], unter="Ein Stab von 1,5 m wirft 2 m Schatten. Der Schatten eines Baums ist 12 m lang.")
        self.sag("Die Sonne steht für beide gleich hoch. Also haben die Dreiecke gleiche Winkel und sind ähnlich.", r[0], r[1])
        self.sag("Der Schatten ist sechsmal so lang. Also ist auch der Baum sechsmal so hoch wie der Stab: neun Meter.", r[2], r[3], unter="Der Schatten ist 6-mal so lang. Also ist auch der Baum 6-mal so hoch wie der Stab: 9 m.")
        self.heft("(1)  Ähnlich?  Seiten 5, 8, 10  und  15, 24, 30", "(2)  Ähnlich?  Winkel 50° und 60°,  60° und 80°", "(3)  Stab 2 m, Schatten 3 m. Turmschatten 36 m: Wie hoch?")
        self.sag("Jetzt du: Prüfe die beiden Paare und berechne die Höhe des Turms. Halte das Video dafür an.")
        self.denkpause()
        L = gut("ja,   $k = 3$", "nein:  70° und 40°", "$k = 12$,   $12 · 2 = 24$ (m)", y=0, d=1)
        self.sag("Alle Seiten werden mit drei gestreckt, also ähnlich.", L[0], unter="Alle Seiten werden mit 3 gestreckt, also ähnlich.")
        self.sag("Die dritten Winkel sind siebzig Grad und vierzig Grad. Das passt nicht zusammen.", L[1], unter="Die dritten Winkel sind 70° und 40°. Das passt nicht zusammen.")
        self.sag("Der Turmschatten ist zwölfmal so lang. Der Turm ist vierundzwanzig Meter hoch.", L[2], unter="Der Turmschatten ist 12-mal so lang. Der Turm ist 24 m hoch.")
        k, m = self.kasten("Ähnlichkeit", "Gleiche Winkel, alle Seiten mal $k$", "Dreiecke: zwei gleiche Winkel genügen", "oder drei gleiche Seitenverhältnisse")
        self.sag("Merke: Ähnliche Figuren haben gleiche Winkel, und alle Seiten sind mit demselben Faktor gestreckt.", k, m[0])
        self.sag("Bei Dreiecken genügen zwei gleiche Winkel oder drei gleiche Verhältnisse.", m[1], m[2], pause=.8)
