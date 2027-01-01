"""M7-2.3 Ungleichungen: Wann dreht sich das Zeichen?"""
from rahmen import *


class M7_2_3(Erklaervideo):
    nummer, titel = "M7-2.3", "Ungleichungen: Wann dreht sich das Zeichen?"
    kurz, code = "Lösen, darstellen und mit zwei Zahlen prüfen", "RT4C4"

    def gerade(self, y, von=-6, bis=6, e=.95):
        z = NumberLine([von, bis + .7, 1], unit_size=e, color=DUNKEL, stroke_width=5, include_tip=True, tip_length=.25, include_numbers=False).move_to([0, y, 0]); z.zahl = {n: gl(str(n).replace("-", "−"), 32).next_to(z.n2p(n), DOWN, buff=.22) for n in range(von, bis + 1)}; z.add(*z.zahl.values()); return z
    def zeig(self, q, z, n): return Transform(q.copy(), z.zahl[n].copy().set_color(BLAU), path_arc=.5, remover=True)      # Grenze fliegt aus der Ungleichung an ihre Stelle auf der Geraden
    def menge(self, z, n, rechts, h=.42):
        """offener Kreis bei n und Strahl: Die Grenze gehört nicht dazu."""
        p = z.n2p(n); e = z.n2p(6.4 if rechts else -6.4); o = np.array([0, h, 0]); return VGroup(Arrow(p + o, e + o, buff=.12, color=BLAU, stroke_width=12, max_tip_length_to_length_ratio=.1), Line(p, p + o * .72, color=BLAU, stroke_width=5), Circle(.13, color=BLAU, stroke_width=5, fill_color=GRUND, fill_opacity=1).move_to(p + o))

    def inhalt(self):
        z = untereinander("2x + 3 < 11", "2x < 8", "x < 4", mitte=0, g=60, abstand=.98); faerbe(z[2][2:], X_)
        self.sag("Eine Ungleichung sieht fast aus wie eine Gleichung. Hier: zwei x plus drei ist kleiner als elf.", Wait(), Write(z[0]), unter="Eine Ungleichung sieht fast aus wie eine Gleichung. Hier: 2x + 3 < 11.")
        u1, u2 = umformung("− 3", z[0], 3.4), umformung(": 2", z[1], 3.4)
        self.sag("Wir lösen sie wie gewohnt: auf beiden Seiten minus drei, dann geteilt durch zwei. Also ist x kleiner als vier.", [FadeIn(u1), *wird(z[0], z[1])], [FadeIn(u2), *wird(z[1], z[2])], unter="Wir lösen sie wie gewohnt: auf beiden Seiten − 3, dann : 2. Also x < 4.")
        g = self.gerade(-1.5); m = self.menge(g, 4, False)
        self.sag("Anders als bei einer Gleichung gibt es nicht nur eine Lösung, sondern unendlich viele: alle Zahlen unter vier.", FadeIn(g), self.zeig(VGroup(z[2][2]), g, 4), Create(m))
        self.sag("Der Kreis ist offen, denn die Vier selbst gehört nicht dazu.", hebe(m[2], scale_factor=2)); self.leere()
        # Warum sich das Zeichen dreht
        a = male(gl("2 < 5", 60), ("2", X_), ("5", C_)).move_to([0, 2.7, 0]); g = self.gerade(-.9); P = lambda n, f: Dot(g.n2p(n), .16, color=f)
        p, q = P(2, BLAU), Square(.28, color=DUNKEL, fill_color=GELB, fill_opacity=1, stroke_width=4).move_to(g.n2p(5)); n2, n5 = (gl(t, 44, f) for t, f in (("2", X_), ("5", C_))); n2.next_to(p, UP, buff=.2); n5.next_to(q, UP, buff=.2)
        self.sag("Jetzt wird es spannend. Zwei ist kleiner als fünf, denn die Zwei liegt weiter links.", FadeIn(a), [FadeIn(g), FadeIn(p), FadeIn(q), flug(a[0], n2[0]), flug(a[2], n5[0])], unter="Jetzt wird es spannend. 2 ist kleiner als 5, denn die 2 liegt weiter links.")
        o = g.n2p(0); d = DashedLine(o + UP * 1.7, o + DOWN * .12, color=ROT, stroke_width=5); p2, q2 = p.copy().move_to(g.n2p(-2)), q.copy().move_to(g.n2p(-5)); m2, m5 = gl("−2", 44, X_).next_to(p2, UP, buff=.2), gl("−5", 44, C_).next_to(q2, UP, buff=.2)
        self.sag("Wir multiplizieren beide Zahlen mit minus eins. Auf der Zahlengeraden werden sie an der Null gespiegelt.", [Create(d), FadeIn(umformung("· (−1)", a, 2.2))], [TransformFromCopy(p, p2, path_arc=PI / 2), TransformFromCopy(q, q2, path_arc=PI / 2), FadeIn(m2), FadeIn(m5)])
        b = male(gl("−2 > −5", 60), ("−2", X_), ("−5", C_)).move_to([0, 1.75, 0]); self.sag("Nun liegt die Zahl, die vorher kleiner war, weiter rechts. Minus zwei ist größer als minus fünf. Das Zeichen hat sich umgedreht.", hebe(p2, scale_factor=1.8), [*[flug(p_, q_) for p_, q_ in zip([*m2, *m5], [*b[:2], *b[3:]])], FadeIn(b[2])], hebe(b[2], scale_factor=1.8), unter="Nun liegt die Zahl, die vorher kleiner war, weiter rechts. −2 ist größer als −5. Das Zeichen hat sich umgedreht.")
        self.leere()
        z = untereinander("−3x < 12", "x > −4", oben=2.9, mitte=0, g=60, abstand=.98); faerbe(z[1][2:], X_); u = umformung(": (−3)", z[0], 3)
        self.sag("Genau das brauchen wir hier: minus drei x ist kleiner als zwölf.", Write(z[0]), unter="Genau das brauchen wir hier: −3x < 12.")
        self.sag("Wir teilen durch minus drei. Das ist eine negative Zahl, also drehen wir das Zeichen um. Also ist x größer als minus vier.", FadeIn(u), [*wird(z[0], z[1]), Flash(z[1][1], color=ROT, line_length=.25, flash_radius=.45)], unter="Wir teilen durch −3. Das ist eine negative Zahl, also drehen wir das Zeichen um: x > −4.")
        g = self.gerade(-.4); m = self.menge(g, -4, True); self.sag("An der Zahlengeraden sind das alle Zahlen rechts von minus vier.", FadeIn(g), self.zeig(VGroup(*z[1][2:]), g, -4), Create(m), unter="An der Zahlengeraden sind das alle Zahlen rechts von −4.")
        t1, t2 = text("$x = 0$:    $−3 · 0 = 0$,     $0 < 12$    ✓", 34, GRUEN, True).move_to([0, -2, 0]), text("$x = −5$:    $−3 · (−5) = 15$,     $15 < 12$    ✗", 34, ROT, True).move_to([0, -2.8, 0])
        self.sag("Unsicher? Dann teste zwei Zahlen. Null liegt im markierten Bereich und passt: Null ist kleiner als zwölf.", [FadeIn(t1), Flash(g.n2p(0), color=GRUEN)], unter="Unsicher? Dann teste zwei Zahlen. 0 liegt im markierten Bereich und passt: 0 < 12.")
        self.sag("Minus fünf liegt draußen. Minus drei mal minus fünf ist fünfzehn, und das ist nicht kleiner als zwölf. Alles richtig.", [FadeIn(t2), Flash(g.n2p(-5), color=ROT)], unter="−5 liegt draußen. −3 · (−5) = 15, und 15 ist nicht kleiner als 12. Alles richtig.")
        self.leere(); k, mm = self.merke("Das Zeichen dreht sich um …", "… beim Multiplizieren mit einer negativen Zahl,", "… beim Dividieren durch eine negative Zahl.", "Beim Addieren und Subtrahieren bleibt es, wie es ist.")
        self.sag("Merke: Das Zeichen dreht sich nur beim Multiplizieren oder Dividieren mit einer negativen Zahl.", FadeIn(k), FadeIn(mm[0]), FadeIn(mm[1])); self.sag("Beim Addieren und Subtrahieren bleibt es, wie es ist.", FadeIn(mm[2])); self.leere()
        y = untereinander("5 − 2x > 9", "−2x > 4", "x < −2", oben=1.9, mitte=0, g=60, abstand=.98); faerbe(y[2][2:], X_); self.sag("Probier es selbst. Löse fünf minus zwei x ist größer als neun in deinem Heft. Halte das Video dafür an.", FadeIn(text("Löse im Heft:", 36, GRAU).move_to([0, 3, 0])), FadeIn(y[0]), unter="Probier es selbst. Löse 5 − 2x > 9 in deinem Heft. Halte das Video dafür an."); self.denkpause()
        v1, v2 = umformung("− 5", y[0], 3), umformung(": (−2)", y[1], 3)
        self.sag("Minus fünf: Das Zeichen bleibt. Geteilt durch minus zwei: Das Zeichen dreht sich. Also ist x kleiner als minus zwei.", [FadeIn(v1), *wird(y[0], y[1])], [FadeIn(v2), *wird(y[1], y[2])], Create(SurroundingRectangle(y[2], color=GRUEN, buff=.18, corner_radius=.12, stroke_width=5)), unter="− 5: Das Zeichen bleibt. : (−2): Das Zeichen dreht sich. Also x < −2.", pause=.8)
