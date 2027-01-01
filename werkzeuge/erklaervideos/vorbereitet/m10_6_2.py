"""M10-6.2 Momentane Änderungsrate"""
from geometrie import *


class M10_6_2(Erklaervideo):
    nummer, titel = "M10-6.2", "Momentane Änderungsrate"
    kurz, code = "Von der Sekante zur Tangente", "33M7X"

    def inhalt(self):
        rolle(h=X_); K = lambda t, y=3.5: text(t, 38, DUNKEL, True).move_to([-.3, y, 0])
        def T(t, x, y, *m, g=36, z=None): q = links(text(t, g), x, y); q.t = z or q.t; return male(q, *m)
        h = K("Wie steil ist der Graph genau bei $x = 1$?"); n = Netz((-1, 3), (-1, 5), 1.05, .95, ort=(-4, -.35)); f = lambda x: x * x; k = n.kurve(f, -1, 5 ** .5); P = n.punkt(1, 1, DUNKEL, .13); pn = n.schild(text("$P$", 32), 1, 1, DR, .08); d = ValueTracker(1)
        def sek(farbe=M_):
            m = 2 + d.get_value(); g = n.gerade(m, 1 - m, farbe); return g
        S = always_redraw(sek); Q = always_redraw(lambda: n.punkt(1 + d.get_value(), f(1 + d.get_value()), Y_, .13).set_z_index(4)); g = T("$f(x) = x^{2}$", .2, 2.6, g=42)
        self.sag("Die mittlere Änderungsrate braucht zwei Punkte. Aber wie steil ist ein Graph genau an einer Stelle?", [FadeIn(h), FadeIn(n), Create(k), FadeIn(g)], [FadeIn(P, scale=2), FadeIn(pn)])
        W = Tafel(("Intervall", "$[1; 2]$", "$[1; 1{,}5]$", "$[1; 1{,}1]$", "$[1; 1{,}01]$"), ("Steigung", "3", "2,5", "2,1", "2,01"), ort=(3.1, 1.2), kopf=1.75, breit=1.25, hoch=.8, g=27); [faerbe(q, M_) for q in W.z[1]]
        self.sag("Wir nehmen zuerst einen zweiten Punkt. Die Sekante hat die Steigung drei.", [FadeIn(Q, scale=2), Create(S)], [FadeIn(W.leer()), FadeIn(W.z[0][1]), FadeIn(W.z[1][1])], unter="Wir nehmen zuerst einen zweiten Punkt. Die Sekante hat die Steigung 3.")
        self.sag("Jetzt rückt der zweite Punkt immer näher an P. Die Steigung wird zwei Komma fünf, dann zwei Komma eins, dann zwei Komma null eins.", *[[fahre(d, a, b), FadeIn(W.z[0][j]), FadeIn(W.z[1][j])] for a, b, j in ((1, .5, 2), (.5, .1, 3), (.1, .01, 4))], unter="Jetzt rückt der zweite Punkt immer näher an P. Die Steigung wird 2,5, dann 2,1, dann 2,01."); [q.clear_updaters() for q in (S, Q)]
        ta = n.gerade(2, -1, ZWEI); t = [T("Tangente: Steigung 2", .2, -.3, ("Tangente", ZWEI), ("2", M_)), T("$f'(1) = 2$", .2, -1.3, ("2", M_), g=46, z="f'(1)=2"), T("momentane Änderungsrate, Ableitung", .2, -2.1, g=27)]; faerbe([t[1][3]], X_)
        self.sag("Die Werte nähern sich der Zwei. Aus der Sekante ist die Tangente geworden, sie berührt den Graphen in P.", [FadeOut(Q), ReplacementTransform(S, ta)], FadeIn(t[0]), unter="Die Werte nähern sich der 2. Aus der Sekante ist die Tangente geworden, sie berührt den Graphen in P.")
        self.sag("Ihre Steigung ist die momentane Änderungsrate. Sie heißt auch Ableitung. Man schreibt f Strich von eins gleich zwei.", FadeIn(t[2]), FadeIn(t[1]), unter="Ihre Steigung ist die momentane Änderungsrate. Sie heißt auch Ableitung. Man schreibt f'(1) = 2."); self.leere()
        # h-Methode
        h = K("Genau ausrechnen: die h-Methode"); Z = [T(t, x, y, g=37, z=z) for t, x, y, z in (("$\\dfrac{f(1 + h) - f(1)}{h}$", -5.8, 2, "f(1+h)−f(1)/h"), ("$= \\dfrac{(1 + h)^{2} - 1^{2}}{h}$", -1.6, 2, "=(1+h)2−12/h"), ("$= \\dfrac{1 + 2h + h^{2} - 1}{h}$", -1.6, .6, "=1+2h+h2−1/h"), ("$= \\dfrac{h · (2 + h)}{h}$", -1.6, -.8, "=h·(2+h)/h"), ("$= 2 + h$", -1.6, -1.9, "=2+h"))]
        for q in Z:
            for i, c in enumerate(q.t):
                if c == "h": faerbe([q[i]], X_)
        faerbe([Z[4][1]], M_); faerbe(Z[0][7:11], Y_); faerbe([Z[0][5]], Y_); self.sag("Statt Zahlen einzusetzen, nennen wir den Abstand h. Der zweite Punkt liegt dann bei eins plus h.", FadeIn(h), FadeIn(Z[0]), unter="Statt Zahlen einzusetzen, nennen wir den Abstand h. Der zweite Punkt liegt dann bei 1 + h.")
        self.sag("Wir setzen in x Quadrat ein und multiplizieren die Klammer aus. Die Einsen heben sich weg.", FadeIn(Z[1]), FadeIn(Z[2]), [hebe(Z[2][1], 1.5), hebe(Z[2][9], 1.5)], unter="Wir setzen in x² ein und multiplizieren die Klammer aus. Die Einsen heben sich weg.")
        self.sag("Jetzt h ausklammern und kürzen. Übrig bleibt zwei plus h.", FadeIn(Z[3]), [hebe(Z[3][1], 1.5), hebe(Z[3][9], 1.5)], FadeIn(Z[4]), unter="Jetzt h ausklammern und kürzen. Übrig bleibt 2 + h.")
        l = T("für $h → 0$:  $2 + h → 2$", -5.8, -3, ("2", M_), ("2", M_, 1), g=38); self.sag("Lässt du h gegen null gehen, bleibt genau zwei. Gleich null setzen darfst du h erst nach dem Kürzen, denn durch null kann man nicht teilen.", FadeIn(l), hebe(Z[4]), hebe(Z[3][9], 1.5), unter="Lässt du h gegen 0 gehen, bleibt genau 2. Gleich 0 setzen darfst du h erst nach dem Kürzen, denn durch 0 kann man nicht teilen."); self.leere()
        # Tangentengleichung
        h = K("Gleichung der Tangente in $P(1|1)$"); n = Netz((-1, 3), (-2, 4), 1.05, .95, ort=(-4, -.35)); k = n.kurve(f, -1, 2); ta = n.gerade(2, -1, ZWEI); Z = [T(t, .6, y, *m, g=42) for t, y, *m in (("$y = 2x + c$", 1.8, ("2", M_)), ("$1 = 2 · 1 + c$", .9), ("$c = -1$", 0), ("$y = 2x - 1$", -1.1, ("2", M_), ("−1", C_)))]
        self.sag("Mit der Steigung bekommst du auch die Gleichung der Tangente. Setze den Punkt P ein, dann ist c gleich minus eins.", [FadeIn(h), FadeIn(n), Create(k), Create(ta), FadeIn(n.punkt(1, 1, DUNKEL, .13))], FadeIn(Z[0]), FadeIn(Z[1]), FadeIn(Z[2]), [FadeIn(Z[3]), FadeIn(n.punkt(0, -1, C_, .13), scale=2)], unter="Mit der Steigung bekommst du auch die Gleichung der Tangente. Setze den Punkt P ein, dann ist c = −1."); self.leere()
        # selbst
        h = text("Im Heft: Bestimme $f'(1)$ mit der h-Methode.", 36, DUNKEL, True).move_to([-1, 3.1, 0]); g = formel("f(x)=2x^{2}", 52).move_to([-1, 2.2, 0]); self.sag("Jetzt du: Bestimme für diese Funktion die Ableitung an der Stelle eins. Halte das Video dafür an.", FadeIn(h), FadeIn(g), unter="Jetzt du: Bestimme für diese Funktion die Ableitung an der Stelle 1. Halte das Video dafür an."); self.denkpause()
        Z = [T(t, x, y, g=40, z=z) for t, x, y, z in (("$\\dfrac{2(1 + h)^{2} - 2}{h}$", -6, .8, "2(1+h)2−2/h"), ("$= \\dfrac{4h + 2h^{2}}{h}$", -2.6, .8, "=4h+2h2/h"), ("$= 4 + 2h$", .6, .8, "=4+2h"))]
        for q in Z:
            for i, c in enumerate(q.t):
                if c == "h": faerbe([q[i]], X_)
        E = links(text("für $h → 0$:  $f'(1) = 4$ ✓", 42, GRUEN, True), -6, -.9); self.sag("Nach dem Ausmultiplizieren bleibt vier h plus zwei h Quadrat. Durch h gekürzt sind das vier plus zwei h. Für h gegen null ist die Ableitung vier.", FadeIn(Z[0]), FadeIn(Z[1]), FadeIn(Z[2]), FadeIn(E), unter="Nach dem Ausmultiplizieren bleibt 4h + 2h². Durch h gekürzt sind das 4 + 2h. Für h → 0 ist die Ableitung 4."); self.leere()
        k, m = self.merke("Momentane Änderungsrate", "Der zweite Punkt rückt heran: Sekante wird zur Tangente.", "$f'(x_{0})$ ist die Steigung der Tangente bei $x_{0}$.", "h-Methode: erst kürzen, dann $h → 0$")
        self.sag("Merke: Rückt der zweite Punkt immer näher, wird aus der Sekante die Tangente.", FadeIn(k), FadeIn(m[0])); self.sag("Ihre Steigung ist die Ableitung. Mit der h-Methode gilt: erst kürzen, dann h gegen null gehen lassen.", FadeIn(m[1]), FadeIn(m[2]), pause=.8)
