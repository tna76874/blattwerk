// Erzeugt katalog/ aus den Lehrkraftfassungen (mit Lösungen), die außerhalb dieses Projekts liegen.
// Aufruf: node werkzeuge/katalog.mjs [Quellordner]   oder: make katalog QUELLEN=../blattwerk-inhalt/katalog
import { existsSync, mkdirSync, readFileSync, readdirSync, rmSync, writeFileSync } from 'node:fs'; import { dirname, join, resolve } from 'node:path';
const KOPF = '---\n# Erzeugt aus der Lehrkraftfassung. Nicht hier ändern.\n';
export function baueKatalog(quelle, ziel, mod) {
  const alt = existsSync(ziel) ? readdirSync(ziel, { recursive: true }).map(String).filter(f => f.endsWith('.md')) : [], neu = readdirSync(quelle, { recursive: true }).map(String).filter(f => /^[^/]+\/[^/]+\/[\d.]+\.md$/.test(f)).sort(); let n = 0; const fehler = [];
  for (const f of neu) try { const t = mod.schreibeLektion(mod.ohneLoesung(mod.liesLektion(readFileSync(join(quelle, f), 'utf8')), true)).trimEnd().replace(/^---\n/, KOPF) + '\n', z = join(ziel, f); if (existsSync(z) && readFileSync(z, 'utf8') === t) continue; mkdirSync(dirname(z), { recursive: true }); writeFileSync(z, t); n++; } catch (e) { fehler.push(`${f}: ${e.message}`); }
  // Nur selbst erzeugte Dateien entfernen, deren Quelle es nicht mehr gibt.
  if (neu.length) for (const f of alt) if (!neu.includes(f) && readFileSync(join(ziel, f), 'utf8').startsWith(KOPF)) { rmSync(join(ziel, f)); n++; }
  return { gesamt: neu.length, geaendert: n, fehler };
}
if (process.argv[1] && resolve(process.argv[1]) === resolve(import.meta.filename)) {
  const q = process.argv[2] ?? '../blattwerk-inhalt/katalog'; if (!existsSync(q)) { console.error(`Den Ordner ${q} gibt es nicht. Der Katalog bleibt, wie er ist.`); process.exit(1); }
  const { runnerImport } = await import('vite'), { module } = await runnerImport(resolve('src/uebungen/lektion.ts'), { configFile: false }), r = baueKatalog(q, 'katalog', module); console.log(`${r.gesamt} Lektionen, ${r.geaendert} geändert.`); if (r.fehler.length) { console.error(r.fehler.join('\n')); process.exit(1); }
}
