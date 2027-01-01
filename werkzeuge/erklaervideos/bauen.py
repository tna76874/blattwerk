"""bauen.py [schnell] [nach ORDNER] [M7_2_1 …]: Erklärvideos bauen. Gebaut wird nur, was sich geändert hat.
Ergebnis: lager/fertig/<Name>.{mp4,vtt,jpg,json}. „nach“ kopiert alles mit liste.json in den Ordner der Website. „schnell“ rendert klein zum Ansehen."""
import concurrent.futures, hashlib, json, os, pathlib, re, shutil, subprocess, sys
W = pathlib.Path(__file__).resolve().parent; BW = W.parents[1]; LAGER = pathlib.Path(os.environ.get("ERKLAER_LAGER", W / "lager")).resolve(); F = LAGER / "fertig"
BIN = pathlib.Path(sys.executable).parent; ENV = {**os.environ, "PATH": f"{BIN}:{os.environ['PATH']}", "PYTHONDONTWRITEBYTECODE": "1", "ERKLAER_LAGER": str(LAGER), "OMP_NUM_THREADS": "2"}
ROH = LAGER / "roh"; quelle = lambda n: W / f"{n.lower()}.py"
def abdruck(n): return hashlib.sha256(b"".join(p.read_bytes() for p in (quelle(n), W / "rahmen.py", W / "bauen.py", BW / "src/logo/figur_winkt.svg"))).hexdigest()[:12]
def angaben(n):
    """nummer, titel, kurz und code stehen als einfache Zuweisungen oben in der Klasse"""
    s = quelle(n).read_text("utf8"); a, b = re.search(r'nummer, titel = "(.*?)", "(.*?)"', s).groups(); c, d = re.search(r'kurz, code = "(.*?)", "(.*?)"', s).groups(); return {"n": a, "d": n, "t": b, "k": c, "c": d}
def lauf(*a):
    r = subprocess.run([str(x) for x in a], cwd=W, env=ENV, capture_output=True, text=True)
    if r.returncode: raise RuntimeError((r.stdout + r.stderr)[-2500:])
    return r.stdout


def bau(n, schnell=False):
    h = abdruck(n); j = F / f"{n}.json"
    if not schnell and j.exists() and json.loads(j.read_text())["h"] == h and (F / f"{n}.mp4").exists(): return f"{n}: unverändert"
    F.mkdir(parents=True, exist_ok=True); q = ["-r", "854,480", "--fps", "15"] if schnell else ["-r", "1920,1080", "--fps", "30"]
    lauf(BIN / "manim", "render", *q, "--media_dir", ROH / n, "--progress_bar", "none", "-v", "WARNING", "-o", n, quelle(n).name, n)
    m = max((ROH / n).rglob(f"{n}.mp4"), key=lambda p: p.stat().st_mtime); z = F / f"{n}{'_klein' if schnell else ''}.mp4"
    # Lautheit wie im Netz üblich, Ton in Mono. „faststart“: Das Video läuft schon, während es lädt.
    lauf(BIN / "ffmpeg", "-y", "-loglevel", "error", "-i", m, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "48000", "-ac", "1", "-c:a", "aac", "-b:a", "96k", "-c:v", "libx264", "-preset", "slow", "-crf", "24", "-pix_fmt", "yuv420p", "-movflags", "+faststart", z)
    d = float(lauf(BIN / "ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", z))
    if not schnell:
        lauf(BIN / "ffmpeg", "-y", "-loglevel", "error", "-ss", "4.6", "-i", z, "-frames:v", "1", "-vf", "scale=960:-2", "-q:v", "4", F / f"{n}.jpg")      # Titelbild
        j.write_text(json.dumps({**angaben(n), "s": round(d), "h": h}, ensure_ascii=False), "utf8")
    return f"{n}: {int(d // 60)}:{int(d % 60):02d} min, {z.stat().st_size / 1e6:.1f} MB"


if __name__ == "__main__":
    a = sys.argv[1:]; nach = pathlib.Path(a.pop(a.index("nach") + 1)).resolve() if "nach" in a else None; alle = sorted(p.stem.upper() for p in W.glob("[a-z]*_*_*.py")); namen = [x for x in a if x not in ("schnell", "nach")] or alle; schlecht = False
    with concurrent.futures.ThreadPoolExecutor(int(os.environ.get("JOBS", "2"))) as ex:
        for n, f in [(n, ex.submit(bau, n, "schnell" in a)) for n in namen]:
            try: print(f.result(), flush=True)
            except Exception as x: schlecht = True; print(n, "FEHLER", x, flush=True)
    if nach:
        nach.mkdir(parents=True, exist_ok=True); L = [json.loads((F / f"{n}.json").read_text("utf8")) for n in alle if (F / f"{n}.json").exists()]
        for x in L:
            for e in ("mp4", "vtt", "jpg"): shutil.copy(F / f"{x['d']}.{e}", nach)
        (nach / "liste.json").write_text(json.dumps(L, ensure_ascii=False, indent=1), "utf8"); print(len(L), "Videos in", nach)
    sys.exit(schlecht)
