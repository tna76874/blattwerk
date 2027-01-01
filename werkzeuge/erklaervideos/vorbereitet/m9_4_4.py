"""M9-4.4 Trigonometrie anwenden"""
from bausteine import *


class M9_4_4(Video):
    nummer, titel = "M9-4.4", "Trigonometrie anwenden"
    kurz, code = "Türme, Steigungen und Dreiecke", "337EE"

    def inhalt(self):
        def rw(P, g, k, al="$α$", t=("", "", ""), r=.8):
            A = pt(*P); B = A + RIGHT * k; C = B + UP * k * np.tan(g * DEGREES); V = VGroup(Polygon(A, B, C, stroke_width=0, fill_color=WHITE, fill_opacity=.8), Line(A, B, color=C_, stroke_width=7), Line(B, C, color=X_, stroke_width=7), Line(A, C, color=M_, stroke_width=7), Winkel(A, B, C, GRUEN, al, r=r, weit=.62 if g > 24 else 1.22), Winkel(B, A, C, GRAU, r=.35, recht=True))
            u = einheit(C - A); o = np.array([-u[1], u[0], 0])
            for s_, q, f in ((t[0], (B + C) / 2, X_), (t[1], (A + B) / 2, C_), (t[2], (A + C) / 2, M_)):
                if s_: w_ = faerbe(text(s_, 32, f), f); w_.move_to(q + (RIGHT * (w_.width / 2 + .2) if f == X_ else DOWN * .35 if f == C_ else o * (.15 + abs(o[0]) * w_.width / 2 + abs(o[1]) * w_.height / 2))); V.add(w_)
            return V

        rolle(h=X_, s=M_, α=GRUEN)
        self.teil("Ein Turm ohne Leiter")
        D1 = rw((-6, -.9), 42, 3.4, al="42°", t=("$h$", "35 m", ""), r=1); bo = Line(pt(-6.4, -1.9), pt(-1.8, -1.9), color=DUNKEL, stroke_width=5); au = Line(pt(-6, -1.9), pt(-6, -.9), color=Y_, stroke_width=7); tu = Line(pt(-2.6, -1.9), pt(-2.6, -.9), color=GRAU, stroke_width=7); an = text("1,6 m", 28, Y_).move_to(pt(-5.4, -1.55)); r = zl("$\\tan(42°) = \\frac{h}{35}$", "$h = 35 · \\tan(42°) \\approx 31,5$", "$31,5 + 1,6 = 33,1$", "Der Turm ist etwa 33 m hoch.", x=-.5, y=1.8, d=1, g=38)
        self.sag("Du stehst fünfunddreißig Meter vor einem Turm und siehst die Spitze unter zweiundvierzig Grad. Deine Augen sind ein Komma sechs Meter hoch.", [D1, bo, tu], [au, an], unter="Du stehst 35 m vor einem Turm und siehst die Spitze unter 42°. Deine Augen sind 1,6 m hoch.")
        self.sag("Bekannt ist die Ankathete, gesucht die Gegenkathete. Das ist der Tangens.", r[0], r[1])
        self.sag("Vergiss die Augenhöhe nicht! Zusammen ist der Turm etwa dreiunddreißig Meter hoch.", r[2], r[3], unter="Vergiss die Augenhöhe nicht! Zusammen ist der Turm etwa 33 m hoch.")
        self.teil("Welche Funktion passt?")
        G, Z = tabelle([["bekannt und gesucht", "Funktion"], ["Gegenkathete, Hypotenuse", "Sinus"], ["Ankathete, Hypotenuse", "Kosinus"], ["Gegenkathete, Ankathete", "Tangens"]], (-1.4, .7), (6, 2.6), .85, 34); w = zl("Zwei Seiten bekannt: Winkel mit der Umkehrtaste", y=-2, g=36)
        self.sag("So findest du die richtige Funktion: Welche zwei Seiten kommen vor?", [G, *Z[0]], *[[*q] for q in Z[1:]])
        self.sag("Sind zwei Seiten bekannt, liefert die Umkehrtaste den Winkel.", w)
        self.teil("Steigung in Prozent")
        D1 = rw((-6.2, .1), 14, 5, t=("12 m", "100 m", ""), r=1.6); r = zl("12 % Steigung:   $\\tan(α) = \\frac{12}{100} = 0,12$", "$α = \\tan^{-1}(0,12) \\approx 6,8°$", "100 %:   $\\tan(α) = 1$,   $α = 45°$", y=-.9, d=.85, g=38, bis=5)
        self.sag("Zwölf Prozent Steigung heißt: Auf einhundert Meter nach vorn geht es zwölf Meter nach oben. Das ist der Tangens.", D1, r[0], unter="12 % Steigung heißt: Auf 100 m nach vorn geht es 12 m nach oben. Das ist der Tangens.")
        self.sag("Der Winkel ist nur etwa sechs Komma acht Grad. Im Bild ist er zur Übersicht größer gezeichnet.", r[1], unter="Der Winkel ist nur etwa 6,8°. Im Bild ist er zur Übersicht größer gezeichnet.")
        self.sag("Und einhundert Prozent? Dann ist der Tangens eins, das sind fünfundvierzig Grad. Eine senkrechte Wand ist das noch lange nicht.", r[2], unter="Und 100 %? Dann ist der Tangens 1, das sind 45°. Eine senkrechte Wand ist das noch lange nicht.")
        self.teil("Auch ohne rechten Winkel")
        A = pt(-6, -1.4); k_ = 1.75; al = 58; B = A + RIGHT * 2 * k_; C = A + RIGHT * k_ + UP * k_ * np.tan(al * DEGREES); H = A + RIGHT * k_; D_ = vieleck(A, B, C); T_ = vieleck(A, H, C, farbe=OCKERHELL, deckung=1); hl = Line(H, C, color=X_, stroke_width=7); sl = Line(A, C, color=M_, stroke_width=7); W = Winkel(A, H, C, GRUEN, "65°", r=.85, g=26); W.set_z_index(3); n = [text("4 cm", 30).move_to((A + H) / 2 + DOWN * .35), text("$h$", 36).move_to(H + UP * 1 + RIGHT * .3), text("$s$", 36).move_to((A + C) / 2 + LEFT * .35), text("4 cm", 30).move_to((B + H) / 2 + DOWN * .35)]; r = zl("Basis 8 cm, Basiswinkel 65°", "$h = 4 · \\tan(65°) \\approx 8,58$", "$s = 4 : \\cos(65°) \\approx 9,46$", "$A = 8 · 8,58 : 2 \\approx 34,3$  (cm²)", x=-1.5, y=1.8, d=1, g=38)
        self.sag("Ein gleichschenkliges Dreieck hat keinen rechten Winkel. Aber die Höhe macht zwei daraus.", [D_, W, n[0], n[3]], r[0], [T_, hl, n[1]])
        self.sag("In der linken Hälfte ist die Ankathete vier Zentimeter. Der Tangens liefert die Höhe.", r[1], unter="In der linken Hälfte ist die Ankathete 4 cm. Der Tangens liefert die Höhe.")
        self.sag("Der Kosinus liefert den Schenkel s. Und mit der Höhe bekommst du die Fläche.", [sl, n[2], r[2]], r[3])
        self.heft("(1)  Ein Baum steht 18 m entfernt, Winkel zur Spitze 35°.", "Wie hoch ist er über deinen Augen?", "(2)  Eine 6 m lange Rampe führt 0,5 m hoch. Welcher Winkel?")
        self.sag("Jetzt du: Berechne die Höhe und den Winkel der Rampe. Halte das Video dafür an.")
        self.denkpause()
        L = gut("$18 · \\tan(35°) \\approx 12,6$   (m)", "$\\sin^{-1}(0,5 : 6) \\approx 4,8°$", y=-.1, d=1.1)
        self.sag("Ankathete und Gegenkathete, also Tangens: etwa zwölf Komma sechs Meter.", L[0], unter="Ankathete und Gegenkathete, also Tangens: etwa 12,6 m.")
        self.sag("Die Rampe ist die Hypotenuse. Mit dem Sinus kommst du auf etwa vier Komma acht Grad.", L[1], unter="Die Rampe ist die Hypotenuse. Mit dem Sinus kommst du auf etwa 4,8°.")
        k, m = self.kasten("Trigonometrie anwenden", "Skizze mit rechtwinkligem Dreieck", "Welche zwei Seiten kommen vor?", "Passende Funktion wählen und auflösen")
        self.sag("Merke: Mach eine Skizze und suche ein rechtwinkliges Dreieck.", k, m[0])
        self.sag("Die beiden Seiten, um die es geht, sagen dir, welche Funktion du brauchst.", m[1], m[2], pause=.8)
