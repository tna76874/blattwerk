"""P11-2.1 Kräfte addieren und zerlegen"""
from physik import *


class P11_2_1(Physik):
    nummer, titel = "P11-2.1", "Kräfte addieren und zerlegen"
    kurz, code = "Pfeile statt Zahlen", "3A3TE"

    def inhalt(self):
        groessen(F=KRAFT, m=ROT, g=ROT, α=BLAU)
        self.teil("Zwei Kräfte, eine Wirkung")
        O = (-5.3, -1.6); e = .55; p1 = pfeil(O, (O[0] + 8 * e, O[1]), KRAFT, 7, .28); p2 = pfeil(O, (O[0], O[1] + 6 * e), KRAFT, 7, .28); hi = [DashedLine(pt(O[0] + 8 * e, O[1]), pt(O[0] + 8 * e, O[1] + 6 * e), color=GRAU, stroke_width=3), DashedLine(pt(O[0], O[1] + 6 * e), pt(O[0] + 8 * e, O[1] + 6 * e), color=GRAU, stroke_width=3)]; pr = pfeil(O, (O[0] + 8 * e, O[1] + 6 * e), KRAFT, 14, .42); nn = [ph("$F_1 = 8 N$", 34).move_to(pt(-3.1, -2.05)), ph("$F_2 = 6 N$", 34).move_to(pt(-4.2, 1.2)), ph("$F$", 42).move_to(pt(-3.3, .35))]; w = pz("Parallelogramm zeichnen", "Diagonale:  resultierende Kraft", "rechter Winkel:  Pythagoras", r"$F = \sqrt{8² + 6²} = 10$", "also $10 N$", x=-.2, y=1.6, d=.95, g=38)
        self.sag("Zwei Seile ziehen an einer Kiste, eines nach rechts, eines nach vorn. Was passiert?", [p1, p2, *nn[:2]])
        self.sag("Zeichne ein Parallelogramm. Die Diagonale ist die resultierende Kraft. Sie wirkt wie beide zusammen.", [*hi, w[0]], [pr, nn[2], w[1]])
        self.sag("Stehen die Kräfte senkrecht aufeinander, hilft Pythagoras: zehn Newton, nicht vierzehn!", w[2], w[3], w[4], unter="Stehen die Kräfte senkrecht aufeinander, hilft Pythagoras: 10 Newton, nicht 14!")
        self.teil("Kräftegleichgewicht")
        bl = Rectangle(width=1.6, height=1, color=DUNKEL, stroke_width=5, fill_color=HELL, fill_opacity=1).move_to(pt(-3.6, .5)); q = [pfeil((-4.4, .5), (-6.2, .5), KRAFT, 9, .32), pfeil((-2.8, .5), (-1, .5), KRAFT, 9, .32)]; nn = [ph("$250 N$", 34).move_to(pt(x, 1)) for x in (-5.3, -1.9)]; w = pz("resultierende Kraft $0$", "ruht oder fährt gleichmäßig", "geradeaus weiter", x=-.4, y=1.3, d=.9, g=38); u = pz("gleiche Richtung:  Plus,   Gegenrichtung:  Minus", x=-5.6, y=-1.6, g=40, bis=5.2)
        self.sag("Ziehen beide gleich stark in Gegenrichtung, heben sich die Kräfte auf.", [bl, *q, *nn, w[0]])
        self.sag("Der Körper bleibt dann in Ruhe, oder er bewegt sich gleichmäßig weiter.", [w[1], w[2]])
        self.sag("Auf einer Linie brauchst du kein Parallelogramm. Da genügt Plus oder Minus.", u[0])
        self.teil("Am Hang")
        a = 25 * DEGREES; B = (-6.1, -1.7); L_ = 5.2; C_ = (B[0] + L_ * np.cos(a), B[1] + L_ * np.sin(a)); ha = Polygon(pt(*B), pt(C_[0], B[1]), pt(*C_), color=DUNKEL, stroke_width=4, fill_color=HELL, fill_opacity=1); M = np.array([B[0] + 3 * np.cos(a) - .3 * np.sin(a), B[1] + 3 * np.sin(a) + .3 * np.cos(a)]); kl = Rectangle(width=.9, height=.6, color=DUNKEL, stroke_width=4, fill_color=GELB, fill_opacity=1).rotate(a).move_to(pt(*M)); G = 2.2; eh = np.array([-np.cos(a), -np.sin(a)]); es = np.array([np.sin(a), -np.cos(a)]); fg = pfeil(M, (M[0], M[1] - G), KRAFT, 12, .36).set_z_index(3); fh = pfeil(M, M + eh * G * np.sin(a), KRAFT, 6, .26).set_z_index(3); fs = pfeil(M, M + es * G * np.cos(a), KRAFT, 6, .26).set_z_index(3); nn = [ph("$F_G$", 36).move_to(pt(M[0] - .4, M[1] - G - .05)), ph("$F_H$", 36).move_to(pt(M[0] - 1.1, M[1] + .15)), ph("$F_S$", 36).move_to(pt(M[0] + 1.35, M[1] - G * .92)), ph("$α$", 34).move_to(pt(B[0] + 1, B[1] + .2))]; [n_.set_z_index(4) for n_ in nn]; w = pz("$F_H = F_G · \\sin(α)$", "treibt hangabwärts", "$F_S = F_G · \\cos(α)$", "drückt auf den Hang", x=-.1, y=1.7, d=.95, g=40)
        self.sag("Ein Schlitten steht am Hang. Seine Gewichtskraft zeigt senkrecht nach unten.", [ha, kl, nn[3]], [fg, nn[0]])
        self.sag("Man kann sie in zwei Teile zerlegen. Ein Teil zieht den Schlitten den Hang hinunter, der andere drückt ihn auf den Boden.", [fh, nn[1], w[1]], [fs, nn[2], w[3]])
        self.sag("Die Hangabtriebskraft berechnest du mit dem Sinus, die Kraft auf den Hang mit dem Kosinus.", w[0], w[2])
        self.teil("Mit Zahlen")
        w = pz("Schlitten mit Kind:  $m = 40 kg$,  $α = 25°$", "$F_G = 40 · 9,81 ≈ 392$,  also $392 N$", "$F_H = 392 · \\sin(25°) ≈ 166$,  also $166 N$", "$F_S = 392 · \\cos(25°) ≈ 355$,  also $355 N$", "steiler:  $F_H$ wächst, $F_S$ wird kleiner", x=-5.6, y=1.8, d=.95, g=42, bis=6)
        self.sag("Schlitten und Kind haben vierzig Kilogramm. Die Gewichtskraft ist dreihundertzweiundneunzig Newton.", w[0], w[1], unter="Schlitten und Kind haben 40 Kilogramm. Die Gewichtskraft ist 392 Newton.")
        self.sag("Mit einhundertsechsundsechzig Newton zieht es den Schlitten nach unten. So stark musst du ihn festhalten, wenn es keine Reibung gibt.", w[2], unter="Mit 166 Newton zieht es den Schlitten nach unten. So stark musst du ihn festhalten, wenn es keine Reibung gibt.")
        self.sag("Auf den Hang drücken dreihundertfünfundfünfzig Newton. Je steiler es ist, desto größer wird der Hangabtrieb.", w[3], w[4], unter="Auf den Hang drücken 355 Newton. Je steiler es ist, desto größer wird der Hangabtrieb.")
        self.heft("Kräfte am Werk", "(1)  $5 N$ nach rechts und $12 N$ nach oben.", "Berechne die resultierende Kraft.", "(2)  Eine Kiste ($F_G = 200 N$) steht auf einer Rampe", "mit $α = 30°$. Berechne $F_H$.")
        self.sag("Jetzt du: Halte das Video an und rechne in deinem Heft.")
        self.denkpause()
        L = pz(r"$F = \sqrt{5² + 12²} = 13$,  also $13 N$", "$F_H = 200 · \\sin(30°) = 100$,  also $100 N$", x=-5.6, y=-1.5, d=.85, g=38, bis=5.2)
        self.sag("Mit Pythagoras sind es dreizehn Newton.", L[0], unter="Mit Pythagoras sind es 13 Newton.")
        self.sag("Der Sinus von dreißig Grad ist ein halb. Also einhundert Newton.", L[1], unter="Der Sinus von 30 Grad ist ein halb. Also 100 Newton.")
        k, m = self.kasten("Kräfte sind Pfeile", "addieren:  Diagonale im Parallelogramm", "resultierende Kraft $0$:  Gleichgewicht", "Hang:  $F_H = F_G · \\sin(α)$")
        self.sag("Merke: Kräfte addierst du wie Pfeile. Ist die Summe null, herrscht Gleichgewicht.", k, m[0], m[1])
        self.sag("Am Hang zerlegst du die Gewichtskraft in zwei Teile.", m[2], pause=.8)
