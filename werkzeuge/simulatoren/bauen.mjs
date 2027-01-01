// Baut die beiden Simulatoren aus ihren Submodulen nach public/simulatoren/. Aufruf: node werkzeuge/simulatoren/bauen.mjs [--neu]
// Die Submodule bleiben unverändert: Gearbeitet wird in einer Kopie. Neue Fassung übernehmen: make simulatoren-neu (LIESMICH.md)
// Passt eine Anpassung nicht mehr zum Quelltext, bricht der Bau mit Datei und Stelle ab, statt still etwas wegzulassen.
import { execFileSync } from 'node:child_process'; import { createHash } from 'node:crypto';
import { cpSync, existsSync, mkdirSync, readdirSync, readFileSync, renameSync, rmSync, symlinkSync, writeFileSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path'; import { fileURLToPath } from 'node:url';
import { AENDERUNGEN } from './aenderungen.mjs';
const HIER = dirname(fileURLToPath(import.meta.url)), WURZEL = resolve(HIER, '../..'), ZIEL = join(WURZEL, 'public/simulatoren'), PAKETE = join(WURZEL, 'node_modules'), KOPIE = join(PAKETE, '.cache/simulatoren');
const lies = f => readFileSync(f, 'utf8'), SCHRIFT = ['400', '700'].map(g => `atkinson-hyperlegible-latin-${g}-normal.woff2`);
/** Nur eigene Dateien: Der Browser lehnt damit jede Verbindung zu fremden Servern ab, auch wenn eine neue Fassung wieder eine einbaut. */
const REGEL = `<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' 'unsafe-inline' 'unsafe-eval'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; connect-src 'self' data: blob:; worker-src 'self' blob:; form-action 'none'; base-uri 'self'">`;
const commit = o => { try { return execFileSync('git', ['-c', 'safe.directory=*', '-C', o, 'rev-parse', 'HEAD'], { encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'] }).trim(); } catch { return ''; } };
/** Fingerabdruck über alle Dateien: Ist nichts neu, gibt es nichts zu bauen. */
const abdruck = (...orte) => { const s = createHash('sha256'), geh = f => { let l; try { l = readdirSync(f); } catch { s.update(f.slice(WURZEL.length)).update(readFileSync(f)); return; } for (const n of l.sort()) if (n !== '.git' && n !== 'node_modules') geh(join(f, n)); }; orte.forEach(geh); return s.digest('hex').slice(0, 16); };
function aendere(name, ordner) {
  for (const [datei, was, alt, neu] of AENDERUNGEN[name]) {
    const f = join(ordner, datei), t = lies(f), n = t.split(alt).length - 1;
    if (n !== 1) throw new Error(`${name}: Die Anpassung „${was}“ passt nicht mehr zu ${datei} (${n} Fundstellen statt einer). Bitte in werkzeuge/simulatoren/aenderungen.mjs nachziehen.`);
    writeFileSync(f, t.replace(alt, () => neu));
  }
}
/** Fremde Skripte, Statistik und App-Manifest aus der Seite nehmen, Aussehen und Sicherheitsregel dazu. */
function seite(f, { kopf, fuss = '' }) {
  let t = lies(f).replace(/^\uFEFF/, '').replace(/<script[^>]*\ssrc="https?:[^>]*>\s*<\/script>/g, '').replace(/<script>(?:(?!<\/script>)[\s\S])*google-analytics[\s\S]*?<\/script>/g, '').replace(/<link[^>]*(?:rel="manifest"|href="https?:)[^>]*>/g, '').replace(/<meta property="og:[^>]*>\s*/g, '');
  t = t.replace(/<html[^>]*>/, '<html lang="de">').replace(/<meta charset="[^"]*">/i, m => m + REGEL).replace('</head>', () => kopf + '</head>').replace('</body>', () => fuss + '</body>');
  const rest = t.match(/<(?:script|link|img|iframe)[^>]*(?:src|href)="https?:[^"]*"/); if (rest || /google-analytics/.test(t) || !t.includes('Content-Security-Policy')) throw new Error(`${f}: Es ist noch etwas von einem fremden Server übrig: ${rest?.[0] ?? 'Statistik oder fehlende Regel'}`);
  writeFileSync(f, t);
}
const BAU = {
  schaltung: { quelle: 'circuitjs1', lizenz: 'COPYING.txt', name: 'CircuitJS1', von: 'Paul Falstad und Iain Sharp', art: 'GPL 2 oder später', adresse: 'https://github.com/pfalstad/circuitjs1', bau(q, ziel) {
    cpSync(join(q, 'ts'), KOPIE + '/ts', { recursive: true }); const o = KOPIE + '/ts'; symlinkSync(PAKETE, o + '/node_modules', 'dir'); aendere('schaltung', o);
    cpSync(join(HIER, 'schaltung/blattwerk.css'), o + '/blattwerk.css');
    seite(o + '/circuitjs.html', { kopf: '<link rel="stylesheet" href="/blattwerk.css">' });
    execFileSync(process.execPath, [join(PAKETE, 'vite/bin/vite.js'), 'build', '--logLevel', 'error'], { cwd: o, stdio: ['ignore', 'ignore', 'inherit'] });
    cpSync(o + '/dist/circuitjs', ziel + '/circuitjs', { recursive: true }); cpSync(o + '/dist/circuitjs.html', ziel + '/circuitjs.html');
    for (const f of readdirSync(o + '/dist').filter(f => /^(custom|diode|sub).*\.html$/.test(f))) cpSync(join(o, 'dist', f), join(ziel, f));
    for (const f of SCHRIFT) cpSync(join(PAKETE, '@fontsource/atkinson-hyperlegible/files', f), join(ziel, 'schrift', f));
    cpSync(join(q, 'ts/public/circuitjs/font/LICENSE.txt'), ziel + '/LIZENZ-Symbole.txt');
  } },
  optik: { quelle: 'ray-optics', lizenz: 'LICENSE', name: 'Ray Optics Simulation', von: 'Rick Tu (ricktu288), j3soon und Paul Falstad', art: 'Apache 2.0', adresse: 'https://github.com/pfalstad/ray-optics', bau(q, ziel) {
    for (const o of ['simulator', 'img', 'samples']) cpSync(join(q, o), join(ziel, o), { recursive: true }); const s = ziel + '/simulator'; aendere('optik', s);
    for (const [von, f] of [['jquery/dist/jquery.min.js', 'jquery.js'], ['bootstrap/dist/js/bootstrap.bundle.min.js', 'bootstrap.js'], ['bootstrap/dist/css/bootstrap.min.css', 'bootstrap.css'], ['knockout/build/output/knockout-latest.js', 'knockout.js']]) writeFileSync(join(s, f), lies(join(PAKETE, von)).replace(/\n?(?:\/\/|\/\*)# sourceMappingURL.*$/m, ''));
    for (const f of ['blattwerk.css', 'blattwerk.js', 'de.js']) cpSync(join(HIER, 'optik', f), join(s, f));
    for (const f of SCHRIFT) cpSync(join(PAKETE, '@fontsource/atkinson-hyperlegible/files', f), join(ziel, 'schrift', f));
    const js = n => `<script src="${n}"></script>`, f = s + '/index.html';
    // Die vier Bibliotheken kommen vor das erste eigene Skript, die deutsche Sprachdatei vor die Werkzeugleiste.
    writeFileSync(f, lies(f).replace('<script src="index.js">', ['jquery.js', 'bootstrap.js', 'knockout.js'].map(js).join('') + '<script src="index.js">').replace('<script src="ToolBarGroup.js">', js('de.js') + '<script src="ToolBarGroup.js">').replace('<link rel="stylesheet" href="style.css">', '<link rel="stylesheet" href="bootstrap.css"><link rel="stylesheet" href="style.css">'));
    seite(f, { kopf: '<link rel="stylesheet" href="blattwerk.css">', fuss: js('blattwerk.js') });
  } },
};
let fehlt = 0;
for (const [n, b] of Object.entries(BAU)) {
  const q = join(HIER, b.quelle), ziel = join(ZIEL, n), marke = join(ziel, 'fassung.json');
  if (!existsSync(join(q, b.lizenz))) { fehlt++; console.warn(`${b.name}: Das Submodul fehlt, das Labor bleibt leer. Holen: git submodule update --init`); continue; }
  const stand = abdruck(q, join(HIER, n), join(HIER, 'bauen.mjs'), join(HIER, 'aenderungen.mjs'), join(WURZEL, 'package-lock.json'));
  if (!process.argv.includes('--neu') && existsSync(marke) && JSON.parse(lies(marke)).stand === stand) { console.log(`${b.name}: schon gebaut`); continue; }
  rmSync(KOPIE, { recursive: true, force: true }); mkdirSync(KOPIE, { recursive: true }); const neu = ziel + '.neu'; rmSync(neu, { recursive: true, force: true }); mkdirSync(neu, { recursive: true });
  b.bau(q, neu); cpSync(join(q, b.lizenz), neu + '/LIZENZ.txt');
  const c = commit(q); writeFileSync(join(neu, 'fassung.json'), JSON.stringify({ stand, name: b.name, von: b.von, lizenz: b.art, quelle: c ? `${b.adresse}/tree/${c}` : b.adresse, commit: c }));
  rmSync(ziel, { recursive: true, force: true }); renameSync(neu, ziel); rmSync(KOPIE, { recursive: true, force: true }); console.log(`${b.name}: gebaut aus ${c.slice(0, 8) || 'unbekanntem Commit'}`);
}
if (fehlt && process.env.CI) process.exit(1);
