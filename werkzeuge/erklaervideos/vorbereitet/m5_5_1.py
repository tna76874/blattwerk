"""M5-5.1 Negative Zahlen"""
from bausteine import *


class M5_5_1(Video):
    nummer, titel = "M5-5.1", "Negative Zahlen"
    kurz, code = "Unter null: ordnen, Betrag, Koordinaten", "J3MTE"

    def inhalt(self):
        self.teil("Unter null")
        def thermo(x, t):
            o = -1.9; y = lambda v: o + (v + 10) * .2; f = BLAU if t < 0 else ROT; return VGroup(RoundedRectangle(width=.5, height=4.4, corner_radius=.25, color=DUNKEL, stroke_width=4, fill_color=WHITE, fill_opacity=1).move_to(pt(x, .1)), Rectangle(width=.2, height=y(t) - o + .15, stroke_width=0, fill_color=f, fill_opacity=1).move_to(pt(x, o - .15), aligned_edge=DOWN), *[VGroup(Line(pt(x + .25, y(v)), pt(x + .42, y(v)), color=DUNKEL, stroke_width=3), text(str(v).replace("-", "−"), 26).move_to(pt(x + .85, y(v)))) for v in (-10, -5, 0, 5, 10)])
        A = [thermo(-5.4, 7), thermo(-1.9, -4)]; n = [text("7 °C", 40, ROT).move_to(pt(-3.6, 1.9)), text("−4 °C", 40, BLAU).move_to(pt(.2, 1.9))]; r = zl("unter dem Nullpunkt:", "negative Zahlen", x=1.6, y=1, d=.75, g=36)
        self.sag("Im Winter fällt die Temperatur unter null. Dafür brauchst du neue Zahlen.", [A[0], n[0]])
        self.sag("Vier Grad unter null schreibt man mit einem Minuszeichen: minus vier Grad Celsius. Das ist eine negative Zahl.", [A[1], n[1]], r, unter="4 Grad unter null schreibt man mit einem Minuszeichen: −4 °C. Das ist eine negative Zahl.")
        self.teil("Auf der Zahlengeraden")
        S = Strahl(-8, 6, 1, (-6.1, 1), 11.6, form=lambda w: f"{w:.0f}"); a, b = S.marke(-7, "$-7$", BLAU), S.marke(-3, "$-3$", ROT); r = zl(("$-7 < -3$", ("−7", BLAU), ("−3", ROT)), "weiter links heißt kleiner", y=-.9, d=.95, g=42)
        self.sag("Auf der Zahlengeraden stehen die negativen Zahlen links von der null.", S, unter="Auf der Zahlengeraden stehen die negativen Zahlen links von der 0.")
        self.sag("Welche ist kleiner, minus sieben oder minus drei? Lass dich nicht täuschen: minus sieben liegt weiter links, also ist sie kleiner.", a, b, r[0], unter="Welche ist kleiner, −7 oder −3? Lass dich nicht täuschen: −7 liegt weiter links, also ist sie kleiner.")
        self.sag("Denk an die Temperatur: Bei minus sieben Grad ist es kälter als bei minus drei Grad.", r[1], unter="Denk an die Temperatur: Bei −7 Grad ist es kälter als bei −3 Grad.")
        self.teil("Betrag und Gegenzahl")
        S = Strahl(-6, 6, 1, (-6.1, .8), 11.6); a, b = S.marke(-5, "$-5$", BLAU, DOWN), S.marke(5, "$5$", BLAU, DOWN); S.remove(S.z[-5], S.z[5]); pf = [masse(S.p(-5), S.p(0), "5", UP, M_), masse(S.p(0), S.p(5), "5", UP, M_)]; r = zl(("Betrag: $|{-5}| = 5$", "Betrag:|−5|=5", ("−5", BLAU), ("5", M_, 1)), ("Gegenzahl von $-5$ ist $5$", ("−5", BLAU), ("5", BLAU, 1)), y=-1.1, d=.95, g=42, bis=5)
        self.sag("Der Betrag ist der Abstand zur null. Minus fünf ist fünf Schritte entfernt, also ist der Betrag fünf.", [S, a], pf[0], r[0], unter="Der Betrag ist der Abstand zur 0. −5 ist 5 Schritte entfernt, also ist der Betrag 5.")
        self.sag("Auf der anderen Seite liegt genauso weit weg die Gegenzahl, hier die fünf.", [b, pf[1]], r[1], unter="Auf der anderen Seite liegt genauso weit weg die Gegenzahl, hier die 5.")
        self.teil("Koordinaten mit Minus")
        N = Netz((-4, 4), (-3, 3), .7, ort=(-3.2, -.1)); w = [N.pfeil((0, 0), (-3, 0), X_), N.pfeil((-3, 0), (-3, 2), Y_)]; P = VGroup(N.punkt(-3, 2), N.schild(text("$P(-3|2)$", 34), -3, 2, UP, .1)); Q = VGroup(N.punkt(2, -2), N.schild(text("$Q(2|{-2})$", 34), 2, -2, DOWN, .1)); r = zl(("$x = -3$:  nach links", "x=−3:nachlinks", ("−3", X_)), ("$y = -2$:  nach unten", "y=−2:nachunten", ("−2", Y_)), x=1, y=1.4, d=1.1, g=38)
        self.sag("Auch das Koordinatensystem geht jetzt weiter: nach links und nach unten.", N)
        self.sag("Bei P ist x ist minus drei. Du gehst also drei nach links und dann zwei nach oben.", [GrowArrow(w[0]), r[0]], GrowArrow(w[1]), P, unter="Bei P ist x = −3. Du gehst also 3 nach links und dann 2 nach oben.")
        self.sag("Ist y negativ, gehst du nach unten, wie beim Punkt Q.", [Q, r[1]])
        self.heft("(1)  Ordne:  4,  $-9$,  0,  $-2$,  $-11$", "(2)  Gib Betrag und Gegenzahl von $-14$ an.")
        self.sag("Jetzt du: Ordne die Zahlen und bestimme Betrag und Gegenzahl. Halte das Video dafür an.")
        self.denkpause()
        L = gut("$-11 < -9 < -2 < 0 < 4$", "Betrag 14,  Gegenzahl 14", y=.4, d=1.15, g=42)
        self.sag("Ganz links liegt minus elf, dann minus neun, minus zwei, null und vier.", L[0], unter="Ganz links liegt −11, dann −9, −2, 0 und 4.")
        self.sag("Der Betrag von minus vierzehn ist vierzehn, und die Gegenzahl auch.", L[1], unter="Der Betrag von −14 ist 14, und die Gegenzahl auch.")
        k, m = self.kasten("Negative Zahlen", "liegen links von der 0", "weiter links heißt kleiner:  $-7 < -3$", "Betrag: Abstand zur 0, nie negativ")
        self.sag("Merke: Negative Zahlen liegen links von der null. Je weiter links, desto kleiner.", k, m[0], m[1], unter="Merke: Negative Zahlen liegen links von der 0. Je weiter links, desto kleiner.")
        self.sag("Der Betrag ist der Abstand zur null.", m[2], pause=.8, unter="Der Betrag ist der Abstand zur 0.")
