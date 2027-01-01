"""bausteine.py: kurze Schreibweise für Erklärvideos und Zeichnungen für die Klassen 5 und 6. Ergänzt geometrie.py und zufall.py.
Video kann mehr als Erklaervideo: teil("Überschrift") räumt auf und beginnt einen Abschnitt, in sag() darf ein Ding ohne FadeIn stehen, heft() stellt die Aufgabe zum Anhalten."""
from zufall import *
from raum import *
BLAUFELD = "#b9d0f5"; PETROLHELL = "#bfe3e0"


def _fein(a):
    if isinstance(a, Mobject): return FadeIn(a)
    return [x for k in a for x in (lambda q: q if isinstance(q, list) else [q])(_fein(k))] if isinstance(a, (list, tuple)) else a
class Video(Erklaervideo):
    _kopf = ()
    def teil(self, t, **k):
        if self._lief: self.leere()
        self._lief, self._kopf = True, (kopf(t, **k),)
    _lief = False
    def sag(self, satz, *a, **k):
        a = [_fein(x) for x in a]
        if self._kopf: v = [FadeIn(q) for q in self._kopf]; a = [v + (a[0] if isinstance(a[0], list) else [a[0]])] + a[1:] if a else [v]; self._kopf = ()
        super().sag(satz, *a, **k)
    def heft(self, *t, y=2.3, g=36):
        """Aufgabe zum Anhalten, steht links unter dem Ring. Erste Zeile fett. Gibt die Zeilen zurück."""
        if self._lief: self.leere()
        z = [passt(satz("Im Heft: " + q if i == 0 else q, -6.4, y - i * .68, g=g - (2 if i else 0), fett=i == 0)) for i, q in enumerate(t)]; [fnamen(q) for q in z]; self._lief, self._kopf = True, tuple(z); return z
    def kasten(self, t, *z):
        if self._lief: self.leere()
        k, m = self.merke(t, *z); return k, [fnamen(q) for q in m]


def passt(m, bis=6.8):
    """zu breite Zeile etwas kleiner setzen, links bleibt sie stehen"""
    l = m.get_left()[0]; b = 5.2 if m.get_bottom()[1] < -2 else bis
    if m.get_right()[0] > b:
        f = (b - l) / m.width; m.scale(f, about_edge=LEFT)
        if f < .8: print("ENG", round(f, 2), getattr(m, "t", ""))
    return m
def zl(*t, x=-5.6, y=1.9, d=.95, g=40, bis=6.8, **k):
    """Zeilen untereinander: "Text" oder ("Text", [Lesefolge], ("3", M_), …)"""
    r = []
    for i, q in enumerate(t):
        q = (q,) if isinstance(q, str) else q; z = q[1] if len(q) > 1 and isinstance(q[1], str) else None; m = satz(q[0], x, y - i * d, g=g, z=z, **k)
        if not re.search("[a-zA-Zα-ω]", re.sub(r"\\[a-zA-Z]+", "", "".join(q[0].split("$")[1::2]))): faerbe(m, k.get("farbe", DUNKEL))      # reine Zahlen: keine Farben nach Muster, nur die angegebenen
        p = q[2 if z else 1:]; r.append(passt(male(m, *p) if p else m, bis))
    return r
def gut(*t, x=-5.6, y=.4, d=.95, g=40): return zl(*[(q if isinstance(q, str) else q[0]) + " ✓" for q in t], x=x, y=y, d=d, g=g, farbe=GRUEN, fett=True)      # Lösungen
def fnamen(q):
    try: striche(q)
    except AssertionError: return q
    for m in re.finditer(r"F('*)\(([^()]*)\)", q.t): farbig(q, ZWEI, *range(m.start(), m.start(2)), m.end() - 1)
    return q
def koord(*t, **k):
    """wie zl(), x₁ blau, x₂ violett, x₃ ocker wie die Koordinaten im Raum"""
    r = zl(*t, **k)
    for q in r:
        s = klar(q.t)
        if len(s) == len(q):
            for m in re.finditer(r"x([123])", s): farbig(q, {"1": X_, "2": Y_, "3": C_}[m[1]], m.start(), m.start() + 1)
    return r
def fz(*t, **k):
    """wie zl(), dazu Funktionsklammern in ihrer Farbe: f violett, f' rot, f'' petrol (striche) und Stammfunktion F petrol"""
    return [fnamen(q) for q in zl(*t, **k)]
def flaeche(N, f, a, b, farbe=BLAUFELD, g=lambda x: 0, n=60, w=0, deckung=.75):
    """Fläche zwischen den Graphen von f und g im Netz N von a bis b, liegt unter den Graphen"""
    x = np.linspace(a, b, n); return Polygon(*[N.p(t, f(t)) for t in x], *[N.p(t, g(t)) for t in x[::-1]], color=DUNKEL, stroke_width=w, fill_color=farbe, fill_opacity=deckung).set_z_index(-1)
def feld(P, b, h, farbe=WHITE, w=4): return Rectangle(width=b, height=h, color=DUNKEL, stroke_width=w, fill_color=farbe, fill_opacity=1).move_to(pt(*P))
def karten(t, P, b=.9, h=.95, farbe=WHITE, g=40):
    """Kästchen nebeneinander, je ein Text, Mitte bei P. farbe: eine oder eine Liste"""
    n = len(t); return VGroup(*[VGroup(feld((P[0] + (i - (n - 1) / 2) * b, P[1]), b, h, farbe[i] if isinstance(farbe, (list, tuple)) else farbe), *([text(q, g).move_to(pt(P[0] + (i - (n - 1) / 2) * b, P[1]))] if q else [])) for i, q in enumerate(t)])


class Strahl(VGroup):
    """Zahlengerade von a bis b. p(w): Stelle der Zahl w. marke(): Punkt mit Namen, bogen(): Sprung mit Beschriftung."""
    def __init__(self, a, b, schritt=1, ort=(-5.8, 0), breit=11, jede=1, klein=0, g=30, form=str):
        super().__init__(); self.a, self.e = a, breit / (b - a); self.o = pt(*ort); P = self.p; R = np.arange(round((b - a) / schritt) + 1) * schritt + a
        self.add(Arrow(self.o + LEFT * (.3 if a else 0), P(b) + RIGHT * .5, buff=0, color=DUNKEL, stroke_width=4, tip_length=.2, max_stroke_width_to_length_ratio=99))
        if klein: self.add(*[Line(P(w) + DOWN * .09, P(w) + UP * .09, color=DUNKEL, stroke_width=3) for w in np.arange(round((b - a) / klein) + 1) * klein + a])
        self.z = {}
        for i, w in enumerate(R):
            self.add(Line(P(w) + DOWN * .16, P(w) + UP * .16, color=DUNKEL, stroke_width=4)); w = round(float(w), 6); w = int(w) if w == int(w) else w
            if i % jede == 0: self.z[w] = text(form(w).replace("-", "−").replace(".", ","), g, X_).next_to(P(w), DOWN, buff=.3); self.add(self.z[w])
    def p(self, w): return self.o + RIGHT * (w - self.a) * self.e
    def marke(self, w, name=None, farbe=ROT, d=UP, g=34): return punkt(self.p(w), name, d, farbe, r=.12, g=g, buff=.18)
    def bogen(self, u, v, t, farbe=M_, unten=False):
        o = (DOWN if unten else UP) * .18; k = CurvedArrow(self.p(u) + o, self.p(v) + o, angle=(-1 if v > u else 1) * (-1 if unten else 1) * PI / 2.6, color=farbe, stroke_width=5, tip_length=.2); return VGroup(k, text(t, 34, farbe).next_to(k, DOWN if unten else UP, buff=.1))


def gitter(P, n, m, e=.6, farbe=BLAUFELD):
    """n mal m Kästchen, P: Ecke links unten. farbe(i, j) darf eine Funktion sein, None lässt ein Kästchen weg"""
    f = farbe if callable(farbe) else lambda i, j: farbe; return VGroup(*[Rectangle(width=e, height=e, color=DUNKEL, stroke_width=2.5, fill_color=f(i, j), fill_opacity=1).move_to(pt(P[0] + (i + .5) * e, P[1] + (j + .5) * e)) for j in range(m) for i in range(n) if f(i, j)])
def masse(A, B, t, d=DOWN, farbe=DUNKEL, g=34, ab=.25):
    """Maßpfeil zwischen A und B, d: auf welcher Seite"""
    A, B = pt(*A[:2]) + d * ab, pt(*B[:2]) + d * ab; return VGroup(DoubleArrow(A, B, buff=0, color=farbe, stroke_width=4, tip_length=.18, max_stroke_width_to_length_ratio=99, max_tip_length_to_length_ratio=.4), text(t, g, farbe).next_to((A + B) / 2, d, buff=.14))
def schriftlich(zeilen, P, strich=(), e=.55, h=.72, g=42, klein=(), farben={}):
    """Schriftliches Rechnen: Zeichen in Spalten, rechtsbündig bei P (rechts oben). strich: nach diesen Zeilen ein Strich. klein: Zeilen mit Überträgen. Gibt die Zeilen und die Striche zurück."""
    Z = []; w = max(map(len, zeilen)); S = []
    for i, r in enumerate(zeilen): Z.append(VGroup(*[text(c, g * (.6 if i in klein else 1), farben.get(i, ROT if i in klein else DUNKEL)).move_to(pt(P[0] - (len(r) - 1 - j) * e, P[1] - i * h - (.22 if c == "," else 0))) for j, c in enumerate(r) if c != " "]))
    for i in strich: S.append(Line(pt(P[0] - (w - .5) * e, P[1] - (i + .5) * h), pt(P[0] + .5 * e, P[1] - (i + .5) * h), color=DUNKEL, stroke_width=4))
    return Z, S


def uhr(h, m, P, r=1.3, g=26):
    M = pt(*P); z = lambda w, l, s: Line(M, polar(M, l, 90 - w), color=DUNKEL, stroke_width=s); return VGroup(Circle(r, color=DUNKEL, stroke_width=5, fill_color=WHITE, fill_opacity=1).move_to(M), *[text(str(i), g).move_to(polar(M, r * .8, 90 - 30 * i)) for i in range(1, 13)], z(h % 12 * 30 + m / 2, r * .48, 9), z(m * 6, r * .68, 5), Dot(M, .07, color=DUNKEL))
def quader(P, a, b, c, t=None, farbe=BLAUFELD, q=.4, g=34):
    """Quader im Schrägbild, P: Ecke vorn links unten; a breit, b tief, c hoch, t: Maße (a, b, c)"""
    o = pt(*P); v = np.array([b * q * .9, b * q * .9, 0]); A, B, C, D = o, o + RIGHT * a, o + RIGHT * a + UP * c, o + UP * c; k = dict(color=DUNKEL, stroke_width=4, fill_opacity=.55)
    V = VGroup(Polygon(A, B, C, D, fill_color=farbe, **k), Polygon(D, C, C + v, D + v, fill_color=WHITE, **k), Polygon(B, B + v, C + v, C, fill_color=farbe, **k), *[DashedLine(x, y, color=DUNKEL, stroke_width=3, dash_length=.12) for x, y in ((A, A + v), (A + v, B + v), (A + v, D + v))])
    if t: V.add(text(t[0], g, X_).next_to((A + B) / 2, DOWN, buff=.15), text(t[1], g, C_).next_to((B + B + v) / 2, DR, buff=.06), text(t[2], g, Y_).next_to((A + D) / 2, LEFT, buff=.15))
    return V
def wuerfelbau(P, n, m, k, e=.6, farbe=BLAUFELD):
    """n breit, m tief, k hoch, gestapelte Einheitswürfel. Gibt Schichten von unten nach oben zurück"""
    return VGroup(*[VGroup(*[quader((P[0] + i * e + j * e * .36, P[1] + s * e + j * e * .36), e, e, e, farbe=farbe)[:3].set_fill(opacity=1) for j in reversed(range(m)) for i in range(n)]) for s in range(k)])
def kreisteile(n, k, P, r=1.3, farbe=BLAUFELD, rest=WHITE, start=90):
    """Kreis in n gleiche Teile, k davon gefärbt"""
    return VGroup(*[Sector(radius=r, start_angle=(start - (i + 1) * 360 / n) * DEGREES, angle=TAU / n, arc_center=pt(*P), fill_color=farbe if i < k else rest, fill_opacity=1, stroke_color=DUNKEL, stroke_width=4) for i in range(n)])
def balken(n, k, P, b=5, h=.9, farbe=BLAUFELD, rest=WHITE):
    """Streifen in n gleiche Teile, k davon gefärbt. P: Mitte links"""
    return VGroup(*[Rectangle(width=b / n, height=h, color=DUNKEL, stroke_width=4, fill_color=farbe if i < k else rest, fill_opacity=1).move_to(pt(P[0] + (i + .5) * b / n, P[1])) for i in range(n)])
def vieleck(*Q, farbe=BLAUFELD, w=5, deckung=.7): return Polygon(*[pt(*q[:2]) for q in Q], color=DUNKEL, stroke_width=w, fill_color=farbe, fill_opacity=deckung)
def tabelle(reihen, P, breit=(2.4,), hoch=.75, g=32, kopf=True, farben={}):
    """Tabelle mit Mitte P. breit: Breiten der Spalten (die letzte gilt weiter). Gibt (Gitter, Zellen[i][j]) zurück"""
    n = len(reihen[0]); B = [breit[min(j, len(breit) - 1)] for j in range(n)]; x = P[0] - sum(B) / 2; o = P[1] + len(reihen) * hoch / 2; X = [x + sum(B[:j]) for j in range(n)]
    G = VGroup(*[Rectangle(width=B[j], height=hoch, color=DUNKEL, stroke_width=3, fill_color=HELL if kopf and i == 0 else WHITE, fill_opacity=1).move_to(pt(X[j] + B[j] / 2, o - (i + .5) * hoch)) for i in range(len(reihen)) for j in range(n)])
    return G, [[text(t, g, farben.get(j, DUNKEL), kopf and i == 0).move_to(pt(X[j] + B[j] / 2, o - (i + .5) * hoch)) if t else VGroup() for j, t in enumerate(r)] for i, r in enumerate(reihen)]
def geodreieck(M, L=2.6, dreh=0):
    """Geodreieck mit der Null in M, lange Seite nach rechts (dreh: Grad). Beide Skalen, Beschriftung alle 30 Grad"""
    G = VGroup(Polygon(polar(M, L, dreh), polar(M, L, 90 + dreh), polar(M, L, 180 + dreh), color=DUNKEL, stroke_width=4, fill_color=PETROLHELL, fill_opacity=.45), *[Line(polar(M, L * (.6 if i % 30 else .56), i + dreh), polar(M, L * .67, i + dreh), color=DUNKEL, stroke_width=2) for i in range(0, 181, 10)])
    for i in range(30, 180, 30): G.add(text(str(i), 22).move_to(polar(M, L * .48, i + dreh)), text(str(180 - i), 20, GRAU).move_to(polar(M, L * .33, i + dreh)))
    return G


class Glocke(VGroup):
    """Glockenkurve zur Normalverteilung (m, s). ort: linkes Ende der Achse, b: Breite, h: Höhe, r: so viele σ nach jeder Seite. marken: beschriftete Werte."""
    def __init__(self, m, s, ort=(-6.4, -1.5), b=5, h=2.7, r=3.3, marken=None, farbe=Y_, name="$x$", g=26):
        super().__init__(); self.m, self.s_, self.h, self.a, self.e, self.o = m, s, h, m - r * s, b / (2 * r * s), pt(*ort); o = self.o; marken = [m - 2 * s, m - s, m, m + s, m + 2 * s] if marken is None else marken
        self.add(Arrow(o + LEFT * .1, o + RIGHT * (b + .4), color=DUNKEL, stroke_width=4, buff=0, tip_length=.18, max_stroke_width_to_length_ratio=99, max_tip_length_to_length_ratio=1), text(name, g + 4, X_).next_to(o + RIGHT * (b + .4), DOWN, buff=.14))
        for w in marken: q = self.p(w, 0); self.add(Line(q + UP * .07, q + DOWN * .07, color=DUNKEL, stroke_width=4), text(f"{w:g}".replace(".", ","), g, X_).next_to(q, DOWN, buff=.16))
        self.kurve = self.linie(m, s, farbe); self.add(self.kurve)
    def hoehe(self, x, m=None, s=None): m, s = self.m if m is None else m, s or self.s_; return self.h * self.s_ / s * float(np.exp(-.5 * ((x - m) / s) ** 2))
    def p(self, x, y=0): return self.o + np.array([(x - self.a) * self.e, y, 0])
    def linie(self, m, s, farbe=Y_, strich=False):
        """Kurve zu anderen Kenngrößen auf derselben Achse, Flächen bleiben vergleichbar"""
        k = VMobject(color=farbe, stroke_width=7).set_points_smoothly([self.p(x, self.hoehe(x, m, s)) for x in np.linspace(self.a, 2 * self.m - self.a, 90)]); return DashedVMobject(k, num_dashes=34, dashed_ratio=.6) if strich else k
    def flaeche(self, a=None, b=None, farbe=BLAUFELD):
        """Fläche von a bis b (None: bis zum Rand)"""
        a = self.a if a is None else a; b = 2 * self.m - self.a if b is None else b; x = np.linspace(a, b, 60)
        return Polygon(self.p(a), *[self.p(t, self.hoehe(t)) for t in x], self.p(b), color=DUNKEL, stroke_width=2, fill_color=farbe, fill_opacity=.85).set_z_index(-1)
    def lot(self, x, farbe=X_): return DashedLine(self.p(x), self.p(x, self.hoehe(x)), color=farbe, stroke_width=5)
