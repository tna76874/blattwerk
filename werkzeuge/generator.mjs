// Prüft alle Vorlagen für „Weitere Übungen“ gründlich. Aufruf: node werkzeuge/generator.mjs [Ziehungen] [fach/klasse …]   oder: make generator
import { readFileSync, readdirSync } from 'node:fs'; import { resolve } from 'node:path'; import katex from 'katex'; import { runnerImport } from 'vite';
const n = Number(process.argv[2] ?? 1000), nur = process.argv.slice(3), lade = async p => (await runnerImport(resolve(p), { configFile: false })).module, { validiere } = await lade('src/ueben/pruefer.ts'), { liesHeft } = await lade('src/ueben/ziehen.ts'), { wuerfel } = await lade('src/uebungen/siegel.ts');
const formel = t => { try { katex.renderToString(t, { strict: false }); return ''; } catch (e) { return e.message; } }; let fehler = 0, hinweise = 0, vorlagen = 0;
for (const f of readdirSync('training', { recursive: true }).map(String).filter(f => f.endsWith('.yaml') && (!nur.length || nur.some(x => f.startsWith(x)))).sort()) {
  const L = []; let v = 0, u = 0, min = Infinity; for (const [nr, V] of Object.entries(liesHeft(readFileSync('training/' + f, 'utf8')))) for (const x of V.aufgaben ?? V) { const b = validiere(x, wuerfel(nr + x.t), n, formel); v++; if (x.zahlen) { u++; min = Math.min(min, b.varianten); } for (const e of b.fehler) { L.push(`  ✗ ${nr} „${x.t}“: ${e}`); fehler++; } for (const e of b.hinweise) { L.push(`  ? ${nr} „${x.t}“: ${e}`); hinweise++; } }
  vorlagen += v; console.log(`${f}: ${v} Vorlagen, davon ${u} mit Zufallszahlen (mindestens ${min} Varianten)`); if (L.length) console.log(L.join('\n'));
}
console.log(`${vorlagen} Vorlagen, je ${n} Ziehungen: ${fehler} Fehler, ${hinweise} Hinweise.`); process.exit(fehler ? 1 : 0);
