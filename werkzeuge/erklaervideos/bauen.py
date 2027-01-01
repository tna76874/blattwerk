"""bauen.py [schnell|stumm] [nach ORDNER] [M7_2_1 …]: Erklärvideos bauen. Gebaut wird nur, was sich geändert hat.
Ergebnis: lager/fertig/<Name>.{mp4,vtt,jpg,json}. „nach“ legt alles mit liste.json in den Ordner (blattwerk-material/erklaervideos), die Fassung steht im Dateinamen, alte Fassungen gehen weg. „schnell“ rendert klein zum Ansehen.
„stumm“ ist wie schnell, aber ohne Ton: Jeder Satz dauert so lange, wie er ungefähr gesprochen wird. Ohne Namen kommen dabei die Videos aus vorbereitet/ dran, sonst nie."""
import concurrent.futures, hashlib, json, os, pathlib, re, shutil, subprocess, sys
import sprecher
W = pathlib.Path(__file__).resolve().parent; BW = W.parents[1]; LAGER = pathlib.Path(os.environ.get("ERKLAER_LAGER", W / "lager")).resolve(); F = LAGER / "fertig"
BIN = pathlib.Path(sys.executable).parent; ENV = {**os.environ, "PATH": f"{BIN}:{os.environ['PATH']}", "PYTHONDONTWRITEBYTECODE": "1", "ERKLAER_LAGER": str(LAGER), "OMP_NUM_THREADS": "2", "PYTHONPATH": f"{W}:{W / 'vorbereitet'}"}
ROH = LAGER / "roh"; quelle = sprecher.quelle
def nutzt(q, m): return any(k == m or nutzt(W / f"{k}.py", m) for k in re.findall(r"^from (geometrie|zufall|raum|bausteine) import", q.read_text("utf8"), re.M))
def abdruck(n): return hashlib.sha256(sprecher.NACHWEIS.encode() + b"".join(p.read_bytes() for p in (*map(quelle, sprecher.kette(n)), *[W / f"{m}.py" for m in ("geometrie", "zufall", "raum", "bausteine") if nutzt(quelle(sprecher.kette(n)[-1]), m)], W / "rahmen.py", W / "graphen.py", W / "sprecher.py", W / "bauen.py", BW / "src/logo/figur_winkt.svg", *map(sprecher.ton, sprecher.saetze(n))))).hexdigest()[:12]
def angaben(n):
    """nummer, titel, kurz und code stehen als einfache Zuweisungen oben in der Klasse"""
    s = quelle(n).read_text("utf8"); a, b = re.search(r'nummer, titel = "(.*?)", "(.*?)"', s).groups(); c, d = re.search(r'kurz, code = "(.*?)", "(.*?)"', s).groups(); return {"n": a, "d": n, "t": b, "k": c, "c": d}
def lauf(*a):
    r = subprocess.run([str(x) for x in a], cwd=W, env=ENV, capture_output=True, text=True)
    if r.returncode: raise RuntimeError((r.stdout + r.stderr)[-2500:])
    return r.stdout


def bau(n, schnell=False):
    h = "" if schnell else abdruck(n); j = F / f"{n}.json"
    if not schnell and j.exists() and json.loads(j.read_text())["h"] == h and (F / f"{n}.mp4").exists(): return f"{n}: unverändert"
    F.mkdir(parents=True, exist_ok=True); q = ["-r", "854,480", "--fps", "15"] if schnell else ["-r", "1920,1080", "--fps", "30"]
    lauf(BIN / "manim", "render", *q, "--media_dir", ROH / n, "--progress_bar", "none", "-v", "WARNING", "-o", n, quelle(n), n)
    m = max((ROH / n).rglob(f"{n}.mp4"), key=lambda p: p.stat().st_mtime); z = F / f"{n}{'_stumm' if 'ERKLAER_STUMM' in ENV else '_klein' if schnell else ''}.mp4"
    # Lautheit wie im Netz üblich, Ton in Mono. „faststart“: Das Video läuft schon, während es lädt.
    lauf(BIN / "ffmpeg", "-y", "-loglevel", "error", "-i", m, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "48000", "-ac", "1", "-c:a", "aac", "-b:a", "96k", "-c:v", "libx264", "-preset", "slow", "-crf", "24", "-pix_fmt", "yuv420p", "-movflags", "+faststart", z)
    d = float(lauf(BIN / "ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", z))
    if not schnell:
        m, t = map(float, re.search(r"(\d+):([\d.]+) -->", (F / f"{n}.vtt").read_text("utf8")).groups())      # erster Satz: Da steht der Titel
        lauf(BIN / "ffmpeg", "-y", "-loglevel", "error", "-ss", f"{m * 60 + t + .6:.2f}", "-i", z, "-frames:v", "1", "-vf", "scale=960:-2", "-q:v", "4", F / f"{n}.jpg")      # Titelbild
        j.write_text(json.dumps({**angaben(n), "s": round(d), "h": h}, ensure_ascii=False), "utf8")
    return f"{n}: {int(d // 60)}:{int(d % 60):02d} min, {z.stat().st_size / 1e6:.1f} MB"


if __name__ == "__main__":
    a = sys.argv[1:]; nach = pathlib.Path(a.pop(a.index("nach") + 1)).resolve() if "nach" in a else None; alle = sorted(p.stem.upper() for p in W.glob("[a-z]*_*_*.py")); stumm = "stumm" in a; namen = [x for x in a if x not in ("schnell", "stumm", "nach")] or (sorted(p.stem.upper() for p in (W / "vorbereitet").glob("*.py")) if stumm else alle); schlecht = False
    if stumm: ENV["ERKLAER_STUMM"] = "1"
    sprecher.auftraege(); offen = {n: 0 if stumm else len(sprecher.fehlt([n])) for n in namen}; namen = [n for n in namen if not offen[n]]
    for n, k in offen.items():
        if k: schlecht = True; print(f"{n}: {k} Sätze sind noch nicht gesprochen (siehe sprecher.py)", flush=True)
    with concurrent.futures.ThreadPoolExecutor(int(os.environ.get("JOBS", "2"))) as ex:
        for n, f in [(n, ex.submit(bau, n, stumm or "schnell" in a)) for n in namen]:
            try: print(f.result(), flush=True)
            except Exception as x: schlecht = True; print(n, "FEHLER", x, flush=True)
    if nach:
        nach.mkdir(parents=True, exist_ok=True); L = [json.loads((F / f"{n}.json").read_text("utf8")) for n in alle if (F / f"{n}.json").exists()]
        gut = {"liste.json"}
        for x in L:
            for e in ("mp4", "vtt", "jpg"): z = f"{x['d']}-{x['h']}.{e}"; gut.add(z); shutil.copy(F / f"{x['d']}.{e}", nach / z)
        for p in nach.iterdir():
            if p.name not in gut and re.fullmatch(r"[A-Z]+\d*_\d+_\d+\w*(-[0-9a-f]{12})?\.(mp4|vtt|jpg)", p.name): p.unlink()
        (nach / "liste.json").write_text(json.dumps(L, ensure_ascii=False, indent=1), "utf8"); print(len(L), "Videos in", nach)
    sys.exit(schlecht)
