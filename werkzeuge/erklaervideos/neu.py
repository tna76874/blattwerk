"""neu.py: Grundgerüst für ein neues Video. neu("M7-4.1", "Titel", "kurz", rumpf) schreibt vorbereitet/m7_4_1.py und rechnet den Mediencode aus."""
import pathlib, sys
W = pathlib.Path(__file__).resolve().parent; M = W.parents[2] / "blattwerk-inhalt/werkzeuge/medien"
def neu(nr, titel, kurz, rumpf):
    sys.path.insert(0, str(M)); import codes; n = nr.replace("-", "_").replace(".", "_"); c = codes.neuer("erklaervideo " + nr, {x["code"] for x in codes.register()})
    (W / f"vorbereitet/{n.lower()}.py").write_text(f'"""{nr} {titel}"""\nfrom graphen import *\n\n\nclass {n}(Erklaervideo):\n    nummer, titel = "{nr}", "{titel}"\n    kurz, code = "{kurz}", "{c}"\n\n    def inhalt(self):\n' + rumpf.strip("\n") + "\n", "utf8")
