"""M10-4.2 Symmetrie und Verhalten im Unendlichen"""
from graphen import *


class M10_4_2(Erklaervideo):
    nummer, titel = "M10-4.2", "Symmetrie und Verhalten im Unendlichen"
    kurz, code = "Am Term erkennen, wie der Graph aussieht", "EW979"

    def inhalt(self):
        # Verhalten
        f0 = male(formel("f(x)=x^{4}-5x^{2}", 58), ("x4", M_)).move_to([-.3, 3, 0]); faerbe([f0[5]], X_); T = Tafel(("$x$", "1", "10", "100"), ("$x^{4}$", "1", "10 000", "100 000 000"), ("$5x^{2}$", "5", "500", "50 000"), ort=(-.3, .6), kopf=1.8, breit=2.9, g=36); [faerbe(c, f) for r, f in zip(T.z, (X_, M_, DUNKEL)) for c in r]
        self.sag("Wie verhält sich ein Graph ganz weit außen? Wir setzen in x hoch vier minus fünf x Quadrat immer größere Zahlen ein.", FadeIn(f0), FadeIn(T.leer()), FadeIn(T.z[0][1]), [FadeIn(T.z[0][2]), FadeIn(T.z[0][3])], unter="Wie verhält sich ein Graph ganz weit außen? Wir setzen in x⁴ − 5x² immer größere Zahlen ein.")
        self.sag("Bei eins ist x hoch vier noch kleiner. Bei hundert sind es hundert Millionen gegen fünfzigtausend.", *[[FadeIn(T.z[1][j]), FadeIn(T.z[2][j])] for j in (1, 2, 3)], unter="Bei 1 ist x⁴ noch kleiner. Bei 100 sind es 100 000 000 gegen 50 000.")
        u = text("Weit außen entscheidet die höchste Potenz.", 40, DUNKEL, True).move_to([-.3, -1.7, 0]); self.sag("Weit außen zählt also nur noch der Summand mit der höchsten Potenz.", FadeIn(u), hebe(VGroup(*f0[5:7]), 1.5)); self.leere()
        # vier Fälle
        N = [Netz((-2, 2), (-2, 2), .62, ort=(x, y), zahlen=False) for x, y in ((-5, 1.9), (-5, -1.5), (1.5, 1.9), (1.5, -1.5))]; S = [lambda x: x ** 4 / 2 - x * x, lambda x: -x ** 4 / 2 + x * x, lambda x: x ** 3 / 2 - x, lambda x: -x ** 3 / 2 + x]; R = (2, 2, 2, 2)
        grenze = [1.797, 1.797, 2, 2]; K = [q.kurve(s, -g, g) for q, s, g in zip(N, S, grenze)]; t = [VGroup(text(a, 28, DUNKEL, True), male(text(b, 32), (b.split("$")[1].replace("^{", "").replace("}", "").replace("-", "−"), M_)), text(c, 28)).arrange(DOWN, buff=.16, aligned_edge=LEFT).next_to(q, RIGHT, buff=.3) for q, a, b, c in zip(N, ("gerade, plus", "gerade, minus", "ungerade, plus", "ungerade, minus"), ("wie $x^{4}$", "wie $-x^{4}$", "wie $x^{3}$", "wie $-x^{3}$"), ("beide oben", "beide unten", "links unten", "links oben"))]
        self.sag("Ist die höchste Hochzahl gerade, gehen beide Enden in dieselbe Richtung: nach oben, oder bei einem Minus nach unten.", [FadeIn(N[0]), Create(K[0]), FadeIn(t[0])], [FadeIn(N[1]), Create(K[1]), FadeIn(t[1])])
        self.sag("Ist sie ungerade, gehen die Enden in verschiedene Richtungen. Bei einem Minus ist es genau umgekehrt.", [FadeIn(N[2]), Create(K[2]), FadeIn(t[2])], [FadeIn(N[3]), Create(K[3]), FadeIn(t[3])]); self.leere()
        # Schreibweise
        z = [male(text(a, 44), *m) for a, *m in (("$f(x) = -2x^{3} + 7x$", ("−2x3", M_)), ("für $x → +∞$:  $f(x) → -∞$", ("x", X_), ("+∞", X_), ("−∞", Y_)), ("für $x → -∞$:  $f(x) → +∞$", ("x", X_), ("−∞", X_), ("+∞", Y_)))]; faerbe([z[0][7]], X_); VGroup(*z).arrange(DOWN, buff=.6).move_to([-.3, 1, 0])
        self.sag("So schreibt man das auf. Hier entscheidet minus zwei x hoch drei.", FadeIn(z[0]), hebe(VGroup(*z[0][5:9])), unter="So schreibt man das auf. Hier entscheidet −2x³.")
        self.sag("Geht x gegen plus unendlich, geht f von x gegen minus unendlich. Und auf der anderen Seite ist es umgekehrt.", FadeIn(z[1]), FadeIn(z[2]), unter="Für x → +∞ geht f(x) → −∞. Und auf der anderen Seite ist es umgekehrt."); self.leere()
        # Symmetrie
        A, B = Netz((-2, 2), (-2, 2), .85, ort=(-4.4, .7), zahlen=False), Netz((-2, 2), (-2, 2), .85, ort=(2.2, .7), zahlen=False); ka, kb = A.kurve(lambda x: x ** 4 / 2 - 1.5 * x * x + .5, -2, 2), B.kurve(lambda x: x ** 3 / 2 - x, -2, 2); a = lambda x: x ** 4 / 2 - 1.5 * x * x + .5; b = lambda x: x ** 3 / 2 - x
        pa = [A.punkt(s * 1.8, a(1.8), Y_, .13) for s in (-1, 1)]; pb = [B.punkt(s * 1.8, b(s * 1.8), Y_, .13) for s in (-1, 1)]; la, lb = DashedLine(A.p(-1.8, a(1.8)), A.p(1.8, a(1.8)), color=Y_, stroke_width=4), DashedLine(B.p(-1.8, b(-1.8)), B.p(1.8, b(1.8)), color=Y_, stroke_width=4)
        ta, tb = [VGroup(text(x, 32, DUNKEL, True), text(y, 34)).arrange(DOWN, buff=.22).next_to(q, DOWN, buff=.25) for q, x, y in ((A, "symmetrisch zur y-Achse", "$f(-x) = f(x)$"), (B, "symmetrisch zum Ursprung", "$f(-x) = -f(x)$"))]
        self.sag("Jetzt zur Symmetrie. Ist ein Graph symmetrisch zur y-Achse, gehören zu x und minus x dieselben Werte.", [FadeIn(A), Create(ka)], [Create(la), *[FadeIn(q, scale=2) for q in pa]], FadeIn(ta), unter="Jetzt zur Symmetrie. Ist ein Graph symmetrisch zur y-Achse, gehören zu x und −x dieselben Werte: f(−x) = f(x).")
        self.sag("Ist er symmetrisch zum Ursprung, haben die Werte nur verschiedene Vorzeichen.", [FadeIn(B), Create(kb)], [Create(lb), *[FadeIn(q, scale=2) for q in pb]], FadeIn(tb), unter="Ist er symmetrisch zum Ursprung, haben die Werte nur verschiedene Vorzeichen: f(−x) = −f(x)."); self.leere()
        h = text("Auf die Hochzahlen schauen:", 40, DUNKEL, True).move_to([-.3, 3, 0]); Z = [(links(formel(t, 46), -6.2, 1.6 - i * 1.2), links(text(s, 33), .2, 1.6 - i * 1.2)) for i, (t, s) in enumerate((("f(x)=x^{4}-3x^{2}+1", "nur gerade: zur $y$-Achse"), ("f(x)=x^{5}-2x^{3}+x", "nur ungerade: zum Ursprung"), ("f(x)=x^{3}+x^{2}", "gemischt: keine von beiden")))]; I = ((6, 10), (6, 10), (6, 9))
        for (q, _), i in zip(Z, I): faerbe([q[j] for j in i], M_)
        self.sag("Am Term erkennst du das sofort. Kommen nur gerade Hochzahlen vor, ist der Graph symmetrisch zur y-Achse. Eine Zahl ohne x zählt als gerade.", FadeIn(h), FadeIn(Z[0][0]), [*[hebe(Z[0][0][j], 1.6) for j in I[0]], FadeIn(Z[0][1])], hebe(Z[0][0][-1], 1.6))
        self.sag("Nur ungerade Hochzahlen bedeuten Symmetrie zum Ursprung. Ein einfaches x ist x hoch eins.", FadeIn(Z[1][0]), [*[hebe(Z[1][0][j], 1.6) for j in I[1]], FadeIn(Z[1][1])], hebe(Z[1][0][-1], 1.6), unter="Nur ungerade Hochzahlen bedeuten Symmetrie zum Ursprung. Ein einfaches x ist x¹.")
        self.sag("Und wenn beides vorkommt, gibt es keine dieser beiden Symmetrien.", FadeIn(Z[2][0]), FadeIn(Z[2][1])); self.leere()
        # Nachweis
        z = zeilen(*[formel(t, 50) for t in ("f(x)=x^{3}-4x", "f(-x)=(-x)^{3}-4\\cdot(-x)", "f(-x)=-x^{3}+4x", "f(-x)=-(x^{3}-4x)", "f(-x)=-f(x)")], x=-1.9, oben=2.9, abstand=1.1)
        for q in z[1:]: faerbe([q[0], q[1], q[4]], Y_)
        for q, i in ((z[1], (2, 7, 15)), (z[4], ())): [faerbe([q[j]], X_) for j in i]
        faerbe([z[2][2], z[3][2], z[4][2]], X_); faerbe([z[2][6], z[3][6], z[4][6]], M_); faerbe([z[4][7], z[4][8], z[4][10]], Y_)
        self.sag("Ein Beweis geht mit Einsetzen. Wir setzen überall minus x für x ein.", FadeIn(z[0]), [*schick([z[0][2]], VGroup(*z[1][2:4])), FadeIn(ohne(z[1], *z[1][2:4]))], unter="Ein Beweis geht mit Einsetzen. Wir setzen überall −x für x ein.")
        self.sag("Ungerade Hochzahlen lassen das Minus stehen. Wir klammern es aus, und in der Klammer steht wieder f von x.", FadeIn(z[2]), FadeIn(z[3]), [FadeIn(VGroup(*z[4][:7])), *schick([VGroup(*z[3][8:12])], VGroup(*z[4][7:]))], unter="Ungerade Hochzahlen lassen das Minus stehen. Wir klammern es aus, und in der Klammer steht wieder f(x)."); self.leere()
        t = text("Im Heft: Symmetrie? Verhalten für $x → ±∞$?", 38, DUNKEL, True).move_to([-.8, 2.9, 0]); g = formel("f(x)=-2x^{4}+3x^{2}+1", 56).move_to([-.8, 1.8, 0]); self.sag("Jetzt du: Wie ist dieser Graph symmetrisch, und wohin gehen seine Enden? Halte das Video dafür an.", FadeIn(t), FadeIn(g)); self.denkpause()
        L = [links(text(s, 36, GRUEN, True), -5.6, .4 - i * .9) for i, s in enumerate(("nur gerade Hochzahlen: symmetrisch zur y-Achse", "höchste Potenz $-2x^{4}$: beide Enden nach unten"))]; self.sag("Alle Hochzahlen sind gerade, also ist er symmetrisch zur y-Achse. Entscheidend ist minus zwei x hoch vier. Beide Enden gehen nach unten.", [hebe(g[8], 1.6), hebe(g[12], 1.6)], FadeIn(L[0]), hebe(VGroup(*g[5:9])), FadeIn(L[1]), unter="Alle Hochzahlen sind gerade, also ist er symmetrisch zur y-Achse. Entscheidend ist −2x⁴. Beide Enden gehen nach unten."); self.leere()
        k, m = self.merke("Was der Term verrät", "Die höchste Potenz entscheidet, wohin die Enden gehen.", "Nur gerade Hochzahlen: symmetrisch zur $y$-Achse", "Nur ungerade Hochzahlen: symmetrisch zum Ursprung")
        self.sag("Merke: Die höchste Potenz entscheidet, wohin die Enden gehen.", FadeIn(k), FadeIn(m[0])); self.sag("Und ob die Hochzahlen gerade oder ungerade sind, verrät dir die Symmetrie.", FadeIn(m[1]), FadeIn(m[2]), pause=.8)
