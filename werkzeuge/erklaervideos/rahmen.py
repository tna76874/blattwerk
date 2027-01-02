"""Gemeinsamer Rahmen der Erklärvideos: Vorspann mit dem Blattwerk-Zeichen, Sprecher, Untertitel, Formeln, Waage.
Ein Video ist eine Klasse mit `nummer`, `titel` und `inhalt()`. Gesprochen wird mit sag("Satz", Animation, …): Die Animationen verteilen
sich gleichmäßig auf die Dauer des Satzes, danach geht es weiter. So passen Bild und Ton immer zusammen, auch wenn ein Text sich ändert."""
import difflib, hashlib, os, pathlib, re, shutil, subprocess, tempfile, wave
import manimpango
import sprecher
from manim import *
W = pathlib.Path(__file__).resolve().parent; BW = W.parents[1]; LAGER = pathlib.Path(os.environ.get("ERKLAER_LAGER", W / "lager"))      # Stimme, Zwischenstände, fertige Videos: nicht im Repo
for s in ("Regular", "Bold"): manimpango.register_font(str(BW / f"werkzeuge/luanti/aussehen/schrift/AtkinsonHyperlegible-{s}.ttf"))
SCHRIFT = "Atkinson Hyperlegible"; DUNKEL, GRUND, HELL, GELB, BLAU, BLAUHELL, GRUEN, ROT, GRAU = "#17324d", "#eef4f9", "#d5dfe8", "#ffc83d", "#1f5fc4", "#dbe8fc", "#1c7a46", "#b3261e", "#52687c"
X_, Y_, M_, C_, ZWEI = BLAU, "#8a2fa8", ROT, "#a05f00", "#00787a"      # feste Farbrollen in Bild, Formel, Text: x, y, Steigung/Faktor, c/Startwert, zweiter Graph
config.background_color = GRUND
STUMM = os.environ.get("ERKLAER_STUMM") == "1"; TEMPO = 15      # bauen.py stumm: Zeichen je Sekunde, gemessen an den ersten drei Videos
MASS = .00031      # Größe von Latin Modern, geeicht an der Ziffernhöhe der Hausschrift


def sprich(text):
    """Satz -> (WAV-Datei, Dauer). Gesprochen wurde er vorher (sprecher.py). In der stummen Vorschau: Stille, so lang wie der Satz ungefähr dauert."""
    if STUMM:
        d = .5 + len(text) / TEMPO; z = LAGER / f"ton/stille-{round(d * 10)}.wav"; z.parent.mkdir(parents=True, exist_ok=True)
        if not z.exists():
            t = z.with_suffix(f".{os.getpid()}.wav")
            with wave.open(str(t), "wb") as w: w.setparams((1, 2, 24000, 0, "NONE", "")); w.writeframes(bytes(2 * int(2400 * round(d * 10))))
            t.rename(z)
        return str(z), round(d * 10) / 10
    q = sprecher.ton(text); z = LAGER / "ton" / f"{q.stem}-{hashlib.sha256(q.read_bytes()).hexdigest()[:8]}.wav"; z.parent.mkdir(parents=True, exist_ok=True)
    if not z.exists(): t = z.with_suffix(f".{os.getpid()}.wav"); subprocess.run([shutil.which("ffmpeg"), "-y", "-loglevel", "error", "-i", q, t], check=True); t.rename(z)
    with wave.open(str(z)) as w: return str(z), w.getnframes() / w.getframerate()


def hausschrift(t, g, farbe): return Text(t, font=SCHRIFT, font_size=g, color=farbe, weight=BOLD)      # nur für den Schriftzug „Blattwerk“
ZEICHEN = {"−": "-", "·": r"\cdot ", "≠": r"\neq ", "≤": r"\leq ", "≥": r"\geq ", "≈": r"\approx ", "→": r"\to ", "∞": r"\infty ", "±": r"\pm ", "€": r"\text{\euro}", "°": r"^{\circ}", "α": r"\alpha ", "β": r"\beta ", "γ": r"\gamma ", "π": r"\pi ", "μ": r"\mu ", "σ": r"\sigma ", "⊥": r"\perp ", "Φ": r"\Phi ", "τ": r"\tau ", "φ": r"\varphi ", "λ": r"\lambda ", "ω": r"\omega ", "Ω": r"\Omega ", "Δ": r"\Delta ", "ε": r"\varepsilon ", "ϑ": r"\vartheta ", "∼": r"\sim ", "⊙": r"\odot ", "⊗": r"\otimes ", "∥": r"\parallel "}
def latex(t):
    t = re.sub(r"\|[-−](?=[\d\\a-z])", "|{-}", t)      # Punkte wie P(3|−4): kein Abstand vor dem Minus
    """LaTeX -> Vektorpfade, ein Teil je Zeichen in Lesereihenfolge. Weg: pdflatex, pdftocairo. Jeder Satz wird nur einmal gesetzt."""
    z = LAGER / "tex" / (hashlib.sha256(t.encode()).hexdigest()[:20] + ".svg")
    if not z.exists():
        z.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory() as o:
            # vierfach vergrößert gesetzt: pdftocairo rundet auf 1/64 pt, das sieht man sonst
            (pathlib.Path(o) / "a.tex").write_text(r"\documentclass[preview,border=2pt]{standalone}\usepackage[T1]{fontenc}\usepackage{lmodern,amsmath,amssymb,eurosym,pifont,graphicx,icomma}\usepackage{siunitx}\sisetup{locale=DE}\begin{document}\scalebox{4}{" + t + r"}\end{document}", "utf8")
            r = subprocess.run(["/usr/bin/pdflatex", "-interaction=nonstopmode", "-halt-on-error", "a.tex"], cwd=o, capture_output=True, text=True, errors="replace")
            if r.returncode: raise ValueError(t + "\n" + r.stdout[-800:])
            subprocess.run(["/usr/bin/pdftocairo", "-svg", "a.pdf", "a.svg"], cwd=o, check=True); t_ = z.with_suffix(f".{os.getpid()}"); v = (pathlib.Path(o) / "a.svg").read_text("utf8")
            # Manim kennt keine Verweise auf Zeichen (<use>): Pfade direkt einsetzen
            d = dict(re.findall(r'<g id="(glyph[\w-]+)">\s*<path d="([^"]*)"/>', v)); v = re.sub(r"<defs>.*?</defs>", "", v, flags=re.S)
            v = re.sub(r'<use xlink:href="#(glyph[\w-]+)" x="([\d.-]+)" y="([\d.-]+)"/>', lambda m: f'<path transform="translate({m[2]} {m[3]})" d="{d[m[1]]}"/>' if d[m[1]] else "", v); t_.write_text(v, "utf8"); t_.rename(z)
    k = LAGER / f"roh/{z.stem}_{os.getpid()}.svg"      # eigener Name je Satz: Manim merkt sich Dateien nach Namen
    k.parent.mkdir(parents=True, exist_ok=True); shutil.copy(z, k); m = SVGMobject(str(k), height=None, width=None); k.unlink(); return VGroup(*m.family_members_with_points())
def _fertig(m, g, farbe):
    m.scale(g * MASS, about_point=ORIGIN).set_fill(farbe, 1).set_stroke(farbe, .5).move_to(ORIGIN)      # feiner Strich: Latin Modern ist für Bildschirme etwas dünn
    for c in m.submobjects:
        if len(c.get_all_points()) and c.height < .025 and c.width > .1: c.set_stroke(width=2)      # Bruchstriche und Periodenstriche
    return m
ROLLE = {"x": X_, "y": Y_, "m": M_, "a": M_, "c": C_, "b": Y_, "G": C_, "W": Y_, "K": C_, "Z": Y_, "p": M_, "α": X_, "β": Y_, "γ": C_}; _ROLLE = dict(ROLLE)
def rolle(**k):
    ROLLE.clear(); ROLLE.update(_ROLLE | k)
    for i, (t, *_) in enumerate(MUSTER):      # „a=7“ bekommt dieselbe Farbe wie a
        if t[0] in k and t[1] == "=" and "(−?\\d*)x" not in t and t.count("(") == 1: MUSTER[i] = (t, k[t[0]])      # am Anfang von inhalt(): andere Buchstabenfarben nur für dieses Video
# Gleichungen, deren Zahlen von selbst die Farbe ihrer Rolle bekommen (ganze Zeile muss passen, Hochzahlen stehen einfach dahinter)
MUSTER = [(r"y=(−?\d*)x\+?(−?\d+)?", M_, C_), (r"y=(−?\d+)/(\d+)x\+?(−?\d+)", M_, X_, C_), (r"(?:y=)?(−?\d+)·(\(?−?\d+\)?)\+?(−?\d+)=(−?\d+)", M_, X_, C_, Y_), (r"(−?\d+)=(−?\d+)·(\d+)\+c", Y_, M_, X_), (r"(−?\d+)=c", C_), (r"c=(−?\d+)", C_), (r"a=([\d,]+)", M_), (r"x=(−?[\d,]+)", X_)]
def klar(t): return re.sub(r"[\^_{}\s$]", "", re.sub(r"\\sqrt(?=\{)", "√/", re.sub(r"\\[td]?frac\{([^{}]*)\}\{([^{}]*)\}", r"\1/\2", t.replace("{,}", ","))).replace(r"\cdot", "·").replace(r"\approx", "=").replace(r"\log", "log").replace(r"\left", "").replace(r"\right", "").replace(r"\!", "").replace(r"\;", "").replace(r"\sin", "sin").replace(r"\cos", "cos").replace(r"\tan", "tan").replace(r"\ln", "ln").replace(r"\int", "∫").replace(r"\infty", "∞").replace(r"\vec", "→").replace(r"\%", "%").replace(r"\,", "").replace("-", "−"))
def faerbe(m, f):
    for z in m: z.set_fill(f, 1).set_stroke(f, 1)
    return m
def male(m, *paare):
    """Teile eines gesetzten Textes in die Farbe ihrer Rolle: male(t, ("4", C_), ("2", M_)). Dritter Wert: das wievielte Vorkommen (ab 0), None = alle."""
    t = klar(m.t)
    for l in ("ffi", "ffl", "ff", "fi", "fl"): t = t.replace(l, "\0") if len(t) > len(m) else t
    assert len(t) == len(m), (t, len(t), len(m))
    for s, f, *nr in paare:
        o = [k.start() for k in re.finditer(re.escape(s), t)]; assert o, (s, t)
        for k in o if nr == [None] else [o[nr[0] if nr else 0]]: faerbe(m[k:k + len(s)], f)
    return m
def rollen(m, t, muster=MUSTER):
    """Buchstaben und Zahlen einer Gleichung nach ihrer Rolle färben, t: ein Zeichen je Teil von m"""
    for z, c in zip(m, re.sub("log|sin|cos|tan", "···", t)):
        if c in ROLLE: faerbe([z], ROLLE[c])
    if "x3" in t: [faerbe(m[k.start():k.end()], (X_, Y_, C_)[int(k[1]) - 1]) for k in re.finditer("x([123])", t)]      # Koordinaten im Raum
    if t.startswith("f("): faerbe([m[0], m[1], m[t.index(")")]], Y_)
    for k in re.finditer(r"\((−?[\d,e]+)\|(−?[\d,e]+)(?:\|(−?[\d,e]+))?\)", t): [faerbe(m[k.start(i):k.end(i)], f) for i, f in ((1, X_), (2, Y_), (3, C_)) if k[i]]
    for p, *f in muster:
        if k := re.fullmatch(p, t):
            for i, c in enumerate(f, 1):
                if c and k[i]: faerbe(m[k.start(i):k.end(i)], c)
            break
def glieder(*ms):
    """Gleichung mit x: Glieder mit x blau wie die Schachteln, Zahlen ocker wie die Kugeln"""
    for m in ms:
        for k in re.finditer(r"(\d*)x|\d+", klar(m.t)): faerbe(m[k.start():k.end()], X_ if "x" in k[0] else C_)
    return ms[0]
class hebe(Indicate):
    """kurz größer werden, ohne die Farbe zu wechseln: Die Farbe steht für die Rolle"""
    def __init__(self, m, scale_factor=1.3, **k): super().__init__(m, scale_factor=scale_factor, **k)
    def create_target(self): return self.mobject.copy().scale(self.scale_factor)
def spaet(p): return smooth(min(max((p - .6) / .4, 0), 1))      # erst am Ende der Bewegung
def flug(q, z, bogen=.7): return TransformFromCopy(q, z, path_arc=bogen)      # ein Zeichen wandert an seinen neuen Platz
def schick(q, z, bogen=.5):
    """Dinge aus der Zeichnung (oder mehrere Zeichen) fliegen zu z und werden dort zu z. So sieht man, woher ein Teil der Gleichung kommt."""
    r = []
    for m in q if isinstance(q, (list, tuple)) else [q]: c = m.copy(); e = m.copy(); e.scale(min(1, z.height * 1.2 / max(e.height, e.width / 9, 1e-6))).move_to(z); r.append(Transform(c, e, path_arc=bogen, remover=True))
    return r + [FadeIn(z, rate_func=spaet)]
def wird(a, b):
    """Zeile a wird zu Zeile b: Links bleibt links, rechts bleibt rechts. Was bleibt, wandert, was verrechnet wird, verschmilzt."""
    i, j = (next(k for k, c in enumerate(m.t) if c in "=<>≤≥") for m in (a, b)); r = [flug(a[i], b[j], 0)]
    for A, B in ((range(i), range(j)), (range(i + 1, len(a.t)), range(j + 1, len(b.t)))):
        p = [(A[x.a + n], B[x.b + n]) for x in difflib.SequenceMatcher(None, [a.t[k] for k in A], [b.t[k] for k in B], autojunk=False).get_matching_blocks() for n in range(x.size)]
        r += [flug(a[x], b[y], 0) for x, y in p]; neu = [y for y in B if y not in {q for _, q in p}]; alt = [x for x in A if x not in {q for q, _ in p} and a.t[x].isdigit()]
        if neu: z = VGroup(*[b[y] for y in neu]); r += schick([VGroup(*[a[x] for x in alt])], z, 0) if alt else [FadeIn(z)]
    return r
def teil(m, s, nr=0):
    """die Zeichen von s im gesetzten Text m, z. B. teil(aufgabe, "26")"""
    t = m.t
    for l in ("ffi", "ffl", "ff", "fi", "fl"): t = t.replace(l, "\0")
    assert len(t) == len(m), (t, len(t), len(m)); k = -1
    for _ in range(nr + 1): k = t.index(s, k + 1)
    return VGroup(*m[k:k + len(s)])
def ohne(m, *weg): return VGroup(*[c for c in m if not any(c is w for w in weg)])      # nie zwei Bewegungen für dasselbe Zeichen: Es verschwände
def worte(a):
    """gewöhnlicher Text (nicht zwischen $) für LaTeX"""
    for k, v in ZEICHEN.items(): a = a.replace(k, {"−": "--", "€": r"\,\euro{}", "·": "$\\cdot$", "≠": "$\\neq$", "°": r"${}^{\circ}$"}.get(k, v))
    return re.sub(" {2,}", lambda m: r"\hspace*{%.1fem}" % (len(m[0]) * .3), a.replace(" \\,", "\\,")).replace("…", r"\dots{}").replace("✓", r"\ding{51}").replace("✗", r"\ding{55}").replace("%", r"\%")
def text(t, g=34, farbe=DUNKEL, fett=False):
    """Text in Latin Modern. Alles Mathematische steht zwischen $…$."""
    o = t.split("$"); roh_ = list(o); roh = re.sub(r"[\s$]", "", t)
    for i, a in enumerate(o):
        if i % 2:
            for k, v in ZEICHEN.items(): a = a.replace(k, v)
        o[i] = a if i % 2 else worte(a)
    t = "$".join(o); m = _fertig(latex(r"\boldmath\textbf{" + t + "}" if fett else t), g * 1.12, farbe); m.t = roh; i = 0
    for k, a in enumerate(roh_):
        a = klar(a) if k % 2 else re.sub("ffi|ffl|ff|fi|fl", "\0", re.sub(r"\s", "", a)); roh_[k] = (i, a); i += len(a)
    if str(farbe) == DUNKEL and i == len(m):
        for k, a in roh_[1::2]: rollen(m[k:k + len(a)], a)
    return m
def gl(t, g=46, farbe=DUNKEL):
    """Gleichung in einer Zeile, gesetzt mit LaTeX. Buchstaben und Zahlen bekommen die Farbe ihrer Rolle (rollen, male). Die Zeichen sind einzeln ansprechbar: gl("3x + 2")[1] ist das x."""
    o = [c for c in t if c != " "]; r = "".join(ZEICHEN.get(c, c) for c in t); r = re.sub(r"(^|[=<>(]\s*)-", r"\1{-}", r)      # Vorzeichen ohne Abstand
    m = _fertig(latex(f"${r}$"), g, farbe); assert len(o) == len(m), (t, len(o), len(m)); m.t = "".join(o)
    if str(farbe) == DUNKEL: rollen(m, klar(m.t))
    return m
def untereinander(*z, abstand=.78, oben=3.1, mitte=0.0, g=46):
    """Gleichungen so setzen, dass die Gleichheitszeichen untereinander stehen. z: Texte; zurück: Liste von Formeln"""
    r = []
    for i, t in enumerate(z):
        m = gl(t, g); k = next(j for j, c in enumerate(t.replace(" ", "")) if c in "=<>≤≥"); m.move_to([0, 0, 0]); m.shift([mitte - m[k].get_center()[0], oben - i * abstand - m[k].get_center()[1], 0]); r.append(m)
    return r
def umformung(t, neben, x=4.0): return text("$|\\;" + re.sub(r"^([−·:+]) ?", lambda m: "{%s}\\," % m[1], t) + "$", 40, GRAU).move_to([x, neben[0].get_center()[1], 0], aligned_edge=LEFT).match_y(neben)


def lizenzzeichen(h=.25, farbe=GRAU):
    """CC BY-NC-SA 4.0 als kleine Zeichen: Creative Commons, Name nennen, nicht kommerziell (Euro), gleiche Bedingungen"""
    def kreis(*m): return VGroup(Circle(1, color=farbe, stroke_width=2.2), *m)
    st = dict(color=farbe, stroke_width=2.6); c = lambda x: Arc(.3, PI * .28, PI * 1.44, arc_center=[x, 0, 0], **st); voll = dict(fill_color=farbe, fill_opacity=1, stroke_width=0)
    cc = kreis(c(-.34), c(.4)); by = kreis(Circle(.17, **voll).move_to(UP * .56), RoundedRectangle(width=.62, height=.56, corner_radius=.1, **voll).move_to(UP * .04), Rectangle(width=.34, height=.62, **voll).move_to(DOWN * .4))
    nc = kreis(Arc(.5, PI * .28, PI * 1.44, arc_center=[.12, 0, 0], **st), Line([-.62, .15, 0], [.2, .15, 0], **st), Line([-.62, -.15, 0], [.2, -.15, 0], **st), Line([-.71, .71, 0], [.71, -.71, 0], **st))
    sa = kreis(Arc(.5, PI * .9, -PI * 1.6, **st), Polygon([-.76, .2, 0], [-.2, .2, 0], [-.48, -.16, 0], **voll))
    z = VGroup(cc, by, nc, sa).arrange(RIGHT, buff=.28).scale_to_fit_height(h); return VGroup(z, text("CC BY-NC-SA 4.0", 13.5, farbe).next_to(z, RIGHT, buff=.12)).to_corner(DL, buff=.16).set_z_index(9)


class Erklaervideo(Scene):
    """nummer: Lektion, titel, kurz: was man danach kann, code: Mediencode aus blattwerk-inhalt/medien/codes.json"""
    nummer = titel = kurz = code = ""
    def construct(self):
        rolle(); self.spur = []; self.lizenz = lizenzzeichen(); self.add(self.lizenz); self.vorspann(); self.inhalt(); self.abspann(); self.untertitel()
    # ------------------------------------------------ Sprecher
    def sag(self, satz, *anim, unter=None, pause=.35, takt=.5):
        """satz: so, wie er gesprochen wird („drei x“). unter: abweichender Untertitel („3x“). takt: so lange dauert jede Animation mindestens, auch über den Satz hinaus."""
        datei, d = sprich(satz); t0 = self.time; self.add_sound(datei); n = len(anim); self.spur.append((t0, t0 + d, unter or satz))
        for i, a in enumerate(anim):
            a = a if isinstance(a, (list, tuple)) else [a]; rest = t0 + d * (i + 1) / n - self.time; z = min(max(rest, takt), 1.4); self.play(*a, run_time=z)
            if (r := t0 + d * (i + 1) / n - self.time) > .05: self.wait(r)
        if (r := t0 + d + pause - self.time) > .05: self.wait(r)
    def untertitel(self):
        z = lambda s: f"{int(s // 3600):02d}:{int(s % 3600 // 60):02d}:{s % 60:06.3f}"; aus = ["WEBVTT", ""]
        for a, b, t in self.spur:
            k = -(-len(t) // 84); ziel, zeilen = len(t) / k, [""]      # gleich lange Teile, damit am Ende kein einzelnes Wort übrig bleibt
            for x in t.split(): zeilen[-1:] = [zeilen[-1] + " " + x if zeilen[-1] else x] if len(zeilen) == k or len(zeilen[-1]) + len(x) / 2 < ziel else [zeilen[-1], x]
            n, v = sum(map(len, zeilen)), a
            for y in zeilen: e = v + (b - a) * len(y) / n; aus += [f"{z(v)} --> {z(e)}", y, ""]; v = e
        (LAGER / "fertig").mkdir(parents=True, exist_ok=True); (LAGER / f"fertig/{type(self).__name__}{'_stumm' if STUMM else ''}.vtt").write_text("\n".join(aus), "utf8")
    # ------------------------------------------------ Vorspann und Abspann
    def figur(self, h=3.4):
        """Das Blattwerk-Blatt. Teile in Zeichenreihenfolge: Schatten, Beine, linker Arm, rechter Arm, Stift (2), Blatt …"""
        z = LAGER / f"roh/figur_{os.getpid()}.svg"; z.parent.mkdir(parents=True, exist_ok=True); shutil.copy(BW / "src/logo/figur_winkt.svg", z)     # Manim schreibt eine Zwischendatei daneben
        m = SVGMobject(str(z), height=h); z.unlink(); return m
    def schriftzug(self, h=.9):
        m = VGroup(*hausschrift("Blatt", 72, DUNKEL), *hausschrift("werk", 72, GRUEN)); a, b = VGroup(*m[:5]), VGroup(*m[5:]); b.next_to(a, RIGHT, buff=.05, aligned_edge=DOWN); return VGroup(a, b).scale_to_fit_height(h)
    def vorspann(self):
        """Ohne Sprecher: Das Blatt landet, sein Stift schreibt „Blattwerk“ auf Heftlinien, unterstreicht „erklärt“ und kommt zurück in die Hand."""
        q = text(sprecher.NACHWEIS, 13.5, GRAU).next_to(self.lizenz, UP, buff=.14, aligned_edge=LEFT)      # Herkunft und Lizenz der Stimme
        f = self.figur().move_to([-3.3, .1, 0]); schatten, rest = f[0].set_opacity(.14), VGroup(*f[1:]); arm = VGroup(*f[3:6]); gelenk = f[3].get_corner(DL); s = self.schriftzug(1.05).next_to(f, RIGHT, buff=.75).shift(UP * .45)
        unter = text("erklärt", 54, DUNKEL).next_to(s, DOWN, buff=.42, aligned_edge=RIGHT); ziel = rest.get_center(); grund = s[0][0].get_bottom()[1]; hoch = s[0][0].height
        linien = VGroup(*[Line([s.get_left()[0] - .3, y, 0], [s.get_right()[0] + .3, y, 0], color=BLAU, stroke_width=1.5, stroke_opacity=.35) for y in (grund + hoch, grund)])
        marker = ArcBetweenPoints(unter.get_corner(DL) + [-.14, .2, 0], unter.get_corner(DR) + [.16, .26, 0], angle=.07, color=GELB, stroke_width=30, stroke_opacity=.75)
        rest.shift(UP * 7); self.play(rest.animate(rate_func=rate_functions.ease_in_quad).move_to(ziel), GrowFromCenter(schatten), FadeIn(q), run_time=.5)
        fuss = rest.get_bottom(); self.play(rest.animate.stretch(.88, 1, about_point=fuss), run_time=.1); self.play(rest.animate(rate_func=rate_functions.ease_out_back).stretch(1 / .88, 1, about_point=fuss), run_time=.28)
        stift = VGroup(f[4], f[5]); heim = stift.copy(); spitze = max(heim[1].points, key=lambda p: np.linalg.norm(p - heim[0].get_center())).copy(); SCHREIB = PI * .93
        def halte(m, punkt, w): m.become(heim.copy().rotate(w, about_point=spitze).shift(np.array(punkt) - spitze))      # Spitze auf den Punkt, um w gedreht
        def fliege(a, b, wa, wb, bogen=.5): return UpdateFromAlphaFunc(stift, lambda m, t: halte(m, a + (b - a) * smooth(t) + UP * bogen * np.sin(PI * smooth(t)), wa + (wb - wa) * smooth(t)), rate_func=linear)
        def schreibe(zeichen, dauer, strich):
            """Umriss für Umriss, der Stift fährt mit; jedes Zeichen füllt sich, sobald er weiter ist"""
            n = len(zeichen); l, r, u, o = zeichen.get_left()[0], zeichen.get_right()[0], zeichen.get_bottom()[1], zeichen.get_top()[1]
            weg = lambda t: np.array([l + (r - l) * t, (u + o) / 2 - (o - u) * .36 * np.cos(TAU * n * t), 0])
            return weg, [LaggedStart(*[DrawBorderThenFill(b, stroke_width=strich, stroke_color=b.get_fill_color()) for b in zeichen], lag_ratio=.3, run_time=dauer * 1.22),
                         UpdateFromAlphaFunc(stift, lambda m, t: halte(m, weg(min(t * 1.22, 1)), SCHREIB), rate_func=linear, run_time=dauer * 1.22)]
        wort = VGroup(*s[0], *s[1]); stift.set_z_index(5); w1, a1 = schreibe(wort, 1.35, 3); w2, a2 = schreibe(unter, .6, 2)
        self.play(fliege(spitze, w1(0), 0, SCHREIB, .9), *[Create(x) for x in linien], run_time=.5); self.play(*a1)
        self.play(fliege(w1(1), w2(0), SCHREIB, SCHREIB, 0), FadeOut(linien), run_time=.22); self.play(*a2)
        a, b = marker.get_start(), marker.get_end(); marker.set_z_index(-1); self.play(fliege(w2(1), a, SCHREIB, SCHREIB, 0), run_time=.2)
        self.play(Create(marker, rate_func=smooth), UpdateFromAlphaFunc(stift, lambda m, t: halte(m, marker.point_from_proportion(0) if t == 0 else a + (b - a) * smooth(t), SCHREIB), rate_func=linear), run_time=.4)
        self.play(fliege(b, spitze, SCHREIB, TAU, .9), LaggedStart(*[z.animate(rate_func=there_and_back).shift(UP * .12) for z in wort], lag_ratio=.12), run_time=.65); stift.become(heim).set_z_index(0)
        self.play(Rotate(arm, .32, about_point=gelenk, rate_func=there_and_back), run_time=.5); self.wait(.25); unter = VGroup(marker, unter)
        t = VGroup(text(self.nummer, 34, BLAU, True), text(self.titel, 52, DUNKEL, True)).arrange(DOWN, buff=.35); t[1].scale_to_fit_width(min(12.4, t[1].width)); t.arrange(DOWN, buff=.35)
        marke = VGroup(schatten, rest)
        self.play(FadeOut(VGroup(s, unter), shift=UP * .3), run_time=.3); self.play(marke.animate.scale(.3).to_corner(DR, buff=.3), FadeIn(t, shift=UP * .4), run_time=.7); self.remove(marke, schatten, rest); self.marke = marke; self.add(marke)
        self.sag(sprecher.titelsatz(self.titel), unter=self.titel, pause=.5); self.play(FadeOut(t, shift=UP * .4), FadeOut(q), run_time=.5)
    def bleibt(self, m): return m in (self.marke, self.lizenz) or m in self.marke or m in self.lizenz      # steht das ganze Video über im Bild
    def abspann(self):
        self.play(*[FadeOut(m) for m in self.mobjects if not self.bleibt(m)], run_time=.6)
        t = VGroup(text("Mehr üben in Blattwerk:", 36, GRAU), text(self.nummer, 84, BLAU, True), text("Dieses Video noch einmal: Mediencode \\textbf{" + self.code + "}", 32, GRAU)).arrange(DOWN, buff=.45)
        s = sprecher.schluss(self.nummer); self.sag(s, FadeIn(t, shift=UP * .3), unter=s.split("unter der")[0] + f"unter {self.nummer}.", pause=1)
        self.play(FadeOut(t), FadeOut(self.marke), run_time=.6)
    def leere(self, *behalten): self.play(*[FadeOut(m) for m in self.mobjects if not self.bleibt(m) and m not in behalten], run_time=.6)
    def merke(self, kopf, *zeilen):
        """Merkkasten, Zeilen erscheinen einzeln über das Ergebnis"""
        k = text(kopf, 38, DUNKEL, True); z = VGroup(*[t if isinstance(t, Mobject) else text(t, 32) for t in zeilen]).arrange(DOWN, buff=.38, aligned_edge=LEFT); g = VGroup(k, z).arrange(DOWN, buff=.45, aligned_edge=LEFT)
        r = RoundedRectangle(width=g.width + 1, height=g.height + .9, corner_radius=.25, fill_color=WHITE, fill_opacity=1, stroke_color=HELL, stroke_width=3).move_to(g); b = Line(r.get_corner(UL) + DOWN * .25, r.get_corner(DL) + UP * .25, color=GELB, stroke_width=12)
        VGroup(r, b, g).move_to(UP * .3); return VGroup(r, b, k), z
    def denkpause(self, s=5):
        """Ring, der abläuft: Zeit zum Selberrechnen"""
        k = Circle(.42, color=HELL, stroke_width=10).move_to([5.9, 3.1, 0]); a = Arc(.42, PI / 2, -TAU, color=BLAU, stroke_width=10, arc_center=k.get_center()); self.play(FadeIn(k), FadeIn(a), run_time=.3); self.play(Uncreate(a, rate_func=linear), run_time=s); self.play(FadeOut(k), run_time=.2)


class Waage(VGroup):
    """Balkenwaage. links/rechts: (Schachteln, Kugeln). kippe(w) neigt sie (w > 0: rechts unten)."""
    def __init__(self, links, rechts, y=-2.55):
        super().__init__(); self.w = 0; self.y = y; c = dict(color=DUNKEL, stroke_width=6)
        self.fuss = VGroup(Polygon([-.55, y - .95, 0], [.55, y - .95, 0], [0, y, 0], fill_color=GELB, fill_opacity=1, **c), Line([-1.2, y - .95, 0], [1.2, y - .95, 0], **c)); self.balken = Line([-3.6, y, 0], [3.6, y, 0], color=DUNKEL, stroke_width=9)
        self.seiten = []
        for sx, (n, k) in ((-1, links), (1, rechts)):
            x = sx * 3.6; teller = VGroup(Line([x, y, 0], [x, y + .5, 0], **c), Line([x - 2.1, y + .5, 0], [x + 2.1, y + .5, 0], color=DUNKEL, stroke_width=9)); s = [self.schachtel() for _ in range(n)]; q = [Circle(.19, color=DUNKEL, stroke_width=3, fill_color=GELB, fill_opacity=1) for _ in range(k)]
            self.ordne(s, q, x, y + .55); self.seiten.append({"x": x, "teller": teller, "s": s, "k": q}); self.add(teller, *s, *q)
        self.add(self.balken, self.fuss)
    def schachtel(self):
        r = RoundedRectangle(width=.82, height=.82, corner_radius=.1, fill_color=BLAUHELL, fill_opacity=1, stroke_color=BLAU, stroke_width=4); return VGroup(r, gl("x", 46).move_to(r))
    def plaetze(self, n, k, x, y):
        sp = -(-k // 2) if k > 3 else k; b = n * .92 + (.15 if n and k else 0) + sp * .42; l = x - b / 2
        return [[l + .46 + i * .92, y + .43, 0] for i in range(n)], [[l + n * .92 + (.15 if n else 0) + .21 + (i % sp) * .42, y + .21 + (i // sp) * .4, 0] for i in range(k)]
    def ordne(self, s, q, x, y):
        a, b = self.plaetze(len(s), len(q), x, y)
        for m, p in zip(s + q, a + b): m.move_to(p)
    def kippe(self, w):
        d = w - self.w; self.w = w; h = 3.6 * np.sin(d); r = [Rotate(self.balken, -d, about_point=[0, self.y, 0])]
        for i, s in enumerate(self.seiten): r.append(VGroup(s["teller"], *s["s"], *s["k"]).animate.shift([0, h if i == 0 else -h, 0]))
        return r
    def nimm(self, i, s=0, k=0):
        """Teile von Seite i (0 links, 1 rechts) wegnehmen; zurück: (Animationen, weggenommene Teile)"""
        S = self.seiten[i]; weg = S["s"][len(S["s"]) - s:] + S["k"][len(S["k"]) - k:]; S["s"] = S["s"][:len(S["s"]) - s]; S["k"] = S["k"][:len(S["k"]) - k]; self.remove(*weg); return [FadeOut(m, shift=UP * 1.2) for m in weg], weg
    def ruecke(self):
        r = []
        for i, S in enumerate(self.seiten):
            a, b = self.plaetze(len(S["s"]), len(S["k"]), S["x"], self.y + .55); r += [m.animate.move_to(p) for m, p in zip(S["s"] + S["k"], a + b)]
        return r
