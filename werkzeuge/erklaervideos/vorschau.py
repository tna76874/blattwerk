"""vorschau.py VIDEO.mp4 UNTERTITEL.vtt ZIEL.jpg: kleines Vorschaubild. Genommen wird die Szene mit dem meisten Bild (farbige Fläche) aus dem Erklärteil, zugeschnitten auf den Inhalt ohne Überschrift und Maskottchen."""
import pathlib, re, subprocess, sys
import numpy as np
from PIL import Image
FF = pathlib.Path(sys.executable).parent / "ffmpeg"; B, H = 480, 270
def szene(video, t):
    r = subprocess.run([FF, "-loglevel", "error", "-ss", f"{t:.2f}", "-i", video, "-frames:v", "1", "-vf", f"scale={2 * B}:{2 * H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True); return np.frombuffer(r.stdout, np.uint8).reshape(2 * H, 2 * B, 3)
def sauber(a):
    """Überschrift oben, Lizenz unten links und Maskottchen unten rechts verschwinden im Hintergrund, Zeilen werden dabei nicht zerschnitten"""
    a = a.copy(); g = a[4, 4]; voll = (np.abs(a.astype(int) - g).sum(2) > 60).any(1); o = next((y for y in range(56, 160) if not voll[y:y + 3].any()), 62); a[:o] = g; a[-135:, -130:] = a[-36:, :210] = g; return a
def inhalt(a): return np.abs(a.astype(int) - a[4, 4].astype(int)).sum(2) > 60
def vorschau(video, vtt, ziel):
    z = [int(m) * 60 + float(s) for m, s in re.findall(r"--> (?:\d+:)?(\d+):([\d.]+)", pathlib.Path(vtt).read_text("utf8"))]; z = [t for t in z[1:] if t < .6 * z[-1]] or z[-1:]
    bilder = [sauber(szene(video, t)) for t in z]; farbig = lambda a: int((inhalt(a) & (np.ptp(a.astype(int), axis=2) > 70)).sum()); a = max(bilder, key=farbig)
    y, x = np.nonzero(inhalt(a)); x0, x1, y0, y1 = x.min() - 24, x.max() + 24, y.min() - 20, y.max() + 20; b = min(2 * B, max(x1 - x0, (y1 - y0) * B / H)); h = b * H / B
    l = min(max(0, (x0 + x1 - b) / 2), 2 * B - b); o = min(max(0, (y0 + y1 - h) / 2), 2 * H - h); Image.fromarray(a).crop((round(l), round(o), round(l + b), round(o + h))).resize((B, H), Image.LANCZOS).save(ziel, quality=82)
if __name__ == "__main__": vorschau(*sys.argv[1:4])
