"""M10-6.1 Mittlere Änderungsrate"""
from geometrie import *


class M10_6_1(Erklaervideo):
    nummer, titel = "M10-6.1", "Mittlere Änderungsrate"
    kurz, code = "Wie schnell sich etwas im Schnitt ändert", "P3K44"

    def inhalt(self):
        rolle(a=X_, b=X_); K = lambda t, y=3.5: text(t, 38, DUNKEL, True).move_to([-.3, y, 0])
        def T(t, x, y, *m, g=36, z=None): q = links(text(t, g), x, y); q.t = z or q.t; return male(q, *m)
        # Radtour
        h = K("Eine Radtour"); n = Netz((0, 5), (0, 60), 1.1, .085, ort=(-3.5, -.3), schritt=(1, 10), namen=("$t$ in h", "$s$ in km")); te, we, ste = [0, 1, 1.7, 2.4, 3, 4], [0, 10, 35, 38, 50, 57], [4, 24, 10, 4, 18, 2]
        def s(t): i = min(int(np.searchsorted(te, t, "right")) - 1, 4); l = te[i + 1] - te[i]; u = (t - te[i]) / l; return (2 * u ** 3 - 3 * u * u + 1) * we[i] + (u ** 3 - 2 * u * u + u) * l * ste[i] + (3 * u * u - 2 * u ** 3) * we[i + 1] + (u ** 3 - u * u) * l * ste[i + 1]      # Geschwindigkeit wechselt deutlich
        k = n.kurve(s, 0, 4); A, B = n.punkt(1, 10, DUNKEL, .13), n.punkt(3, 50, DUNKEL, .13); se = Line(n.p(.6, 2), n.p(3.5, 60), color=M_, stroke_width=6); dx, dy = Line(n.p(1, 10), n.p(3, 10), color=X_, stroke_width=8), Line(n.p(3, 10), n.p(3, 50), color=Y_, stroke_width=8); lx, ly = n.schild(text("2 h", 32, X_), 2, 10, DOWN), n.schild(text("40 km", 32, Y_), 3, 28, RIGHT)
        self.sag("Der Graph zeigt eine Radtour: nach wie vielen Stunden wie viele Kilometer geschafft sind. Mal geht es schneller, mal langsamer.", [FadeIn(h), FadeIn(n)], Create(k)); self.sag("Wie schnell war die Gruppe zwischen der ersten und der dritten Stunde im Schnitt?", [FadeIn(A, scale=2), FadeIn(B, scale=2)], Create(dx))
        q = [T("von 10 km auf 50 km:  40 km", .9, 1.9, ("40km", Y_), g=31), T("von 1 h bis 3 h:  2 h", .9, 1.2, ("2h", X_), g=31), T("$\\dfrac{40\\text{ km}}{2\\text{ h}} = 20\\,\\dfrac{\\text{km}}{\\text{h}}$", .9, -.1, ("40km", Y_), ("2h", X_), ("20km/h", M_), g=40, z="40km/2h=20km/h")]
        self.sag("Sie fuhr in dieser Zeit von zehn auf fünfzig Kilometer, also vierzig Kilometer in zwei Stunden.", [Create(dy), FadeIn(ly), FadeIn(q[0])], [FadeIn(lx), FadeIn(q[1])], unter="Sie fuhr in dieser Zeit von 10 km auf 50 km, also 40 km in 2 Stunden.")
        self.sag("Das sind zwanzig Kilometer pro Stunde. So eine Zahl heißt mittlere Änderungsrate.", [*schick([ly[1]], VGroup(*q[2][:4])), *schick([lx[1]], VGroup(*q[2][5:7])), FadeIn(ohne(q[2], *q[2][:4], *q[2][5:7]))], FadeIn(T("mittlere Änderungsrate", .9, -1.3, ("mittlereÄnderungsrate", M_))), unter="Das sind 20 km/h. So eine Zahl heißt mittlere Änderungsrate."); self.sag("Sie ist die Steigung der Geraden durch beide Punkte. Diese Gerade heißt Sekante.", Create(se), FadeIn(T("Steigung der Sekante", .9, -2, ("Sekante", M_)))); self.leere()
        # Formel
        h = K("Für jede Funktion"); n = Netz((-3, 4), (-1, 8), .78, .6, ort=(-3.6, -.35)); f = lambda x: x * x / 2; k = n.kurve(f, -3, 4); g = T("$f(x) = \\dfrac{1}{2}x^{2}$", .9, 2.6, g=36); F = T("$\\dfrac{f(b) - f(a)}{b - a}$", .9, 1.3, ("f(b)", Y_), ("f(a)", Y_), g=40); faerbe([F[2], F[7]], X_); iv = T("im Intervall $[a; b]$", 4, 1.3, g=27)
        self.sag("Allgemein rechnest du so: Unterschied der Funktionswerte, geteilt durch den Unterschied der x-Werte. Das ist der Differenzenquotient.", [FadeIn(h), FadeIn(n), Create(k), FadeIn(g)], [FadeIn(F), FadeIn(iv)], hebe(VGroup(*F[:9]), 1.1), hebe(VGroup(*F[10:]), 1.2))
        st = lambda a, b: VGroup(Line(n.p(a, f(a)), n.p(b, f(b)), color=M_, stroke_width=7), n.punkt(a, f(a), DUNKEL, .12), n.punkt(b, f(b), DUNKEL, .12)); S = [st(2, 4), st(-2, 0), st(-2, 2)]
        R = [T(t, .9, y, *m, g=30, z=z) for t, y, z, *m in (("$[2; 4]:\\;\\dfrac{8 - 2}{4 - 2} = 3$", -.05, "[2;4]:8−2/4−2=3", ("8", Y_), ("2", Y_, 1), ("4−2", X_), ("3", M_)), ("$[-2; 0]:\\;\\dfrac{0 - 2}{0 - (-2)} = -1$", -1.2, "[−2;0]:0−2/0−(−2)=−1", ("0−2", Y_), ("0−(−2)", X_), ("−1", M_)), ("$[-2; 2]:\\;\\dfrac{2 - 2}{2 - (-2)} = 0$", -2.35, "[−2;2]:2−2/2−(−2)=0", ("2−2", Y_), ("2−(−2)", X_), ("0", M_)))]; [faerbe(q[:q.t.index(":")], X_) for q in R]
        self.sag("Zwischen zwei und vier steigt der Graph von zwei auf acht. Sechs geteilt durch zwei ist drei.", [FadeIn(S[0])], FadeIn(R[0]), unter="Zwischen 2 und 4 steigt der Graph von 2 auf 8. 6 : 2 = 3.")
        self.sag("Links fällt der Graph. Dort ist die Änderungsrate negativ.", ReplacementTransform(S[0], S[1]), FadeIn(R[1])); self.sag("Und von minus zwei bis zwei ist sie null, obwohl sich der Graph dazwischen bewegt. Nur Anfang und Ende zählen.", ReplacementTransform(S[1], S[2]), FadeIn(R[2]), unter="Und von −2 bis 2 ist sie 0, obwohl sich der Graph dazwischen bewegt. Nur Anfang und Ende zählen."); self.leere()
        # selbst
        h = text("Im Heft: Mittlere Änderungsrate auf $[1; 4]$?", 36, DUNKEL, True).move_to([-1, 3, 0]); g = formel("f(x)=x^{2}-2x", 52).move_to([-1, 2, 0]); self.sag("Jetzt du: Berechne die mittlere Änderungsrate dieser Funktion im Intervall von eins bis vier. Halte das Video dafür an.", FadeIn(h), FadeIn(g), unter="Jetzt du: Berechne die mittlere Änderungsrate dieser Funktion im Intervall [1; 4]. Halte das Video dafür an."); self.denkpause()
        L = [T("$f(1) = -1$", -5.4, .9, ("f(1)", Y_), ("−1", Y_), g=40), T("$f(4) = 8$", -1.4, .9, ("f(4)", Y_), ("8", Y_), g=40), T("$\\dfrac{8 - (-1)}{4 - 1} = \\dfrac{9}{3} = 3$", -5.4, -.6, ("8−(−1)", Y_), ("4−1", X_), ("9", Y_), ("3", X_), ("3", M_, 1), g=42, z="8−(−1)/4−1=9/3=3")]; E = links(text("Im Schnitt steigt $f$ um 3 je Einheit. ✓", 34, GRUEN, True), -5.4, -2.1)
        self.sag("f von eins ist minus eins, f von vier ist acht. Der Unterschied ist neun, denn minus minus eins ist plus eins. Neun durch drei ist drei.", FadeIn(L[0]), FadeIn(L[1]), FadeIn(L[2]), FadeIn(E), unter="f(1) = −1, f(4) = 8. Der Unterschied ist 9, denn −(−1) ist +1. 9 : 3 = 3."); self.leere()
        m1 = T("$\\dfrac{f(b) - f(a)}{b - a}$", 0, 0, ("f(b)", Y_), ("f(a)", Y_), g=38); faerbe([m1[2], m1[7]], X_); k, m = self.merke("Mittlere Änderungsrate", m1, "Steigung der Sekante durch zwei Punkte des Graphen", "Was dazwischen passiert, sieht man ihr nicht an.")
        self.sag("Merke: Die mittlere Änderungsrate ist die Steigung der Sekante durch zwei Punkte.", FadeIn(k), FadeIn(m[0]), FadeIn(m[1])); self.sag("Was dazwischen passiert, verrät sie nicht.", FadeIn(m[2]), pause=.8)
