import type { Plugin } from 'vite'; import { configDefaults, defineConfig } from 'vitest/config'; import { execFileSync } from 'node:child_process';
import { createReadStream, existsSync, readdirSync, readFileSync, statSync } from 'node:fs';
import { load } from 'js-yaml';
import { join, resolve } from 'node:path';
// @ts-expect-error reines JavaScript, damit es auch ohne Vite läuft
import { baueKatalog } from './werkzeuge/katalog.mjs';
/** Stellt Dateien aus node_modules (Pyodide, Blockly-Symbole, Bildformate für pdf.js) unter festen Adressen bereit: ohne fremde Server. */
const ORDNER: Record<string, { von: string; nur?: RegExp }> = { pyodide: { von: 'node_modules/pyodide', nur: /^(pyodide\.mjs|pyodide\.asm\.(mjs|js|wasm)|python_stdlib\.zip|pyodide-lock\.json)$/ }, blockly: { von: 'node_modules/blockly/media' }, pdfjs: { von: 'node_modules/pdfjs-dist/wasm' } };
const ART: Record<string, string> = { mjs: 'text/javascript', js: 'text/javascript', wasm: 'application/wasm', json: 'application/json', zip: 'application/zip', svg: 'image/svg+xml', png: 'image/png' };
function beilagen(): Plugin {
  return {
    name: 'beilagen',
    configureServer(s) { s.middlewares.use((q, r, weiter) => { const m = (q.url ?? '').split('?')[0].match(/\/(pyodide|blockly|pdfjs)\/([\w.-]+)$/), f = m && join(ORDNER[m[1]].von, m[2]); if (!f || !existsSync(f) || !statSync(f).isFile()) return weiter(); r.setHeader('Content-Type', ART[f.split('.').pop()!] ?? 'application/octet-stream'); createReadStream(f).pipe(r); }); },
    generateBundle() { for (const [ziel, o] of Object.entries(ORDNER)) for (const n of readdirSync(o.von)) if (!o.nur || o.nur.test(n)) this.emitFile({ type: 'asset', fileName: `${ziel}/${n}`, source: readFileSync(join(o.von, n)) }); },
  };
}
/** ?kopf liefert nur den Kopf einer Lektion, ?eintraege die Kurzfassung ihrer Übungen für den Katalog: So bleibt die Startseite klein. */
const koepfe = (): Plugin => ({
  name: 'koepfe', enforce: 'pre', load(id) {
    const a = id.match(/\.md\?(kopf|eintraege)$/)?.[1]; if (!a) return null; const f = id.slice(0, id.lastIndexOf('?')), t = readFileSync(f, 'utf8'); this.addWatchFile(f);
    const u = [...t.matchAll(/^```uebung[ \t]*\n([\s\S]*?)\n```[ \t]*$/gm)].map(m => load(m[1]) as Record<string, never>);
    const wert = a === 'kopf' ? { ...load(t.match(/^---\n([\s\S]*?)\n---/)![1]) as object, nummern: u.flatMap((x, i) => x.typ === 'labor' ? [] : [i]) } : u.map(x => ({ typ: x.typ, titel: x.titel, name: x.name, stufe: x.stufe, blatt: x.blatt, text: String(x.text || (x.varianten as { t: string }[] | undefined)?.[0]?.t || (x.aussagen as { a: string }[] | undefined)?.map(a => a.a).join(' ') || x.inhalt || '').replace(/\[\[\]\]/g, '…').slice(0, 160) }));
    return { code: 'export default ' + JSON.stringify(wert), moduleType: 'js' };
  },
});
/** Entwicklungsserver: Änderungen an den Lehrkraftfassungen landen sofort im Katalog. */
const quellen = (): Plugin => ({
  name: 'quellen', apply: 'serve', async configureServer(s) {
    const q = resolve(process.env.QUELLEN ?? '../blattwerk-inhalt/katalog'); if (process.env.VITEST || !existsSync(q)) return; let uhr: ReturnType<typeof setTimeout>;
    const baue = async () => { try { const r = baueKatalog(q, 'katalog', await s.ssrLoadModule('/src/uebungen/lektion.ts')); if (r.geaendert) s.config.logger.info(`Katalog: ${r.geaendert} Lektionen neu`); r.fehler.forEach((f: string) => s.config.logger.error(f)); } catch (e) { s.config.logger.error(String(e)); } };
    s.watcher.add(q); s.watcher.on('all', (_, f) => { if (f.startsWith(q) && f.endsWith('.md')) { clearTimeout(uhr); uhr = setTimeout(() => void baue(), 150); } }); return () => { void baue(); };
  },
});
/** Im Betrieb holt der Webserver die Erklärvideos aus dem Repo blattwerk-material, hier liegen sie gleich daneben. */
const videos = (): Plugin => ({ name: 'videos', apply: 'serve', configureServer(s) { const o = resolve(process.env.MATERIALREPO ?? '../blattwerk-material', 'erklaervideos'), T: Record<string, string> = { mp4: 'video/mp4', vtt: 'text/vtt', jpg: 'image/jpeg', json: 'application/json' };
  s.middlewares.use((q, r, weiter) => { const n = (q.url ?? '').split('?')[0].match(/^\/erklaervideos\/([\w-]+\.(mp4|vtt|jpg|json))$/); if (!n) return weiter(); const f = join(o, n[1]); if (!existsSync(f)) { r.statusCode = 404; r.end(); return; }
    const g = statSync(f).size, b = q.headers.range?.match(/^bytes=(\d+)-(\d*)$/), von = b ? +b[1] : 0, bis = b?.[2] ? Math.min(+b[2], g - 1) : g - 1; if (von > bis) { r.statusCode = 416; r.end(); return; }
    r.setHeader('Content-Type', T[n[2]]); r.setHeader('Accept-Ranges', 'bytes'); r.setHeader('Content-Length', bis - von + 1); if (b) { r.statusCode = 206; r.setHeader('Content-Range', `bytes ${von}-${bis}/${g}`); } createReadStream(f, { start: von, end: bis }).pipe(r); }); } });
/** Nur der Entwicklungsserver nimmt die Fassung des Lernmodells, die auch auf localhost läuft. Ein Bau kennt diese Datei nicht. */
const LOKAL = resolve('src/lernmodell/lernmodell.lokal.wasm');
const lokal = (): Plugin => ({ name: 'lernmodell-lokal', apply: 'serve', enforce: 'pre', resolveId: q => !process.env.VITEST && /lernmodell\/lernmodell\.wasm\?url$|^\.\/lernmodell\.wasm\?url$/.test(q) && existsSync(LOKAL) ? LOKAL + '?url' : null });
/** Adresse der Website, nur an einer Stelle: public/CNAME, die GitHub Pages ohnehin braucht. */
const SEITE = `https://${(process.env.BLATTWERK_SEITE || readFileSync('public/CNAME', 'utf8')).trim().replace(/^https?:\/\/|\/+$/g, '')}/`;
/** Commit, aus dem gebaut wird. Der Treffpunkt-Server gibt damit das Material heraus, das zu dieser Fassung der Website gehört. Unbekannt: leer, dann gilt sein neuestes. */
const COMMIT = (() => { if (process.env.GITHUB_SHA && process.env.GITHUB_EVENT_NAME !== 'pull_request') return process.env.GITHUB_SHA; try { return execFileSync('git', ['rev-parse', 'HEAD'], { encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'] }).trim(); } catch { return ''; } })();
export default defineConfig({ define: { __SEITE__: JSON.stringify(SEITE), __COMMIT__: JSON.stringify(COMMIT) }, base: './', resolve: { alias: { 'node:zlib': resolve('src/leer/zlib.ts') } }, plugins: [beilagen(), koepfe(), quellen(), videos(), lokal()], server: { host: true, port: 5173 }, /* Die Submodule bringen eigene Tests mit, deren Pakete hier fehlen. */ test: { exclude: [...configDefaults.exclude, 'werkzeuge/simulatoren/{circuitjs1,ray-optics}/**'] }, worker: { format: 'es' }, build: { target: 'es2022', chunkSizeWarningLimit: 1500, /* Der zweite Eingang ist der Editor des Bauroboters im Spielfenster. */ rolldownOptions: { input: { index: 'index.html', editor: 'luanti/editor.html' } } } });
