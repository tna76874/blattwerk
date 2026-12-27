"""Das Aussehen der Welt im Stil von Blattwerk: flächige, freundliche Blöcke, Figuren, Leiste und Fenster.
Aufruf: python gestalt.py ORDNER_VON_MINETEST_GAME  (braucht Pillow). Schreibt nach texturen/, die Ergebnisse liegen im Repo, packen.sh legt sie über das Spiel.
Handgemachte Blöcke zeichnet dieses Skript neu (MIT). Alle übrigen sind geglättete Fassungen der Bilder aus Minetest Game und bleiben unter deren Lizenz (CC BY-SA)."""
import colorsys, glob, os, random, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
ZIEL = Path(__file__).with_name("texturen"); PROG = Path(__file__).with_name("programm"); SPIEL = Path(sys.argv[1]); N = 32
DK = "#17324d"; GELB = "#ffc83d"; HELL = "#eef5fb"
rgb = lambda f: tuple(int(f[i:i + 2], 16) for i in (1, 3, 5)); eigen = set()
def ton(f, k): r = rgb(f) if isinstance(f, str) else f; return tuple(max(0, min(255, round(c * k if k <= 1 else c + (255 - c) * (k - 1)))) for c in r[:3])
def ab(name, b): eigen.add(name); b.save(ZIEL / f"{name}.png", optimize=True)
def flaeche(f, n=N): return Image.new("RGBA", (n, n), rgb(f) if isinstance(f, str) else f)
def punkt(d, x, y, r, f, n=N):
    """Runder Fleck, der über den Rand hinaus nahtlos weitergeht."""
    for dx in (-n, 0, n):
        for dy in (-n, 0, n): d.ellipse([x + dx - r, y + dy - r, x + dx + r, y + dy + r], fill=f)
def fleckig(f, saat, viele=9, k=(.93, 1.16), r=(1, 3)):
    z = random.Random(saat); b = flaeche(f); d = ImageDraw.Draw(b)
    for i in range(viele): punkt(d, z.randrange(N), z.randrange(N), z.uniform(*r), ton(f, k[i % 2]))
    return b
def rand(b, f, hell=1.28, dunkel=.84):
    d = ImageDraw.Draw(b); n = b.width - 1; d.line([0, n, 0, 0, n, 0], fill=ton(f, hell)); d.line([0, n, n, n, n, 0], fill=ton(f, dunkel)); return b

def bretter(f):
    b = flaeche(f); d = ImageDraw.Draw(b)
    for i in range(4):
        y = i * 8; d.rectangle([0, y, 31, y + 7], fill=ton(f, (1.0, 1.1, .96, 1.05)[i])); d.line([0, y + 7, 31, y + 7], fill=ton(f, .74)); d.line([0, y, 31, y], fill=ton(f, 1.25)); x = (9, 24, 4, 18)[i]; d.line([x, y, x, y + 7], fill=ton(f, .74))
        d.line([(x + 6) % 26, y + 4, (x + 6) % 26 + 5, y + 4], fill=ton(f, .86))
    return b
def rinde(f, saat):
    b = flaeche(f); d = ImageDraw.Draw(b); z = random.Random(saat)
    for x in range(0, 32, 4):
        d.rectangle([x, 0, x + 3, 31], fill=ton(f, z.choice((.9, 1, 1.1)))); y = z.randrange(26); d.line([x + 1, y, x + 1, y + 6], fill=ton(f, .74), width=2)
    return b
def ringe(f, holz):
    b = flaeche(f); d = ImageDraw.Draw(b); d.rounded_rectangle([3, 3, 28, 28], 6, fill=ton(holz, 1.12))
    for r in (3, 7): d.rounded_rectangle([3 + r, 3 + r, 28 - r, 28 - r], 4, outline=ton(holz, .8), width=1)
    d.ellipse([14, 14, 17, 17], fill=ton(holz, .7)); return b
def laub(f, saat, loch=False):
    z = random.Random(saat); b = flaeche(ton(f, .82)); d = ImageDraw.Draw(b)
    for i in range(34): punkt(d, z.randrange(N), z.randrange(N), 2.6, ton(f, (.92, 1.0, 1.14, 1.26)[i % 4]))
    if loch:
        m = Image.new("L", (N, N), 255); e = ImageDraw.Draw(m)
        for _ in range(9): punkt(e, z.randrange(N), z.randrange(N), 1.6, 0)
        b.putalpha(m)
    return b
def steine(f, fuge, saat):
    """Runde Pflastersteine in versetzten Reihen."""
    z = random.Random(saat); b = flaeche(fuge); d = ImageDraw.Draw(b)
    for r in range(4):
        x = (0, -5, 2, -8)[r]
        while x < 32:
            w = z.choice((9, 11, 13)); k = ton(f, z.choice((.94, 1.0, 1.12)))
            for dx in (0, 32, -32): d.rounded_rectangle([x + dx, r * 8, x + dx + w - 2, r * 8 + 6], 3, fill=k); d.line([x + dx + 3, r * 8 + 1, x + dx + w - 6, r * 8 + 1], fill=ton(f, 1.4))
            x += w
    return b
def ziegel(f, fuge, h=8, w=16):
    b = flaeche(fuge); d = ImageDraw.Draw(b)
    for r in range(32 // h):
        for i in range(-1, 32 // w + 1):
            x = i * w + (w // 2 if r % 2 else 0); d.rectangle([x, r * h, x + w - 2, r * h + h - 2], fill=ton(f, (1.0, .93, 1.1)[(i + r * 2) % 3])); d.line([x, r * h, x + w - 2, r * h], fill=ton(f, 1.3))
    return b
def platte(f): b = fleckig(f, 5, 5); d = ImageDraw.Draw(b); d.rounded_rectangle([1, 1, 30, 30], 4, outline=ton(f, 1.35), width=1); d.rectangle([0, 0, 31, 31], outline=ton(f, .8)); return b
def edel(f): b = rand(flaeche(f), f); d = ImageDraw.Draw(b); d.rounded_rectangle([4, 4, 27, 27], 5, fill=ton(f, 1.18), outline=ton(f, .8)); d.line([9, 20, 20, 9], fill=ton(f, 1.7), width=2); d.line([14, 22, 22, 14], fill=ton(f, 1.5)); return b
def wolle(f):
    b = flaeche(f); d = ImageDraw.Draw(b)
    for y in range(0, 32, 8):
        for x in range(0, 32, 8): o = 4 if y % 16 else 0; d.arc([x + o - 1, y, x + o + 6, y + 7], 200, 340, fill=ton(f, .88)); d.point([((x + o + 3) % 32, y + 5)], fill=ton(f, 1.3))
    return rand(b, f, 1.18, .88)
def kante(grund, f, saat, tief=7):
    z = random.Random(saat); b = grund.copy() if grund else Image.new("RGBA", (N, N), (0, 0, 0, 0)); d = ImageDraw.Draw(b); d.rectangle([0, 0, 31, tief - 3], fill=rgb(f))
    for x in range(0, 32, 4): t = tief - 3 + z.choice((1, 2, 4)); d.rounded_rectangle([x, 0, x + 3, t], 1, fill=rgb(f))
    d.line([0, 0, 31, 0], fill=ton(f, 1.25)); return b
def film(f, bilder, alpha=255, saat=3):
    b = Image.new("RGBA", (N, N * bilder)); z = random.Random(saat); w = [(z.randrange(32), z.randrange(32), z.randint(5, 9)) for _ in range(7)]
    for k in range(bilder):
        i = flaeche(f); d = ImageDraw.Draw(i)
        for x, y, l in w:
            dx = round(3 * (1 - abs(2 * k / bilder - 1)))
            for o in (-32, 0, 32): d.line([x + dx + o, y, x + dx + l + o, y], fill=ton(f, 1.35), width=2)
        i.putalpha(alpha); b.paste(i, (0, k * N))
    return b
def glas(f, r=2):
    b = Image.new("RGBA", (N, N), (0, 0, 0, 0)); d = ImageDraw.Draw(b); d.rectangle([0, 0, 31, 31], outline=rgb(f), width=r); d.line([7, 14, 14, 7], fill=(255, 255, 255, 200), width=2); d.line([7, 20, 20, 7], fill=(255, 255, 255, 140)); return b

# ---- Figuren
def blattgesicht(n, mund="froh"):
    """Das Gesicht des Blatts, n Pixel breit."""
    b = flaeche("#ffffff", n); d = ImageDraw.Draw(b); k = n / 16; s = lambda *p: [x * k for x in p]
    d.polygon(s(11, 0, 16, 5, 16, 0), fill=rgb("#dcebf8")); d.line(s(11, 0, 11, 4.4, 15.8, 4.6), fill=rgb(DK), width=max(1, round(k * .8)))
    for x in (4.2, 10.2): d.ellipse(s(x, 5.6, x + 1.9, 8.6), fill=rgb(DK))
    for x in (1.6, 12): d.ellipse(s(x, 8.8, x + 2.4, 10.4), fill=rgb("#f29a9a"))
    d.chord(s(5.4, 7.2, 10.8, 12.6), 10, 170, fill=rgb("#c8453b")); d.line(s(3, 14, 13, 14), fill=rgb("#b9d3ec"), width=max(1, round(k))); return b
def tabletgesicht(n):
    b = flaeche("#2f78c4", n); d = ImageDraw.Draw(b); k = n / 16; q = lambda x, y, u, v, f: d.rectangle([x * k, y * k, u * k - 1, v * k - 1], fill=rgb(f)); q(1.5, 1.5, 14.5, 13, DK)
    q(4, 4, 6, 7, GELB); q(10, 4, 12, 7, GELB); q(4, 9, 6, 10.5, GELB); q(6, 10, 10, 11.5, GELB); q(10, 9, 12, 10.5, GELB); q(7, 13.8, 9, 15.2, "#ffffff"); return b
HEMD = {"blau": "#2f78c4", "rot": "#e2645a", "gruen": "#3f9f5b", "gelb": "#f0b429", "lila": "#9a67c7", "orange": "#ee8434", "tuerkis": "#1f9e9a", "rosa": "#e07fa8"}
def figur(name, hemd, hose, tablet=False):
    k = 4; b = Image.new("RGBA", (64 * k, 32 * k), (0, 0, 0, 0)); d = ImageDraw.Draw(b); q = lambda x, y, w, h, f: d.rectangle([x * k, y * k, (x + w) * k - 1, (y + h) * k - 1], fill=rgb(f) if isinstance(f, str) else f)
    kopf = "#2f78c4" if tablet else "#ffffff"; q(0, 8, 32, 8, kopf); q(8, 0, 16, 8, ton(kopf, .97) if not tablet else ton(kopf, 1.2)); b.paste(tabletgesicht(8 * k) if tablet else blattgesicht(8 * k), (8 * k, 8 * k))
    if tablet: q(25, 9, 6, 5, DK)
    else:
        for y in (10, 12, 14): q(25, y, 6, .5, "#b9d3ec"); q(1, y, 6, .5, "#e3edf6"); q(17, y, 6, .5, "#e3edf6")
    # Rumpf (16..40, 16..32), Arme (40..56), Beine (0..16)
    q(16, 16, 24, 16, hemd); q(16, 30, 24, 2, ton(hemd, .8)); q(40, 16, 16, 16, hemd); q(40, 25, 16, 7, "#ffffff" if not tablet else "#8fb9e6"); q(48, 16, 4, 4, "#ffffff" if not tablet else "#8fb9e6"); q(40, 24, 16, 1, ton(hemd, .8))
    q(0, 16, 16, 16, hose); q(0, 29, 16, 3, DK); q(8, 16, 4, 4, DK); q(0, 28, 16, .6, "#ffffff")
    d.polygon([(22 * k, 23 * k), (26 * k, 23 * k), (26 * k, 27 * k), (22 * k, 27 * k)], fill=rgb("#ffffff")); d.polygon([(25 * k, 23 * k), (26 * k, 23 * k), (26 * k, 24 * k)], fill=rgb(GELB)); q(22.6, 25, 2.8, .5, "#2f78c4"); q(22.6, 26, 2, .5, "#2f78c4")
    ab(f"blattwerk_figur_{name}", b)

# ---- Fenster und Leiste (doppelt so groß zeichnen, dann verkleinern: runde Ecken ohne Treppen)
def rund(w, h, r, f, linie=None, dick=0):
    b = Image.new("RGBA", (w * 4, h * 4), (0, 0, 0, 0)); ImageDraw.Draw(b).rounded_rectangle([2, 2, w * 4 - 3, h * 4 - 3], r * 4, fill=f, outline=linie, width=dick * 4); return b.resize((w, h), Image.LANCZOS)

def zeichne():
    gras, erde, stein, holz = "#74c98a", "#b98a5e", "#bcc8d4", "#dba869"
    e = fleckig(erde, 2, 12); ab("default_dirt", e); ab("default_grass", fleckig(gras, 1, 16, (.92, 1.22), (1, 2.4))); ab("default_grass_side", kante(None, gras, 1)); ab("default_dry_grass", fleckig("#e2c56e", 4, 16, (.92, 1.22), (1, 2.4))); ab("default_dry_grass_side", kante(None, "#e2c56e", 4))
    ab("default_dry_dirt", fleckig("#cfa77a", 12, 12)); ab("default_snow", fleckig("#ffffff", 6, 8, (.95, 1.0))); ab("default_snow_side", kante(None, "#ffffff", 6)); ab("default_coniferous_litter", fleckig("#9a7a55", 7, 18)); ab("default_coniferous_litter_side", kante(None, "#9a7a55", 7)); ab("default_rainforest_litter", fleckig("#6aa35b", 8, 18)); ab("default_rainforest_litter_side", kante(None, "#6aa35b", 8)); ab("default_moss", fleckig("#8fbf6a", 9, 16)); ab("default_moss_side", kante(None, "#8fbf6a", 9))
    for n, f in (("sand", "#f6e0a0"), ("desert_sand", "#f0bf85"), ("silver_sand", "#dfe3e6"), ("clay", "#b7c4d2"), ("gravel", "#a9b4bf"), ("permafrost", "#8f8b88"), ("ice", "#bfe3fb")): ab(f"default_{n}", fleckig(f, n, 14 if n != "gravel" else 30, (.92, 1.3), (1, 2)))
    for n, f, fu in (("stone", stein, "#93a3b3"), ("desert_stone", "#d98d6b", "#b06a4b"), ("sandstone", "#efd594", "#cdae66"), ("desert_sandstone", "#e8b079", "#c08851"), ("silver_sandstone", "#d5dade", "#aab4bd"), ("obsidian", "#3c4660", "#242c42")):
        ab(f"default_{n}", fleckig(f, n, 7, (.93, 1.22), (2, 4))); ab(f"default_{n}_block", platte(f)); ab(f"default_{n}_brick", ziegel(f, rgb(fu)))
    ab("default_cobble", steine(stein, rgb("#7f91a3"), 1)); ab("default_mossycobble", steine("#b5cbb0", rgb("#5f9a63"), 2)); ab("default_desert_cobble", steine("#dd9775", rgb("#a35f42"), 3)); ab("default_brick", ziegel("#e2715f", rgb("#f3dcd2")))
    for n, r, h in (("", "#9c7350", holz), ("acacia_", "#8d7f78", "#e08a5b"), ("aspen_", "#e9e6df", "#f0dfba"), ("pine_", "#7a5f4c", "#efcf93"), ("jungle", "#7d6a45", "#b98350")):
        ab(f"default_{n}tree", rinde(r, n)); ab(f"default_{n}tree_top", ringe(ton(r, .95), h)); ab(f"default_{n}wood", bretter(h))
        for z in ("fence", "fence_rail"): ab(f"default_{z}_{n}wood", bretter(h))
    for n, f in (("leaves", "#4fae68"), ("jungleleaves", "#3f9f5b"), ("acacia_leaves", "#8abb52"), ("aspen_leaves", "#8ecb6a"), ("pine_needles", "#2f8260"), ("blueberry_bush_leaves", "#5aa679")): ab(f"default_{n}", laub(f, n, True)); (ab(f"default_{n}_simple", laub(f, n)) if n in ("leaves", "jungleleaves", "acacia_leaves") else 0)
    for n, f in (("gold", "#ffcf4d"), ("steel", "#e3eaf0"), ("bronze", "#e09a5a"), ("copper", "#e8895f"), ("tin", "#cfd6db"), ("diamond", "#7fdcea"), ("mese", "#ffe04d"), ("coal", "#3a4452")): ab(f"default_{n}_block", edel(f))
    ab("default_glass", glas("#ffffff")); ab("default_glass_detail", glas("#ffffff", 1)); ab("default_obsidian_glass", glas("#3c4660")); ab("default_obsidian_glass_detail", glas("#3c4660", 1)); lampe = edel("#ffe88a"); ab("default_meselamp", lampe)
    for n, f in (("water", "#4aa8ee"), ("river_water", "#5cc3f0"), ("lava", "#ff8a3c")):
        a = 255 if n == "lava" else 190; ab(f"default_{n}", film(f, 1, a)); ab(f"default_{n}_source_animated", film(f, 8 if n == "lava" else 16, a)); ab(f"default_{n}_flowing_animated", film(f, 16, a, 9))
    for n, f in dict(white="#ffffff", grey="#c3ccd5", dark_grey="#5f7183", black="#22384f", red="#e2574c", orange="#f28a3c", yellow="#ffc83d", green="#6cc458", dark_green="#2f8a4c", cyan="#33b5c4", blue="#2f78c4", violet="#8a5cc7", magenta="#d458a8", pink="#f4a3bd", brown="#9c6b43").items(): ab(f"wool_{n}", wolle(f))
    # Eigene Blöcke, Figuren, Sonne
    ab("blattwerk_blatt", blattgesicht(32)); r = flaeche("#ffffff"); d = ImageDraw.Draw(r); [d.line([4, y, 27, y], fill=rgb("#b9d3ec"), width=2) for y in range(6, 30, 6)]; ab("blattwerk_blatt_seite", r)
    ab("blattwerk_tablet", tabletgesicht(32)); r = rand(flaeche("#2f78c4"), "#2f78c4"); ab("blattwerk_tablet_seite", r); s = Image.new("RGBA", (64, 64), (0, 0, 0, 0)); d = ImageDraw.Draw(s); d.rounded_rectangle([10, 10, 53, 53], 12, fill=rgb(GELB) + (255,)); [d.ellipse([x, 26, x + 4, 33], fill=rgb(DK) + (255,)) for x in (22, 37)]; d.arc([23, 26, 40, 43], 20, 160, fill=rgb(DK) + (255,), width=3); [d.ellipse([x, 35, x + 6, 39], fill=rgb("#f29a6a") + (255,)) for x in (14, 43)]; ab("blattwerk_sonne", s)
    for n, f in HEMD.items(): figur(n, f, "#3b5570")
    figur("lehrkraft", GELB, "#2f78c4", True)
    dk, hl = rgb(DK), (255, 255, 255)
    b = rund(596, 78, 18, dk + (225,)); [b.alpha_composite(rund(66, 66, 12, (255, 255, 255, 46)), (6 + 73 * i + (i > 3), 6)) for i in range(8)]; ab("gui_hotbar", b); ab("gui_hotbar_selected", rund(84, 84, 18, (255, 200, 61, 60), rgb(GELB) + (255,), 6))
    ab("gui_formbg", rund(64, 64, 9, dk + (245,), rgb("#4a6f94") + (255,), 2)); ab("gui_hb_bg", rund(49, 49, 8, (255, 200, 61, 46), rgb(GELB) + (150,), 1))
    ab("blattwerk_knopf", rund(48, 32, 9, rgb("#2f78c4") + (255,))); ab("blattwerk_knopf_an", rund(48, 32, 9, rgb("#4a92dd") + (255,))); ab("blattwerk_knopf_gelb", rund(48, 32, 9, rgb(GELB) + (255,)))
    PROG.mkdir(exist_ok=True); rund(256, 48, 20, rgb("#ffffff") + (70,)).save(PROG / "progress_bar_bg.png"); rund(256, 48, 20, rgb(GELB) + (255,)).save(PROG / "progress_bar.png")
    h = Image.new("RGBA", (72, 72), (0, 0, 0, 0)); d = ImageDraw.Draw(h); d.ellipse([6, 10, 38, 42], fill=rgb("#e2574c")); d.ellipse([33, 10, 65, 42], fill=rgb("#e2574c")); d.polygon([(8, 33), (63, 33), (36, 64)], fill=rgb("#e2574c")); d.ellipse([15, 17, 24, 26], fill=(255, 255, 255)); ab("heart", h.resize((18, 18), Image.LANCZOS))
    b = Image.new("RGBA", (72, 72), (0, 0, 0, 0)); d = ImageDraw.Draw(b); d.ellipse([10, 10, 61, 61], fill=rgb("#8fd0f7") + (220,), outline=(255, 255, 255, 255), width=5); d.ellipse([20, 20, 30, 30], fill=(255, 255, 255)); ab("bubble", b.resize((18, 18), Image.LANCZOS))

def hand():
    """Die Hand, die man selbst sieht: weiß wie das Blatt."""
    i = Image.open(SPIEL / "mods/default/textures/wieldhand.png").convert("RGBA"); g = i.convert("L"); w = Image.merge("RGB", [g.point(lambda v, c=c: round(c * (.62 + .38 * min(1, v / 200)))) for c in (250, 252, 255)]).convert("RGBA"); w.putalpha(i.getchannel("A")); ab("wieldhand", w)

def glaette(datei):
    """Alle übrigen Bilder: Rauschen heraus, Farben wärmer und klarer. Form und Durchsichtigkeit bleiben."""
    i = Image.open(datei).convert("RGBA"); a = i.getchannel("A"); r = i.convert("RGB"); f = r.quantize(7, dither=0).convert("RGB") if min(i.size) >= 8 else r; o = Image.blend(r, f, .85); p = o.load()
    for y in range(o.height):
        for x in range(o.width): h, l, s = colorsys.rgb_to_hls(*(c / 255 for c in p[x, y])); p[x, y] = tuple(round(255 * c) for c in colorsys.hls_to_rgb(h, min(1, l * .86 + .13), min(1, s * 1.25)))
    o = o.convert("RGBA"); o.putalpha(a); return o

ZIEL.mkdir(exist_ok=True); [x.unlink() for x in ZIEL.glob("*.png")]; zeichne(); hand(); n = 0; je = {'default': ['wieldhand']}
for f in sorted(glob.glob(str(SPIEL / "mods/*/textures/*.png"))):
    s = Path(f).stem
    if s in eigen or f.split("/")[-3] in ("tnt", "map", "keys", "sfinv", "creative", "bones") or "gui_" in s or "overlay" in s or "sign" in s or s.startswith(("crack", "character", "wieldhand", "default_invisible")): continue
    glaette(f).save(ZIEL / f"{s}.png", optimize=True); n += 1; je.setdefault(f.split('/')[-3], []).append(s)
(ZIEL.parent / "LIZENZ.txt").write_text("Aussehen der Welt im Stil von Blattwerk, gezeichnet von gestalt.py\n\nSelbst gezeichnet, MIT-Lizenz wie das Skript:\n" + ", ".join(sorted(eigen - {"wieldhand"})) + "\n\nBearbeitet aus Minetest Game (weniger Farben, heller, kräftiger). Urheber und Lizenz wie beim gleichnamigen Bild dort, meist CC BY-SA 3.0, genannt in der Datei license.txt der jeweiligen Mod:\n" + "\n".join(f"{mod}: {', '.join(l)}" for mod, l in sorted(je.items())) + "\n")
print(len(eigen), "eigene,", n, "geglättete,", sum(os.path.getsize(x) for x in ZIEL.glob("*.png")) // 1024, "kB")
