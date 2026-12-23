import { afterAll, beforeAll, describe, expect, it } from 'vitest'; import { execFileSync, spawnSync } from 'node:child_process'; import { mkdtempSync, rmSync, writeFileSync } from 'node:fs'; import { tmpdir } from 'node:os'; import { join } from 'node:path'; import * as B from 'just-bash/browser';
import { Ablage } from '../src/notizbuch/ablage'; import { neueShell } from '../src/notizbuch/terminal'; import { system } from '../src/notizbuch/bruecke'; import { httpsAdresse, netzweg } from '../src/notizbuch/git';
const antwort = (b: BodyInit | null, art: string, status = 200) => new Response(b, { status, headers: { 'content-type': art } });
describe('Weg ins Internet', () => {
  it('formt Adressen um', () => { expect(httpsAdresse('git@codeberg.org:a/b.git')).toBe('https://codeberg.org/a/b.git'); expect(httpsAdresse('ssh://git@gitlab.com/a/b')).toBe('https://gitlab.com/a/b'); });
});
/** Ein echter Git-Server im Kleinen: Statt des Programms antwortet git upload-pack auf der Platte. */
describe('Welches Programm', () => it('erkennt das System', () => { const w = (ua: string, f = 0) => system(ua, f); expect(w('Mozilla/5.0 (Windows NT 10.0; Win64; x64)')).toBe('windows'); expect(w('Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)')).toBe('mac'); expect(w('Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)', 5)).toBe(''); expect(w('Mozilla/5.0 (X11; Linux x86_64)')).toBe('linux'); expect(w('Mozilla/5.0 (X11; Linux aarch64)')).toBe('linux-arm'); expect(w('Mozilla/5.0 (Linux; Android 15)')).toBe(''); expect(w('Mozilla/5.0 (X11; CrOS x86_64)')).toBe(''); }));
describe('git über das Programm', () => {
  let ort = ''; const g = (...a: string[]) => execFileSync('git', ['-c', 'user.name=T', '-c', 'user.email=t@t', '-c', 'commit.gpgsign=false', ...a], { cwd: ort, stdio: 'pipe' }), alt = { ...netzweg };
  beforeAll(() => {
    ort = mkdtempSync(join(tmpdir(), 'bruecke-')); g('init', '-b', 'haupt'); for (const n of [1, 2, 3]) { writeFileSync(join(ort, 'a.txt'), `Stand ${n}\n`); g('add', '.'); g('commit', '-m', `Nr ${n}`); }
    const hole = async (u: string, i: { method?: string; body: Buffer }) => { if (!u.startsWith('https://w.example/git/git.beliebig.example/team/spiel')) return antwort(null, 'text/plain', 404); const lesen = i.method === 'GET', r = spawnSync('git', ['upload-pack', '--stateless-rpc', ...(lesen ? ['--advertise-refs'] : []), ort], { input: lesen ? undefined : i.body, maxBuffer: 1e8 }); return antwort(new Uint8Array(Buffer.concat([Buffer.from(lesen ? '001e# service=git-upload-pack\n0000' : ''), r.stdout])), `application/x-git-upload-pack-${lesen ? 'advertisement' : 'result'}`); };
    netzweg.bruecke = 'https://w.example'; netzweg.http = { request: async ({ url, method, body }) => { const teile: Uint8Array[] = []; if (body) for await (const t of body as AsyncIterable<Uint8Array>) teile.push(t); const a = await hole(url, { method, body: Buffer.concat(teile) }), b = new Uint8Array(await a.arrayBuffer()); return { url, method, statusCode: a.status, statusMessage: a.statusText, headers: Object.fromEntries(a.headers), body: (async function* () { yield b; })() as never }; } };
  });
  afterAll(() => { Object.assign(netzweg, { http: undefined }, alt); rmSync(ort, { recursive: true, force: true }); });
  const neu = () => { const sh = neueShell(B, new Ablage(false), { python: async () => ({ aus: '' }), oeffne: () => 0, eingaben: () => '' }, () => 0); return async (z: string) => { const r = await sh.fuehre(z); return r.aus + r.fehler; }; };
  it('klont, holt Neues nach und lehnt push ab', async () => {
    const t = neu(); expect(await t('git clone https://git.beliebig.example/team/spiel.git')).toMatch(/Geklont nach spiel: 1 Dateien, 3 Stände/); expect(await t('cd spiel; cat a.txt; git log --oneline')).toMatch(/Stand 3[\s\S]*Nr 3[\s\S]*Nr 1/); expect(await t('git status')).toContain('Nichts zu tun');
    writeFileSync(join(ort, 'a.txt'), 'Stand 4\n'); g('commit', '-am', 'Nr 4'); await t('git config user.name Mia'); await t('git pull'); expect(await t('cat a.txt')).toBe('Stand 4\n'); expect(await t('git push')).toContain('Passwort');
  });
  it('merkt sich große Pakete, aber keine großen Einzeldateien', () => { const ab = new Ablage(false), g = new Uint8Array(6e6); expect(ab.uebernimm({ setze: [['p/.git/objects/pack/pack-1.pack', g], ['p/film.mp4', g]], weg: [] })).toEqual(['p/film.mp4']); });
  it('kann flach klonen und meldet Fehler verständlich', async () => { const t = neu(); expect(await t('git clone --depth 1 git@git.beliebig.example:team/spiel.git s')).toContain('1 Stand'); expect(await t('git clone https://git.beliebig.example/gibts/nicht')).toContain('nicht öffentlich'); expect(await t('ls')).toBe('s\n'); expect(await t('git clone https://ich:geheim@git.beliebig.example/x')).toContain('Passwörter'); });
});
