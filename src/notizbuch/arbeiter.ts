/// <reference lib="webworker" />
import turtlePy from './turtle_modul.py?raw'; import netzPy from './klassennetz_modul.py?raw'; import { pakete } from './pakete'; import { type Aenderung, type Inhalt, type Stand, unterschied, wende, WURZEL } from './ablage';
type Py = { runPythonAsync(c: string, o?: object): Promise<unknown>; loadPackagesFromImports(c: string, o?: object): Promise<unknown>; loadPackage(n: string[], o?: object): Promise<unknown>; loadedPackages: Record<string, string>; FS: { writeFile(p: string, t: string | Uint8Array): void; readFile(p: string): Uint8Array; mkdirTree(p: string): void; readdir(p: string): string[]; stat(p: string): { mode: number }; isDir(m: number): boolean; unlink(p: string): void; rmdir(p: string): void }; globals: { get(n: string): any; set(n: string, w: unknown): void }; setStdout(o: object): void; setStderr(o: object): void; version: string; toPy(w: unknown): unknown };
let py: Promise<Py> | null = null, dateinamen: Record<string, { file_name: string }> = {};
const sende = (m: object) => self.postMessage(m);
async function start(basis: string): Promise<Py> {
  const { loadPyodide } = await import(/* @vite-ignore */ basis + 'pyodide.mjs'), sperre = await (await fetch(basis + 'pyodide-lock.json')).json(), v = sperre.info.version; dateinamen = sperre.packages;
  const p: Py = await loadPyodide({ indexURL: basis, packageBaseUrl: `https://cdn.jsdelivr.net/pyodide/v${v}/full/` });
  p.FS.mkdirTree('/home/pyodide/infomodules'); p.FS.writeFile('/home/pyodide/turtle.py', turtlePy); p.FS.writeFile('/home/pyodide/klassennetz.py', netzPy); p.FS.writeFile('/home/pyodide/infomodules/__init__.py', ''); p.FS.writeFile('/home/pyodide/infomodules/turtleinit.py', 'from turtle import *\nfrom turtle import newturtle\n');
  p.FS.mkdirTree(WURZEL);
  p.globals.set('_frage', (t: string) => new Promise<string>(r => { warte = r; sende({ t: 'frage', text: t }); }));
  p.globals.set('_netz', (art: string, d: string) => new Promise<string>(r => { netzWartet = r; sende({ t: 'netz', art, text: d }); }));
  await p.runPythonAsync(`
import builtins, ast, sys, os, importlib
for _p in ('/home/pyodide', '${WURZEL}'):
    if _p in sys.path: sys.path.remove(_p)
    sys.path.insert(0, _p)
os.chdir('${WURZEL}')
from pyodide.code import eval_code_async
from pyodide.ffi import run_sync, can_run_sync
_vorrat = []
def _input(frage=''):
    if can_run_sync():
        w = run_sync(_frage(str(frage)))
    elif _vorrat:
        w = _vorrat.pop(0)
        print(f'{frage}{w}')
    else:
        raise EOFError('Dieser Browser kann beim Laufen nichts abfragen. Schreibe die Eingaben vorher in das Feld „Eingaben“.')
    return str(w)
builtins.input = _input
_raum = {'__name__': '__main__'}
def _frisch():
    # Eigene Module neu laden, falls ihre Datei geändert wurde
    importlib.invalidate_caches()
    for n, m in list(sys.modules.items()):
        if (getattr(m, '__file__', None) or '').startswith('${WURZEL}/'): del sys.modules[n]
async def _zelle(code, vorrat, args=None):
    import turtle
    _frisch()
    raum = _raum
    if args is None:
        sys.argv = ['']
        if not os.path.isdir(os.getcwd()): os.chdir('${WURZEL}')
    else:
        sys.argv = list(args)
        raum = {'__name__': '__main__', '__file__': sys.argv[0]}
    _vorrat[:] = vorrat.split('\\n') if vorrat else []
    turtle._neu()
    w = await eval_code_async(code, raum)
    bild = ''
    if 'matplotlib.pyplot' in sys.modules:
        import io, base64
        plt = sys.modules['matplotlib.pyplot']
        for n in plt.get_fignums():
            f = io.BytesIO(); plt.figure(n).savefig(f, format='png', dpi=90, bbox_inches='tight'); bild += base64.b64encode(f.getvalue()).decode() + '|'
        plt.close('all')
    return [None if w is None or args is not None else repr(w), turtle._svg(), bild]
def _kurz(e):
    import traceback
    l = [x for x in traceback.extract_tb(e.__traceback__) if x.filename == '<exec>']
    z = l[-1].lineno if l else getattr(e, 'lineno', None)
    return (f'Zeile {z}: ' if z else '') + f'{type(e).__name__}: {e}'
def _sql(code):
    """Führt SQL-Anweisungen nacheinander in der Datei datenbank.db aus und liefert die Ergebnistabellen."""
    import sqlite3, json
    con = sqlite3.connect('${WURZEL}/datenbank.db', isolation_level=None); con.execute('pragma foreign_keys = on')
    aus = []; anfang = 0; zeile = 1
    try:
        for i, z in enumerate(code + ';'):
            if z != ';': continue
            teil = (code + ';')[anfang:i + 1]
            if not sqlite3.complete_statement(teil) and i < len(code): continue
            zeile = 1 + code[:anfang + len(teil) - len(teil.lstrip())].count('\\n'); anfang = i + 1
            vorher = con.total_changes; c = con.execute(teil)
            if c.description:
                zeilen = c.fetchmany(201); aus.append({'kopf': [d[0] for d in c.description], 'zeilen': [[None if w is None else w.hex() if isinstance(w, bytes) else w for w in r] for r in zeilen[:200]], 'mehr': len(zeilen) > 200})
            elif con.total_changes > vorher: aus.append({'text': '1 Zeile geändert.' if con.total_changes - vorher == 1 else f'{con.total_changes - vorher} Zeilen geändert.'})
        return ['ok', None, '', '', json.dumps(aus or [{'text': 'Erledigt.'}])]
    except sqlite3.Error as e:
        return ['fehler', f'Zeile {zeile}: {e}', '', '', json.dumps(aus)]
    finally:
        con.close()
async def _lauf(code, vorrat, args=None, ordner=''):
    alt = os.getcwd()
    try:
        if ordner: os.chdir(ordner)
        return ['ok', *(await _zelle(code, vorrat, args))]
    except SystemExit as e:
        if e.code in (None, 0): return ['ok', None, '', '']
        return ['fehler', str(e.code)]
    except BaseException as e:
        return ['fehler', _kurz(e)]
    finally:
        if ordner: os.chdir(alt if os.path.isdir(alt) else '${WURZEL}')
`); return p;
}
let warte: ((t: string) => void) | null = null, netzWartet: ((t: string) => void) | null = null; const stand: Stand = new Map();
/** Die ORMs liegen bei Blattwerk selbst: Sie laufen auch ohne Zugriff auf fremde Server. */
async function eigene(p: Py, code: string, basis: string) { const L = pakete(code).filter(n => !(n in p.loadedPackages)); if (L.length) await p.loadPackage(L.map(n => new URL('../python/' + dateinamen[n].file_name, basis).href), { messageCallback: () => {}, checkIntegrity: false }); }
/** Bringt Änderungen aus der Ablage in das Dateisystem von Python. */
function hin(p: Py, a: Aenderung) {
  const still = (f: () => void) => { try { f(); } catch { /* schon weg */ } };
  for (const x of [...a.weg].sort((u, v) => v.length - u.length)) still(() => x.endsWith('/') ? p.FS.rmdir(`${WURZEL}/${x.slice(0, -1)}`) : p.FS.unlink(`${WURZEL}/${x}`));
  for (const [x, i] of a.setze) if (x.endsWith('/')) p.FS.mkdirTree(`${WURZEL}/${x.slice(0, -1)}`); else { p.FS.mkdirTree(`${WURZEL}/${x}`.replace(/\/[^/]*$/, '')); p.FS.writeFile(`${WURZEL}/${x}`, i); } wende(stand, a);
}
/** Liest den Arbeitsordner und meldet, was das Programm geändert hat. */
function zurueck(p: Py): Aenderung {
  const neu: Stand = new Map(), geh = (o: string) => { const n = p.FS.readdir(WURZEL + (o ? '/' + o : '')).filter(x => x !== '.' && x !== '..' && x !== '__pycache__'); if (!n.length && o) neu.set(o + '/', new Uint8Array() as Inhalt); for (const x of n) { const r = o ? `${o}/${x}` : x, v = `${WURZEL}/${r}`; if (p.FS.isDir(p.FS.stat(v).mode)) geh(r); else neu.set(r, p.FS.readFile(v).slice() as Inhalt); } };
  geh(''); const a = unterschied(stand, neu); wende(stand, a); return a;
}
self.onmessage = async ({ data: d }) => {
  if (d.t === 'antwort') { warte?.(d.text); warte = null; return; }
  if (d.t === 'netz') { netzWartet?.(d.text); netzWartet = null; return; }
  try {
    py ??= start(d.basis); const p = await py; sende({ t: 'bereit', id: d.id }); if (d.t !== 'lauf') return;
    if (d.dateien) hin(p, d.dateien); const out = { batched: (s: string) => sende({ t: 'aus', id: d.id, text: s + '\n' }) }; p.setStdout(out); p.setStderr(out); if (d.sprache !== 'sql') await eigene(p, d.code, d.basis).then(() => p.loadPackagesFromImports(d.code, { messageCallback: (t: string) => { if (!/already loaded|No new packages/.test(t)) out.batched(t); } })).catch(() => sende({ t: 'aus', id: d.id, text: 'Zusatzpakete konnten nicht geladen werden (Internet nötig).\n' }));
    const r = (d.sprache === 'sql' ? p.globals.get('_sql')(d.code) : await p.globals.get('_lauf')(d.code, d.vorrat, ...(d.args ? [p.toPy(d.args), d.ordner] : []))).toJs() as (string | undefined)[], tabellen = r[4] ? JSON.parse(r[4]) : undefined; const dateien = zurueck(p); sende(r[0] === 'ok' ? { t: 'fertig', id: d.id, dateien, wert: r[1], svg: r[2], bild: r[3], tabellen } : { t: 'fertig', id: d.id, dateien, fehler: r[1], tabellen });
  } catch (e) { sende({ t: 'fertig', id: d.id, fehler: String(e) }); }
};
