"""Koordinatensystem, Formeln mit Hochzahlen und Tabellen für die Erklärvideos. Ergänzt rahmen.py."""
from rahmen import *
from rahmen import _fertig
# Exponentialgleichungen und Potenzen, Hochzahl ohne ^ geschrieben
HOCH = [(r"f\(x\)=(\d+)·([\d,]+)x", C_, M_), (r"f\((\d+)\)=(\d+)·(\d,\d\d)(\d+)=(.+)", X_, C_, M_, X_, Y_), (r"(\d+)·([\d,]+)x", C_, M_), (r"(\d+)·(\d+)x=(\d+)", C_, M_, Y_), (r"(\d+)x=(\d+)", M_, Y_), (r"y=(\d+)x", M_),
        (r"x=log(\d+)\((\d+)\)", M_, Y_), (r"log(\d+)\((.+)\)=(−?\d+)", M_, Y_, X_), (r"(\d+)·a(\d)=(\d+)", C_, X_, Y_), (r"a(\d)=\d+", X_), (r"(3)((?:·2)+)=(\d+)", C_, M_, Y_), (r"\((−\d)\)\d=(−?\d+)", X_, Y_), (r"(0,5)\d=([\d,]+)", X_, Y_), (r"(2)[\dn]=(\d+)", X_, Y_)]
OCKERHELL, LILAHELL, ROTHELL = "#f7e6c0", "#dcb8ea", "#f3c1bb"; NETZ = "#c3d1dd"; KLAR = {r"\cdot": "·", r"\approx": "=", r"\log": "log", r"\,": "", r"\;": "", r"\%": "%"}
_x = []
def _ist_x(m):
    """Ist dieses Zeichen ein kursives x? Verglichen wird die Form, einmal normal und einmal als Hochzahl gesetzt."""
    if not _x: _x.extend(latex("$x^{x}$"))
    n = lambda q: (q.points - q.get_center()) / q.height
    return any(len(m.points) == len(v.points) and np.abs(n(m) - n(v)).max() < .03 for v in _x)
def formel(t, g=46, farbe=DUNKEL, zeichen=None):
    """Wie gl(), aber für echtes LaTeX mit Hochzahlen, Brüchen, log. x ist blau. zeichen: Lesefolge, wenn sie sich nicht von selbst ergibt (Bruchstrich = „/“). „≈“ zählt wie „=“."""
    m = _fertig(latex(f"${t}$"), g, farbe); s = t
    for k, v in KLAR.items(): s = s.replace(k, v)
    m.t = zeichen or re.sub(r"[\^_{}\s]", "", s); m.t = m.t if "\\" not in m.t else None
    assert m.t is None or len(m.t) == len(m), (t, m.t, len(m.t), len(m))
    for z in m:
        if _ist_x(z): faerbe([z], X_)
    if str(farbe) == DUNKEL and m.t and len(klar(m.t)) == len(m): rollen(m, klar(m.t), HOCH + MUSTER)
    return m
def zeilen(*m, x=0.0, oben=3.0, abstand=.95):
    """Formeln untereinander, die Gleichheitszeichen stehen bei x."""
    for i, q in enumerate(m): q.shift(np.array([x, oben - i * abstand, 0]) - q[q.t.index("=")].get_center())
    return list(m)
def links(m, x, y): return m.move_to([x, y, 0], aligned_edge=LEFT)
def satz(t, x, y, *m, g=36, z=None, farbe=DUNKEL, fett=False):
    """Text linksbündig bei (x|y), Teile gefärbt wie bei male(). z: Lesefolge, wenn klar() sie nicht kennt, etwa bei Wurzeln („√/x“) oder Hochzahlen in Brüchen"""
    q = links(text(t, g, farbe, fett), x, y); q.t = z or q.t; return male(q, *m) if m else q
def kopf(t, y=3.4, g=38, x=-.3): return text(t, g, DUNKEL, True).move_to([x, y, 0])      # Überschrift eines Abschnitts
def farbig(m, f, *i): faerbe([m[k] for k in i], f); return m      # einzelne Zeichen nach ihrer Stelle färben
def striche(w):
    """Funktionsklammern färben: f violett, erste Ableitung rot wie die Steigung, zweite petrol, dritte ocker"""
    t = klar(w.t); t = t.replace("≠", "≠≠") if len(t) < len(w) else t; assert len(t) == len(w), (t, len(t), len(w)); w.t = t      # „≠“ besteht aus zwei Zeichen
    for m in re.finditer(r"f('*)\(([^()]*)\)", t): farbig(w, (Y_, M_, ZWEI, C_)[len(m[1])], *range(m.start(), m.start(2)), m.end() - 1)
    return w
def unterlegt(m): return VGroup(Rectangle(width=m.width + .16, height=m.height + .12, stroke_width=0, fill_color=GRUND, fill_opacity=.9).move_to(m).set_z_index(1), m.set_z_index(2))      # Schrift auf dem Gitter bleibt lesbar
def fahre(u, a, b): return UpdateFromAlphaFunc(u, lambda m, t: m.set_value(a + (b - a) * t), rate_func=linear)      # u.animate geht je Satz nur einmal: Das zweite Ziel überschreibt das erste
def weg(*m): return [FadeOut(q) for q in m]


class Netz(VGroup):
    """Koordinatensystem. x, y: (von, bis); e, ey: Länge einer Einheit; ort: Mitte; schritt: Abstand der Gitterlinien und Zahlen."""
    def __init__(self, x, y, e=.68, ey=None, ort=(0, 0), schritt=(1, 1), namen=("$x$", "$y$"), zahlen=True, g=26):
        super().__init__(); self.x, self.y, self.e, self.ey = x, y, e, ey or e; self.o = np.array([ort[0] - (x[0] + x[1]) / 2 * e, ort[1] - (y[0] + y[1]) / 2 * self.ey, 0]); P = self.p
        r = lambda v, s: [k * s for k in range(int(np.ceil(v[0] / s)), int(np.floor(v[1] / s)) + 1)]; X, Y = r(x, schritt[0]), r(y, schritt[1])
        self.add(VGroup(*[Line(P(a, y[0]), P(a, y[1]), color=NETZ, stroke_width=2) for a in X], *[Line(P(x[0], b), P(x[1], b), color=NETZ, stroke_width=2) for b in Y]))
        pf = dict(color=DUNKEL, stroke_width=4, buff=0, tip_length=.2, max_stroke_width_to_length_ratio=99, max_tip_length_to_length_ratio=1)
        self.achsen = VGroup(Arrow(P(x[0], 0), P(x[1], 0) + RIGHT * .35, **pf), Arrow(P(0, y[0]), P(0, y[1]) + UP * .35, **pf)); self.add(self.achsen)
        a = text(namen[0], g + 4).next_to(P(x[1], 0) + RIGHT * .3, UP if len(namen[0]) > 3 else DOWN, buff=.14); b = text(namen[1], g + 4).next_to(P(0, y[1]) + UP * .3, RIGHT if len(namen[1]) > 3 else LEFT, buff=.14)
        if len(namen[0]) > 3: a.align_to(P(x[1], 0) + RIGHT * .35, RIGHT).shift(DOWN * (a.get_top()[1] - P(0, 0)[1] + .5))
        faerbe(a, X_); faerbe(b, Y_); self.add(a, b); self.zx, self.zy = {}, {}
        if zahlen:
            for v, d, ziel, q in ((X, DOWN, self.zx, lambda k: P(k, 0)), (Y, LEFT, self.zy, lambda k: P(0, k))):
                for k in v:
                    if k: ziel[k] = formel(str(k).replace(".", "{,}"), g).next_to(q(k), d, buff=.13); faerbe(ziel[k], X_ if d is DOWN else Y_); self.add(ziel[k])
    def p(self, a, b): return self.o + np.array([a * self.e, b * self.ey, 0])
    def kurve(self, f, a, b, farbe=DUNKEL, strich=False, breite=7, n=90):
        """Graph von f zwischen a und b. strich: gestrichelt, damit man zwei Graphen auch ohne Farbe unterscheidet."""
        m = VMobject(color=farbe, stroke_width=breite).set_points_smoothly([self.p(t, f(t)) for t in np.linspace(a, b, n)]); return DashedVMobject(m, num_dashes=max(8, int(m.get_arc_length() / .26)), dashed_ratio=.6) if strich else m
    def zug(self, *pkt, farbe=DUNKEL, breite=7): return VMobject(color=farbe, stroke_width=breite).set_points_as_corners([self.p(*q) for q in pkt])
    def gerade(self, m, c, farbe=DUNKEL, strich=False):
        """y = mx + c, am Rand des Gitters abgeschnitten"""
        a, b = self.x
        if m: u, v = sorted(((self.y[0] - c) / m, (self.y[1] - c) / m)); a, b = max(a, u), min(b, v)
        q = (self.p(a, m * a + c), self.p(b, m * b + c)); return DashedLine(*q, color=farbe, stroke_width=7, dash_length=.2, dashed_ratio=.6) if strich else Line(*q, color=farbe, stroke_width=7)
    def punkt(self, a, b, farbe=DUNKEL, r=.11): return Dot(self.p(a, b), r, color=farbe)
    def pfeil(self, a, b, farbe=ROT): return Arrow(self.p(*a), self.p(*b), buff=0, color=farbe, stroke_width=6, tip_length=.2, max_stroke_width_to_length_ratio=99, max_tip_length_to_length_ratio=.5)
    def schild(self, m, a, b, d=RIGHT, buff=.15): return unterlegt(m).next_to(self.p(a, b), d, buff=buff)


class Tafel(VGroup):
    """Tabelle quer: [(Kopf, Wert, Wert, …), …]. Erste Zeile in der Farbe von x, zweite in der von y. z[i][j] ist die Zelle, j = 0 der Kopf. bogen() zeigt „· 2“ von Spalte zu Spalte."""
    def __init__(self, *reihen, ort=(0, 0), kopf=3.0, breit=1.25, hoch=.8, g=34):
        super().__init__(); n = len(reihen[0]) - 1; B = kopf + n * breit; l, o = ort[0] - B / 2, ort[1] + len(reihen) * hoch / 2; self.hoch = hoch
        xs = [l] + [l + kopf + i * breit for i in range(n + 1)]; ys = [o - i * hoch for i in range(len(reihen) + 1)]
        self.gitter = VGroup(Rectangle(width=B, height=ys[0] - ys[-1], stroke_width=0, fill_color=WHITE, fill_opacity=1).move_to([ort[0], ort[1], 0]), *[Line([x, ys[0], 0], [x, ys[-1], 0], color=DUNKEL, stroke_width=3) for x in xs], *[Line([xs[0], y, 0], [xs[-1], y, 0], color=DUNKEL, stroke_width=3) for y in ys])
        self.z = [[text(t, g).move_to([(xs[j] + xs[j + 1]) / 2, (ys[i] + ys[i + 1]) / 2, 0]) for j, t in enumerate(r)] for i, r in enumerate(reihen)]; [faerbe(c, f) for r, f in zip(self.z, (X_, Y_)) for c in r]; self.add(self.gitter, *[c.set_z_index(2) for r in self.z for c in r]); self.ys = ys
    def leer(self): return VGroup(self.gitter, *[r[0] for r in self.z])
    def spalte(self, j): return VGroup(*[r[j] for r in self.z])
    def bogen(self, a, b, t, unten=False, farbe=ROT):
        y = self.ys[-1] - .08 if unten else self.ys[0] + .08; p, q = ([self.z[0][j].get_center()[0], y, 0] for j in (a, b)); k = CurvedArrow(p, q, angle=(1 if unten else -1) * (1 if b > a else -1) * PI / 2.4, color=farbe, stroke_width=5, tip_length=.2); return VGroup(k, text(t, 34, farbe, True).next_to(k, DOWN if unten else UP, buff=.1))


class Streifen(VGroup):
    """Prozentstreifen: Länge b ist das Ganze (ocker), anteil davon ist der Prozentwert (violett). marke() beschriftet eine Stelle mit Strich."""
    def __init__(self, anteil=0, ort=(0, 0), b=9, hoch=.8, farbe=LILAHELL):
        super().__init__(); self.b, self.h = b, hoch; self.l = np.array([ort[0] - b / 2, ort[1], 0]); R = lambda w, f: Rectangle(width=w, height=hoch, color=DUNKEL, stroke_width=4, fill_color=f, fill_opacity=1)
        self.ganz = R(b, OCKERHELL).move_to(self.l, aligned_edge=LEFT); self.add(self.ganz); self.teil = None
        if anteil: self.teil = R(b * anteil, farbe).move_to(self.l, aligned_edge=LEFT); self.add(self.teil)
    def stelle(self, a, oben=True): return self.l + np.array([self.b * a, (1 if oben else -1) * self.h / 2, 0])
    def marke(self, a, t, farbe, oben=True, g=34):
        p = self.stelle(a, oben); d = UP if oben else DOWN; s = Line(p, p + d * .16, color=DUNKEL, stroke_width=4); return VGroup(s, text(t, g, farbe).next_to(s, d, buff=.1))
