"""neu.py: Grundgerüst für ein neues Video. neu("M7-4.1", "Titel", "kurz", rumpf, modul) schreibt vorbereitet/m7_4_1.py und rechnet den Mediencode aus. Informatik hat keinen Buchstaben: „7-1.1“ wird zu i7_1_1.py, „J1-1.1“ zu ij1_1_1.py.
wieder("M8-1.1", "M7_4_1"): dasselbe Video unter einer zweiten Nummer, wenn zwei Klassen dasselbe Thema haben. Die Töne gelten für beide."""
import pathlib, re, sys, textwrap
W = pathlib.Path(__file__).resolve().parent; M = W.parents[2] / "blattwerk-inhalt/werkzeuge/medien"
def _schreibe(nr, titel, kurz, modul, basis, rumpf):
    sys.path.insert(0, str(M)); import codes; n = ("I" if re.match(r"\d|J", nr) else "") + nr.replace("-", "_").replace(".", "_"); z = W / f"vorbereitet/{n.lower()}.py"
    da = {x["code"] for x in codes.register()} | {c for p in (W / "vorbereitet").glob("*.py") if p != z for c in re.findall(r'kurz, code = ".*?", "(.*?)"', p.read_text("utf8"))}; c = codes.neuer("erklaervideo " + nr, da)
    z.write_text(f'"""{nr} {titel}"""\nfrom {modul} import *\n\n\nclass {n}({basis}):\n    nummer, titel = "{nr}", "{titel}"\n    kurz, code = "{kurz}", "{c}"\n' + rumpf, "utf8")
def neu(nr, titel, kurz, rumpf, modul="geometrie"): _schreibe(nr, titel, kurz, modul, "Erklaervideo", "\n    def inhalt(self):\n" + rumpf.strip("\n") + "\n")
def wieder(nr, basis):
    q = next(p for p in (W / f"{basis.lower()}.py", W / f"vorbereitet/{basis.lower()}.py") if p.exists()).read_text("utf8"); _schreibe(nr, re.search(r'nummer, titel = ".*?", "(.*?)"', q)[1], re.search(r'kurz, code = "(.*?)"', q)[1], basis.lower(), basis, "")
def _sag(r):
    """SAG("… 7 · 6 …", a, b) wird zu self.sag("… sieben mal sechs …", a, b, unter="… 7 · 6 …")"""
    from worte import beide; aus = ""
    while m := re.search(r'(?<![\w.])SAG\("((?:[^"\\]|\\.)*)"', r):
        g, z = beide(m[1]); i, t, q = m.end(), 1, None
        while t:
            c = r[i]
            if q: i += c == "\\"; q = None if r[i] == q and c != "\\" else q
            elif c in "\"'": q = c
            else: t += (c in "([{") - (c in ")]}")
            i += 1
        aus += r[:m.start()] + f'self.sag("{g}"' + r[m.end():i - 1] + (f', unter="{z}"' if z != g else "") + ")"; r = r[i:]
    return aus + r
def video(nr, titel, kurz, rumpf, modul="bausteine", basis="Video"):
    """Kurzschrift: T("Überschrift"), SAG(…) mit Ziffern, HEFT("Aufgabe", …), PAUSE, K("Merktitel", …) gibt k und m. Der Rumpf steht ganz links."""
    r = _sag(textwrap.dedent(rumpf).strip("\n")); r = re.sub(r"^T\(", "self.teil(", r, flags=re.M); r = re.sub(r"^HEFT\(", "self.heft(", r, flags=re.M); r = re.sub(r"\bPAUSE\b", "self.denkpause()", r); r = re.sub(r"^K\(", "k, m = self.kasten(", r, flags=re.M)
    _schreibe(nr, titel, kurz, modul, basis, "\n    def inhalt(self):\n" + textwrap.indent(r, " " * 8) + "\n")
def physik(nr, titel, kurz, rumpf): video(nr, titel, kurz, rumpf, "physik", "Physik")
