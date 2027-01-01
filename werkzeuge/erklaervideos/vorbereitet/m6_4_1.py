"""M6-4.1 Winkel messen und zeichnen"""
from bausteine import *


class M6_4_1(Video):
    nummer, titel = "M6-4.1", "Winkel messen und zeichnen"
    kurz, code = "Mit dem Geodreieck umgehen", "EDX9F"

    def inhalt(self):
        self.teil("Was ist ein Winkel?")
        A = pt(-5.6, -.6); w = VGroup(Line(A, polar(A, 3.6, 0), color=DUNKEL, stroke_width=6), Line(A, polar(A, 3.6, 40), color=DUNKEL, stroke_width=6)); W = Winkel(A, polar(A, 1, 0), polar(A, 1, 40), X_, "$α$", r=1.3); n = [text("Scheitel", 34, ROT).move_to(pt(-5.3, -1.1)), text("Schenkel", 34).move_to(pt(-3.2, -1)), Dot(A, .11, color=ROT).set_z_index(4)]
        self.sag("Ein Winkel hat einen Scheitel und zwei Schenkel. Er sagt, wie weit die Schenkel offen sind.", w, [W, n[0], n[2]], n[1])
        art = []
        for i, (g, t) in enumerate(((40, "spitz"), (90, "recht"), (125, "stumpf"), (180, "gestreckt"), (250, "überstumpf"))):
            M = pt(.5 + i % 3 * 2.3, 1.1 - i // 3 * 2.35); l = VGroup(Line(M, polar(M, .95, 0), color=DUNKEL, stroke_width=5), Line(M, polar(M, .95, g), color=DUNKEL, stroke_width=5), Arc(.45, 0, g * DEGREES, arc_center=M, color=X_, stroke_width=5), text(t, 30).move_to(M + DOWN * .42 + RIGHT * (.1 if g < 200 else .25) + DOWN * (0 if g < 200 else .75))); art.append(l)
        self.sag("Unter neunzig Grad heißt er spitz. Genau neunzig Grad ist ein rechter Winkel, darüber ist er stumpf.", art[0], art[1], art[2], unter="Unter 90° heißt er spitz. Genau 90° ist ein rechter Winkel, darüber ist er stumpf.")
        self.sag("Einhundertachtzig Grad ist eine gerade Linie, also gestreckt. Mehr als einhundertachtzig Grad nennt man überstumpf.", art[3], art[4], unter="180° ist eine gerade Linie, also gestreckt. Mehr als 180° nennt man überstumpf.")
        self.teil("Winkel messen")
        A = pt(-3, -1.6); w = VGroup(Line(A, polar(A, 3.2, 0), color=DUNKEL, stroke_width=6), Line(A, polar(A, 3.6, 50), color=DUNKEL, stroke_width=6)).set_z_index(3); G = geodreieck(A, 3); W = Winkel(A, polar(A, 1, 0), polar(A, 1, 50), M_, r=.7).set_z_index(3); r = zl("1.  Null auf den Scheitel", "2.  Kante an einen Schenkel", "3.  Am anderen Schenkel ablesen", x=.9, y=1.8, d=.85, g=34); a = zl("spitz, also 50°", "und nicht 130°", x=.9, y=-.9, d=.8, g=38); faerbe(a[0], M_)
        self.sag("So misst du: Lege die Null des Geodreiecks auf den Scheitel und die lange Kante an einen Schenkel.", [w, W], [G, r[0]], r[1])
        self.sag("Am anderen Schenkel liest du ab. Dort stehen zwei Zahlen: fünfzig und einhundertdreißig.", r[2], unter="Am anderen Schenkel liest du ab. Dort stehen zwei Zahlen: 50 und 130.")
        self.sag("Welche stimmt? Der Winkel ist spitz, also fünfzig Grad. Überleg dir das immer vor dem Messen.", a[0], a[1], unter="Welche stimmt? Der Winkel ist spitz, also 50°. Überleg dir das immer vor dem Messen.")
        self.teil("Winkel zeichnen")
        A = pt(-3, -1.6); l1 = Line(A, polar(A, 3.2, 0), color=DUNKEL, stroke_width=6).set_z_index(3); G = geodreieck(A, 3); P = Dot(polar(A, 2.15, 110), .1, color=ROT).set_z_index(5); l2 = Line(A, polar(A, 3.4, 110), color=DUNKEL, stroke_width=6).set_z_index(3); W = Winkel(A, polar(A, 1, 0), polar(A, 1, 110), M_, "110°", r=1, weit=.6, g=26); r = zl("Winkel von 110°", "1.  Ersten Schenkel zeichnen", "2.  Geodreieck anlegen", "3.  Bei 110° Punkt setzen", "4.  Verbinden", x=.9, y=1.9, d=.85, g=34)
        self.sag("Ein Winkel von einhundertzehn Grad soll gezeichnet werden. Beginne mit einem Schenkel und lege das Geodreieck an.", r[0], [Create(l1), FadeIn(r[1])], [G, r[2]], unter="Ein Winkel von 110° soll gezeichnet werden. Beginne mit einem Schenkel und lege das Geodreieck an.")
        self.sag("Einhundertzehn Grad ist stumpf, also mehr als neunzig Grad. Bei einhundertzehn setzt du einen Punkt.", [P, r[3]], unter="110° ist stumpf, also mehr als 90°. Bei 110 setzt du einen Punkt.")
        self.sag("Geodreieck weg und verbinden. Fertig.", FadeOut(G), [Create(l2), FadeIn(r[4])], W)
        self.teil("Winkel berechnen")
        A = pt(-3.9, .5); w = VGroup(Line(A + LEFT * 2, A + RIGHT * 2, color=DUNKEL, stroke_width=5), Line(A, polar(A, 1.9, 68), color=DUNKEL, stroke_width=5)); W1 = Winkel(A, polar(A, 1, 0), polar(A, 1, 68), X_, "68°", r=1, g=26); W2 = Winkel(A, polar(A, 1, 68), polar(A, 1, 180), C_, "$α$", r=.8); r = zl(("$α = 180° - 68° = 112°$", ("68°", X_), ("112°", C_)), x=-5.9, y=-.7, g=36, bis=-.4); faerbe(r[0][0], C_); U = uhr(4, 0, (2.5, .9), 1.35); r2 = zl("Von Stunde zu Stunde:  $360° : 12 = 30°$", "Um 4 Uhr:  $4 · 30° = 120°$", x=-.1, y=-1, d=.8, g=34)
        self.sag("Manchmal musst du gar nicht messen. Auf einer Geraden sind beide Winkel zusammen einhundertachtzig Grad.", [w, W1, W2], r[0], unter="Manchmal musst du gar nicht messen. Auf einer Geraden sind beide Winkel zusammen 180°.")
        self.sag("An der Uhr sind es von Stunde zu Stunde dreißig Grad. Um vier Uhr stehen die Zeiger im Winkel von einhundertzwanzig Grad.", U, r2[0], r2[1], unter="An der Uhr sind es von Stunde zu Stunde 30°. Um 4 Uhr stehen die Zeiger im Winkel von 120°.")
        self.heft("(1)  Zeichne einen Winkel von 75°.", "(2)  Wie zeichnest du einen Winkel von 310°?", "(3)  Welcher Winkel gehört zu 5 Uhr?")
        self.sag("Jetzt du: Bearbeite die drei Aufgaben. Halte das Video dafür an.")
        self.denkpause()
        A = pt(5.1, .1); w = VGroup(Line(A, polar(A, 1.5, 0), color=GRUEN, stroke_width=5), Line(A, polar(A, 1.5, 50), color=GRUEN, stroke_width=5), Arc(.55, 50 * DEGREES, 310 * DEGREES, arc_center=A, color=GRUEN, stroke_width=5)); L = gut("spitz, kleiner als 90°", "$360° - 310° = 50°$:  außen herum", "$5 · 30° = 150°$", y=0, d=1)
        self.sag("Fünfundsiebzig Grad ist ein spitzer Winkel. Das hilft dir bei der Wahl der Skala.", L[0], unter="75° ist ein spitzer Winkel. Das hilft dir bei der Wahl der Skala.")
        self.sag("Für dreihundertzehn Grad zeichnest du fünfzig Grad und nimmst den Winkel außen herum.", L[1], w, unter="Für 310° zeichnest du 50° und nimmst den Winkel außen herum.")
        self.sag("Zu fünf Uhr gehören einhundertfünfzig Grad.", L[2], unter="Zu 5 Uhr gehören 150°.")
        k, m = self.kasten("Winkel", "Spitz, recht, stumpf, gestreckt, überstumpf", "Messen: Null auf den Scheitel, Kante an den Schenkel", "Vorher schätzen: spitz oder stumpf?")
        self.sag("Merke: Die Null kommt auf den Scheitel, die lange Kante an einen Schenkel.", k, m[0], m[1])
        self.sag("Überlege vorher, ob der Winkel spitz oder stumpf ist. Dann nimmst du die richtige Skala.", m[2], pause=.8)
