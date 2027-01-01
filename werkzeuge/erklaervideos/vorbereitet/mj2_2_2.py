"""MJ2-2.2 Extremwertprobleme"""
from bausteine import *


class MJ2_2_2(Video):
    nummer, titel = "MJ2-2.2", "Extremwertprobleme"
    kurz, code = "So groß wie möglich", "W9X7F"

    def inhalt(self):
        self.teil("Ein Auslauf an der Mauer")
        ma = Rectangle(width=5, height=.35, color=DUNKEL, stroke_width=3, fill_color=GRAU, fill_opacity=1).move_to(pt(-3.9, 1.7)); wi = Rectangle(width=3.6, height=1.8, color=DUNKEL, stroke_width=0, fill_color=GRUENHELL if "GRUENHELL" in globals() else PETROLHELL, fill_opacity=1).move_to(pt(-3.9, .6)); za = VMobject(color=C_, stroke_width=9).set_points_as_corners([pt(-5.7, 1.5), pt(-5.7, -.3), pt(-2.1, -.3), pt(-2.1, 1.5)]); n = [text("$x$", 36, X_).move_to(pt(-6.05, .6)), text("$x$", 36, X_).move_to(pt(-1.75, .6)), text("$y$", 36, Y_).move_to(pt(-3.9, -.7))]; r = zl("60 m Zaun,  drei Seiten", "gesucht: größte Fläche  $A = x · y$", "Nebenbedingung:   $2x + y = 60$", "$y = 60 - 2x$", x=-.6, y=1.7, d=1, g=37)
        self.sag("An einer Mauer soll mit sechzig Meter Zaun ein rechteckiger Auslauf entstehen. Wie wird er am größten?", [ma, wi, za], r[0], unter="An einer Mauer soll mit 60 m Zaun ein rechteckiger Auslauf entstehen. Wie wird er am größten?")
        self.sag("Schreiben Sie auf, was möglichst groß werden soll. Das ist die Fläche.", n, r[1])
        self.sag("X und y hängen zusammen. Diese Nebenbedingung lösen Sie nach y auf.", r[2], r[3], unter="x und y hängen zusammen. Diese Nebenbedingung lösen Sie nach y auf.")
        self.teil("Die Zielfunktion")
        N = Netz((0, 30), (0, 500), .145, .0068, ort=(-3.9, 0), schritt=(10, 100), namen=("$x$", "$A$")); g = lambda x: x * (60 - 2 * x); K1 = N.kurve(g, 0, 30, Y_); h = N.punkt(15, 450, GRUEN); r = zl("$A(x) = x · (60 - 2x) = 60x - 2x^{2}$", "Bereich:  $0 < x < 30$", "$A'(x) = 60 - 4x = 0$", "$x = 15$,   $y = 30$", "größte Fläche:  $450$ (m²)", x=-.5, y=1.9, d=.92, g=37)
        self.sag("Einsetzen ergibt die Zielfunktion. Sie hat nur noch eine Variable.", r[0], r[1])
        self.sag("Nun suchen Sie den Hochpunkt: Ableitung gleich null.", [N, K1], r[2], unter="Nun suchen Sie den Hochpunkt: Ableitung gleich 0.")
        self.sag("X ist fünfzehn und y ist dreißig. Die größte Fläche hat vierhundertfünfzig Quadratmeter.", h, r[3], r[4], unter="x ist 15 und y ist 30. Die größte Fläche hat 450 m².")
        self.teil("Die offene Schachtel")
        q0 = pt(-4.2, .3); qs = Square(3.6, color=DUNKEL, stroke_width=4, fill_color=OCKERHELL, fill_opacity=1).move_to(q0); ec = VGroup(*[Square(.6, color=DUNKEL, stroke_width=3, fill_color=WHITE, fill_opacity=1).move_to(q0 + np.array([a * 1.5, b * 1.5, 0])) for a in (-1, 1) for b in (-1, 1)]); n = [text("$x$", 32, X_).move_to(q0 + np.array([-1.5, -2.1, 0])), text("18 cm", 32).move_to(q0 + UP * 2.1), text("$18 - 2x$", 32).move_to(q0 + DOWN * 2.1 + RIGHT * .1)]; r = zl("$V(x) = x · (18 - 2x)^{2}$", "Bereich:  $0 < x < 9$", "$V'(x) = (18 - 2x) · (18 - 6x) = 0$", "$x = 3$,   $V(3) = 3 · 12^{2} = 432$ (cm³)", x=-1.5, y=1.6, d=1, g=36)
        self.sag("Aus einem quadratischen Karton schneiden Sie an den Ecken Quadrate heraus und klappen den Rest hoch.", qs, [ec, *n])
        self.sag("Die Höhe ist x, die Grundseite achtzehn minus zwei x. Das ist schon die Zielfunktion.", r[0], r[1], unter="Die Höhe ist x, die Grundseite 18 minus 2x. Das ist schon die Zielfunktion.")
        self.sag("Ableiten mit der Produktregel und ausklammern. x gleich neun scheidet aus, denn dann bleibt kein Karton übrig.", r[2], unter="Ableiten mit der Produktregel und ausklammern. x gleich 9 scheidet aus, denn dann bleibt kein Karton übrig.")
        self.sag("Also schneiden Sie drei Zentimeter ab. Die Schachtel fasst vierhundertzweiunddreißig Kubikzentimeter.", r[3], unter="Also schneiden Sie 3 cm ab. Die Schachtel fasst 432 cm³.")
        self.teil("Ein Rechteck unter der Parabel")
        N = Netz((-4, 4), (0, 12), .55, .3, ort=(-4.1, -.1), schritt=(1, 4)); g = lambda x: 12 - x * x; K1 = N.kurve(g, -3.46, 3.46, Y_); re_ = Polygon(N.p(-2, 0), N.p(2, 0), N.p(2, 8), N.p(-2, 8), color=GRUEN, stroke_width=5, fill_color=PETROLHELL, fill_opacity=.7); pu = N.punkt(2, 8, GRUEN); r = fz("$f(x) = 12 - x^{2}$", "$A(x) = 2x · (12 - x^{2}) = 24x - 2x^{3}$", "$A'(x) = 24 - 6x^{2} = 0$,   $x = 2$", "$A(2) = 4 · 8 = 32$", "Ränder prüfen:  $A \\to 0$", x=-1.2, y=1.8, d=.95, g=36)
        self.sag("Ein Rechteck liegt unter einer Parabel. Seine Ecke wandert auf dem Graphen.", [N, K1], r[0])
        self.sag("Die Breite ist zwei x, die Höhe ist der Funktionswert.", [re_, pu], r[1], unter="Die Breite ist 2x, die Höhe ist der Funktionswert.")
        self.sag("Die Ableitung ist null bei x gleich zwei. Der Flächeninhalt ist dann zweiunddreißig.", r[2], r[3], unter="Die Ableitung ist 0 bei x gleich 2. Der Flächeninhalt ist dann 32.")
        self.sag("Schauen Sie immer auch auf die Ränder. Dort geht die Fläche hier gegen null.", r[4], unter="Schauen Sie immer auch auf die Ränder. Dort geht die Fläche hier gegen 0.")
        self.heft("Ein Rechteck hat eine Ecke im Ursprung,", "zwei Seiten auf den Achsen und eine Ecke auf  $y = 8 - 2x$.", "Berechnen Sie den größten Flächeninhalt.")
        self.sag("Jetzt Sie: Stellen Sie die Zielfunktion auf und berechnen Sie das Maximum. Halten Sie das Video dafür an.")
        self.denkpause()
        L = gut("$A(x) = x · (8 - 2x) = 8x - 2x^{2}$", "$A'(x) = 8 - 4x = 0$,   $x = 2$", "$A(2) = 2 · 4 = 8$", y=-.1, d=1)
        self.sag("Die Zielfunktion ist x mal acht minus zwei x.", L[0], unter="Die Zielfunktion ist x mal 8 minus 2x.")
        self.sag("Das Maximum liegt bei x gleich zwei. Der Flächeninhalt ist acht.", L[1], L[2], unter="Das Maximum liegt bei x gleich 2. Der Flächeninhalt ist 8.")
        k, m = self.kasten("Extremwertprobleme", "Was soll extrem werden? Formel aufschreiben", "Nebenbedingung einsetzen: Zielfunktion", "Extremstelle berechnen, Ränder prüfen")
        self.sag("Merke: Mit der Nebenbedingung bleibt nur eine Variable übrig.", k, m[0], m[1])
        self.sag("Dann suchen Sie den Extrempunkt und prüfen die Ränder.", m[2], pause=.8)
