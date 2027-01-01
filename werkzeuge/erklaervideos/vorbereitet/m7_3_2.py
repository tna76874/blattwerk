"""M7-3.2 Steigung und y-Achsenabschnitt"""
from graphen import *


class M7_3_2(Erklaervideo):
    nummer, titel = "M7-3.2", "Steigung und y-Achsenabschnitt"
    kurz, code = "Geraden zeichnen und ablesen, ganz ohne Wertetabelle", "MW3EN"

    def schritt(self, n, x, y, dx, dy, tx, ty):
        """Steigungsdreieck ab (x|y): zwei Pfeile und ihre Beschriftung"""
        a, b = n.pfeil((x, y), (x + dx, y), X_), n.pfeil((x + dx, y), (x + dx, y + dy), M_); return a, b, unterlegt(gl(tx, 36, X_)).next_to(a, DOWN if dy > 0 else UP, buff=.12), unterlegt(gl(ty, 36, M_)).next_to(b, RIGHT, buff=.12)

    def inhalt(self):
        n = Netz((-4, 4), (-3, 6), .7, ort=(-3.5, -.1)); k = n.gerade(2, 1); g = gl("y = 2x + 1", 64).move_to([3.5, 2.6, 0])
        self.sag("Diese Gerade gehört zur Gleichung y gleich zwei x plus eins. Was verraten uns die beiden Zahlen?", [FadeIn(n), Create(k)], Write(g), [hebe(g[2]), hebe(g[5])], unter="Diese Gerade gehört zur Gleichung y = 2x + 1. Was verraten uns die beiden Zahlen?")
        d = n.punkt(0, 1, C_, .15); tc = links(text("$y$-Achsenabschnitt", 34, C_), .9, .2)
        self.sag("Die Gerade schneidet die y-Achse bei eins. Das ist die Zahl ohne x. Sie heißt y-Achsenabschnitt.", FadeIn(d, scale=2), [*schick([d], g[5])[:1], hebe(g[5], scale_factor=1.5)], FadeIn(tc), unter="Die Gerade schneidet die y-Achse bei 1. Das ist die Zahl ohne x. Sie heißt y-Achsenabschnitt.")
        a, b, ta, tb = self.schritt(n, 0, 1, 1, 2, "1", "2"); tm = links(text("Steigung", 34, M_), .9, 1.1)
        self.sag("Von dort gehen wir eins nach rechts. Um wieder auf die Gerade zu kommen, müssen wir zwei nach oben.", [GrowArrow(a), FadeIn(ta)], [GrowArrow(b), FadeIn(tb)], unter="Von dort gehen wir 1 nach rechts. Um wieder auf die Gerade zu kommen, müssen wir 2 nach oben.")
        self.sag("Diese Zwei steht vor dem x. Sie heißt Steigung.", [*schick([tb[1]], g[2])[:1], hebe(g[2], scale_factor=1.5)], FadeIn(tm), unter="Diese 2 steht vor dem x. Sie heißt Steigung.")
        s = [self.schritt(n, x, 2 * x + 1, 1, 2, "1", "2") for x in (1, -1)]
        self.sag("Das klappt an jeder Stelle: immer eins nach rechts und zwei nach oben.", *[[GrowArrow(q[0]), GrowArrow(q[1])] for q in s], unter="Das klappt an jeder Stelle: immer 1 nach rechts und 2 nach oben.")
        h = gl("y = mx + c", 64); h.shift(g[1].get_center() - h[1].get_center() + DOWN * 3.9); m_, c_ = male(links(text("$m$ ist die Steigung.", 34), .9, 1.1), ("Steigung", M_)), male(links(text("$c$ ist der $y$-Achsenabschnitt.", 34), .9, .2), ("y−Achsenabschnitt", C_))
        self.sag("Allgemein schreiben wir y gleich m x plus c. m ist die Steigung, c ist der y-Achsenabschnitt.", [flug(g[i], h[i], 0) for i in range(6)], [FadeOut(tm), FadeIn(m_), hebe(h[2], scale_factor=1.5)], [FadeOut(tc), FadeIn(c_), hebe(h[5], scale_factor=1.5)], unter="Allgemein schreiben wir y = mx + c. m ist die Steigung, c ist der y-Achsenabschnitt."); self.leere()
        # m und c verändern
        n = Netz((-4, 4), (-3, 5), .75, ort=(-3.3, 0)); k = n.gerade(1, 1); d = n.punkt(0, 1, C_, .14); L = [gl(t, 60) for t in ("y = x + 1", "y = 3x + 1", "y = 0x + 1", "y = −2x + 1")]
        for q in L: q.shift([2.3, 2.5, 0] - q[1].get_center())
        w = links(text("$m$ dreht die Gerade.", 34, DUNKEL, True), 1.2, 1.2); self.sag("Was passiert, wenn wir nur die Steigung ändern? Der Punkt auf der y-Achse bleibt fest.", [FadeIn(n), Create(k)], Write(L[0]), FadeIn(d, scale=2))
        def neu(i, m): return [Transform(k, n.gerade(m, 1)), FadeOut(L[i - 1]), *wird(L[i - 1], L[i])]
        self.sag("Ist m größer, wird die Gerade steiler.", neu(1, 3)); self.sag("Ist m null, verläuft sie waagerecht.", neu(2, 0)); self.sag("Und ist m negativ, fällt sie von links nach rechts.", neu(3, -2), FadeIn(w))
        M = [gl(t, 60) for t in ("y = −2x + 4", "y = −2x − 1")]
        for q in M: q.shift([2.3, 2.5, 0] - q[1].get_center())
        v = links(text("$c$ verschiebt die Gerade.", 34, DUNKEL, True), 1.2, .3); self.sag("Ändern wir nur c, rutscht die Gerade nach oben oder nach unten. Die Steigung bleibt gleich.", [Transform(k, n.gerade(-2, 4)), Transform(d, n.punkt(0, 4, C_, .14)), FadeOut(L[3]), *wird(L[3], M[0])], [Transform(k, n.gerade(-2, -1)), Transform(d, n.punkt(0, -1, C_, .14)), FadeOut(M[0]), *wird(M[0], M[1])], FadeIn(v)); self.leere()
        # Zeichnen mit Bruch
        n = Netz((-2, 5), (-2, 5), .8, ort=(-3.3, 0)); g = formel(r"y=-\frac{2}{3}x+2", 60, zeichen="y=−2/3x+2").move_to([3.4, 2.3, 0]); T = [links(text(t, 34), .6, .9 - i * .8) for i, t in enumerate(("Start bei $c = 2$", "Nenner: 3 nach rechts", "Zähler mit Minus: 2 nach unten", "Gerade durch beide Punkte"))]; male(T[1], ("Nenner", X_), ("3", X_)); male(T[2], ("ZählermitMinus", M_), ("2", M_))
        self.sag("So zeichnest du eine Gerade ohne Wertetabelle. Hier ist die Steigung ein Bruch: minus zwei Drittel.", FadeIn(n), Write(g), hebe(VGroup(*g[2:6])), unter="So zeichnest du eine Gerade ohne Wertetabelle. Hier ist die Steigung ein Bruch: −2/3.")
        p = n.punkt(0, 2, C_, .14); a, b, ta, tb = self.schritt(n, 0, 2, 3, -2, "3", "2"); q = n.punkt(3, 0, r=.14); k = n.gerade(-2 / 3, 2)
        self.sag("Starte beim y-Achsenabschnitt, also bei zwei.", [*schick([g[8]], p), FadeIn(T[0])], unter="Starte beim y-Achsenabschnitt, also bei 2.")
        self.sag("Der Nenner sagt dir: drei nach rechts.", [GrowArrow(a), FadeIn(ta[0]), flug(g[5], ta[1][0]), FadeIn(T[1])], unter="Der Nenner sagt dir: 3 nach rechts.")
        self.sag("Der Zähler ist zwei, und davor steht ein Minus. Also zwei nach unten.", hebe(g[2], scale_factor=1.6), [GrowArrow(b), FadeIn(tb[0]), flug(g[3], tb[1][0]), FadeIn(T[2])], unter="Der Zähler ist 2, und davor steht ein Minus. Also 2 nach unten.")
        self.sag("Jetzt verbindest du beide Punkte zu einer Geraden. Fertig.", FadeIn(q, scale=2), [Create(k), FadeIn(T[3])]); self.leere()
        # Selbst ablesen
        n = Netz((-3, 5), (-3, 4), .8, ort=(-3, .1)); k = n.gerade(.5, -1); t = text("Im Heft: Lies die Gleichung ab.", 32, GRAU).move_to([4, 2.1, 0])
        self.sag("Jetzt du: Lies die Gleichung dieser Geraden ab. Suche zuerst c und dann ein Steigungsdreieck. Halte das Video dafür an.", [FadeIn(n), Create(k)], FadeIn(t)); self.denkpause()
        r = formel(r"y=\frac{1}{2}x-1", 64, zeichen="y=1/2x−1").move_to([4, 1, 0]); d = n.punkt(0, -1, C_, .14); a, b, ta, tb = self.schritt(n, 0, -1, 2, 1, "2", "1")
        self.sag("Die Gerade schneidet die y-Achse bei minus eins. Also ist c gleich minus eins.", FadeIn(d, scale=2), [FadeIn(VGroup(*r[:2])), *schick([n.zy[-1]], VGroup(*r[6:]))], unter="Die Gerade schneidet die y-Achse bei −1. Also c = −1.")
        self.sag("Dann gehen wir zwei nach rechts und eins nach oben. Die Steigung ist eins geteilt durch zwei, also ein Halb.", [GrowArrow(a), FadeIn(ta)], [GrowArrow(b), FadeIn(tb)], [flug(tb[1][0], r[2]), FadeIn(r[3]), flug(ta[1][0], r[4]), FadeIn(r[5])], unter="Dann gehen wir 2 nach rechts und 1 nach oben. Die Steigung ist 1 : 2, also 1/2.")
        self.leere(); k, m = self.merke("Geradengleichung $y = mx + c$", "$c$: Hier schneidet die Gerade die $y$-Achse.", "$m$: 1 nach rechts, dann $m$ nach oben.", "Ist $m$ negativ, geht es nach unten."); male(m[1], ("1", X_))
        self.sag("Merke: Bei c schneidet die Gerade die y-Achse.", FadeIn(k), FadeIn(m[0])); self.sag("Die Steigung m sagt, wie weit es nach oben geht, wenn du eins nach rechts gehst. Ist m negativ, geht es nach unten.", FadeIn(m[1]), FadeIn(m[2]), pause=.8)
