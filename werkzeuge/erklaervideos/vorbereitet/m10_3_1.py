"""M10-3.1 Potenzfunktionen und ihre Graphen"""
from graphen import *


class M10_3_1(Erklaervideo):
    nummer, titel = "M10-3.1", "Potenzfunktionen und ihre Graphen"
    kurz, code = "Was die Hochzahl über den Graphen verrät", "DT7KW"

    def wuerfel(self, k, n, ort):
        """n × n × n kleine Würfel in Schrägsicht, Kante k, linke untere Ecke ort"""
        s, d = np.array([k * .42, k * .32, 0]), dict(stroke_color=DUNKEL, stroke_width=3, fill_opacity=1); o = np.array([*ort, 0.0]); R, U = RIGHT * k, UP * k; r = VGroup(); P = lambda a, u, v, f: Polygon(a, a + u, a + u + v, a + v, fill_color=f, **d)
        for i in range(n):
            for j in range(n): r.add(P(o + n * U + i * R + j * s, R, s, WHITE), P(o + n * R + i * U + j * s, s, U, HELL), P(o + i * R + j * U, R, U, BLAUHELL))
        return r

    def inhalt(self):
        q1 = VGroup(Square(1, color=DUNKEL, fill_color=BLAUHELL, fill_opacity=1, stroke_width=3)).move_to([-5.6, 1.5, 0]); q2 = VGroup(*[q1[0].copy().move_to([-4 + i, 1 + j, 0]) for i in (0, 1) for j in (0, 1)]); w1, w2 = self.wuerfel(1, 1, (-6.1, -2.6)), self.wuerfel(1, 2, (-4.5, -2.6))
        t1, t2 = links(text("Fläche: $2^{2} = 4$-mal so groß", 38), -.6, 1.5), links(text("Volumen: $2^{3} = 8$-mal so groß", 38), -.6, -1.4); [male(t, ("2", X_), (e, Y_)) for t, e in ((t1, "4"), (t2, "8"))]
        self.sag("Wir verdoppeln die Seite eines Quadrats. Die Fläche wird nicht doppelt so groß, sondern viermal so groß.", FadeIn(q1), LaggedStart(*[TransformFromCopy(q1[0], q) for q in q2], lag_ratio=.2), FadeIn(t1))
        self.sag("Beim Würfel passen sogar acht kleine in den großen. Zwei hoch drei ist acht.", FadeIn(w1), FadeIn(w2), FadeIn(t2), unter="Beim Würfel passen sogar acht kleine in den großen. 2³ = 8.")
        f1, f2 = links(formel("f(x)=x^{2}", 46), -.6, .7), links(formel("f(x)=x^{3}", 46), -.6, -2.2); self.sag("Solche Zusammenhänge beschreiben Potenzfunktionen: x hoch zwei, x hoch drei, allgemein x hoch n.", schick([q1], f1), schick([w1], f2), [FadeIn(links(formel("f(x)=x^{n}", 54), 3.2, -.35))], unter="Solche Zusammenhänge beschreiben Potenzfunktionen: x², x³, allgemein xⁿ."); self.leere()
        # gerade
        n = Netz((-3, 3), (-1, 5), .95, ort=(-3.3, 0)); a, b = n.kurve(lambda x: x ** 2, -5 ** .5, 5 ** .5), n.kurve(lambda x: x ** 4, -5 ** .25, 5 ** .25, ZWEI, True); la, lb = n.schild(formel("x^{2}", 38), 2.1, 4.2), n.schild(formel("x^{4}", 38), 1.38, 2.6, LEFT, .28); faerbe([lb[1][1]], ZWEI); X = .9
        k = links(text("Hochzahl gerade", 42, DUNKEL, True), X, 2.7); z = [links(text(t, 34), X, 1.7 - i * .8) for i, t in enumerate(("symmetrisch zur $y$-Achse", "nie negativ", "durch $(-1|1)$, $(0|0)$, $(1|1)$"))]
        self.sag("Schauen wir uns die Graphen an. Zuerst gerade Hochzahlen: x hoch zwei und gestrichelt x hoch vier.", FadeIn(n), [Create(a), FadeIn(la)], [Create(b), FadeIn(lb), FadeIn(k)], unter="Schauen wir uns die Graphen an. Zuerst gerade Hochzahlen: x² und gestrichelt x⁴.")
        r = links(formel("(-2)^{2}=4", 42), X, -1.0); r2 = links(formel("2^{2}=4", 42), X, -1.8); p, q = n.punkt(-2, 4, Y_, .13), n.punkt(2, 4, Y_, .13); l = DashedLine(n.p(-2, 4), n.p(2, 4), color=Y_, stroke_width=4)
        self.sag("Minus zwei hoch zwei ist vier, genau wie zwei hoch zwei. Deshalb ist der Graph symmetrisch zur y-Achse, und er wird nie negativ.", [FadeIn(r), *schick([VGroup(*r[6:])], p)], [FadeIn(r2), *schick([VGroup(*r2[3:])], q)], [Create(l), FadeIn(z[0])], FadeIn(z[1]), unter="(−2)² = 4, genau wie 2² = 4. Deshalb ist der Graph symmetrisch zur y-Achse, und er wird nie negativ.")
        self.sag("Drei Punkte haben alle gemeinsam: minus eins und eins, null und null, eins und eins.", [FadeIn(n.punkt(-1, 1, r=.13), scale=2), FadeIn(z[2])], FadeIn(n.punkt(0, 0, r=.13), scale=2), FadeIn(n.punkt(1, 1, r=.13), scale=2), unter="Drei Punkte haben alle gemeinsam: (−1|1), (0|0) und (1|1)."); self.leere()
        # ungerade
        n = Netz((-3, 3), (-4, 4), .8, ort=(-3.3, 0)); w = lambda y, m: np.sign(y) * abs(y) ** (1 / m); a, b = n.kurve(lambda x: x ** 3, w(-4, 3), w(4, 3)), n.kurve(lambda x: x ** 5, w(-4, 5), w(4, 5), ZWEI, True); la, lb = n.schild(formel("x^{3}", 38), 1.6, 3.5), n.schild(formel("x^{5}", 38), 1.15, 2.6, LEFT, .25); faerbe([lb[1][1]], ZWEI)
        k = links(text("Hochzahl ungerade", 42, DUNKEL, True), X, 2.7); z = [links(text(t, 34), X, 1.7 - i * .8) for i, t in enumerate(("symmetrisch zum Ursprung", "links negativ, rechts positiv", "durch $(-1|{-1})$, $(0|0)$, $(1|1)$"))]
        self.sag("Jetzt ungerade Hochzahlen: x hoch drei und gestrichelt x hoch fünf.", [FadeIn(n), FadeIn(k)], [Create(a), FadeIn(la)], [Create(b), FadeIn(lb)], unter="Jetzt ungerade Hochzahlen: x³ und gestrichelt x⁵.")
        p = n.punkt(1, 1, Y_, .14); h = Line(n.p(1, 1), n.p(-1, -1), color=ROT, stroke_width=4); e = p.copy(); r = links(formel("(-1)^{3}=-1", 42), X, -1.0)
        self.sag("Minus eins hoch drei ist minus eins. Drehen wir den Graphen um hundertachtzig Grad um den Ursprung, liegt er wieder auf sich selbst.", [FadeIn(r), FadeIn(p), *schick([VGroup(*r[6:])], n.punkt(-1, -1, Y_, .14))], [Create(h), Rotate(e, PI, about_point=n.p(0, 0))], Rotate(a.copy(), PI, about_point=n.p(0, 0), remover=True), unter="(−1)³ = −1. Drehen wir den Graphen um 180° um den Ursprung, liegt er wieder auf sich selbst.")
        self.sag("Er ist also symmetrisch zum Ursprung. Links ist er negativ, rechts positiv.", FadeIn(z[0]), FadeIn(z[1]), FadeIn(z[2])); self.leere()
        # größeres n
        n = Netz((0, 2), (0, 4), 2.3, 1.5, (-3.6, -.2), g=30); K = [n.kurve(lambda x, m=m: x ** m, 0, 4 ** (1 / m), f, s) for m, f, s in ((2, DUNKEL, False), (4, ZWEI, True))]; la, lb = n.schild(formel("x^{2}", 38), 1.78, 3.0), n.schild(formel("x^{4}", 38), 1.3, 3.0, LEFT, .25); faerbe([lb[1][1]], ZWEI)
        self.sag("Was ändert sich, wenn die Hochzahl größer wird? Wir vergleichen zwei Stellen.", [FadeIn(n), Create(K[0]), FadeIn(la)], [Create(K[1]), FadeIn(lb)])
        A = zeilen(formel("0{,}5^{2}=0{,}25", 44), formel("0{,}5^{4}=0{,}0625", 44), x=2.6, oben=2.3, abstand=.8); B = zeilen(formel("2^{2}=4", 44), formel("2^{4}=16", 44), x=2.6, oben=-.6, abstand=.8); faerbe([A[1][3], B[1][1]], ZWEI); ta, tb = links(text("zwischen 0 und 1: flacher", 33, DUNKEL, True), .7, .7), links(text("rechts von 1: steiler", 33, DUNKEL, True), .7, -2.2)
        d = [n.punkt(.5, .25, Y_, .12), n.punkt(.5, .0625, Y_, .12)]; self.sag("Bei null Komma fünf wird das Ergebnis kleiner, wenn man öfter malnimmt. Nahe der Null ist der Graph also flacher.", *[[FadeIn(a), *schick([VGroup(*a[a.t.index("=") + 1:])], p)] for a, p in zip(A, d)], FadeIn(ta), unter="Bei 0,5 wird das Ergebnis kleiner, wenn man öfter malnimmt. Nahe der 0 ist der Graph also flacher.")
        self.sag("Bei zwei wird es schnell größer: vier und sechzehn. Rechts von eins ist der Graph steiler.", FadeIn(B[0]), FadeIn(B[1]), FadeIn(tb), unter="Bei 2 wird es schnell größer: 4 und 16. Rechts von 1 ist der Graph steiler."); self.leere()
        # negative Hochzahlen
        n = Netz((-4, 4), (-4, 4), .78, ort=(-3.3, 0)); f = lambda x: 1 / x; a = VGroup(n.kurve(f, .25, 4), n.kurve(f, -4, -.25)); g = formel(r"x^{-1}=\frac{1}{x}", 52, zeichen="x−1=1/x").move_to([3.2, 2.8, 0])
        self.sag("Hochzahlen können auch negativ sein. x hoch minus eins ist eins geteilt durch x.", FadeIn(n), Write(g), unter="Hochzahlen können auch negativ sein. x⁻¹ ist 1 : x.")
        T = Tafel(("$x$", "1", "2", "4", "0,5", "0,25"), (r"$\frac{1}{x}$", "1", "0,5", "0,25", "2", "4"), ort=(3.3, 1.2), kopf=.8, breit=1.05, hoch=.8, g=30); D = [n.punkt(x, 1 / x, r=.11) for x in (1, 2, 4, .5, .25)]
        self.sag("Je größer x wird, desto kleiner wird der Wert. Und je näher x an null kommt, desto größer wird er.", FadeIn(T.leer()), *[[FadeIn(T.spalte(j)), *schick([T.spalte(j)], D[j - 1])] for j in (1, 2, 3, 4, 5)], takt=.8)
        u = [links(text(t, 34), .7, -.5 - i * .75) for i, t in enumerate(("keine Werte bei $x = 0$", "Graph nähert sich den Achsen:", "Die Achsen sind Asymptoten."))]
        self.sag("Durch null darf man nicht teilen. Bei null gibt es also keinen Wert, und der Graph besteht aus zwei Teilen.", FadeIn(u[0]), Create(a[0]), Create(a[1]))
        self.sag("Der Graph nähert sich den Achsen beliebig genau. Solche Geraden heißen Asymptoten.", [FadeIn(u[1]), hebe(n.achsen, scale_factor=1.03)], FadeIn(u[2])); self.leere()
        # selbst
        t = text("Im Heft: Der Graph von $f(x) = x^{n}$ geht durch $P(2|32)$.", 34, DUNKEL, True).move_to([-.3, 2.2, 0]); t2 = text("Bestimme $n$ und beschreibe die Symmetrie.", 34, DUNKEL, True).move_to([-.3, 1.5, 0])
        self.sag("Jetzt du: Der Graph von x hoch n geht durch den Punkt zwei, zweiunddreißig. Bestimme n und beschreibe die Symmetrie. Halte das Video dafür an.", FadeIn(t), FadeIn(t2), unter="Jetzt du: Der Graph von xⁿ geht durch den Punkt P(2|32). Bestimme n und beschreibe die Symmetrie. Halte das Video dafür an."); self.denkpause()
        i = len(t) - 6; z = zeilen(formel("2^{n}=32", 56), formel("2^{5}=32", 56), formel("n=5", 56), x=-.3, oben=.4, abstand=1); s = text("5 ist ungerade: symmetrisch zum Ursprung", 38, GRUEN, True).move_to([-.3, -2.4, 0])
        self.sag("Wir setzen ein: zwei hoch n soll zweiunddreißig sein. Zwei hoch fünf ist zweiunddreißig, also ist n gleich fünf.", [flug(t[i], z[0][0]), FadeIn(z[0][1]), FadeIn(z[0][2]), flug(VGroup(*t[i + 2:i + 4]), VGroup(*z[0][3:]))], wird(z[0], z[1]), [flug(z[0][1], z[2][0]), FadeIn(z[2][1]), flug(z[1][1], z[2][2])], unter="Wir setzen ein: 2ⁿ = 32. 2⁵ = 32, also n = 5.")
        self.sag("Fünf ist ungerade. Der Graph ist also symmetrisch zum Ursprung.", FadeIn(s), unter="5 ist ungerade. Der Graph ist also symmetrisch zum Ursprung."); self.leere()
        k, m = self.merke("Potenzfunktionen $f(x) = x^{n}$", "$n$ gerade: symmetrisch zur $y$-Achse", "$n$ ungerade: symmetrisch zum Ursprung", "$n$ negativ: kein Wert bei 0, die Achsen sind Asymptoten")
        self.sag("Merke: Gerade Hochzahl heißt symmetrisch zur y-Achse, ungerade Hochzahl heißt symmetrisch zum Ursprung.", FadeIn(k), FadeIn(m[0]), FadeIn(m[1])); self.sag("Ist die Hochzahl negativ, fehlt der Wert bei null, und die Achsen sind Asymptoten.", FadeIn(m[2]), pause=.8)
