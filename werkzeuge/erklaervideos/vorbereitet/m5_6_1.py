"""M5-6.1 Flächeninhalte messen"""
from bausteine import *


class M5_6_1(Video):
    nummer, titel = "M5-6.1", "Flächeninhalte messen"
    kurz, code = "Mit Quadraten auslegen und umwandeln", "WRA7K"

    def inhalt(self):
        rolle(a=X_, b=C_)
        self.teil("Wie viele Quadrate passen hinein?")
        G = gitter((-6, -1.2), 6, 4, .75, GRUND); e = gitter((-6, -1.2), 1, 1, .75, GELB); R = gitter((-6, -1.2), 6, 1, .75); voll = gitter((-6, -1.2), 6, 4, .75); mz = [masse((-6, -1.2), (-1.5, -1.2), "6 cm", DOWN, X_), text("4 cm", 34, C_).move_to(pt(-.9, .3))]; r = zl("1 cm²:  Quadrat mit 1 cm Seite", ("1 Reihe:  6 cm²", ("6", X_)), ("4 Reihen:  $4 · 6 = 24$ cm²", ("4", C_), ("4", C_, 1), ("6", X_)), x=.3, y=1.7, d=1, g=36)
        self.sag("Der Flächeninhalt sagt, wie oft ein Einheitsquadrat in eine Figur passt.", G, [e, r[0]])
        self.sag("In eine Reihe passen sechs Quadrate, denn das Rechteck ist sechs Zentimeter lang.", [R, mz[0], r[1]], unter="In eine Reihe passen 6 Quadrate, denn das Rechteck ist 6 Zentimeter lang.")
        self.sag("Vier Reihen passen übereinander. Das sind vier mal sechs, also vierundzwanzig Quadratzentimeter.", [voll, mz[1]], r[2], unter="4 Reihen passen übereinander. Das sind 4 · 6, also 24 Quadratzentimeter.")
        f = zl(("Rechteck:  $A = a · b$"), "Quadrat:  $A = a · a$", x=.3, y=-1.3, d=.8, g=38, bis=5.2)
        self.sag("Darum gilt beim Rechteck: Länge mal Breite. Beim Quadrat sind beide gleich.", f[0], f[1])
        self.teil("Warum die Umwandlungszahl 100 ist")
        Q = gitter((-5.9, -2), 10, 10, .42, BLAUFELD); mz = [masse((-5.9, -2), (-1.7, -2), "10 mm = 1 cm", DOWN, X_, ab=.1)]; r = zl("10 Reihen mit je 10 Quadraten", "$10 · 10 = 100$", ("1 cm² = 100 mm²", ("100", M_)), x=-1, y=1.7, d=1, g=40)
        self.sag("Ein Quadratzentimeter unter der Lupe: Jede Seite ist zehn Millimeter lang.", Q, mz, unter="Ein Quadratzentimeter unter der Lupe: Jede Seite ist 10 Millimeter lang.")
        self.sag("Also passen zehn Reihen mit je zehn kleinen Quadraten hinein. Das sind einhundert, nicht zehn.", r[0], r[1], r[2], unter="Also passen 10 Reihen mit je 10 kleinen Quadraten hinein. Das sind 100, nicht 10.")
        self.teil("Die Treppe der Flächen")
        n = ("km²", "ha", "a", "m²", "dm²", "cm²", "mm²"); K_ = karten(n, (-.5, 1.4), 1.75, .9, OCKERHELL, 36); pf = [VGroup(CurvedArrow(K_[i].get_top() + RIGHT * .1, K_[i + 1].get_top() + LEFT * .1, angle=-1.5, color=M_, stroke_width=4, tip_length=.15), text("$· 100$", 26, M_).move_to(K_[i].get_top() + pt(.87, .62))) for i in range(6)]; r = zl(("7 m² = 700 dm²", ("7", X_), ("700", X_)), ("4500 mm² = 45 cm²", ("4500", X_), ("45", X_, 1)), "1 a ist 10 m mal 10 m,   1 ha ist 100 m mal 100 m", y=-.3, d=.95, g=40)
        self.sag("Von einer Flächeneinheit zur nächsten ist es immer der Faktor einhundert.", K_, pf, unter="Von einer Flächeneinheit zur nächsten ist es immer der Faktor 100.")
        self.sag("Sieben Quadratmeter sind siebenhundert Quadratdezimeter. Viertausendfünfhundert Quadratmillimeter sind fünfundvierzig Quadratzentimeter.", r[0], r[1], unter="7 Quadratmeter sind 700 Quadratdezimeter. 4500 Quadratmillimeter sind 45 Quadratzentimeter.")
        self.sag("Ein Ar und ein Hektar kennt man von Feldern. Ein Hektar ist etwas größer als ein Fußballfeld.", hebe(VGroup(K_[1], K_[2]), 1.1), r[2])
        self.teil("Erst gleiche Einheit")
        z = zl(("Regalbrett:  $a = 9\\,$dm,  $b = 25\\,$cm", ("9", X_), ("25", C_)), ("$a = 90\\,$cm", ("90", X_)), ("$A = 90\\,$cm${}· 25\\,$cm = 2250 cm²", ("90", X_), ("25", C_)), y=1.7, d=1.1, g=42)
        self.sag("Ein Regalbrett ist neun Dezimeter lang und fünfundzwanzig Zentimeter breit. So darfst du noch nicht multiplizieren.", z[0], unter="Ein Regalbrett ist 9 Dezimeter lang und 25 Zentimeter breit. So darfst du noch nicht multiplizieren.")
        self.sag("Erst beide Längen in Zentimeter. Dann sind es zweitausendzweihundertfünfzig Quadratzentimeter.", z[1], z[2], unter="Erst beide Längen in Zentimeter. Dann sind es 2250 Quadratzentimeter.")
        self.heft("(1)  Gib 12 dm² in cm² an.", "(2)  Gib 800 a in ha an.", "(3)  Berechne den Flächeninhalt:  $a = 15\\,$m,  $b = 8\\,$m")
        self.sag("Jetzt du: Wandle um und berechne den Flächeninhalt. Halte das Video dafür an.")
        self.denkpause()
        L = gut("12 dm² = 1200 cm²", "800 a = 8 ha", "$A = 15\\,$m${}· 8\\,$m = 120 m²", y=0, d=1)
        self.sag("Zur kleineren Einheit mal einhundert, zur größeren geteilt durch einhundert.", L[0], L[1], unter="Zur kleineren Einheit mal 100, zur größeren geteilt durch 100.")
        self.sag("Und fünfzehn mal acht ist einhundertzwanzig, also einhundertzwanzig Quadratmeter.", L[2], unter="Und 15 · 8 = 120, also 120 Quadratmeter.")
        k, m = self.kasten("Flächeninhalt", "zählt Einheitsquadrate", "Rechteck:  $A = a · b$", "Umwandlungszahl 100")
        self.sag("Merke: Der Flächeninhalt zählt Einheitsquadrate. Beim Rechteck rechnest du Länge mal Breite.", k, m[0], m[1])
        self.sag("Bei Flächen ist die Umwandlungszahl einhundert.", m[2], pause=.8, unter="Bei Flächen ist die Umwandlungszahl 100.")
