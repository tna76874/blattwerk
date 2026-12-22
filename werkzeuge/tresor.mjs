// Verschlüsselt Lösungen für loesungen/. Läuft nur auf dem Rechner der Lehrkraft, nie auf GitHub.
// Aufruf: BLATTWERK_SCHLUESSEL=<hex> node werkzeuge/tresor.mjs <auftrag.json>   (Auftrag: [{blatt, titel, codes, inhalte}])
import { existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs'; import { resolve } from 'node:path';
const s = process.env.BLATTWERK_SCHLUESSEL; if (!s || !/^[0-9a-f]{64,}$/i.test(s.trim())) { console.error('BLATTWERK_SCHLUESSEL fehlt.'); process.exit(1); }
const { runnerImport } = await import('vite'), { module: m } = await runnerImport(resolve('src/tresor.ts'), { configFile: false }), haupt = Uint8Array.from(Buffer.from(s.trim(), 'hex')); mkdirSync('loesungen', { recursive: true }); let n = 0;
const auftrag = JSON.parse(readFileSync(process.argv[2], 'utf8')), einer = async a => {
  const z = `loesungen/${a.blatt}.json`, alt = existsSync(z) ? readFileSync(z, 'utf8') : '', t = await m.verschliesse(a.blatt, a.titel, a.codes, a.inhalte, haupt, m.RUNDEN, alt ? JSON.parse(alt) : undefined), neu = JSON.stringify(t) + '\n';
  if (alt === neu) return;
  if ((await m.oeffne(t, a.codes.alles)).size !== a.inhalte.length || (await m.oeffne(t, a.codes.aufgaben[0])).size !== 1) throw new Error('Gegenprobe gescheitert: ' + a.blatt);
  writeFileSync(z, neu); n++;
};
// Vier Blätter gleichzeitig: Das Prüfen der Codes ist absichtlich rechenintensiv.
await Promise.all(Array.from({ length: 4 }, async () => { while (auftrag.length) await einer(auftrag.shift()); }));
console.log(`${n} Dateien in loesungen/ geändert.`);
