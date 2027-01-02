"""pruefe.py [bilder] [M7_3_1 …]: läuft ohne Rendern durch jede Szene (wenige Sekunden je Video) und meldet Fehler im Code, Dinge außerhalb des Bildes und sich überdeckende Texte.
„bilder“ legt dazu Bögen mit dem Bild nach jedem Satz nach lager/boegen/. Geprüft wird nach jedem Satz. Ohne Namen: alle Videos aus vorbereitet/. Ersetzt nicht das Ansehen (bauen.py stumm)."""
import importlib, os, sys, traceback
os.environ["ERKLAER_STUMM"] = "1"; import sprecher; W = sprecher.W; sys.path[:0] = [str(W), str(W / "vorbereitet")]
from rahmen import *
def pruefe(n, bilder=False):
    B = []
    config.media_dir = str(sprecher.W / "lager/roh" / f"pruefe_{n}"); config.dry_run = True; config.disable_caching = True; config.verbosity = "ERROR"; config.progress_bar = "none"; config.frame_rate = 1
    S = getattr(importlib.import_module(n.lower()), n); alt, aus, zeit = S.sag, [], []
    def gesetzt(m):      # gesetzte Texte: haben .t
        return [m] if hasattr(m, "t") else [x for k in m.submobjects for x in gesetzt(k)]
    pause = S.denkpause; S.denkpause = lambda self, *a: (aus.extend(f"unter dem Ring der Denkpause: {x.t}" for m in self.mobjects for x in gesetzt(m) if len(x) and x.get_right()[0] > 5.4 and x.get_top()[1] > 2.6), pause(self, *a))
    def sag(self, satz, *a, **k):
        alt(self, satz, *a, **k)
        if bilder: self.renderer.update_frame(self, ignore_skipping=True); B.append(self.renderer.camera.get_image().convert("RGB").resize((620, 349)))
        T = [x for m in self.mobjects for x in gesetzt(m) if len(x) and any(z.get_fill_opacity() > 0 for z in x)]
        for m in self.mobjects:
            if m.width and (m.get_left()[0] < -7.05 or m.get_right()[0] > 7.05 or m.get_top()[1] > 3.97 or m.get_bottom()[1] < -3.97): aus.append(f"ragt hinaus nach „{satz[:50]}“: {getattr(m, 't', type(m).__name__)} x {m.get_left()[0]:.1f}…{m.get_right()[0]:.1f} y {m.get_bottom()[1]:.1f}…{m.get_top()[1]:.1f}")
        for a in T:
            if (k := getattr(self, "marke", None)) and a.get_right()[0] > k.get_left()[0] and a.get_bottom()[1] < k.get_top()[1] - .1: aus.append(f"am Maskottchen nach „{satz[:50]}“: {a.t}")
        z = self.lizenz; eigen = {id(x) for x in z.get_family()}
        for m in {id(x): x for q in self.mobjects for x in q.get_family()}.values():
            if isinstance(m, VMobject) and id(m) not in eigen and len(m.points) and max(m.get_fill_opacity(), m.get_stroke_opacity()) > 0 and m.get_left()[0] < z.get_right()[0] and m.get_bottom()[1] < z.get_top()[1]: aus.append(f"auf der Lizenz nach „{satz[:50]}“: {type(m).__name__} bis y {m.get_bottom()[1]:.2f}, ab x {m.get_left()[0]:.1f}"); break
        N = [m for q in self.mobjects for m in q.get_family() if type(m).__name__ == "Netz"]
        for q in N:
            (l, u, _), (r, o, _) = q.p(q.x[0], q.y[0]), q.p(q.x[1], q.y[1]); eigen = {id(x) for x in gesetzt(q)}
            for a in T:
                if id(a) not in eigen and a.z_index < 1 and min(a.get_right()[0], r) - max(a.get_left()[0], l) > .05 and min(a.get_top()[1], o) - max(a.get_bottom()[1], u) > .05: aus.append(f"liegt im Koordinatensystem nach „{satz[:50]}“: {a.t}")
        for i, a in enumerate(T):
            for b in T[i + 1:]:
                u, v = min(a.get_right()[0], b.get_right()[0]) - max(a.get_left()[0], b.get_left()[0]), min(a.get_top()[1], b.get_top()[1]) - max(a.get_bottom()[1], b.get_bottom()[1])
                if u > .05 and v > .05: aus.append(f"überdeckt nach „{satz[:50]}“: {a.t} / {b.t}")
    S.sag = sag
    try: s = S(); s.render(); zeit.append(s.time)
    except Exception: aus.append(traceback.format_exc(limit=-3))
    O = W / "lager/boegen"; O.mkdir(parents=True, exist_ok=True)
    for i in range(0, len(B), 12):
        from PIL import Image
        q = B[i:i + 12]; g = Image.new("RGB", (3 * 626, -(-len(q) // 3) * 355)); [g.paste(b, (j % 3 * 626, j // 3 * 355)) for j, b in enumerate(q)]; g.save(O / f"{n}_{i // 12 + 1}.png")
    return [f"{n}: {len(dict.fromkeys(aus))} Hinweise" + (f", {zeit[0] / 60:.1f} min" if zeit else "")] + ["  " + x for x in dict.fromkeys(aus)]
if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if x != "bilder"]
    for n in a or sorted(p.stem.upper() for p in (W / "vorbereitet").glob("*.py")): print("\n".join(pruefe(n, "bilder" in sys.argv)), flush=True)
