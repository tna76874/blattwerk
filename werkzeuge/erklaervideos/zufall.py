"""Zufall für die Erklärvideos: Baumdiagramm, Würfel, Kugeln, Säulen. Ergänzt geometrie.py."""
from geometrie import *


class Baum(VGroup):
    """Baumdiagramm von links nach rechts. aeste: [(Wahrscheinlichkeit, Name, Farbe, [Kinder wie aeste]), …]. k["rb"] = (Ast, Wahrscheinlichkeit, Knoten) zum Weg r, dann b. ort: Wurzel, dy: Abstand der Enden."""
    def __init__(self, aeste, ort=(-6, 0), dx=2.4, dy=1.1, g=34, r=.3):
        super().__init__(); self.k = {}; self.ende = {}; blatt = lambda a: sum(blatt(q[3]) for q in a) if a else 1; n = blatt(aeste); W = pt(*ort); self.wurzel = Dot(W, .08, color=DUNKEL); self.add(self.wurzel); self.mitte = r
        def baue(P, a, oben, weg, start):
            for p, name, f, kinder in a:
                m = blatt(kinder) if kinder else 1; Q = pt(P[0] + dx, oben - (m - 1) * dy / 2); oben -= m * dy; u = einheit(Q - P); l = Line(P + u * start, Q - u * r, color=DUNKEL, stroke_width=4); o = np.array([-u[1], u[0], 0]) * (1 if Q[1] >= P[1] - 1e-6 else -1)
                t = text(p, g - 4); t.move_to((P + Q) / 2 + o * (.12 + abs(o[0]) * t.width / 2 + abs(o[1]) * t.height / 2)); kn = VGroup(Circle(r, color=f, stroke_width=5, fill_color=WHITE, fill_opacity=1), text(name, g, f)).move_to(Q); self.k[weg + name.strip("$")] = (l, t, kn); self.add(l, t, kn); self.ende[weg + name.strip("$")] = Q
                baue(Q, kinder, Q[1] + (m - 1) * dy / 2, weg + name.strip("$"), r)
        baue(W, aeste, W[1] + (n - 1) * dy / 2, "", .08)
    def stufe(self, i): return [FadeIn(VGroup(*v)) for w, v in self.k.items() if len(w) == i]      # alle Äste der i-ten Stufe, Namen müssen einen Buchstaben lang sein
    def pfad(self, w): return VGroup(*[q for i in range(len(w)) for q in self.k[w[:i + 1]]])
    def spur(self, w, farbe=GELB): return VGroup(*[self.k[w[:i + 1]][0].copy().set_stroke(farbe, 16, .8).set_z_index(-1) for i in range(len(w))])      # Pfad unterlegen
    def neben(self, w, t, g=34, x=.55): return links(text(t, g), self.ende[w][0] + x, self.ende[w][1])


def wuerfel(n, P, a=.8, farbe=WHITE):
    """Würfelseite mit n Augen"""
    o = {1: [(0, 0)], 2: [(-1, 1), (1, -1)], 3: [(-1, 1), (0, 0), (1, -1)], 4: [(-1, 1), (1, 1), (-1, -1), (1, -1)], 5: [(-1, 1), (1, 1), (0, 0), (-1, -1), (1, -1)], 6: [(-1, 1), (1, 1), (-1, 0), (1, 0), (-1, -1), (1, -1)]}[n]
    return VGroup(RoundedRectangle(width=a, height=a, corner_radius=a * .16, color=DUNKEL, stroke_width=4, fill_color=farbe, fill_opacity=1), *[Dot([x * a * .26, y * a * .26, 0], a * .085, color=DUNKEL) for x, y in o]).move_to(P)
def kugel(name, P, farbe, r=.3, g=30): return VGroup(Circle(r, color=DUNKEL, stroke_width=3, fill_color=farbe, fill_opacity=1), text(name, g)).move_to(P)
def rad(felder, M, r=1.5, g=34):
    """Glücksrad: [(Name, Farbe), …], gleich große Felder"""
    w = TAU / len(felder); return VGroup(*[VGroup(Sector(radius=r, start_angle=PI / 2 - (i + 1) * w, angle=w, arc_center=M, fill_color=f, fill_opacity=1, stroke_color=DUNKEL, stroke_width=4), text(n, g).move_to(M + r * .66 * np.array([np.cos(PI / 2 - (i + .5) * w), np.sin(PI / 2 - (i + .5) * w), 0]))) for i, (n, f) in enumerate(felder)])


class Saeulen(VGroup):
    """Säulen ab der Stelle x0, jede 1 breit. hoch: Länge der Einheit 1 auf der y-Achse, e: Breite einer Säule. s[k] ist die Säule zu k."""
    def __init__(self, werte, ort=(-6, -2), e=.5, hoch=10, x0=0, jede=1, marken=(), farbe=LILAHELL, name="$k$", g=24):
        super().__init__(); o = self.o = pt(*ort); self.e, self.hoch, self.x0 = e, hoch, x0; self.s = {}; n = len(werte); pf = dict(color=DUNKEL, stroke_width=4, buff=0, tip_length=.18, max_stroke_width_to_length_ratio=99, max_tip_length_to_length_ratio=1); H = max([*werte, *marken]) * hoch
        for m in marken: y = o + UP * m * hoch; self.add(Line(y, y + RIGHT * n * e, color=NETZ, stroke_width=2), text(f"{m:.2f}".replace(".", ",").rstrip("0").rstrip(","), g, Y_).next_to(y, LEFT, buff=.12))
        for i, w in enumerate(werte):
            if w * hoch > .01: self.s[x0 + i] = Rectangle(width=e, height=w * hoch, color=DUNKEL, stroke_width=min(3, e * 6), fill_color=farbe, fill_opacity=1).move_to(o + RIGHT * (i + .5) * e, aligned_edge=DOWN).align_to(o, DOWN); self.add(self.s[x0 + i])
            if (x0 + i) % jede == 0: self.add(text(str(x0 + i), g, X_).next_to(o + RIGHT * (i + .5) * e, DOWN, buff=.14))
        self.add(Arrow(o, o + RIGHT * (n * e + .4), **pf), Arrow(o, o + UP * (H + .4), **pf), text(name, g + 4, X_).next_to(o + RIGHT * (n * e + .4), DOWN, buff=.14))
    def oben(self, k): return self.o + np.array([(k - self.x0 + .5) * self.e, self.s[k].height if k in self.s else 0, 0])
    def faerbe(self, ks, farbe): return [self.s[k].animate.set_fill(farbe, 1) for k in ks if k in self.s]
