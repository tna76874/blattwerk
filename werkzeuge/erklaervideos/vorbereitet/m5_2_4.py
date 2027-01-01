"""M5-2.4 Maßstab"""
from bausteine import *


class M5_2_4(Video):
    nummer, titel = "M5-2.4", "Maßstab"
    kurz, code = "Von der Karte in die Wirklichkeit und zurück", "43MAE"

    def inhalt(self):
        self.teil("Was bedeutet 1 : 100?")
        H = VGroup(feld((-4.2, .2), 2.6, 2, BLAUFELD), vieleck((-5.7, 1.2), (-4.2, 2.3), (-2.7, 1.2), farbe=ROTHELL), feld((-4.2, -.3), .6, 1, OCKERHELL)); mz = masse((-5.5, -.8), (-2.9, -.8), "8 cm", DOWN, X_); r = zl("auf dem Plan: 1 cm", "in Wirklichkeit: 100 cm = 1 m", ("$8 · 100\\,$cm = 800 cm = 8 m", ("8", X_), ("100", M_), ("8m", Y_)), x=-1.4, y=1.7, d=1, g=38)
        self.sag("Ein Haus passt nicht ins Heft. Darum zeichnet man es verkleinert. Der Maßstab eins zu einhundert sagt, wie stark.", H, unter="Ein Haus passt nicht ins Heft. Darum zeichnet man es verkleinert. Der Maßstab 1 : 100 sagt, wie stark.")
        self.sag("Ein Zentimeter auf dem Plan sind einhundert Zentimeter in Wirklichkeit, also ein Meter.", r[0], r[1], unter="1 Zentimeter auf dem Plan sind 100 Zentimeter in Wirklichkeit, also 1 Meter.")
        self.sag("Das Haus ist auf dem Plan acht Zentimeter breit. In Wirklichkeit sind es acht mal einhundert Zentimeter, also acht Meter.", mz, r[2], unter="Das Haus ist auf dem Plan 8 Zentimeter breit. In Wirklichkeit sind es 8 · 100 Zentimeter, also 8 Meter.")
        self.teil("Karte und Wirklichkeit")
        A = [karten((t,), (x, 1.1), 3.4, 1.1, f, 38) for t, x, f in (("Karte", -4, BLAUFELD), ("Wirklichkeit", 2.8, OCKERHELL))]; p = [VGroup(CurvedArrow(pt(-2.2, 1.35), pt(1, 1.35), angle=-.8, color=M_, stroke_width=6, tip_length=.22), text("$· 50\\,000$", 36, M_).move_to(pt(-.6, 2.4))), VGroup(CurvedArrow(pt(1, .85), pt(-2.2, .85), angle=-.8, color=M_, stroke_width=6, tip_length=.22), text("$: 50\\,000$", 36, M_).move_to(pt(-.6, -.2)))]; r = zl(("$6 · 50\\,000\\,$cm = 300 000 cm", ("6", X_)), ("= 3000 m = 3 km", ("3km", Y_)), y=-1.2, d=.9, g=38)
        self.sag("Auf einer Wanderkarte steht eins zu fünfzigtausend. Von der Karte zur Wirklichkeit multiplizierst du.", A, p[0], unter="Auf einer Wanderkarte steht 1 : 50 000. Von der Karte zur Wirklichkeit multiplizierst du.")
        self.sag("Sechs Zentimeter auf der Karte sind also dreihunderttausend Zentimeter.", r[0], unter="6 Zentimeter auf der Karte sind also 300 000 Zentimeter.")
        self.sag("Einhundert Zentimeter sind ein Meter. Das macht dreitausend Meter oder drei Kilometer.", r[1], unter="100 Zentimeter sind 1 Meter. Das macht 3000 Meter oder 3 Kilometer.")
        self.sag("Umgekehrt, von der Wirklichkeit zur Karte, dividierst du durch dieselbe Zahl.", p[1])
        self.teil("Ein Zimmer zeichnen: 1 : 50")
        z = zl("Zimmer: 4 m lang, 3 m breit", ("4 m = 400 cm,   $400 : 50 = 8$", ("8", X_)), ("3 m = 300 cm,   $300 : 50 = 6$", ("6", C_)), x=-.9, y=1.8, d=1, g=36); R = feld((-4, .2), 4.4, 3.3, WHITE); mz = [masse((-6.2, -1.45), (-1.8, -1.45), "8 cm", DOWN, X_), text("6 cm", 34, C_).move_to(pt(-4, 1.5))]; l = Line(pt(-6.2, 1.85), pt(-6.2, -1.45), color=C_, stroke_width=9)
        self.sag("Ein Zimmer ist vier Meter lang und drei Meter breit. Du zeichnest es im Maßstab eins zu fünfzig.", z[0], unter="Ein Zimmer ist 4 Meter lang und 3 Meter breit. Du zeichnest es im Maßstab 1 : 50.")
        self.sag("Zuerst alles in Zentimeter, dann durch fünfzig teilen. Aus vier Metern werden acht Zentimeter.", z[1], [R, mz[0]], unter="Zuerst alles in Zentimeter, dann durch 50 teilen. Aus 4 Metern werden 8 Zentimeter.")
        self.sag("Aus drei Metern werden sechs Zentimeter.", z[2], [l, text("6 cm", 34, C_).next_to(l, RIGHT, buff=.15)], unter="Aus 3 Metern werden 6 Zentimeter.")
        self.teil("Manchmal wird vergrößert")
        a = VGroup(Ellipse(width=.18, height=.11, color=DUNKEL, fill_color=ROT, fill_opacity=1, stroke_width=2), Dot([-.11, 0, 0], .03, color=DUNKEL)).move_to(pt(-5, .8)); b = a.copy().scale(20).move_to(pt(-1.2, .8)); r = zl(("20 : 1 heißt: Das Bild ist 20-mal so groß.", ("20", M_)), ("Bild 8 cm,  Käfer $80\\,$mm${}: 20 = 4\\,$mm", ("4mm", Y_)), y=-1.3, d=.9, g=38)
        self.sag("Winzige Dinge zeichnet man größer. Dann steht die große Zahl vorn: zwanzig zu eins.", a, b, r[0], unter="Winzige Dinge zeichnet man größer. Dann steht die große Zahl vorn: 20 : 1.")
        self.sag("Ist der Käfer auf dem Bild acht Zentimeter lang, ist er in Wirklichkeit achtzig Millimeter geteilt durch zwanzig, also vier Millimeter.", r[1], unter="Ist der Käfer auf dem Bild 8 Zentimeter lang, ist er in Wirklichkeit 80 Millimeter geteilt durch 20, also 4 Millimeter.")
        self.heft("Berechne.", "(1)  Karte 1 : 25 000, Strecke auf der Karte 12 cm", "(2)  Plan 1 : 200, Gebäude in Wirklichkeit 30 m lang")
        self.sag("Jetzt du: Bestimme die wirkliche Strecke und die Länge auf dem Plan. Halte das Video dafür an.")
        self.denkpause()
        L = gut("$12 · 25\\,000\\,$cm = 300 000 cm = 3 km", "3000 cm : 200 = 15 cm", y=-.1, d=1.15)
        self.sag("Zwölf mal fünfundzwanzigtausend Zentimeter sind dreihunderttausend Zentimeter, also drei Kilometer.", L[0], unter="12 · 25 000 Zentimeter sind 300 000 Zentimeter, also 3 Kilometer.")
        self.sag("Dreißig Meter sind dreitausend Zentimeter. Geteilt durch zweihundert sind das fünfzehn Zentimeter.", L[1], unter="30 Meter sind 3000 Zentimeter. Geteilt durch 200 sind das 15 Zentimeter.")
        k, m = self.kasten("Maßstab", "1 : 100 heißt: 1 cm sind in Wirklichkeit 100 cm", "Karte zur Wirklichkeit: mal", "Wirklichkeit zur Karte: geteilt")
        self.sag("Merke: Der Maßstab sagt, wie viele Zentimeter ein Zentimeter auf der Karte bedeutet.", k, m[0])
        self.sag("Zur Wirklichkeit multiplizierst du, zur Karte dividierst du.", m[1], m[2], pause=.8)
