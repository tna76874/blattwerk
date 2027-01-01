"""neu.py: Grundgerüst für ein neues Video. neu("M7-4.1", "Titel", "kurz", rumpf, modul) schreibt vorbereitet/m7_4_1.py und rechnet den Mediencode aus.
wieder("M8-1.1", "M7_4_1"): dasselbe Video unter einer zweiten Nummer, wenn zwei Klassen dasselbe Thema haben. Die Töne gelten für beide."""
import pathlib, re, sys
W = pathlib.Path(__file__).resolve().parent; M = W.parents[2] / "blattwerk-inhalt/werkzeuge/medien"
def _schreibe(nr, titel, kurz, modul, basis, rumpf):
    sys.path.insert(0, str(M)); import codes; n = nr.replace("-", "_").replace(".", "_"); z = W / f"vorbereitet/{n.lower()}.py"
    da = {x["code"] for x in codes.register()} | {c for p in (W / "vorbereitet").glob("*.py") if p != z for c in re.findall(r'kurz, code = ".*?", "(.*?)"', p.read_text("utf8"))}; c = codes.neuer("erklaervideo " + nr, da)
    z.write_text(f'"""{nr} {titel}"""\nfrom {modul} import *\n\n\nclass {n}({basis}):\n    nummer, titel = "{nr}", "{titel}"\n    kurz, code = "{kurz}", "{c}"\n' + rumpf, "utf8")
def neu(nr, titel, kurz, rumpf, modul="geometrie"): _schreibe(nr, titel, kurz, modul, "Erklaervideo", "\n    def inhalt(self):\n" + rumpf.strip("\n") + "\n")
def wieder(nr, basis):
    q = next(p for p in (W / f"{basis.lower()}.py", W / f"vorbereitet/{basis.lower()}.py") if p.exists()).read_text("utf8"); _schreibe(nr, re.search(r'nummer, titel = ".*?", "(.*?)"', q)[1], re.search(r'kurz, code = "(.*?)"', q)[1], basis.lower(), basis, "")
