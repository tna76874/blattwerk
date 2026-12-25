/** Netzwerk-Befehle für das Terminal: ping, traceroute, ip, hostname, nslookup, webserver, curl, sende, empfange. Sie wirken im Treffpunkt. */
import type { Ergebnis, Umgebung } from '../notizbuch/befehle'; import type { Stand as Dateien } from '../notizbuch/ablage'; import { imRaum, netz } from './netz'; import { laufend } from '../netzwerk/laufend'; import { abrufe, hole, serverOrdner, starte, stoppe, teile } from './web';
const gut = (stdout = ''): Ergebnis => ({ stdout, stderr: '', exitCode: 0 }), schlecht = (stderr: string, code = 1, stdout = ''): Ergebnis => ({ stdout, stderr: stderr + '\n', exitCode: code });
const ms = (n: number) => n.toFixed(n < 10 ? 2 : 1), schlaf = (n: number) => new Promise(r => setTimeout(r, n)), IP = /^\d+\.\d+\.\d+\.\d+$/;
type Befehl = (args: string[], c: Umgebung) => Promise<Ergebnis>;
export function netzBefehle(wurzel: string, dateien: () => Dateien, vorher: () => Promise<unknown>): Record<string, Befehl> {
  const mitFehler = (n: string, f: Befehl): Befehl => async (a, c) => { try { return await f(a, c); } catch (e) { return schlecht(`${n}: ${(e as Error).message}`); } };
  /** IP-Adressen gehören zum eigenen virtuellen Netzwerk (src/netzwerk), wenn dort ein Rechner läuft. Namen gehören zum Treffpunkt. */
  const virtuell = async (zeile: string, ziel?: string): Promise<Ergebnis | null> => { const z = ziel && IP.test(ziel) && !netz.stand?.raum.mitglieder.some(m => m.adresse === ziel) ? laufend.zugang() : null; return z ? gut(`(von ${z.name} im virtuellen Netzwerk)\n` + await z.fuehre(zeile)) : null; };
  const b: Record<string, Befehl> = {
    async ping(a) {
      const v = await virtuell(['ping', ...a].join(' '), a.filter((x, j) => x[0] !== '-' && a[j - 1] !== '-c').at(-1)); if (v) return v;
      let n = 3; const i = a.indexOf('-c'); if (i >= 0) { n = Number(a[i + 1]); a = a.filter((_, j) => j !== i && j !== i + 1); if (!Number.isInteger(n) || n < 1 || n > 10) return schlecht('ping: Bei -c geht eine Zahl von 1 bis 10', 2); } const ziel = a[0]; if (!ziel || a.length > 1) return schlecht('Aufruf: ping [-c Anzahl] Name oder Adresse, zum Beispiel ping anna', 2);
      let aus = `PING ${ziel}\n`; const z: number[] = []; for (let j = 1; j <= n; j++) { try { const r = await netz.ping(ziel); z.push(r.ms); aus += `Antwort von ${ziel}: Nr. ${j}, Zeit ${ms(r.ms)} ms${r.weg && r.weg.length > 2 ? `, über ${r.weg.slice(1, -1).join(', ')}` : ''}\n`; } catch (e) { const t = (e as Error).message; if (!/^(Keine Antwort|Dieses Gerät gibt es)/.test(t)) return schlecht('ping: ' + t, 2); aus += `Nr. ${j}: ${t.startsWith('Dieses') ? 'Unbekanntes Gerät' : 'Keine Antwort'}\n`; } if (j < n) await schlaf(450); }
      aus += `--- ${n} gesendet, ${z.length} beantwortet, ${Math.round(100 * (n - z.length) / n)} % verloren\n`; if (z.length) aus += `Zeit: kürzeste ${ms(Math.min(...z))} ms, Mittel ${ms(z.reduce((x, y) => x + y) / z.length)} ms, längste ${ms(Math.max(...z))} ms\n`; return { stdout: aus, stderr: '', exitCode: z.length ? 0 : 1 };
    },
    async traceroute(a) {
      const ziel = a[0]; if (!ziel) return schlecht('Aufruf: traceroute Name', 2); const v = await virtuell('traceroute ' + ziel, ziel); if (v) return v; const r = await netz.ping(ziel); if (!r.weg) return gut(`Weg zu ${ziel}:\n 1  ${ziel}  ${ms(r.ms)} ms\nGleiches Netz, also ohne Umweg.\n`);
      let aus = `Weg zu ${ziel}:\n`; for (const [i, w] of r.weg.slice(1).entries()) { const p = w === ziel ? r : await netz.ping(w); aus += ` ${i + 1}  ${w}  ${ms(p.ms)} ms\n`; } return gut(aus);
    },
    async hostname() { const s = await imRaum().catch(() => null); return gut((s?.ich || 'blattwerk') + '\n'); },
    async ip() { const s = await imRaum(); return gut(`treff0: Adresse ${s.raum.mitglieder.find(m => m.name === s.ich)?.adresse ?? '?'}, Raum „${s.raum.raum}“\nlo: Adresse 127.0.0.1 (dieser Rechner selbst)\n`); },
    async nslookup(a) { if (!a[0]) return schlecht('Aufruf: nslookup Name', 2); const s = await imRaum(), l = s.raum.mitglieder, m = l.filter(x => IP.test(a[0]) ? x.adresse === a[0] : x.name === a[0].toLowerCase()); return m.length ? gut(`Auskunft: Raum „${s.raum.raum}“\n` + m.map(x => `Name: ${x.name}\nAdresse: ${x.adresse ?? 'unbekannt'}\n`).join('')) : schlecht(`nslookup: ${a[0]} ist im Raum nicht bekannt`); },
    async webserver(a, c) {
      if (a[0] === 'stopp') { const da = serverOrdner(); stoppe(); return gut(da ? 'Der Webserver ist aus.\n' : 'Es läuft kein Webserver.\n'); }
      if (a[0] === 'status') return gut((serverOrdner() ? `Der Webserver läuft mit dem Ordner ${serverOrdner()}.\n` : 'Es läuft kein Webserver.\n') + abrufe.slice(-20).map(x => `${x.von}  ${x.frage}  ${x.status}\n`).join(''));
      const s = await imRaum(), p = c.fs.resolvePath(c.cwd, a[0] ?? '.'); if (p !== wurzel && !p.startsWith(wurzel + '/')) return schlecht('webserver: Das geht nur mit Ordnern aus deiner Dateiablage'); if (!await c.fs.exists(p) || !(await c.fs.stat(p)).isDirectory) return schlecht(`webserver: ${a[0]} ist kein Ordner`);
      await vorher(); starte(p.slice(wurzel.length + 1), dateien()); return gut(`Der Webserver läuft. Andere im Raum erreichen ihn mit:  curl http://${s.ich}/\nAlle im Raum können die Dateien in diesem Ordner lesen.\nAnsehen, wer da war: webserver status   Ausschalten: webserver stopp\n`);
    },
    async curl(a) {
      const kopf = a.some(x => /^-[a-z]*[iI]/.test(x)), nur = a.some(x => /^-[a-z]*I/.test(x)), o = a.indexOf('-o'), r = a.filter((x, i) => !x.startsWith('-') && (o < 0 || i !== o + 1)); if (o >= 0) return schlecht('curl: Zum Speichern nimm die Umleitung: curl http://name/seite.html > seite.html', 2); if (r.length !== 1) return schlecht('Aufruf: curl http://name/seite.html', 2);
      const v = await virtuell('curl ' + r[0], r[0].replace(/^http:\/\//i, '').split(/[/:]/)[0]); if (v) return v; const z = teile(r[0]); if (!z) return schlecht('curl: Hier sind nur Geräte im Treffpunkt erreichbar, zum Beispiel http://anna/', 6); const x = await hole(...z); return { stdout: (kopf ? `HTTP ${x.status}\nContent-Type: ${x.art}\n\n` : '') + (nur ? '' : x.b64 ? atob(x.text) : x.text.replace(/\n?$/, '\n')), stderr: '', exitCode: 0, ...(x.b64 ? { stdoutEncoding: 'binary' } : {}) };
    },
    async sende(a, c) { const t = a.slice(1).join(' ') || new TextDecoder().decode(Uint8Array.from(String(c.stdin ?? ''), z => z.charCodeAt(0))).trimEnd(); if (!a[0] || !t) return schlecht('Aufruf: sende Name Text', 2); const s = await imRaum(); if (a[0] !== 'alle' && !s.raum.mitglieder.some(m => m.name === a[0])) return schlecht(`sende: ${a[0]} ist nicht im Raum`); await netz.sende(a[0], 'text', t); return gut(); },
    async empfange(a) {
      await imRaum(); const zeit = Math.min(60, Math.max(1, Number(a[0]) || 20)) * 1000, t = await new Promise<string>(ja => { let ab = () => {}; const uhr = setTimeout(() => { ab(); ja(''); }, zeit); ab = netz.hoere(neu => { const l = neu.filter(e => e.n?.dienst === 'text' && e.n.von !== netz.ich); if (l.length) { clearTimeout(uhr); ab(); ja(l.map(e => `${e.n!.von}: ${e.n!.inhalt}\n`).join('')); } }); }); if (t) return gut(t);
      return schlecht('empfange: Es ist nichts angekommen');
    },
  };
  b.tracert = b.traceroute; return Object.fromEntries(Object.entries(b).map(([n, f]) => [n, mitFehler(n, f)]));
}
