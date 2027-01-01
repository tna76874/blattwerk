"""MJ1-2.1 Von der Änderungsrate zum Bestand"""
from bausteine import *


class MJ1_2_1(Video):
    nummer, titel = "MJ1-2.1", "Von der Änderungsrate zum Bestand"
    kurz, code = "Flächen zählen den Bestand", "N3CH7"

    def inhalt(self):
        self.teil("Wie viel Wasser ist im Tank?")
        N = Netz((0, 9), (-3, 5), .62, .5, ort=(-3.7, -.1), namen=("$t$", "Rate")); g = lambda t: 4 if t <= 3 else 10 - 2 * t if t <= 6 else -2; K1 = VGroup(Line(N.p(0, 4), N.p(3, 4)), Line(N.p(3, 4), N.p(6, -2)), Line(N.p(6, -2), N.p(9, -2))).set_color(Y_).set_stroke(width=7); F = [flaeche(N, g, 0, 3, BLAUFELD), flaeche(N, g, 3, 5, PETROLHELL), flaeche(N, g, 5, 9, ROTHELL, n=81)]; n = [text(t, 32, f).move_to(N.p(a, b)).set_z_index(3) for t, a, b, f in (("$+12$", 1.5, 2, X_), ("$+4$", 3.7, 1, ZWEI), ("$-7$", 7.3, -1, ROT))]; r = zl("Start: 10 Liter", "nach 3 min:  $10 + 12 = 22$", "nach 5 min:  $22 + 4 = 26$", "nach 9 min:  $26 - 7 = 19$", x=-.1, y=1.9, d=.95, g=38)
        self.sag("Der Graph zeigt, wie viele Liter pro Minute in einen Tank fließen. Am Anfang sind zehn Liter darin.", [N, K1], r[0], unter="Der Graph zeigt, wie viele Liter pro Minute in einen Tank fließen. Am Anfang sind 10 Liter darin.")
        self.sag("Drei Minuten lang fließen je vier Liter zu. Das sind zwölf Liter, genau so viel wie die Fläche unter dem Graphen.", [F[0], n[0]], r[1], unter="3 Minuten lang fließen je 4 Liter zu. Das sind 12 Liter, genau so viel wie die Fläche unter dem Graphen.")
        self.sag("Danach lässt der Zufluss nach. Das Dreieck hat den Inhalt vier.", [F[1], n[1]], r[2], unter="Danach lässt der Zufluss nach. Das Dreieck hat den Inhalt 4.")
        self.sag("Ab Minute fünf ist die Rate negativ: Wasser läuft ab. Diese Fläche zählt negativ.", [F[2], n[2]], r[3], unter="Ab Minute 5 ist die Rate negativ: Wasser läuft ab. Diese Fläche zählt negativ.")
        self.teil("Das Integral")
        z = [satz("$\\int^{9}_{0} f(t)\\,dt = 12 + 4 - 7 = 9$", -5.6, 1.7, g=46), *zl("orientierter Flächeninhalt:", "über der Achse positiv, darunter negativ", "neuer Bestand = Anfangsbestand + Integral", y=.5, d=.9, g=40)]; faerbe([z[3]], ROT) if 0 else None; faerbe(z[3], BLAU); e_ = zl("$19 = 10 + 9$", y=-2, g=40)
        self.sag("Für diese Summe schreibt man ein Integral. Unten steht der Anfang, oben das Ende.", z[0])
        self.sag("Es zählt Flächen mit Vorzeichen. Man sagt: orientierter Flächeninhalt.", z[1], z[2])
        self.sag("Das Integral ist die Änderung. Den Anfangsbestand müssen Sie noch dazuzählen.", z[3], e_[0])
        self.teil("Mit bekannten Flächen rechnen")
        N = Netz((-3, 4), (-3, 5), .58, .5, ort=(-4.3, -.1)); K1 = N.gerade(1, 1, Y_); F = flaeche(N, lambda x: x + 1, 0, 4, BLAUFELD, w=3); r = zl("$\\int^{4}_{0} (x + 1)\\,dx$", "Rechteck:  $4 · 1 = 4$", "Dreieck:  $4 · 4 : 2 = 8$", "zusammen:  $12$", x=-.7, y=1.9, d=1, g=42)
        self.sag("Bei Geraden brauchen Sie keine neue Technik. Gesucht ist die Fläche unter x plus eins von null bis vier.", [N, K1], r[0], unter="Bei Geraden brauchen Sie keine neue Technik. Gesucht ist die Fläche unter x plus 1 von 0 bis 4.")
        self.sag("Sie besteht aus einem Rechteck und einem Dreieck. Zusammen sind das zwölf.", F, r[1], r[2], r[3], unter="Sie besteht aus einem Rechteck und einem Dreieck. Zusammen sind das 12.")
        self.teil("Und bei krummen Graphen?")
        def tr(n, oben): N_ = N2; b = 3 / n; return VGroup(*[Polygon(N_.p(i * b, 0), N_.p((i + 1) * b, 0), N_.p((i + 1) * b, ((i + oben) * b) ** 2), N_.p(i * b, ((i + oben) * b) ** 2), color=DUNKEL, stroke_width=2, fill_color=OCKERHELL if oben else BLAUFELD, fill_opacity=.9) for i in range(n) if i + oben])
        N2 = Netz((-1, 4), (0, 10), .8, .4, ort=(-4.2, -.1), schritt=(1, 2)); K1 = N2.kurve(lambda x: x * x, -1, 3.16, Y_); A_, B_ = tr(6, 1), tr(6, 0); C2, D2 = tr(24, 1), tr(24, 0); r = zl("$f(x) = x^{2}$  von $0$ bis $3$", "6 Streifen:  zwischen $6,9$ und $11,4$", "24 Streifen:  zwischen $8,4$ und $9,6$", "unendlich fein:  genau $9$", x=-1.4, y=1.9, d=1, g=36)
        self.sag("Unter der Parabel helfen Streifen. Einmal ragen sie etwas über den Graphen, einmal bleiben sie darunter.", [N2, K1, r[0]], A_, B_)
        self.sag("Der wahre Wert liegt dazwischen: zwischen sechs Komma neun und elf Komma vier.", r[1], unter="Der wahre Wert liegt dazwischen: zwischen 6,9 und 11,4.")
        self.sag("Mit mehr Streifen wird die Lücke kleiner. Im Grenzfall bleibt genau ein Wert übrig, hier neun.", [FadeOut(A_), FadeOut(B_), FadeIn(C2), FadeIn(D2), FadeIn(r[2])], r[3], unter="Mit mehr Streifen wird die Lücke kleiner. Im Grenzfall bleibt genau ein Wert übrig, hier 9.")
        self.heft("Berechnen Sie mit bekannten Flächen.", "(1)  $\\int^{5}_{0} 2\\,dx$     (2)  $\\int^{3}_{0} (x - 1)\\,dx$", "(3)  In einem Tank sind 30 Liter. 6 min lang fließen 2 l/min ab,", "dann 4 min lang 5 l/min zu. Wie viel ist am Ende darin?")
        self.sag("Jetzt Sie: Berechnen Sie die Integrale und den Bestand. Halten Sie das Video dafür an.")
        self.denkpause()
        L = gut("$5 · 2 = 10$", "$-0,5 + 2 = 1,5$", "$30 - 12 + 20 = 38$   (Liter)", y=-.7, d=.85)
        self.sag("Das erste ist ein Rechteck. Beim zweiten liegt ein kleines Dreieck unter der Achse.", L[0], L[1])
        self.sag("Im Tank sind am Ende achtunddreißig Liter.", L[2], unter="Im Tank sind am Ende 38 Liter.")
        k, m = self.kasten("Integral", "orientierter Flächeninhalt unter dem Graphen", "Integral der Rate = Änderung des Bestands", "neuer Bestand = Anfangsbestand + Integral")
        self.sag("Merke: Das Integral zählt Flächen über der Achse positiv und darunter negativ.", k, m[0])
        self.sag("Es gibt die Änderung an. Der Anfangsbestand kommt dazu.", m[1], m[2], pause=.8)
