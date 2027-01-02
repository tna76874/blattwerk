"""physik.py: Physikvideos. Jede Größe hat eine feste Farbe, in Bild, Formel und Zahlenwert gleich: groessen(B=FELD, I=STROM, …) am Anfang von inhalt(),
den Rest macht ph(): „0,2 T“ bekommt die Farbe von B, weil T die Einheit von B ist. Dazu Magnete, Feldlinien, Leiter, Ladungen, die Hand der Drei-Finger-Regel, Messdiagramme."""
from bausteine import *
from rahmen import _fertig
from hand_form import drei_finger, faust as faust_form
FELD, STROM, KRAFT, LAENGE, SPANNUNG = X_, M_, Y_, C_, ZWEI      # Ursache rot, Feld blau, Wirkung violett, Längen und Flächen ocker, Spannung petrol
F_ = {}; ZEICHEN["η"] = r"\eta "; ZEICHEN["ρ"] = r"\varrho "
def groessen(**k): F_.clear(); F_.update(k)
# Einheit -> Größen, die so gemessen werden. Die erste, die im Video eine Farbe hat, gilt.
EINHEIT = {"T mT μT nT": "B", "A mA": "I", "V mV kV": "U", "N mN cN kN nN": "F", "m cm mm km nm μm": "s d l r h b x λ a", "m/s km/s km/h": "v c", "s ms μs min h": "t T", "Hz kHz MHz GHz": "f", "Vs mVs": "Φ", "J mJ kJ eV keV kWh": "E W", "kg g mg": "m", "C nC μC mC fC": "q Q e",
           "Ω kΩ": "R", "F μF nF mF": "C", "H mH": "L", "°": "α φ β", "m² cm² mm²": "A", "N/A mN/A": "k", "N/m N/cm": "D", "m/s² N/kg": "a g", "V/m kV/m": "E", "W kW mW MW GW": "P", "K °C": "T ϑ", "V/s T/s mT/s": "k", "Vs/Am": "μ", "J/K": "", "kg/m": "", "g/cm³ kg/m³": "ρ", "mSv μSv": "H", "Bq kBq MBq": "A", "1/s": "f ω", "eVs Js": "h"}
_E = {e: g.split() for k, g in EINHEIT.items() for e in k.split()}; _U = "|".join(sorted(map(re.escape, _E), key=len, reverse=True))
def _einheit(u):
    if u == "°": return r"{}^{\circ}", "°"
    p = [(r"\mathrm{" + q.replace("μ", r"\text{\textmu}").replace("Ω", r"\Omega ").replace("°", r"{}^{\circ}").replace("²", "^{2}").replace("³", "^{3}") + "}", q.replace("²", "2").replace("³", "3")) for q in u.split("/")]
    return (r"\," + p[0][0], p[0][1]) if len(p) == 1 else (r"\,\tfrac{%s}{%s}" % (p[0][0], p[1][0]), p[0][1] + "/" + p[1][1])
def _klammer(s, i):
    """s[i] ist „{“: Inhalt und Stelle dahinter"""
    t = 0
    for j in range(i, len(s)):
        t += (s[j] == "{") - (s[j] == "}")
        if not t: return s[i + 1:j], j + 1
def _ende(s, i):
    """Stelle des > zum <…| ab i, auch verschachtelt"""
    t = 0
    for j in range(i, len(s)):
        t += (s[j] == "<") - (s[j] == ">")
        if not t: return j
    raise ValueError(s)
def _mathe(s, farbe=None):
    """Formel -> (LaTeX, [(Zeichen, Farbe), …] in Lesefolge). <B|…> gibt allem darin die Farbe von B."""
    L, Z, i, vor = "", [], 0, ""; setze = lambda l, t, f: (Z.extend((c, farbe or f) for c in t), l)[1]
    while i < len(s):
        r = s[i:]
        if m := re.match(r"\s+|\\[,;! ]|\\quad|\\left|\\right", r): L += m[0]; i += len(m[0]); continue
        if m := re.match(r"<([^|<>]+)\|", r):
            j = _ende(s, i); l, z = _mathe(s[i + len(m[0]):j], F_.get(m[1], m[1] if m[1][0] == "#" else None)); L += "{" + l + "}"; Z += z; i = j + 1; continue
        if m := re.match(r"\\([dt]?frac)", r):
            a, j = _klammer(s, i + len(m[0])); b, j = _klammer(s, j); la, za = _mathe(a, farbe); lb, zb = _mathe(b, farbe); L += f"\\{m[1]}{{{la}}}{{{lb}}}"; Z += za + [("/", farbe)] + zb; i = j; continue
        if r.startswith(r"\sqrt"): a, j = _klammer(s, i + 5); la, za = _mathe(a, farbe); L += r"\sqrt{" + la + "}"; Z += [("√", farbe), ("/", farbe)] + za; i = j; continue
        if r.startswith("^{"): a, j = _klammer(s, i + 1); la, za = _mathe(a, farbe or (Z[-1][1] if Z and Z[-1][0] != ")" else None)); L += "^{" + la + "}"; Z += za; i = j; continue
        if m := re.match(r"\\kern\{(\d+)\}\{(\d+)\}\{(\w+)\}", r): L += r"{}^{%s}_{%s}\mathrm{%s}" % (m[1], r"\phantom{0}" * (len(m[1]) - len(m[2])) + m[2], m[3]); Z += [(c, F_.get("A")) for c in m[1]] + [(c, F_.get("Z")) for c in m[2]] + [(c, farbe) for c in m[3]]; i += len(m[0]); continue      # \kern{226}{88}{Ra}
        if m := re.match(r"'([^']+)'(?:_(\w))?", r): L += r"\mathrm{" + m[1].replace("Ω", r"\Omega ") + "}" + (f"_{{{m[2]}}}" if m[2] else ""); Z += [(c, farbe) for c in m[1] + (m[2] or "")]; i += len(m[0]); continue      # 'N': aufrecht, 'CO'_2
        if m := re.match(r"\\(sin|cos|tan|ln|log)", r): L += m[0] + " "; Z += [(c, farbe) for c in m[1]]; i += len(m[0]); continue
        if m := re.match(r"(\d[\d,]*)(\s*·\s*10\^\{(-?\d+)\})?(?:\s*(" + _U + r")(?![A-Za-zΑ-ω]))?", r):
            f = (F_[vor] if vor in _E[m[4]] and vor in F_ else next((F_[g] for g in _E[m[4]] if g in F_), None)) if m[4] else None;      # „λ = 4 cm“: Farbe von λ, auch wenn cm sonst zu s gehört
            l, t = _einheit(m[4]) if m[4] else ("", "")
            L += setze(m[1] + (r" \cdot 10^{%s}" % m[3] if m[2] else "") + l, m[1] + ("·10" + m[3].replace("-", "−") if m[2] else "") + t, f); i += len(m[0]); continue
        if m := re.match(r"(Δ?)(?:\\(vec|dot|hat)\{([A-Za-zΑ-ω])\}|([A-Za-zΑ-ω]))(?:_(?:\{([^{}]*)\}|(\w)))?", r):
            b, u = m[3] or m[4], m[5] or m[6] or ""; vor = b; q = lambda c: ZEICHEN.get(c, c); f = F_.get(m[1] + b + u, F_.get(b + u, F_.get(b)))
            L += setze((q("Δ") if m[1] else "") + (f"\\{m[2]}{{{q(b)}}}" if m[2] else q(b)) + (("_{" + ("\\mathrm{%s}" % u if len(u) > 1 and u.isalpha() else q(u)) + "}") if u else ""), m[1] + {"vec": "→", "dot": "˙", "hat": "^", None: ""}[m[2]] + b + u, f); i += len(m[0]); continue
        if r[0] in "²³": n = "23"["²³".index(r[0])]; L += "^{" + n + "}"; Z.append((n, farbe or (Z[-1][1] if Z and Z[-1][0].isalpha() else None))); i += 1; continue
        c = r[0]; L += {"-": "-", "[": "[", "%": r"\%"}.get(c, ZEICHEN.get(c, c)); Z += [("−" if c == "-" else c, farbe)] * (2 if c == "≠" else 1); i += 1
    return L, Z
def ph(t, g=38, farbe=DUNKEL, fett=False):
    """Text mit Formeln zwischen $…$, Größen und Zahlenwerte in ihrer Farbe"""
    L, Z = "", []
    for i, a in enumerate(t.split("$")):
        if i % 2: l, z = _mathe(a); L += f"${l}$"; Z += z
        else: L += worte(a); Z += [(c, None) for c in re.sub("ffi|ffl|ff|fi|fl", "\0", re.sub(r"\s", "", a))]
    m = _fertig(latex(r"\boldmath\textbf{" + L + "}" if fett else L), g * 1.12, farbe); assert len(m) == len(Z), (t, "".join(c for c, _ in Z), len(Z), len(m)); m.t = "".join(c for c, _ in Z)
    if str(farbe) == DUNKEL:
        for q, (_, f) in zip(m, Z):
            if f: faerbe([q], f)
    return m
def pz(*t, x=-.2, y=1.9, d=.95, g=38, bis=6.8, **k):
    """Zeilen untereinander, linksbündig. Ist eine zu breit, werden alle gleich viel kleiner, damit ein Block einheitlich aussieht."""
    r = [links(ph(q, g, **k), x, y - i * d) for i, q in enumerate(t)]; f = min([1] + [((5.2 if q.get_bottom()[1] < -2 else bis) - x) / q.width for q in r])
    if f < .8: print("ENG", round(f, 2), max(r, key=lambda q: q.width).t)
    return [q.scale(f, about_edge=LEFT) for q in r] if f < 1 else r
def pgut(*t, x=-5.6, y=.2, d=1.05, g=38): return pz(*[q + " ✓" for q in t], x=x, y=y, d=d, g=g, farbe=GRUEN, fett=True)


class Physik(Video):
    def heft(self, *t, y=2.3, g=36):
        if self._lief: self.leere()
        z = [passt(links(ph("Im Heft: " + q if i == 0 else q, g - (2 if i else 0), fett=i == 0), -6.4, y - i * .74)) for i, q in enumerate(t)]; self._lief, self._kopf = True, tuple(z); return z
    def kasten(self, t, *z): return super().kasten(t, *[ph(q, 34) for q in z])


# ---------------------------------------------------------------- Pfeile, Ladungen, Felder
def pfeil(A, B, farbe=KRAFT, w=7, spitze=.24): return Arrow(pt(*A[:2]), pt(*B[:2]), buff=0, color=farbe, stroke_width=w, tip_length=spitze, max_stroke_width_to_length_ratio=99, max_tip_length_to_length_ratio=.6)
def schild(m, grund=BLAUHELL): return VGroup(Rectangle(width=m.width + .1, height=m.height + .1, stroke_width=0, fill_color=grund, fill_opacity=1).move_to(m).set_z_index(4), m.set_z_index(5))      # Schrift im Feld bleibt lesbar
def vektor(P, d, name=None, farbe=KRAFT, wo=None, g=34, w=7, grund=None):
    """Pfeil ab P in Richtung d, Name neben der Spitze (wo: Richtung), grund: Hintergrund für den Namen"""
    P, d = pt(*P[:2]), pt(*d[:2]); v = pfeil(P, P + d, farbe, w); n = ph(f"${name}$", g, farbe).next_to(P + d, einheit(d) if wo is None else wo, buff=.14) if name else None; return VGroup(v, schild(n, grund) if grund else n) if name else VGroup(v)
def kreuz(P, hinein=True, farbe=FELD, r=.17, w=4, grund=GRUND):
    """Richtung senkrecht zur Zeichenebene: Kreuz = hinein, Punkt = heraus"""
    P = pt(*P[:2]); k = Circle(r, color=farbe, stroke_width=w, fill_color=grund, fill_opacity=1).move_to(P); q = r * .7
    return VGroup(k, *([Line(P + pt(-q, -q), P + pt(q, q), color=farbe, stroke_width=w), Line(P + pt(-q, q), P + pt(q, -q), color=farbe, stroke_width=w)] if hinein else [Dot(P, r * .35, color=farbe)]))
def feldraum(x0, y0, x1, y1, nx, ny, hinein=True, r=.15, name=None):
    """Homogenes Feld senkrecht zur Ebene"""
    G = VGroup(Rectangle(width=x1 - x0, height=y1 - y0, stroke_width=0, fill_color=BLAUHELL, fill_opacity=.75).move_to(pt((x0 + x1) / 2, (y0 + y1) / 2)), *[kreuz((x0 + (i + .5) * (x1 - x0) / nx, y0 + (j + .5) * (y1 - y0) / ny), hinein, r=r, w=3, grund=BLAUHELL) for i in range(nx) for j in range(ny)])
    if name: G.add(ph(f"${name}$", 34, FELD).next_to(pt(x1, y1), DR, buff=.12))
    return G
def ladung(P, z="−", r=.2):
    P = pt(*P[:2]); q = r * .5; k = [Line(P + LEFT * q, P + RIGHT * q, color=DUNKEL, stroke_width=4)] + ([Line(P + DOWN * q, P + UP * q, color=DUNKEL, stroke_width=4)] if z == "+" else [])
    return VGroup(Circle(r, color=DUNKEL, stroke_width=4, fill_color=GELB if z == "+" else WHITE, fill_opacity=1).move_to(P), *k).set_z_index(3)
def magnet(P, b=2.4, h=.8, nord="rechts", g=36, dreh=0):
    """Stabmagnet: Nordpol dunkel, Südpol weiß. nord: rechts, links, oben, unten"""
    q = nord in ("oben", "unten"); s = 1 if nord in ("rechts", "oben") else -1; d = (UP if q else RIGHT) * s * (h if q else b) / 4; P = pt(*P[:2]); w, k = (b, h / 2) if q else (b / 2, h)
    f = lambda c, n, v, t: VGroup(Rectangle(width=w, height=k, color=DUNKEL, stroke_width=4, fill_color=c, fill_opacity=1).move_to(P + v), text(n, g, t, True).move_to(P + v)); return VGroup(f(DUNKEL, "N", d, WHITE), f(WHITE, "S", -d, DUNKEL)).set_z_index(2)
def nadel(P, grad, L=.42, kreis=True):
    """Kompassnadel, dunkle Hälfte zeigt nach grad"""
    P = pt(*P[:2]); u = polar(ORIGIN, L, grad); n = polar(ORIGIN, L * .26, grad + 90); m = VGroup(*([Circle(L * 1.18, color=GRAU, stroke_width=3, fill_color=WHITE, fill_opacity=1).move_to(P)] if kreis else []), Polygon(P + n, P + u, P - n, color=DUNKEL, stroke_width=3, fill_color=DUNKEL, fill_opacity=1), Polygon(P + n, P - u, P - n, color=DUNKEL, stroke_width=3, fill_color=WHITE, fill_opacity=1)); return m.set_z_index(3)
def spitze(k, a=.5, farbe=FELD, g=.13):
    """Pfeilspitze auf einer Kurve beim Anteil a"""
    p, q = k.point_from_proportion(a), k.point_from_proportion(min(a + .01, 1)); w = richtung(p, q); return Polygon(polar(p, g, w), polar(p, g, w + 140), polar(p, g, w - 140), color=farbe, stroke_width=2, fill_color=farbe, fill_opacity=1)
def polfeld(pole, X):
    """Richtung des Felds am Ort X aus Punktpolen [(x, y, Stärke)]"""
    F = np.zeros(2)
    for x, y, s in pole: d = X - np.array([x, y]); F += s * d / max(np.hypot(*d), .05) ** 3
    return F
def feldlinien(pole, winkel, rand=(-7, -3.9, 7, 3.9), r0=.12, w=4, von=0):
    """Feldlinien von pole[von] aus, je Startwinkel eine, mit Pfeilspitze. Rechnet das Feld nach, nichts ist von Hand gezogen."""
    G = VGroup(); z = 1 if pole[von][2] > 0 else -1      # vom Südpol aus wird rückwärts gerechnet
    for a in winkel:
        X = np.array(pole[von][:2]) + r0 * np.array([np.cos(a * DEGREES), np.sin(a * DEGREES)]); Q = [X]
        for _ in range(4000):
            f = z * polfeld(pole, X); f = f / np.hypot(*f); m = z * polfeld(pole, X + .02 * f); X = X + .04 * m / np.hypot(*m); Q.append(X)
            if not (rand[0] < X[0] < rand[2] and rand[1] < X[1] < rand[3]) or any(s * z < 0 and np.hypot(X[0] - x, X[1] - y) < .1 for x, y, s in pole): break
        k = VMobject(color=FELD, stroke_width=w).set_points_as_corners([pt(*q) for q in (Q[::3] + [Q[-1]])[::z]]); G.add(VGroup(k, spitze(k)))
    return G
def spule(P, b=4, h=1.5, n=8, oben_hinein=True, r=.17):
    """Spule im Längsschnitt: oben und unten die Drähte, physikalischer Strom (Elektronen) rot. oben hinein: Feld innen nach rechts, Nordpol rechts (linke Hand)"""
    P = pt(*P[:2]); x = [(-b / 2 + (i + .5) * b / n) for i in range(n)]; return VGroup(*[kreuz(P + pt(u, h / 2), oben_hinein, STROM, r, grund=WHITE) for u in x], *[kreuz(P + pt(u, -h / 2), not oben_hinein, STROM, r, grund=WHITE) for u in x]).set_z_index(2)
HAUT, AERMEL = "#f3d3b8", "#8fa9c4"
def _form(T, P, e, w=4.5):
    """Umrisse aus hand_form.py zeichnen"""
    G = VGroup()
    for a, q in T:
        m = VMobject(color=GRAU_ if a == "l" else DUNKEL, stroke_width=w * {"l": .5, "n": .5}.get(a, 1)); m.set_points_as_corners([P + pt(x, y) * e for x, y in (q if a in "lo" else [*q, q[0]])])
        if a != "l": m.set_fill({"n": "#fdf1e8", "s": AERMEL}.get(a, HAUT), 1)
        G.add(m)
    return G
GRAU_ = "#5b5148"
def hand(P, namen=("I", "B", "F"), farben=(STROM, FELD, KRAFT), e=.72, g=36):
    """Drei-Finger-Regel, immer die linke Hand (physikalische Stromrichtung, Elektronen von − nach +): Daumen oben, Zeigefinger rechts, Mittelfinger auf den Betrachter zu. Teile: Hand, Daumenpfeil, Zeigefingerpfeil, Mittelfingerpfeil"""
    P = pt(*P[:2]); G = VGroup(_form(drei_finger(), P, e))
    for (x, y), d, n, f, wo in zip(((-.45, 2.62), (3.07, .52), (1.92, -1.4)), ((0, 1), (1, 0), (.69, -.73)), namen, farben, (RIGHT, UP, RIGHT)):
        A = P + pt(x, y) * e; v = pfeil(A, A + pt(*d) * .85, f, 9, .28); G.add(VGroup(v, ph(f"${n}$", g, f).next_to(v.get_end(), wo, buff=.16)))
    return G
def faust(P, namen=("I", "B"), e=.72, g=36, pole=True):
    """Linke Faust um einen senkrechten Draht: Daumen in Richtung der Elektronen, Finger in Feldrichtung (vorn nach links). Teile: Draht, Hand, Strompfeil, Feldring"""
    P = pt(*P[:2]); h, v = faust_form(); q = lambda x, y: P + pt(x, y) * e; dr = Rectangle(width=.34 * e, height=6.2 * e, color=DUNKEL, stroke_width=3, fill_color="#c98a55", fill_opacity=1).move_to(q(0, .3)); vz = [text(t, 38, DUNKEL, True).next_to(q(0, y), LEFT, buff=.22) for t, y in (("$-$", -2.6), ("$+$", 3.15))] if pole else []
    ip = pfeil(q(-.45, 1.35), q(-.45, 2.75), STROM, 9, .28); rh = Arc(1, 0, PI, color=FELD, stroke_width=5).stretch(1.15 * e, 0).stretch(.34 * e, 1); rv = Arc(1, 0, -PI, color=FELD, stroke_width=7).stretch(1.15 * e, 0).stretch(.34 * e, 1); m = q(0, -1.62); rh.shift(m - pt(0, 0)); rv.shift(m - pt(0, 0))
    rh.move_to(m + UP * .17 * e); rv.move_to(m + DOWN * .17 * e); return VGroup(VGroup(rh, dr, *vz), VGroup(_form(h, P, e), dr.copy(), _form(v, P, e)), VGroup(ip, ph(f"${namen[0]}$", g, STROM).next_to(ip, LEFT, buff=.14)), VGroup(rv, spitze(rv, .62, FELD, .17), ph(f"${namen[1]}$", g, FELD).next_to(rv, RIGHT, buff=.2)))
def welle(x0, x1, y, A, n, phi=0, farbe=FELD, w=6, N=160): return VMobject(color=farbe, stroke_width=w).set_points_smoothly([pt(x0 + (x1 - x0) * t, y + A * np.sin(TAU * n * t + phi)) for t in np.linspace(0, 1, N)])
def feder(A, B, n=9, r=.2, farbe=DUNKEL, w=5):
    """Schraubenfeder als Zickzack von A nach B"""
    A, B = pt(*A[:2]), pt(*B[:2]); u = einheit(B - A); q = np.array([-u[1], u[0], 0]); l = laenge(A, B); a = min(.2, l * .1); P = [A, A + u * a] + [A + u * (a + (l - 2 * a) * (i + .5) / n) + q * r * (-1) ** i for i in range(n)] + [B - u * a, B]; return VMobject(color=farbe, stroke_width=w).set_points_as_corners(P)

def kondensator(P, h=.9, d=.26, oben=None, g=30):
    """Schaltzeichen, liegt in einer senkrechten Leitung. oben: Vorzeichen der oberen Platte oder None"""
    P = pt(*P[:2]); k = VGroup(*[Line(P + pt(-h / 2, s * d / 2), P + pt(h / 2, s * d / 2), color=DUNKEL, stroke_width=8) for s in (1, -1)])
    if oben: k.add(*[text({"+": "$+$", "−": "$-$"}[z], g + 6, DUNKEL, True).move_to(P + pt(-h / 2 - .1, s * (d / 2 + .24))) for z, s in ((oben, 1), ("−" if oben == "+" else "+", -1))])
    return k
def spulenzeichen(P, n=4, r=.17, farbe=DUNKEL):
    """Schaltzeichen Spule, senkrecht, Bögen nach rechts. Länge 2nr"""
    P = pt(*P[:2]); return VGroup(*[Arc(r, PI / 2, -PI, arc_center=P + UP * r * (n - 1 - 2 * i), color=farbe, stroke_width=5) for i in range(n)])
def leitung(*Q, w=4): return VMobject(color=DUNKEL, stroke_width=w).set_points_as_corners([pt(*q[:2]) for q in Q])


class Diagramm(VGroup):
    """Diagramm ab ort (links unten), b × h. x, y: (von, bis, Schritt); namen: „$I$ in A“. p(x, y), kreuze(), gerade(m, c), kurve(f, a, b). Messpunkte nie verbinden."""
    def __init__(self, x, y, namen, ort=(-6, -2.3), b=5, h=4, g=26, gitter=True, zahlen=(True, True)):
        super().__init__(); self.x, self.y = x, y; self.o = pt(*ort); self.ex, self.ey = b / (x[1] - x[0]), h / (y[1] - y[0]); P = self.p; R = lambda v: [round(v[0] + i * v[2], 9) for i in range(int(round((v[1] - v[0]) / v[2])) + 1)]; n = lambda k: f"{k:g}".replace(".", "{,}").replace("-", "{-}")
        if gitter: self.add(*[Line(P(k, y[0]), P(k, y[1]), color=NETZ, stroke_width=2) for k in R(x)], *[Line(P(x[0], k), P(x[1], k), color=NETZ, stroke_width=2) for k in R(y)])
        pf = dict(color=DUNKEL, stroke_width=4, buff=0, tip_length=.2, max_stroke_width_to_length_ratio=99, max_tip_length_to_length_ratio=1); nx, ny = max(0, y[0]), max(0, x[0]); self.add(Arrow(P(x[0], nx), P(x[1], nx) + RIGHT * .35, **pf), Arrow(P(ny, y[0]), P(ny, y[1]) + UP * .35, **pf))
        fx, fy = (next((c for z, c in reversed(_mathe(q.split("$")[1])[1]) if c), DUNKEL) if "$" in q else DUNKEL for q in namen); z0 = P(x[0], y[0])
        if zahlen[0]: self.add(*[schild(text(f"${n(k)}$", g, fx), GRUND).next_to([P(k, 0)[0], (P(0, nx) if y[0] >= 0 else P(0, 0))[1], 0], DOWN, buff=.1) for k in R(x) if k or (x[0] == 0 == y[0])])
        if zahlen[1]: self.add(*[text(f"${n(k)}$", g, fy).next_to([P(ny, 0)[0], P(0, k)[1], 0], LEFT, buff=.14) for k in R(y) if k])
        self.add((schild(ph(namen[0], g + 4), GRUND) if y[0] < 0 else ph(namen[0], g + 4)).next_to(P(x[1], nx) + RIGHT * .35, DOWN if y[0] < 0 else UP, buff=.58 if y[0] < 0 and zahlen[0] else .16).align_to(P(x[1], 0) + RIGHT * .5, RIGHT), ph(namen[1], g + 4).next_to(P(ny, y[1]) + UP * .25, RIGHT, buff=.16))
    def p(self, a, b): return self.o + pt((a - self.x[0]) * self.ex, (b - self.y[0]) * self.ey)
    def kreuze(self, X, Y, farbe=DUNKEL, r=.1): return VGroup(*[VGroup(Line(self.p(a, b) + pt(-r, -r), self.p(a, b) + pt(r, r), color=farbe, stroke_width=5), Line(self.p(a, b) + pt(-r, r), self.p(a, b) + pt(r, -r), color=farbe, stroke_width=5)) for a, b in zip(X, Y)])
    def gerade(self, m, c, farbe=DUNKEL, a=None, e=None, strich=False): a, e = self.x[0] if a is None else a, self.x[1] if e is None else e; return strecke(self.p(a, m * a + c), self.p(e, m * e + c), farbe, 6, strich)
    def kurve(self, f, a=None, e=None, farbe=DUNKEL, strich=False, n=120): k = VMobject(color=farbe, stroke_width=6).set_points_smoothly([self.p(t, f(t)) for t in np.linspace(self.x[0] if a is None else a, self.x[1] if e is None else e, n)]); return DashedVMobject(k, num_dashes=40, dashed_ratio=.6) if strich else k
    def zug(self, *q, farbe=DUNKEL): return VMobject(color=farbe, stroke_width=6).set_points_as_corners([self.p(*k) for k in q])
