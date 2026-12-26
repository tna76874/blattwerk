/**
 * Übersetzungen für „Wo stehe ich?“ (docs/SPRACHEN.md).
 *   node werkzeuge/sprachen.mjs pruefe                     Vollständigkeit und Platzhalter aller Sprachen
 *   node werkzeuge/sprachen.mjs offen <kürzel> <fach>      fehlende Texte, nummeriert: „nr<Tab>Text“
 *   node werkzeuge/sprachen.mjs block <fach> <von> <bis>   Zeilen „nr<Tab>Text“ für mehrere Sprachen zugleich
 *   node werkzeuge/sprachen.mjs alle <fach> <datei> [kürzel …]   Zeilen „nr<Tab>Übersetzung<Tab>…“, eine Spalte je Sprache
 *   node werkzeuge/sprachen.mjs rein <kürzel> <fach> <datei>   übersetzte Zeilen „kennung<Tab>Übersetzung“ prüfen und aufnehmen
 */
import { existsSync, mkdirSync, readFileSync, readdirSync, writeFileSync } from 'node:fs'; import { load } from 'js-yaml'; import { resolve } from 'node:path'; import { runnerImport } from 'vite';
const { hatWorte, kern, liesTafel, schluessel, texte } = (await runnerImport(resolve('src/lernmodell/tafel.ts'))).module;
const W = 'training/sprachen/', ordner = f => f === 'mathe' ? 'diagnose' : 'diagnose-' + f;
/** Kennung → deutscher Text, in der Reihenfolge der Klassen */
export function quellen(fach) {
  if (fach === 'oberflaeche') return new Map(readFileSync(W + 'oberflaeche-de.txt', 'utf8').split('\n').filter(z => z && z[0] !== '#').map(z => [schluessel(z), z]));
  const Q = new Map(), o = 'training/' + ordner(fach); for (const f of readdirSync(o).filter(f => f.endsWith('.yaml')).sort((a, b) => parseInt(a) - parseInt(b))) for (const [nr, V] of Object.entries(load(readFileSync(`${o}/${f}`, 'utf8')))) for (const v of V) { if (istLesecheck(v)) continue; for (const t of texte(v)) Q.set(schluessel(t), kern(t).text); if (v.sorten && !v.text) Q.set(schluessel('Sortiere ein.'), 'Sortiere ein.'); } return Q;
}
/** Der Lesecheck prüft Deutsch und wird nie übersetzt. */
export const istLesecheck = v => /^(Sätze lesen|Wörter lesen|Kurzer Text|Sieht das Wort richtig aus\?|Welches Wort stimmt\?)( \d+)?$/.test(v.t);
const marken = t => (t.match(/<\d+>|\$[^$]*\$/g) ?? []).map(x => x.replace(/\\text\{[^}]*\}/g, '\\text')).sort().join(' ');
/** Was an einer Übersetzung nicht stimmen kann */
export function maengel(de, x) { const M = []; if (!x.trim()) M.push('leer'); if (marken(de) !== marken(x)) M.push('Marken'); if (/[{}]/.test(x.replace(/\$[^$]*\$/g, ''))) M.push('Klammer'); if ((x.match(/\*\*/g) ?? []).length % 2) M.push('Fettdruck'); if (/^!(?!\[)|^[+-] /.test(x) || x.split(' | ').length !== de.split(' | ').length) M.push('Steuerzeichen'); return M; }
export const ort = (k, f) => `${W}${k}/${f}.txt`; export const tafel = (k, f) => existsSync(ort(k, f)) ? liesTafel(readFileSync(ort(k, f), 'utf8')) : new Map();
/** Einheiten bleiben wie auf dem deutschen Blatt und neben dem Eingabefeld. */
const LATEIN = { см: 'cm', мм: 'mm', дм: 'dm', км: 'km', м: 'm', кг: 'kg', г: 'g' };
function nimm(k, f, Z) {
  const Q = quellen(f), T = tafel(k, f); let n = 0, schlecht = 0; for (const [i, roh] of Z) { const x = k === 'uk' || k === 'ru' ? roh.replace(/(?<=[>\d] )(см|мм|дм|км|м|кг|г)(?=[²³]?(?!\p{L}))/gu, e => LATEIN[e]) : roh, M = Q.has(i) ? maengel(Q.get(i), x) : ['unbekannt']; if (M.length) { console.log(`${k} ${i} ${M.join(', ')}\n  ${Q.get(i)}\n  ${x}`); schlecht++; continue; } T.set(i, x); n++; }
  mkdirSync(W + k, { recursive: true }); writeFileSync(ort(k, f), `# ${k}, ${f}. Maschinell übersetzt, nicht von Muttersprachlern geprüft. Schreibweise: docs/SPRACHEN.md\n` + [...Q.keys()].filter(i => T.has(i)).map(i => i + '\t' + T.get(i)).join('\n') + '\n'); console.log(`${k} ${f}: ${n} aufgenommen, ${schlecht} abgelehnt, ${[...Q.keys()].filter(i => !T.has(i)).length} offen`);
}
if (process.argv[1]?.endsWith('sprachen.mjs')) {
  const [, , was, k, f, d] = process.argv;
  if (was === 'offen') { const T = tafel(k, f); for (const [i, t] of quellen(f)) if (!T.has(i)) console.log(i + '\t' + t); }
  else if (was === 'block') [...quellen(k)].slice(Number(f) - 1, Number(d)).forEach(([, t], i) => console.log(Number(f) + i + '\t' + t));
  else if (was === 'alle') {
    const Q = [...quellen(k)], K = process.argv.slice(5), S = K.length ? K : ['en', 'tr', 'uk', 'ar', 'ru', 'ro'], neu = S.map(() => []), da = new Set(); let schlecht = 0;
    for (const z of readFileSync(f, 'utf8').split('\n')) { if (!z.trim() || z[0] === '#') continue; const T = z.split('\t'), q = Q[Number(T[0]) - 1]; if (!q || T.length !== S.length + 1) { console.log(`Spalten ${T.length - 1} statt ${S.length}: ${z.slice(0, 90)}`); schlecht++; continue; } da.add(Number(T[0])); S.forEach((_, i) => neu[i].push([q[0], T[i + 1].trim()])); }
    const N = [...da], luecke = []; for (let i = Math.min(...N); i <= Math.max(...N); i++) if (!da.has(i)) luecke.push(i); if (luecke.length) console.log('ausgelassen:', luecke.join(' ')); S.forEach((x, i) => nimm(x, k, neu[i])); if (schlecht) process.exitCode = 1;
  } else if (was === 'rein') nimm(k, f, readFileSync(d, 'utf8').split('\n').filter(z => z.trim() && z[0] !== '#').map(z => { const j = z.indexOf('\t'); return [z.slice(0, j), z.slice(j + 1).trim()]; }));
  else for (const k of readdirSync(W).filter(k => !k.includes('.'))) for (const f of readdirSync(W + k)) { const n = f.replace('.txt', ''), Q = quellen(n), T = tafel(k, n), M = [...T].filter(([i, x]) => Q.has(i) && maengel(Q.get(i), x).length); console.log(`${k} ${n}: ${[...Q.keys()].filter(i => T.has(i)).length} von ${Q.size}, ${M.length} mit Mängeln, ${[...T.keys()].filter(i => !Q.has(i)).length} veraltet`); }
}
