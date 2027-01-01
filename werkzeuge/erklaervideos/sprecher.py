"""sprecher.py [M7_2_1 …]: schreibt für jeden Satz der Videos einen Auftrag nach SPRACHE/stuecke und meldet, welcher Ton noch fehlt.
Gesprochen wird dort mit sprechen.py (sprache/LIESMICH.md). Der fertige Ton liegt danach neben seinem Auftrag.
SPRACHE ist blattwerk-inhalt/sprache neben diesem Repo, sonst die Umgebungsvariable SPRACHE."""
import ast, hashlib, json, os, pathlib, re, sys
W = pathlib.Path(__file__).resolve().parent; STUECKE = pathlib.Path(os.environ.get("SPRACHE", W.parents[2] / "blattwerk-inhalt/sprache")) / "stuecke"; SPRACHE = "German"
_l = json.loads((STUECKE.parent / "stimmen.json").read_text("utf8")); STIMME = _l["aktiv"]; NACHWEIS = _l["stimmen"][STIMME]["nachweis"]      # gewechselt wird mit SPRACHE/stimme.py nimm NAME
SCHLUSS = "Jetzt bist du dran. Aufgaben dazu findest du in Blattwerk unter der Nummer auf deinem Blatt."
SCHLUSS_SIE = "Jetzt sind Sie dran. Aufgaben dazu finden Sie in Blattwerk unter der Nummer auf Ihrem Blatt."
def schluss(n): return SCHLUSS_SIE if re.match("[A-Z]+J", n) else SCHLUSS      # in der Kursstufe wird gesiezt
def name(text, stimme=None):
    k = text.lower()
    for a, b in zip("äöüß", ("ae", "oe", "ue", "ss")): k = k.replace(a, b)
    return re.sub(r"[^a-z0-9]+", "-", k)[:40].strip("-") + "-" + hashlib.sha256(f"{stimme or STIMME}|{text}".encode()).hexdigest()[:10]
def ton(text, stimme=None): return STUECKE / f"{name(text, stimme)}.flac"
def auftrag(s, fuer, stimme=None):
    p = ton(s, stimme).with_suffix(".json"); t = json.dumps({"text": s, "sprache": SPRACHE, "stimme": stimme or STIMME, "fuer": fuer}, ensure_ascii=False, indent=1) + "\n"
    if not p.exists() or p.read_text("utf8") != t: p.write_text(t, "utf8")
def titelsatz(t): return t if t[-1] in "?!" else t + "."


def quelle(n):
    """W oder vorbereitet/: Dort warten Videos, deren Ton noch fehlt."""
    p = W / f"{n.lower()}.py"; return p if p.exists() else W / "vorbereitet" / p.name
def kette(n):
    """n und, wenn das Video nur unter anderer Nummer wiederkehrt (class M8_1_1(M7_4_1)), seine Vorlage"""
    m = re.search(r"^class \w+\(([A-Z]+\d*_\d+_\d+)\)", quelle(n).read_text("utf8"), re.M); return [n] + (kette(m[1]) if m else [])
def saetze(n):
    """der Titel und alle fest geschriebenen Sätze in sag("…"), in der Reihenfolge des Videos"""
    q = quelle(n).read_text("utf8"); S = [titelsatz(re.search(r'nummer, titel = ".*?", "(.*?)"', q)[1])]
    A = [k for k in ast.walk(ast.parse(quelle(kette(n)[-1]).read_text("utf8"))) if isinstance(k, ast.Call) and isinstance(k.func, ast.Attribute) and k.func.attr == "sag"]
    for k in sorted(A, key=lambda k: (k.lineno, k.col_offset)):
        if not isinstance(k.args[0], ast.Constant): raise SystemExit(f"{n}, Zeile {k.lineno}: sag() braucht einen festen Satz")
        S.append(k.args[0].value)
    return S + [schluss(n)]
def videos(): return sorted(p.stem.upper() for o in (W, W / "vorbereitet") for p in o.glob("[a-z]*_*_*.py"))


def auftraege():
    """Aufträge aller Videos schreiben; was nie gesprochen wurde und nicht mehr gebraucht wird, verschwindet."""
    STUECKE.mkdir(parents=True, exist_ok=True); fuer = {}
    for n in videos():
        for s in saetze(n):
            if n not in fuer.setdefault(s, []): fuer[s].append(n)
    for s, v in fuer.items(): auftrag(s, v)
    gut = {ton(s).stem for s in fuer}
    for p in STUECKE.glob("*.json"):
        if not p.name.endswith(".pruefung.json") and p.stem not in gut and not p.with_suffix(".flac").exists():
            d = json.loads(p.read_text("utf8"))
            if all(re.fullmatch(r"[A-Z]+\d+_\d+_\d+", x) for x in d.get("fuer", [])): p.unlink()      # nur eigene, andere Werkzeuge dürfen hier auch Aufträge ablegen


def fehlt(namen): return list(dict.fromkeys(s for n in namen for s in saetze(n) if not ton(s).exists()))


if __name__ == "__main__":
    auftraege(); namen = sys.argv[1:] or videos(); offen = fehlt(namen); alle = {s for n in namen for s in saetze(n)}
    print(f"{len(alle) - len(offen)} von {len(alle)} Sätzen sind gesprochen.")
    for s in alle:
        p = ton(s).with_suffix(".pruefung.json")
        if p.exists() and (d := json.loads(p.read_text("utf8")))["anhoeren"]: print(f"  ANHÖREN: {ton(s).name}\n    soll: {s}\n    verstanden: {d['verstanden']}")
    if offen: print("Es fehlen noch:", *[f"  {s}" for s in offen], "Jetzt blattwerk-inhalt/sprache/sprechen.py laufen lassen.", sep="\n"); sys.exit(1)
