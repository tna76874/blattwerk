"""MJ2-1.2 Spiegeln, Körper und Bewegungen"""
from bausteine import *


class MJ2_1_2(Video):
    nummer, titel = "MJ2-1.2", "Spiegeln, Körper und Bewegungen"
    kurz, code = "Zweimal der Weg zum Lotfußpunkt", "7F3WK"

    def inhalt(self):
        self.teil("An einer Ebene spiegeln")
        q = reihe(-6, 1.7, "$P(4|1|5)$", ",", vek("x"), "$=$", spalte("4", "1", "5"), "$+\\; t ·$", spalte("1", "2", "2", farbe=GRUEN), g=38); z = koord("$x_{1} + 2x_{2} + 2x_{3} = 7$", x=1.4, y=1.7, g=38) + zl("$16 + 9t = 7$,   $t = -1$", "$F(3|-1|3)$   bei  $t = -1$", "$P'(2|-3|1)$   bei  $t = -2$", x=-6, y=.3, d=.95, g=40); pf = [Dot(pt(x, -1), .11, color=f) for x, f in ((1.6, M_), (3.1, GRUEN), (4.6, M_))]; li = [Line(pt(1.6, -1), pt(3.1, -1), color=GRUEN, stroke_width=6), Line(pt(3.1, -1), pt(4.6, -1), color=GRUEN, stroke_width=6), Line(pt(3.1, -.1), pt(3.1, -1.9), color=DUNKEL, stroke_width=6)]; n = [text(t, 34).move_to(pt(x, y)) for t, x, y in (("$P$", 1.6, -1.45), ("$F$", 3.45, -1.45), ("$P'$", 4.7, -1.45), ("$t = -1$", 2.3, -.6), ("$t = -2$", 4.1, -.6))]
        self.sag("Spiegeln Sie P an dieser Ebene. Zuerst brauchen Sie den Lotfußpunkt.", z[0], q)
        self.sag("Die Lotgerade trifft die Ebene bei t gleich minus eins.", z[1], [z[2], *pf[:2], li[0], li[2], n[0], n[1], n[3]], unter="Die Lotgerade trifft die Ebene bei t gleich −1.")
        self.sag("Gehen Sie denselben Weg noch einmal, also bis t gleich minus zwei. Dort liegt der Spiegelpunkt.", [z[3], pf[2], li[1], n[2], n[4]], unter="Gehen Sie denselben Weg noch einmal, also bis t gleich −2. Dort liegt der Spiegelpunkt.")
        self.teil("An einem Punkt spiegeln")
        z = zl("$P(4|1|5)$,   $Z(1|2|0)$", "$P' = (2 · 1 - 4\\,|\\,2 · 2 - 1\\,|\\,2 · 0 - 5)$", "$P'(-2|3|-5)$", "Probe: $Z$ ist die Mitte von $P$ und $P'$.", y=1.6, d=1, g=42)
        self.sag("Beim Spiegeln an einem Punkt Z ist Z die Mitte.", z[0])
        self.sag("Rechnen Sie in jeder Zeile zweimal Z minus P.", z[1], z[2])
        self.sag("Zur Probe: Der Mittelwert der Koordinaten ergibt wieder Z.", z[3])
        self.teil("Ein Haus als Körper")
        R = Raum((8, 10, 8), ort=(-4.6, -.8), e=.3, zahlen=False); P = R.p; A, B, C, D_, E_, F_, G_, H_, I_, J_ = [P(*q) for q in ((8, 0, 0), (8, 10, 0), (0, 10, 0), (0, 0, 0), (8, 0, 5), (8, 10, 5), (0, 10, 5), (0, 0, 5), (4, 0, 8), (4, 10, 8))]; hs = VGroup(*[Polygon(*q, color=DUNKEL, stroke_width=4, fill_color=f, fill_opacity=1) for q, f in (((A, B, F_, E_), BLAUFELD), ((B, C, G_, J_, F_), PETROLHELL), ((E_, F_, J_, I_), OCKERHELL))]); r = zl("8 m breit, 10 m lang, Wand 5 m, Dach 3 m", "Quader:  $8 · 10 · 5 = 400$", "Dach:  $\\frac{1}{2} · 8 · 3 · 10 = 120$", "$V = 400 + 120 = 520$  (m³)", "Dachfläche:  $2 · 10 · 5 = 100$  (m²)", x=-.9, y=1.8, d=.92, g=35)
        self.sag("Ein Haus besteht aus einem Quader und einem Dach als Prisma.", hs, r[0])
        self.sag("Rechnen Sie beide Teile getrennt aus und addieren Sie: fünfhundertzwanzig Kubikmeter.", r[1], r[2], r[3], unter="Rechnen Sie beide Teile getrennt aus und addieren Sie: 520 m³.")
        self.sag("Die Dachschräge bekommen Sie mit dem Pythagoras. Sie ist fünf Meter lang, zwei Rechtecke ergeben einhundert Quadratmeter.", r[4], unter="Die Dachschräge bekommen Sie mit dem Pythagoras. Sie ist 5 m lang, zwei Rechtecke ergeben 100 m².")
        self.teil("Eine Drohne fliegt")
        q = reihe(-6, 1.6, vek("x"), "$=$", spalte("10", "20", "0"), "$+\\; t ·$", spalte("2", "1", "2", farbe=M_), "($t$ in s, Angaben in m)", g=38); z = zl("Geschwindigkeit:  $\\sqrt{2^{2} + 1^{2} + 2^{2}} = 3$  (m/s)", "nach 10 s:  $(30|30|20)$", x=-6, y=-.1, d=1, g=40)
        self.sag("Auch Bewegungen beschreibt eine Gerade. t ist jetzt die Zeit in Sekunden.", q)
        self.sag("Der Betrag des Richtungsvektors ist die Geschwindigkeit: drei Meter pro Sekunde.", z[0], unter="Der Betrag des Richtungsvektors ist die Geschwindigkeit: 3 Meter pro Sekunde.")
        self.sag("Nach zehn Sekunden ist die Drohne zwanzig Meter hoch.", z[1], unter="Nach 10 Sekunden ist die Drohne 20 m hoch.")
        self.heft("(1)  Spiegeln Sie $P(3|4|1)$ an der Ebene", "$2x_{1} + 2x_{2} + x_{3} = 6$.", "(2)  Ein Ball rollt mit dem Vektor $(3|4|0)$ in m/s. Wie schnell ist er?")
        self.sag("Jetzt Sie: Bestimmen Sie Spiegelpunkt und Geschwindigkeit. Halten Sie das Video dafür an.")
        self.denkpause()
        L = gut("$15 + 9t = 6$,   $t = -1$,   $F(1|2|0)$", "$P'(-1|0|-1)$   bei  $t = -2$", "$\\sqrt{9 + 16} = 5$  (m/s)", y=-.3, d=1)
        self.sag("Der Lotfußpunkt gehört zu t gleich minus eins, der Spiegelpunkt zu minus zwei.", L[0], L[1], unter="Der Lotfußpunkt gehört zu t gleich −1, der Spiegelpunkt zu −2.")
        self.sag("Der Ball rollt mit fünf Metern pro Sekunde.", L[2], unter="Der Ball rollt mit 5 Metern pro Sekunde.")
        k, m = self.kasten("Spiegeln und Bewegen", "Ebene: bis $F$ und denselben Weg weiter", "Punkt: $Z$ ist die Mitte", "Betrag der Richtung: Geschwindigkeit")
        self.sag("Merke: Beim Spiegeln gehen Sie den Weg zum Lotfußpunkt zweimal.", k, m[0], m[1])
        self.sag("Bei Bewegungen ist der Betrag des Richtungsvektors die Geschwindigkeit.", m[2], pause=.8)
