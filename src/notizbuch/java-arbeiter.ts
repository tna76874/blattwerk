/// <reference lib="webworker" />
/** Übersetzt und startet Java-Zellen: javac und TeaVM als WebAssembly (public/java/), ohne Server. Spricht dasselbe wie arbeiter.ts. */
import scanner from './java/Scanner.java?raw'; import falsch from './java/InputMismatchException.java?raw'; import { baue, meldung } from './java';
interface Hinweis { type: string; severity: string; fileName: string; lineNumber: number; message: string }
interface Uebersetzer { setSdk(b: Int8Array): void; setTeaVMClasslib(b: Int8Array): void; onDiagnostic(f: (d: Hinweis) => void): unknown; addSourceFile(p: string, t: string): void; clearSourceFiles(): void; clearOutputFiles(): void; compile(): boolean; generateWebAssembly(o: object): Promise<boolean>; getWebAssemblyOutputFile(p: string): Int8Array }
type Lade = (b: BufferSource | string, o?: object) => Promise<{ exports: any }>;
let fertig: Promise<{ load: Lade; u: Uebersetzer }> | null = null, warte: ((t: string | null) => void) | null = null, hinweise: Hinweis[] = [];
const klassen = new Map<string, string>(), sende = (m: object) => self.postMessage(m);
async function start(basis: string) {
  const { load } = await import(/* @vite-ignore */ basis + 'compiler.wasm-runtime.js') as { load: Lade }, hole = async (n: string) => { const a = await fetch(basis + n); if (!a.ok) throw new Error(`${n} fehlt (${a.status})`); return a.arrayBuffer(); };
  const [w, s, r] = await Promise.all(['compiler.wasm', 'compile-classlib-teavm.bin', 'runtime-classlib-teavm.bin'].map(hole)); let p; try { p = await load(w); } catch (e) { if (e instanceof WebAssembly.CompileError) throw new Error('Dieser Browser ist für Java zu alt. Nimm eine aktuelle Fassung von Chrome, Edge, Firefox oder Safari.'); throw e; }
  const u = p.exports.createCompiler() as Uebersetzer; u.setSdk(new Int8Array(s)); u.setTeaVMClasslib(new Int8Array(r)); u.onDiagnostic(d => { hinweise.push({ type: d.type, severity: d.severity, fileName: d.fileName, lineNumber: d.lineNumber, message: d.message }); }); return { load, u };
}
async function lauf(id: number, code: string, basis: string) {
  fertig ??= start(basis); fertig.catch(() => { fertig = null; }); const { load, u } = await fertig; sende({ t: 'bereit', id }); hinweise = [];
  const p = baue(code, klassen); u.clearSourceFiles(); u.clearOutputFiles(); for (const [n, t] of p.dateien) u.addSourceFile(n + '.java', n === 'Scanner' ? scanner : n === 'InputMismatchException' ? falsch : t);
  const fehler = () => [...new Set(hinweise.filter(d => d.severity === 'error').map(d => meldung(d.lineNumber, d.message)))].join('\n') || 'Das Programm ließ sich nicht übersetzen.';
  if (!u.compile()) return { fehler: fehler() }; for (const [n, t] of p.typen) klassen.set(n, t);
  if (!p.start) return { wert: p.typen.size ? `Bekannt: ${[...p.typen.keys()].join(', ')}` : undefined };
  if (!await u.generateWebAssembly({ outputName: 'app', mainClass: 'BlattwerkStart' })) return { fehler: fehler() };
  let zeile = '', err = '', puffer = ''; const raus = () => { if (puffer) { sende({ t: 'aus', id, text: puffer }); puffer = ''; } }, aus = (c: number) => { zeile += String.fromCharCode(c); if (c === 10) { puffer += zeile; zeile = ''; if (puffer.length > 2000) raus(); } };
  (globalThis as any).blattwerkZeile = () => { raus(); const text = zeile; zeile = ''; return new Promise<string | null>(r => { warte = r; sende({ t: 'frage', text }); }); };
  const ende = new Promise<void>(r => { (globalThis as any).blattwerkFertig = r; }); // main kehrt schon zurück, wenn das Programm auf eine Eingabe wartet
  const app = await load(u.getWebAssemblyOutputFile('app.wasm') as unknown as BufferSource, { installImports: (o: any) => { o.teavmConsole.putcharStdout = aus; o.teavmConsole.putcharStderr = (c: number) => { err += String.fromCharCode(c); }; } });
  try { await app.exports.main([]); await ende; } catch (e) { err += /stack|recursion/i.test(String(e)) ? 'java.lang.StackOverflowError' : String(e); } puffer += zeile; raus(); return { fehler: err.trim() || undefined };
}
self.onmessage = async ({ data: d }) => { if (d.t === 'antwort') { warte?.(d.text); warte = null; return; } if (d.t !== 'lauf') return; try { sende({ t: 'fertig', id: d.id, ...await lauf(d.id, d.code, d.java) }); } catch (e) { sende({ t: 'fertig', id: d.id, fehler: String((e as Error).message ?? e) }); } };
