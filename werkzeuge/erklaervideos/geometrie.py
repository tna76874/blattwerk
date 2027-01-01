"""Geometrie für die Erklärvideos: Punkte, Winkel, Dreiecke, Zirkel. Ergänzt graphen.py. Seite a und Winkel α blau, b und β violett, c und γ ocker, Hilfslinien petrol."""
from graphen import *
def pt(x, y): return np.array([x, y, 0.0])
def polar(M, r, grad): return M + r * np.array([np.cos(grad * DEGREES), np.sin(grad * DEGREES), 0])
def richtung(M, A): return np.degrees(np.arctan2(A[1] - M[1], A[0] - M[0]))
def laenge(A, B): return float(np.linalg.norm(B - A))
def einheit(v): return v / np.linalg.norm(v)
def lot(A, P, Q): return P + (Q - P) * np.dot(A - P, Q - P) / np.dot(Q - P, Q - P)      # Fußpunkt von A auf PQ
def schnitt(P, Q, R, S): return line_intersection([P, Q], [R, S])
def kreise(M, r, N, s):
    """Schnittpunkte zweier Kreise: erst links, dann rechts von M nach N gesehen"""
    d = laenge(M, N); u = einheit(N - M); a = (r * r - s * s + d * d) / (2 * d); h = (r * r - a * a) ** .5; n = np.array([-u[1], u[0], 0]); return M + a * u + h * n, M + a * u - h * n
def punkt(P, name=None, d=UP, farbe=DUNKEL, r=.09, g=34, buff=.14):
    k = Dot(P, r, color=farbe).set_z_index(3); return VGroup(k, text(name, g, farbe).next_to(k, d, buff=buff)) if name else VGroup(k)
def strecke(A, B, farbe=DUNKEL, w=5, strich=False, ueber=0): u = einheit(B - A) * ueber; return DashedLine(A - u, B + u, color=farbe, stroke_width=w, dash_length=.18, dashed_ratio=.6) if strich else Line(A - u, B + u, color=farbe, stroke_width=w)
def zirkel(M, r, von, bis, farbe=ZWEI, w=4):
    """Zirkel sticht in M ein und zeichnet den Bogen von … bis … (Grad). Gibt (Bogen, Animationen) zurück."""
    b = Arc(r, von * DEGREES, (bis - von) * DEGREES, arc_center=M, color=farbe, stroke_width=w); z = VGroup(*[Line(M, M + UP, color=DUNKEL, stroke_width=s) for s in (6, 6)], Line(M, M + UP, color=GELB, stroke_width=9), Dot(M, .1, color=DUNKEL), Line(M, M + UP, color=DUNKEL, stroke_width=9)).set_z_index(6); L = max(1.3, r * .75)
    def stelle(m, t):
        q = polar(M, r, von + (bis - von) * t); k = (M + q) / 2 + UP * L; m[0].put_start_and_end_on(M, k); m[1].put_start_and_end_on(q, k); m[2].put_start_and_end_on(q, q + (k - q) * .25); m[3].move_to(k); m[4].put_start_and_end_on(k, k + UP * .3)
    stelle(z, 0); return b, [Create(b, rate_func=smooth), UpdateFromAlphaFunc(z, lambda m, t: stelle(m, smooth(t)), rate_func=linear, remover=True)]


class Winkel(VGroup):
    """Winkel ASB mit Scheitel S (der kleinere der beiden). name steht im Feld, weit: Abstand des Namens von S in Vielfachen von r. recht=True: Viertelbogen mit Punkt."""
    def __init__(self, S, A, B, farbe=X_, name=None, r=.9, weit=.62, g=30, recht=False):
        super().__init__(); a, b = richtung(S, A), richtung(S, B); d = (b - a + 180) % 360 - 180; self.grad = abs(d); k = dict(start_angle=a * DEGREES, angle=d * DEGREES, arc_center=S)
        self.feld = Sector(radius=r, fill_color=farbe, fill_opacity=.2, stroke_width=0, **k); self.bogen = Arc(radius=r, color=farbe, stroke_width=5, **k); self.add(self.feld, self.bogen); m = a + d / 2; self.name = None
        if recht: self.add(Dot(polar(S, r * .55, m), .055, color=farbe))
        if name: self.name = text(name, g, farbe).move_to(polar(S, r * weit, m)).set_z_index(3); self.add(self.name)


class Dreieck(VGroup):
    """Dreieck mit Namen außen. .a .b .c Seiten, .sa .sb .sc ihre Namen, .A .B .C Namen der Ecken, .e Ecken als Punkte"""
    def __init__(self, A, B, C, ecken=("$A$", "$B$", "$C$"), seiten=("$a$", "$b$", "$c$"), farben=(X_, Y_, C_), g=32, w=6):
        super().__init__(); self.e = (A, B, C); s = (A + B + C) / 3; self.feld = Polygon(A, B, C, stroke_width=0, fill_color=WHITE, fill_opacity=.75); self.add(self.feld); farben = farben or (DUNKEL,) * 3
        for n, P, Q, t, f in (("a", B, C, seiten and seiten[0], farben[0]), ("b", C, A, seiten and seiten[1], farben[1]), ("c", A, B, seiten and seiten[2], farben[2])):
            l = Line(P, Q, color=f, stroke_width=w); setattr(self, n, l); self.add(l); setattr(self, "s" + n, None)
            if t: m = (P + Q) / 2; v = einheit(Q - P); o = np.array([-v[1], v[0], 0]); o = o if np.dot(o, m - s) > 0 else -o; k = text(t, g, f); k.move_to(m + o * (.16 + abs(o[0]) * k.width / 2 + abs(o[1]) * k.height / 2)); setattr(self, "s" + n, k); self.add(k)
        for n, P, t in zip("ABC", self.e, ecken or (None,) * 3):
            setattr(self, n, None)
            if t: k = text(t, g + 2); k.move_to(P + einheit(P - s) * .36); setattr(self, n, k); self.add(k)
    def winkel(self, i, name=None, farbe=None, **k): S, P, Q = self.e[i], self.e[i - 2], self.e[i - 1]; return Winkel(S, P, Q, farbe or (X_, Y_, C_)[i], name, **k)


def ellipse(M, r, von=0, bis=360, farbe=DUNKEL, strich=False, q=.28, w=5):
    """Kreis im Schrägbild, von und bis in Grad. Unten (180 bis 360) ist vorn."""
    m = VMobject(color=farbe, stroke_width=w).set_points_smoothly([M + np.array([r * np.cos(a), q * r * np.sin(a), 0]) for a in np.linspace(von * DEGREES, bis * DEGREES, 40)]); return DashedVMobject(m, num_dashes=max(8, int(r * 9)), dashed_ratio=.55) if strich else m
def rumpf(M, r, R, h, farbe, deckung=1, q=.28):
    """Gefüllter Körper ohne Rand: unten Radius r, oben R. Für Zylinder, Kegel und das Wasser darin."""
    P = [M + np.array([r * np.cos(a), q * r * np.sin(a), 0]) for a in np.linspace(PI, TAU, 30)] + [M + np.array([R * np.cos(a), h + q * R * np.sin(a), 0]) for a in np.linspace(0, PI, 30)]; return Polygon(*P, stroke_width=0, fill_color=farbe, fill_opacity=deckung)
class Zylinder(VGroup):
    """M: Mitte der Grundfläche"""
    def __init__(self, M, r, h, farbe="#dbe8fc"):
        super().__init__(); o = M + UP * h; self.M, self.r, self.h = M, r, h; self.feld = rumpf(M, r, r, h, farbe, .7); self.deckel = ellipse(o, r); self.boden = VGroup(ellipse(M, r, 0, 180, strich=True, w=3), ellipse(M, r, 180, 360)); self.add(self.feld, self.boden, self.deckel, *[Line(M + d * r, o + d * r, color=DUNKEL, stroke_width=5) for d in (LEFT, RIGHT)])
class Kegel(VGroup):
    """Spitze oben, kopf=True: Spitze unten wie ein Trichter. M: Mitte der Kreisfläche"""
    def __init__(self, M, r, h, farbe="#dbe8fc", kopf=False):
        super().__init__(); s = M + (DOWN if kopf else UP) * h; self.M, self.s = M, s; self.feld = (rumpf(s, 0, r, h, farbe, .7) if kopf else rumpf(M, r, 0, h, farbe, .7)); self.add(self.feld, *([ellipse(M, r)] if kopf else [ellipse(M, r, 0, 180, strich=True, w=3), ellipse(M, r, 180, 360)]), *[Line(M + d * r, s, color=DUNKEL, stroke_width=5) for d in (LEFT, RIGHT)])
class Kugel(VGroup):
    def __init__(self, M, r, farbe="#dbe8fc"): super().__init__(); self.M = M; self.add(Circle(r, color=DUNKEL, stroke_width=5, fill_color=farbe, fill_opacity=.7).move_to(M), ellipse(M, r, 0, 180, strich=True, w=3), ellipse(M, r, 180, 360, w=3))
