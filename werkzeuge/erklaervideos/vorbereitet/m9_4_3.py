"""M9-4.3 Sinus, Kosinus und Tangens"""
from bausteine import *


class M9_4_3(Video):
    nummer, titel = "M9-4.3", "Sinus, Kosinus und Tangens"
    kurz, code = "Seitenverhältnisse bekommen Namen", "HM4J3"

    def inhalt(self):
        def rw(P, g, k, al="$α$", t=("", "", ""), r=.8):
            A = pt(*P); B = A + RIGHT * k; C = B + UP * k * np.tan(g * DEGREES); V = VGroup(Polygon(A, B, C, stroke_width=0, fill_color=WHITE, fill_opacity=.8), Line(A, B, color=C_, stroke_width=7), Line(B, C, color=X_, stroke_width=7), Line(A, C, color=M_, stroke_width=7), Winkel(A, B, C, GRUEN, al, r=r, weit=.62 if g > 24 else 1.22), Winkel(B, A, C, GRAU, r=.35, recht=True))
            u = einheit(C - A); o = np.array([-u[1], u[0], 0])
            for s_, q, f in ((t[0], (B + C) / 2, X_), (t[1], (A + B) / 2, C_), (t[2], (A + C) / 2, M_)):
                if s_: w_ = faerbe(text(s_, 32, f), f); w_.move_to(q + (RIGHT * (w_.width / 2 + .2) if f == X_ else DOWN * .35 if f == C_ else o * (.15 + abs(o[0]) * w_.width / 2 + abs(o[1]) * w_.height / 2))); V.add(w_)
            return V

        rolle(y=C_, α=GRUEN)
        self.teil("Die Größe spielt keine Rolle")
        D1 = rw((-6.1, -1), 30, 2.3, t=("2", "", "4")); D2 = rw((-2.9, -1), 30, 4.2, t=("3,5", "", "7")); r = [satz("$\\dfrac{2}{4} = 0,5$", 2.6, 1.4, g=42), satz("$\\dfrac{3,5}{7} = 0,5$", 2.6, -.2, g=42)]; [male(q, (u, X_), (v, M_)) for q, u, v in zip(r, ("2", "3,5"), ("4", "7"))]
        self.sag("Zwei rechtwinklige Dreiecke mit demselben Winkel von dreißig Grad. Eins ist klein, eins groß.", D1, D2, unter="Zwei rechtwinklige Dreiecke mit demselben Winkel von 30°. Eins ist klein, eins groß.")
        self.sag("Teile die senkrechte Seite durch die schräge. Beide Male kommt null Komma fünf heraus.", r[0], r[1], unter="Teile die senkrechte Seite durch die schräge. Beide Male kommt 0,5 heraus.")
        self.sag("Denn die Dreiecke sind ähnlich. Das Verhältnis hängt nur vom Winkel ab, nicht von der Größe.", hebe(r[0], 1.1), hebe(r[1], 1.1))
        self.teil("Drei Namen für drei Verhältnisse")
        D1 = rw((-6.1, -1), 35, 3.4, t=("Gegenkathete", "Ankathete", ""), r=.9); hn = text("Hypotenuse", 32, M_).rotate(35 * DEGREES).move_to(pt(-4.75, .6)); F = lambda n, o, u, y, fo, fu: VGroup(text(n, 38).move_to(pt(.9, y), aligned_edge=LEFT), Line(pt(3.1, y), pt(5.7, y), color=DUNKEL, stroke_width=3), text(o, 30, fo).move_to(pt(4.4, y + .32)), text(u, 30, fu).move_to(pt(4.4, y - .32))); f = [F("$\\sin(α) =$", "Gegenkathete", "Hypotenuse", 1.7, X_, M_), F("$\\cos(α) =$", "Ankathete", "Hypotenuse", .2, C_, M_), F("$\\tan(α) =$", "Gegenkathete", "Ankathete", -1.3, X_, C_)]
        self.sag("Die Seiten bekommen Namen. Gegenüber vom Winkel liegt die Gegenkathete, am Winkel die Ankathete.", [D1, hn])
        self.sag("Der Sinus ist Gegenkathete durch Hypotenuse. Der Kosinus ist Ankathete durch Hypotenuse.", f[0], f[1])
        self.sag("Und der Tangens ist Gegenkathete durch Ankathete.", f[2])
        self.teil("Ablesen und Winkel finden")
        D1 = rw((-6, -1.2), 22.62, 4.2, t=("5", "12", "13"), r=1.1); r = [satz(t, .2, y, g=38) for t, y in (("$\\sin(α) = \\frac{5}{13} \\approx 0,385$", 1.8), ("$\\cos(α) = \\frac{12}{13} \\approx 0,923$", .8), ("$\\tan(α) = \\frac{5}{12} \\approx 0,417$", -.2), ("$α = \\sin^{-1}(\\frac{5}{13}) \\approx 22,6°$", -1.5))]; [male(q, (u, f), (v, g)) for q, u, f, v, g in zip(r, ("5", "12", "5", "5"), (X_, C_, X_, X_), ("13", "13", "12", "13"), (M_, M_, C_, M_))]
        self.sag("Ein Beispiel mit den Seiten fünf, zwölf und dreizehn. Schreibe die drei Verhältnisse auf.", D1, r[0], r[1], r[2], unter="Ein Beispiel mit den Seiten 5, 12 und 13. Schreibe die drei Verhältnisse auf.")
        self.sag("Den Winkel dazu liefert die Umkehrtaste am Rechner. Sie heißt Sinus hoch minus eins.", r[3], unter="Den Winkel dazu liefert die Umkehrtaste am Rechner. Sie heißt sin⁻¹.")
        self.sag("Der Rechner muss dabei auf Grad stehen. Alpha ist ungefähr zweiundzwanzig Komma sechs Grad.", hebe(r[3], 1.05), unter="Der Rechner muss dabei auf Grad stehen. Alpha ist ungefähr 22,6°.")
        self.teil("Eine Seite berechnen")
        D1 = rw((-6, -1.2), 40, 3.4, al="40°", t=("$x$", "$y$", "9 cm"), r=1); r = zl("$\\sin(40°) = \\frac{x}{9}$", "$x = 9 · \\sin(40°) \\approx 5,79$", "$\\cos(40°) = \\frac{y}{9}$", "$y = 9 · \\cos(40°) \\approx 6,89$", x=-.4, y=1.8, d=1, g=40); [faerbe(q[:1], X_) for q in r[1:2]]; [faerbe(q[:1], C_) for q in r[3:4]]
        self.sag("Bekannt sind die Hypotenuse und der Winkel. Gesucht ist die Gegenkathete x.", D1)
        self.sag("Gegenkathete und Hypotenuse: Das ist der Sinus. Multipliziere mit neun. x ist etwa fünf Komma sieben neun Zentimeter.", r[0], r[1], unter="Gegenkathete und Hypotenuse: Das ist der Sinus. Multipliziere mit 9. x ist etwa 5,79 cm.")
        self.sag("Für die Ankathete y nimmst du den Kosinus. Das sind etwa sechs Komma acht neun Zentimeter.", r[2], r[3], unter="Für die Ankathete y nimmst du den Kosinus. Das sind etwa 6,89 cm.")
        self.heft("(1)  Seiten 8, 15, 17: Gib $\\sin(α)$, $\\cos(α)$, $\\tan(α)$ an.", "$α$ liegt gegenüber der 8.     (2)  Berechne $α$.", "(3)  Hypotenuse 12 cm, $α = 30°$: Gegenkathete?")
        self.sag("Jetzt du: Bestimme die Verhältnisse, den Winkel und die Gegenkathete. Halte das Video dafür an.")
        self.denkpause()
        L = gut("$\\sin(α) = \\frac{8}{17}$,   $\\cos(α) = \\frac{15}{17}$,   $\\tan(α) = \\frac{8}{15}$", "$α \\approx 28,1°$", "$12 · \\sin(30°) = 6$   (cm)", y=0, d=1.05)
        self.sag("Die längste Seite siebzehn ist die Hypotenuse. Alpha ist ungefähr achtundzwanzig Komma eins Grad.", L[0], L[1], unter="Die längste Seite 17 ist die Hypotenuse. Alpha ist ungefähr 28,1°.")
        self.sag("Der Sinus von dreißig Grad ist null Komma fünf. Also ist die Gegenkathete sechs Zentimeter lang.", L[2], unter="Der Sinus von 30° ist 0,5. Also ist die Gegenkathete 6 cm lang.")
        k, m = self.kasten("Sinus, Kosinus, Tangens", "$\\sin(α)$ = Gegenkathete : Hypotenuse", "$\\cos(α)$ = Ankathete : Hypotenuse", "$\\tan(α)$ = Gegenkathete : Ankathete")
        self.sag("Merke: Die drei Werte sind Verhältnisse im rechtwinkligen Dreieck.", k, m[0], m[1], m[2])
        self.sag("Sie hängen nur vom Winkel ab. Mit der Umkehrtaste kommst du zurück zum Winkel.", pause=.8)
