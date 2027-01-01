import { describe, expect, it } from 'vitest'; import { execFileSync } from 'node:child_process'; import { existsSync, mkdtempSync, readdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs'; import { tmpdir } from 'node:os'; import { join } from 'node:path'; import { liesNummer } from '../src/faecher'; import { dauer } from '../src/medien/erklaervideos';
const O = 'werkzeuge/erklaervideos', quellen = readdirSync(O).filter(f => /^[a-z]+\d*_\d+_\d+\w*\.py$/.test(f)), codes = JSON.parse(readFileSync('public/medien/codes.json', 'utf8')) as Record<string, { a: string; z: string; t: string }>;
describe('Erklärvideos', () => {
  it.each(quellen)('%s: Nummer, Titel und Mediencode passen zum Verzeichnis', f => { const s = readFileSync(`${O}/${f}`, 'utf8'), [, n, t] = s.match(/nummer, titel = "(.*?)", "(.*?)"/)!, [, k, c] = s.match(/kurz, code = "(.*?)", "(.*?)"/)!;
    expect(liesNummer(n)).toBeTruthy(); expect(k).toBeTruthy(); expect(codes[c]).toEqual({ a: 'e', z: n, t }); expect(s).toContain(`class ${f.replace('.py', '').toUpperCase()}(`); });
  it('jeder Code eines Erklärvideos hat ein Video', () => { const da = quellen.map(f => readFileSync(`${O}/${f}`, 'utf8')).join(); for (const [c, x] of Object.entries(codes)) if (x.a === 'e') expect(da, x.z).toContain(`"${c}"`); });
  const M = '../blattwerk-material/erklaervideos';      // liegt nur beim Bauen daneben, auf GitHub nicht
  it.runIf(existsSync(M + '/liste.json'))('jedes Video liegt fertig im Materialrepo, mit Untertiteln und Titelbild', () => { const l = JSON.parse(readFileSync(M + '/liste.json', 'utf8')) as { n: string; d: string; t: string; c: string; s: number; h: string }[]; expect(l.map(v => v.d.toLowerCase() + '.py').sort()).toEqual([...quellen].sort());
    for (const v of l) { expect(codes[v.c]).toEqual({ a: 'e', z: v.n, t: v.t }); expect(v.s).toBeGreaterThan(20); for (const e of ['mp4', 'vtt', 'jpg']) expect(existsSync(`${M}/${v.d}-${v.h}.${e}`), `${v.d}.${e}`).toBe(true); expect(readFileSync(`${M}/${v.d}-${v.h}.vtt`, 'utf8')).toMatch(/^WEBVTT/); } });
  it('im Repo und damit im Image liegt kein Video', () => expect(existsSync('public/erklaervideos')).toBe(false));
  it('der Webserver lässt genau die Dateinamen durch, die das Bauwerkzeug vergibt', () => { const c = readFileSync('werkzeuge/docker/nginx.conf', 'utf8'), r = new RegExp(c.match(/location ~ "(\^\/erklaervideos.*?)"/)![1]); expect(r.test('/erklaervideos/M7_2_1-0123456789ab.mp4')).toBe(true); expect(r.test('/erklaervideos/../stand.json')).toBe(false); expect(r.test('/erklaervideos/M7_2_1.mp4')).toBe(false); });
  it('nginx fragt nur nach IPv6, wenn der Container eine Route nach draußen hat', () => {
    const d = mkdtempSync(join(tmpdir(), 'bw-')), null32 = '0'.repeat(32), route = (dev: string, ziel = null32, maske = '00') => `${ziel} ${maske} ${null32} 00 ${null32} 00000400 00000001 00000000 00000003 ${dev}\n`;
    const zeile = (inhalt: string | null) => { if (inhalt !== null) writeFileSync(join(d, 'routen'), inhalt); execFileSync('sh', ['werkzeuge/docker/einstellungen.sh'], { env: { PATH: process.env.PATH, ZIEL: join(d, 'z'), RESOLV: join(d, 'resolv'), ROUTEN6: join(d, inhalt === null ? 'fehlt' : 'routen') } }); return readFileSync(join(d, 'z/namensdienst.conf'), 'utf8').trim(); };
    writeFileSync(join(d, 'resolv'), 'nameserver 127.0.0.11\n'); const aus = 'resolver 127.0.0.11 valid=300s ipv6=off;';
    expect(zeile(null)).toBe(aus); expect(zeile(route('lo'))).toBe(aus); expect(zeile(route('eth0', 'fe80' + '0'.repeat(28), '40') + route('lo'))).toBe(aus);
    expect(zeile(route('lo') + route('eth0'))).toBe('resolver 127.0.0.11 valid=300s;'); rmSync(d, { recursive: true });
  });
  it('.dockerignore lässt alles durch, was das Dockerfile kopiert', () => { const frei = readFileSync('.dockerignore', 'utf8').split('\n'); const k = [...readFileSync('Dockerfile', 'utf8').matchAll(/^COPY (?:--\S+ )*(.+) \S+$/gm)].flatMap(m => m[1].split(' ')); expect(k.length).toBeGreaterThan(4); for (const d of k) { expect(frei, d).toContain('!' + d); if (d !== 'dist') expect(existsSync(d), d).toBe(true); } });
  it('Dauer', () => { expect(dauer(113)).toBe('1:53 min'); expect(dauer(60)).toBe('1:00 min'); });
});
