/// <reference lib="webworker" />
import turtlePy from './turtle_modul.py?raw';
type Py = { runPythonAsync(c: string, o?: object): Promise<unknown>; loadPackagesFromImports(c: string): Promise<unknown>; FS: { writeFile(p: string, t: string): void; mkdirTree(p: string): void }; globals: { get(n: string): any; set(n: string, w: unknown): void }; setStdout(o: object): void; setStderr(o: object): void; version: string };
let py: Promise<Py> | null = null;
const sende = (m: object) => self.postMessage(m);
async function start(basis: string): Promise<Py> {
  const { loadPyodide } = await import(/* @vite-ignore */ basis + 'pyodide.mjs'), v = (await (await fetch(basis + 'pyodide-lock.json')).json()).info.version;
  const p: Py = await loadPyodide({ indexURL: basis, packageBaseUrl: `https://cdn.jsdelivr.net/pyodide/v${v}/full/` });
  p.FS.mkdirTree('/home/pyodide/infomodules'); p.FS.writeFile('/home/pyodide/turtle.py', turtlePy); p.FS.writeFile('/home/pyodide/infomodules/__init__.py', ''); p.FS.writeFile('/home/pyodide/infomodules/turtleinit.py', 'from turtle import *\nfrom turtle import newturtle\n');
  p.globals.set('_frage', (t: string) => new Promise<string>(r => { warte = r; sende({ t: 'frage', text: t }); }));
  await p.runPythonAsync(`
import builtins, ast, sys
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
async def _zelle(code, vorrat):
    import turtle
    _vorrat[:] = vorrat.split('\\n') if vorrat else []
    turtle._neu()
    w = await eval_code_async(code, _raum)
    bild = ''
    if 'matplotlib.pyplot' in sys.modules:
        import io, base64
        plt = sys.modules['matplotlib.pyplot']
        for n in plt.get_fignums():
            f = io.BytesIO(); plt.figure(n).savefig(f, format='png', dpi=90, bbox_inches='tight'); bild += base64.b64encode(f.getvalue()).decode() + '|'
        plt.close('all')
    return [None if w is None else repr(w), turtle._svg(), bild]
def _kurz(e):
    import traceback
    l = [x for x in traceback.extract_tb(e.__traceback__) if x.filename == '<exec>']
    z = l[-1].lineno if l else getattr(e, 'lineno', None)
    return (f'Zeile {z}: ' if z else '') + f'{type(e).__name__}: {e}'
async def _lauf(code, vorrat):
    try:
        return ['ok', *(await _zelle(code, vorrat))]
    except BaseException as e:
        return ['fehler', _kurz(e)]
`); return p;
}
let warte: ((t: string) => void) | null = null;
self.onmessage = async ({ data: d }) => {
  if (d.t === 'antwort') { warte?.(d.text); warte = null; return; }
  try {
    py ??= start(d.basis); const p = await py; sende({ t: 'bereit', id: d.id }); if (d.t !== 'lauf') return;
    const out = { batched: (s: string) => sende({ t: 'aus', id: d.id, text: s + '\n' }) }; p.setStdout(out); p.setStderr(out); await p.loadPackagesFromImports(d.code).catch(() => sende({ t: 'aus', id: d.id, text: 'Zusatzpakete konnten nicht geladen werden (Internet nötig).\n' }));
    const r = (await p.globals.get('_lauf')(d.code, d.vorrat)).toJs() as (string | undefined)[]; sende(r[0] === 'ok' ? { t: 'fertig', id: d.id, wert: r[1], svg: r[2], bild: r[3] } : { t: 'fertig', id: d.id, fehler: r[1] });
  } catch (e) { sende({ t: 'fertig', id: d.id, fehler: String(e) }); }
};
