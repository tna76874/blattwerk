"""M7-3.1 Was ist eine Funktion?"""
from graphen import *


class M7_3_1(Erklaervideo):
    nummer, titel = "M7-3.1", "Was ist eine Funktion?"
    kurz, code = "Genau ein y-Wert zu jedem x-Wert, im Bild und in der Rechnung", "X4TTT"

    def inhalt(self):
        T = [(0, 3), (4, 2), (8, 4), (12, 8), (16, 10), (20, 6), (24, 3)]; hoehe = lambda u: float(np.interp(u, *zip(*T)))
        n = Netz((0, 24), (0, 12), .3, .45, (-2.3, -.1), (4, 2), ("Uhrzeit in h", "Temperatur in °C")); k = n.zug(*T)
        self.sag("Diese Linie zeigt, wie warm es an einem Tag war. Unten steht die Uhrzeit, links die Temperatur.", [FadeIn(n), Create(k)], hebe(VGroup(*n.zx.values()), scale_factor=1.15), hebe(VGroup(*n.zy.values()), scale_factor=1.15))
        h, v = n.pfeil((12, 0), (12, 8), X_), n.pfeil((12, 8), (0, 8), Y_); a = male(links(text("12 Uhr $→$ 8 °C", 38), 2.9, 2.2), ("12Uhr", X_), ("8°C", Y_))
        self.sag("Wie warm war es um zwölf Uhr? Geh von der Zwölf nach oben bis zur Linie und dann nach links. Es waren acht Grad.", flug(VGroup(*n.zx[12]), teil(a, "12")), GrowArrow(h), GrowArrow(v), [flug(n.zy[8], teil(a, "8")), FadeIn(ohne(a, *teil(a, "12"), *teil(a, "8")))], unter="Wie warm war es um 12 Uhr? Geh von der 12 nach oben bis zur Linie und dann nach links. Es waren 8 °C.")
        self.play(FadeOut(h), FadeOut(v), run_time=.3); u = ValueTracker(0)
        s = always_redraw(lambda: VGroup(DashedLine(n.p(u.get_value(), 0), n.p(u.get_value(), 12), color=X_, stroke_width=5), Dot(n.p(u.get_value(), hoehe(u.get_value())), .13, color=Y_)))
        self.add(s); self.sag("Zu jeder Uhrzeit gibt es genau eine Temperatur. Egal, wo wir nachsehen: Die senkrechte Linie trifft den Graphen nur einmal.", *[fahre(u, x, x + 6) for x in (0, 6, 12, 18)]); self.remove(s)
        q = DashedLine(n.p(0, 6), n.p(24, 6), color=Y_, stroke_width=5); p1, p2 = n.punkt(10, 6, X_), n.punkt(20, 6, X_); r1, r2 = n.pfeil((10, 6), (10, 0), X_), n.pfeil((20, 6), (20, 0), X_); b, c = (male(links(text(f"6 °C $→$ {h} Uhr", 38), 2.9, y), ("6°C", Y_), (f"{h}Uhr", X_)) for h, y in ((10, .5), (20, -.2)))
        self.sag("Und umgekehrt? Sechs Grad waren es um zehn Uhr und noch einmal um zwanzig Uhr.", [Create(q), *[flug(n.zy[6], teil(z, "6")) for z in (b, c)]], [FadeIn(p1), GrowArrow(r1), FadeIn(ohne(b, *teil(b, "6")))], [FadeIn(p2), GrowArrow(r2), FadeIn(ohne(c, *teil(c, "6")))], unter="Und umgekehrt? 6 °C waren es um 10 Uhr und noch einmal um 20 Uhr.")
        j = links(text("Funktion  ✓", 30, GRUEN, True), 2.9, 1.5); e = links(text("keine Funktion  ✗", 30, ROT, True), 2.9, -.9)
        self.sag("Die Zuordnung von der Uhrzeit zur Temperatur nennen wir Funktion. Andersherum ist es keine Funktion, denn zu sechs Grad gehören zwei Uhrzeiten.", FadeIn(j, shift=LEFT * .3), FadeIn(e, shift=LEFT * .3), unter="Die Zuordnung Uhrzeit → Temperatur nennen wir Funktion. Andersherum ist es keine Funktion, denn zu 6 °C gehören zwei Uhrzeiten."); self.leere()
        # Linealtest
        A, B = Netz((-3, 3), (-3, 3), .68, ort=(-3.5, .2), zahlen=False), Netz((-3, 3), (-3, 3), .68, ort=(2.8, .2), zahlen=False); ka = A.kurve(lambda t: t * t - 2, -2.2, 2.2); kb = Circle(2 * .68, color=DUNKEL, stroke_width=7).move_to(B.p(0, 0))
        self.sag("Ob ein Bild zu einer Funktion gehört, kannst du mit dem Lineal prüfen. Halte es senkrecht und schiebe es von links nach rechts.", [FadeIn(A), FadeIn(B)], [Create(ka), Create(kb)])
        u = ValueTracker(-2.15); la = always_redraw(lambda: VGroup(Line(A.p(u.get_value(), -3), A.p(u.get_value(), 3), color=X_, stroke_width=6), Dot(A.p(u.get_value(), u.get_value() ** 2 - 2), .13, color=Y_))); ja = text("Funktion  ✓", 36, GRUEN, True).next_to(A, DOWN, buff=.3)
        self.add(la); self.sag("Links trifft das Lineal den Graphen nie öfter als einmal. Das ist eine Funktion.", fahre(u, -2.15, 0), fahre(u, 0, 1.6), FadeIn(ja)); la.clear_updaters()
        w = ValueTracker(-1.9); y = lambda: np.sqrt(max(4 - w.get_value() ** 2, 0)); lb = always_redraw(lambda: VGroup(Line(B.p(w.get_value(), -3), B.p(w.get_value(), 3), color=X_, stroke_width=6), *[Dot(B.p(w.get_value(), z * y()), .13, color=Y_) for z in (1, -1)])); nein = text("keine Funktion  ✗", 36, ROT, True).next_to(B, DOWN, buff=.3)
        self.add(lb); self.sag("Beim Kreis trifft das Lineal zweimal. Zu einem x gehören dann zwei y-Werte, also ist das keine Funktion.", fahre(w, -1.9, .8), [hebe(lb[1], scale_factor=2), hebe(lb[2], scale_factor=2)], FadeIn(nein)); lb.clear_updaters(); self.leere()
        # Gleichung, Tabelle, Graph
        n = Netz((-3, 4), (-2, 6), .72, ort=(3, 0)); g = gl("y = 2x + 1", 60).move_to([-4, 3, 0]); R = [(1, "2 · 1 + 1 = 3"), (-1, "2 · (−1) + 1 = −1"), (0, "2 · 0 + 1 = 1"), (2, "2 · 2 + 1 = 5")]
        self.sag("Viele Funktionen kann man als Gleichung schreiben. Hier: y gleich zwei x plus eins.", FadeIn(n), Write(g), unter="Viele Funktionen kann man als Gleichung schreiben. Hier: y = 2x + 1.")
        z = []
        for i, (x, t) in enumerate(R): a, b = gl(f"x = {x}".replace("-", "−"), 38), gl(t, 38); links(a, -6.6, 1.9 - i * .8); links(b, -4.5, 1.9 - i * .8); z.append((a, b))
        ziffer = lambda b, s: VGroup(*b[b.t.index(s, 1):b.t.index(s, 1) + len(s)]); d = [n.punkt(x, 2 * x + 1, r=.13) for x, _ in R]; L = unterlegt(text("$(1|3)$", 32)).next_to(d[0], RIGHT, buff=.15)
        self.sag("Wir setzen für x eine Zahl ein, zum Beispiel eins. Zwei mal eins plus eins ist drei.", FadeIn(z[0][0]), [*[flug(g[i], z[0][1][j]) for i, j in ((2, 0), (4, 3), (5, 4))], FadeIn(z[0][1][1]), flug(z[0][0][2], z[0][1][2])], FadeIn(VGroup(*z[0][1][5:])), unter="Wir setzen für x eine Zahl ein, zum Beispiel 1. 2 · 1 + 1 = 3.")
        p = [n.pfeil((0, 0), (1, 0), X_), n.pfeil((1, 0), (1, 3), Y_)]
        self.sag("Das gibt den Punkt eins, drei. Also eins nach rechts und drei nach oben.", [FadeIn(L[0]), *[FadeIn(teil(L[1], c)) for c in "(|)"], flug(z[0][0][2], teil(L[1], "1")[0]), flug(z[0][1][6], teil(L[1], "3")[0])], GrowArrow(p[0]), [GrowArrow(p[1]), FadeIn(d[0], scale=2)], unter="Das gibt den Punkt (1|3). Also 1 nach rechts und 3 nach oben.")
        self.sag("Genauso machen wir es mit minus eins, null und zwei.", weg(*p), *[[FadeIn(z[i][0]), FadeIn(z[i][1]), *schick([z[i][1][-1]], d[i])] for i in (1, 2, 3)], unter="Genauso machen wir es mit −1, 0 und 2.")
        k = n.gerade(2, 1); self.sag("Alle Punkte liegen auf einer Geraden. Das ist der Graph der Funktion.", Create(k), FadeOut(L)); self.play(*weg(*[m for q in z for m in q]), run_time=.4); self.remove(L)
        # Punktprobe
        t = links(text("Liegt $P(3|7)$ auf dem Graphen?", 29, DUNKEL, True), -6.7, 1.7); r = links(gl("2 · 3 + 1 = 7", 50), -6.3, .6); ok = text("✓", 60, GRUEN, True).next_to(r, RIGHT, buff=.5)
        self.sag("Liegt auch der Punkt drei, sieben auf dem Graphen? So weit reicht unser Bild nicht. Also rechnen wir.", FadeIn(t), unter="Liegt auch der Punkt P(3|7) auf dem Graphen? So weit reicht unser Bild nicht. Also rechnen wir.")
        self.sag("Wir setzen drei für x ein. Zwei mal drei plus eins ist sieben. Das passt zum y-Wert, also liegt der Punkt auf dem Graphen.", [flug(g[2], r[0]), FadeIn(r[1]), flug(teil(t, "3")[0], r[2]), flug(g[4], r[3]), flug(g[5], r[4])], FadeIn(VGroup(*r[5:])), [hebe(teil(t, "7"), scale_factor=1.5), FadeIn(ok, scale=1.6)], unter="Wir setzen 3 für x ein. 2 · 3 + 1 = 7. Das passt zum y-Wert, also liegt der Punkt auf dem Graphen.")
        t2 = links(text("Im Heft: Liegt $Q(4|8)$ darauf?", 29, DUNKEL, True), -6.7, -.7); r2 = (links(text("$2 · 4 + 1 = 9$,  aber  $9 ≠ 8$", 36), -6.3, -1.7)); faerbe([r2[-4], r2[-1]], Y_); no = text("✗", 54, ROT, True).next_to(r2, RIGHT, buff=.4)
        self.sag("Jetzt du: Liegt der Punkt vier, acht auf dem Graphen? Halte das Video an und rechne.", FadeIn(t2), unter="Jetzt du: Liegt der Punkt Q(4|8) auf dem Graphen? Halte das Video an und rechne."); self.denkpause()
        self.sag("Zwei mal vier plus eins ist neun und nicht acht. Der Punkt liegt nicht auf dem Graphen.", [flug(teil(t2, "4")[0], r2[2]), FadeIn(ohne(r2, r2[2]))], FadeIn(no, scale=1.6), unter="2 · 4 + 1 = 9 und nicht 8. Der Punkt liegt nicht auf dem Graphen."); self.leere()
        k, m = self.merke("Funktion", "Zu jedem $x$-Wert gehört genau ein $y$-Wert.", "Im Bild: Ein senkrechtes Lineal trifft höchstens einmal.", "Punktprobe: $x$ einsetzen und mit $y$ vergleichen.")
        self.sag("Merke: Bei einer Funktion gehört zu jedem x-Wert genau ein y-Wert.", FadeIn(k), FadeIn(m[0])); self.sag("Im Bild prüfst du das mit dem senkrechten Lineal. Und ob ein Punkt auf dem Graphen liegt, zeigt die Punktprobe.", FadeIn(m[1]), FadeIn(m[2]), pause=.8)
