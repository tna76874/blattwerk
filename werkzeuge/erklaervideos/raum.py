"""Vektoren für die Erklärvideos: Spalten, Zeilen mit Spalten darin, Koordinatensystem im Raum. Ergänzt geometrie.py."""
from geometrie import *


def spalte(*w, farbe=DUNKEL, g=36):
    """Spaltenvektor. farbe: eine für alle oder eine je Zeile"""
    f = list(farbe) if isinstance(farbe, (list, tuple)) else [farbe] * len(w); d = g / 36 * .5; z = VGroup(*[text(f"${v}$", g, c).move_to([0, ((len(w) - 1) / 2 - i) * d, 0]) for i, (v, c) in enumerate(zip(w, f))]); b, h = z.width / 2 + .1, len(w) * d / 2 + .04
    k = [ArcBetweenPoints(np.array([s * b, h, 0]), np.array([s * b, -h, 0]), angle=s * -.75, color=DUNKEL, stroke_width=3.5) for s in (-1, 1)]; m = VGroup(k[0], z, k[1]); m.zahlen = z; return m
def reihe(x, y, *t, g=36, b=.2):
    """Texte und Spalten nebeneinander, links bei x, alle auf der Höhe des Gleichheitszeichens. t: Text, (Text, Farbe) oder fertiges Bild. Zurück: VGroup mit einem Teil je Angabe"""
    r = VGroup()
    for q in t:
        if isinstance(q, (str, tuple)):
            s, f = q if isinstance(q, tuple) else (q, DUNKEL); m = text(s + " $=$", g, f); e = m[-1]; m.shift(UP * (y - e.get_center()[1])); m.remove(e)
        else: m = q; m.shift(UP * (y - m.get_center()[1]))
        m.shift(RIGHT * (x - m.get_left()[0])); x = m.get_right()[0] + b; r.add(m)
    return r
def vek(n, farbe=DUNKEL, g=36): return text("$\\vec{%s}$" % n, g, farbe)


class Raum(VGroup):
    """Koordinatensystem im Schrägbild: x₁ nach vorn, x₂ nach rechts, x₃ nach oben. n: Längen der Achsen, ort: Ursprung, e: Länge einer Einheit"""
    def __init__(self, n=(4, 5, 4), ort=(-4.6, -1), e=.8, zahlen=True, g=24, minus=(0, 0, 0)):
        super().__init__(); self.o = pt(*ort); self.e = e; P = self.p; E = np.eye(3); pf = dict(color=DUNKEL, stroke_width=4, buff=0, tip_length=.18, max_stroke_width_to_length_ratio=99, max_tip_length_to_length_ratio=1); d = (UL * .8, DOWN, LEFT)
        for i in range(3):
            self.add(Arrow(P(*(-E[i] * minus[i])), P(*(E[i] * (n[i] + .55))), **pf), text(f"$x_{i + 1}$", g + 6, (X_, Y_, C_)[i]).next_to(P(*(E[i] * (n[i] + .55))), (DOWN, RIGHT, UP)[i], buff=.1)); q = (UP * .07, UP * .07, RIGHT * .07)[i]
            for k in range(-minus[i], n[i] + 1):
                if k: self.add(Line(P(*(E[i] * k)) - q, P(*(E[i] * k)) + q, color=DUNKEL, stroke_width=3))
                if k and zahlen: self.add(text(str(k) if k > 0 else f"$-{-k}$", g).next_to(P(*(E[i] * k)), d[i], buff=.1))
    def p(self, a, b, c): return self.o + self.e * np.array([b - a * .5, c - a * .5, 0])
    def pfeil(self, A, B, farbe=M_, breite=6): return Arrow(self.p(*A), self.p(*B), buff=0, color=farbe, stroke_width=breite, tip_length=.22, max_stroke_width_to_length_ratio=99, max_tip_length_to_length_ratio=.6)
    def weg(self, P, farbe=(X_, Y_, C_)): a, b, c = P; Q = [(0, 0, 0), (a, 0, 0), (a, b, 0), (a, b, c)]; return [DashedLine(self.p(*Q[i]), self.p(*Q[i + 1]), color=farbe[i], stroke_width=5, dash_length=.14) for i in range(3)]      # Weg vom Ursprung zum Punkt
    def gerade(self, p, u, a, b, farbe=DUNKEL, strich=False):
        q = [self.p(*(np.array(p) + t * np.array(u))) for t in (a, b)]; return DashedLine(*q, color=farbe, stroke_width=6, dash_length=.2, dashed_ratio=.6) if strich else Line(*q, color=farbe, stroke_width=6)
    def punkt(self, P, name=None, d=UR, farbe=DUNKEL, g=30, buff=.14): return punkt(self.p(*P), name, d, farbe, r=.1, g=g, buff=buff) if name else Dot(self.p(*P), .1, color=farbe)
