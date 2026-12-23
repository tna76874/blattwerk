import { afterAll, beforeAll, describe, expect, it } from 'vitest'; import { execFileSync, spawnSync } from 'node:child_process'; import { mkdtempSync, rmSync, writeFileSync } from 'node:fs'; import { tmpdir } from 'node:os'; import { join } from 'node:path'; import * as B from 'just-bash/browser';
import { Ablage } from '../src/notizbuch/ablage'; import { neueShell } from '../src/notizbuch/terminal'; import { httpsAdresse, netzweg } from '../src/notizbuch/git';
// @ts-expect-error reines JavaScript
import { pruefe, weiche } from '../werkzeuge/git-weiche/weiche.mjs';
// @ts-expect-error reines JavaScript
import { istIntern } from '../werkzeuge/git-weiche/server.mjs';
const SEITE = 'https://s.hilberg.eu', LESEN = '/info/refs?service=git-upload-pack', antwort = (b: BodyInit | null, art = 'application/x-git-upload-pack-advertisement', status = 200, h = {}) => new Response(b, { status, headers: { 'content-type': art, ...h } });
const frag = (pfad: string, hole: unknown, init: RequestInit = {}, von = SEITE) => weiche(new Request('https://w.example' + pfad, { ...init, headers: { origin: von } }), { herkunft: [SEITE], hole }) as Promise<Response>;
describe('Git-Weiche', () => {
  it('lässt nur lesende Git-Zugriffe auf öffentliche Namen zu', () => {
    for (const h of ['github.com', 'gitlab.com', 'codeberg.org', 'git.schule.example.de']) expect(pruefe('GET', `https://${h}/a/b.git${LESEN}`).hostname).toBe(h);
    for (const a of ['https://127.0.0.1/a' + LESEN, 'https://2130706433/a' + LESEN, 'https://[::1]/a' + LESEN, 'https://localhost/a' + LESEN, 'https://nas.local/a' + LESEN, 'https://db.internal/a' + LESEN, 'http://github.com/a' + LESEN, 'https://github.com:8443/a' + LESEN, 'https://x:y@github.com/a' + LESEN, 'https://github.com/a/info/refs?service=git-receive-pack', 'https://github.com/a']) expect(() => pruefe('GET', a), a).toThrow();
    expect(() => pruefe('POST', 'https://github.com/a/git-receive-pack')).toThrow();
  });
  it('erkennt interne Adressen', () => { for (const a of ['10.1.2.3', '192.168.1.1', '169.254.169.254', '127.0.0.1']) expect(istIntern(a, 4), a).toBe(true); for (const a of ['::1', 'fd00::1', 'fe80::1', '::ffff:192.168.1.1']) expect(istIntern(a, 6), a).toBe(true); expect(istIntern('140.82.121.3', 4)).toBe(false); expect(istIntern('2606:50c0::1', 6)).toBe(false); });
  it('weist fremde Webseiten und Antworten ohne Git-Form ab', async () => { let n = 0; const hole = async () => { n++; return antwort('<html>', 'text/html'); }; expect((await frag('/github.com/a' + LESEN, hole, {}, 'https://boese.example')).status).toBe(403); expect(n).toBe(0); expect((await frag('/github.com/a' + LESEN, hole)).status).toBe(502); });
  it('prüft jede Umleitung neu und gibt keine Anmeldung weiter', async () => { const ziele: string[] = []; const um = (nach: string) => async (u: string, i: RequestInit) => { ziele.push(u); expect(Object.keys(i.headers!).join().toLowerCase()).not.toMatch(/auth|cookie/); return u.includes('alt') ? antwort(null, '', 301, { location: nach }) : antwort('ok'); }; const gut = await frag('/github.com/alt' + LESEN, um('https://codeberg.org/neu' + LESEN)); expect(await gut.text()).toBe('ok'); expect(gut.headers.get('access-control-allow-origin')).toBe(SEITE); ziele.length = 0; expect((await frag('/github.com/alt' + LESEN, um('https://169.254.169.254/neu' + LESEN))).status).toBe(403); expect(ziele).toHaveLength(1); });
  it('formt Adressen um', () => { expect(httpsAdresse('git@codeberg.org:a/b.git')).toBe('https://codeberg.org/a/b.git'); expect(httpsAdresse('ssh://git@gitlab.com/a/b')).toBe('https://gitlab.com/a/b'); });
});
/** Ein echter Git-Server im Kleinen: Die Weiche spricht mit git upload-pack auf der Platte. */
describe('git über die Weiche', () => {
  let ort = ''; const g = (...a: string[]) => execFileSync('git', ['-c', 'user.name=T', '-c', 'user.email=t@t', '-c', 'commit.gpgsign=false', ...a], { cwd: ort, stdio: 'pipe' }), alt = { ...netzweg };
  beforeAll(() => {
    ort = mkdtempSync(join(tmpdir(), 'weiche-')); g('init', '-b', 'haupt'); for (const n of [1, 2, 3]) { writeFileSync(join(ort, 'a.txt'), `Stand ${n}\n`); g('add', '.'); g('commit', '-m', `Nr ${n}`); }
    const hole = async (u: string, i: RequestInit) => { if (!u.startsWith('https://git.beliebig.example/team/spiel')) return antwort(null, 'text/plain', 404); const lesen = i.method === 'GET', r = spawnSync('git', ['upload-pack', '--stateless-rpc', ...(lesen ? ['--advertise-refs'] : []), ort], { input: lesen ? undefined : Buffer.from(i.body as ArrayBuffer), maxBuffer: 1e8 }); return antwort(new Uint8Array(Buffer.concat([Buffer.from(lesen ? '001e# service=git-upload-pack\n0000' : ''), r.stdout])), `application/x-git-upload-pack-${lesen ? 'advertisement' : 'result'}`); };
    netzweg.weiche = 'https://w.example'; netzweg.http = { request: async ({ url, method, body }) => { const teile: Uint8Array[] = []; if (body) for await (const t of body as AsyncIterable<Uint8Array>) teile.push(t); const a = await weiche(new Request(url, { method, headers: { origin: SEITE }, body: teile.length ? Buffer.concat(teile) : undefined }), { herkunft: [SEITE], hole }) as Response, b = new Uint8Array(await a.arrayBuffer()); return { url, method, statusCode: a.status, statusMessage: a.statusText, headers: Object.fromEntries(a.headers), body: (async function* () { yield b; })() as never }; } };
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
