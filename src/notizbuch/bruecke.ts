/** Weg ins Internet für alles, was der Browser allein nicht darf (zum Beispiel git clone). Zwei Wege: das Programm „Blattwerk-Treffpunkt“ auf
 *  diesem Rechner (Repo blattwerk-treffpunkt) oder das der Lehrkraft, wenn sie es in der Gruppe erlaubt.
 *  Einstellen lässt es sich mit brueckeFeld(): auf der Seite Treffpunkt → Weg ins Internet und bei Bedarf unter dem Terminal. */
import type { HttpClient } from 'isomorphic-git'; import { h } from '../dom'; import { treff } from '../treff/treff';
export interface Zustand { server?: string; name: string; version: string; dienste: string[]; art: 'auto' | 'direkt' | 'hand'; adresse: string; proxy: string; anmeldung: string; falsch: boolean; angemeldet: boolean; gefunden: boolean; gesperrt: boolean }
/** erlaubnis: Das Programm läuft, kennt diese Webseite aber noch nicht. Was es dazu sagt. */
export const netzweg: { bruecke: string; fehlt: boolean; erlaubnis: string; http?: HttpClient } = { bruecke: 'http://localhost:8765', fehlt: false, erlaubnis: '' };
class Unerlaubt extends Error {}
const frage = async (aendern?: object): Promise<Zustand> => { const a = await fetch(netzweg.bruecke + '/', aendern ? { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(aendern) } : {}); if (a.status === 428 || a.status === 403) throw new Unerlaubt(await a.text()); if (!a.ok) throw new Error(await a.text()); return await a.json() as Zustand; };
export const zustand = () => frage().then(z => { netzweg.erlaubnis = ''; return z; }, e => { netzweg.erlaubnis = e instanceof Unerlaubt ? e.message : ''; return null; });
/** Eine neue Webseite muss man im Fenster des Programms bestätigen. Danach geht es von selbst weiter, weil die Seite alle paar Sekunden nachfragt. */
export const brauchtErlaubnis = () => h('div', { class: 'wichtig', role: 'status' }, h('b', {}, 'Das Programm läuft und fragt nach'), h('p', {}, `${netzweg.erlaubnis}. Dort steht die Adresse ${location.origin}. Stimmt sie, wähle „Ja“, hier geht es dann von selbst weiter.`), h('p', { class: 'leise' }, 'So kann keine fremde Webseite deinen Treffpunkt steuern. Gefragt wird nur einmal. Siehst du kein Fenster, liegt es vielleicht hinter dem Browser.'));
const durchTreff: HttpClient = { async request({ url, method = 'GET', body }) {
  const teile: Uint8Array[] = []; if (body) for await (const t of body as unknown as AsyncIterable<Uint8Array>) teile.push(t); const b = new Uint8Array(teile.reduce((n, t) => n + t.length, 0)); let i = 0; for (const t of teile) { b.set(t, i); i += t.length; }
  const u = new URL(url), r = await treff.holeNetz(method, u.pathname, u.search.slice(1), b); return { url, method, statusCode: 200, statusMessage: 'OK', headers: { 'content-type': r.art }, body: (async function* () { yield r.inhalt; })() as never };
} };
/** Holt etwas über das Programm auf diesem Rechner, für die Gruppe, die man leitet. */
export async function holeHier(methode: string, pfad: string, frage_: string, inhalt: Uint8Array): Promise<{ art: string; inhalt: Uint8Array }> {
  let a: Response; try { a = await fetch(`${netzweg.bruecke}${pfad}${frage_ ? '?' + frage_ : ''}`, { method: methode, ...(methode === 'POST' ? { headers: { 'Content-Type': 'application/x-git-upload-pack-request' }, body: inhalt as Uint8Array<ArrayBuffer> } : {}) }); } catch { throw new Error('Auf dem Computer deiner Lehrkraft läuft das Treffpunkt-Programm gerade nicht.'); } if (!a.ok) throw new Error(await a.text()); return { art: a.headers.get('content-type') ?? '', inhalt: new Uint8Array(await a.arrayBuffer()) };
}
/** Der beste Weg für einen Dienst: eigenes Programm, sonst der Treffpunkt, sonst keiner. */
export async function weg(dienst = 'git'): Promise<{ http: HttpClient; basis: string } | null> {
  netzweg.fehlt = false; if (netzweg.http) return { http: netzweg.http, basis: `${netzweg.bruecke}/${dienst}` }; if (treff.internet) return { http: durchTreff, basis: `https://treffpunkt.invalid/${dienst}` };
  if ((await zustand())?.dienste?.includes(dienst)) return { http: (await import('isomorphic-git/http/web')).default, basis: `${netzweg.bruecke}/${dienst}` }; netzweg.fehlt = true; return null;
}
/** Hat gerade etwas nicht geklappt, was man auf der Einstellungsseite lösen kann? */
export const brauchtHilfe = async () => { const f = netzweg.fehlt; netzweg.fehlt = false; if (treff.internet) return false; const z = await zustand(); return f || !!z?.anmeldung || !!z?.gesperrt; };
export type System = 'windows' | 'linux' | 'linux-arm' | ''; type Rechner = Exclude<System, ''>;
/** Welches Programm passt? '' heißt: auf diesem Gerät gibt es keines (Mac, Tablet, Handy, Chromebook). */
export function system(ua: string): System { if (/Android|iPhone|iPad|CrOS|Mac/.test(ua)) return ''; return /Windows/.test(ua) ? 'windows' : /Linux/.test(ua) ? /aarch64|arm/i.test(ua) ? 'linux-arm' : 'linux' : ''; }
const DATEI: Record<Rechner, [string, string]> = { windows: ['blattwerk-treffpunkt.exe', 'Windows'], linux: ['blattwerk-treffpunkt-linux.zip', 'Linux'], 'linux-arm': ['blattwerk-treffpunkt-linux-arm.zip', 'Raspberry Pi'] };
const LINUX = ['ZIP entpacken, dann Doppelklick auf blattwerk-treffpunkt.', 'Passiert nichts: Rechtsklick auf die Datei, dann „Als Programm ausführen“.'];
const START: Record<Rechner, string[]> = {
  windows: ['Doppelklick auf blattwerk-treffpunkt.exe.', 'Warnt Windows: „Weitere Informationen“, dann „Trotzdem ausführen“.'],
  linux: LINUX, 'linux-arm': LINUX,
};
const LADEN = 'https://github.com/tna76874/blattwerk-treffpunkt/releases/latest/download/';
const PROBE = 'github.com/octocat/Hello-World/info/refs?service=git-upload-pack';

const laden = (s: Rechner, k = '') => h('a', { class: k, href: LADEN + DATEI[s][0] }, k ? `Für ${DATEI[s][1]} laden` : DATEI[s][1]);
/** Das Programm laden und starten, passend zum System. */
export const programmLaden = (sys: System = system(navigator.userAgent)): HTMLElement => h('div', {}, ...(sys ? [h('p', {}, 'Dafür braucht dieser Computer ein kleines Programm. Du startest es nur, installiert wird nichts.'), h('ol', {}, h('li', {}, laden(sys, 'knopf haupt')), ...START[sys].map(t => h('li', {}, t)), h('li', {}, 'Es erscheint ein Fenster „Blattwerk-Treffpunkt“. Lass es offen, hier geht es von selbst weiter. Fragt der Browser nach Zugriff auf Geräte oder Apps im lokalen Netz: erlauben.')), h('p', { class: 'leise' }, 'Anderes System? ', ...(Object.keys(DATEI) as Rechner[]).filter(s => s !== sys).flatMap((s, i) => [i ? ', ' : '', laden(s)]))] : [h('p', {}, 'Das Programm gibt es nur für Computer mit Windows oder Linux. Mitmachen und einen Treffpunkt auf einem Server leiten geht auch hier.')]));

/** Laden, Zustand, Weg ins Internet, Anmeldung und Probe. weiter() läuft einmal, sobald alles bereit ist (für das Terminal). */
export function brueckeFeld(weiter?: () => void, sys: System = system(navigator.userAgent)): HTMLElement {
  const licht = h('p', { class: 'wstand', role: 'status' }, '○ Suche das Programm …'), inhalt = h('div'), el = h('section', { class: 'bruecke', 'aria-label': 'Weg ins Internet' }, h('div', { class: 'leiste' }, h('b', {}, 'Weg ins Internet'), h('span', { class: 'luft' }), licht), inhalt) as HTMLElement;
  if (weiter) el.firstElementChild!.append(h('button', { type: 'button', class: 'klein', 'aria-label': 'Schließen', onclick: () => el.remove() }, '✕'));
  let bild = '', war = false; const zeige = (t: string, da = false) => { licht.textContent = t; licht.classList.toggle('da', da); };
  const mit = (z: Zustand): Node[] => {
    const melde = h('p', { class: 'leise', role: 'status' }), tu = async (w: object) => { try { zeichne(await frage(w), true); return true; } catch (e) { melde.textContent = e instanceof TypeError ? 'Das Programm antwortet nicht mehr.' : String((e as Error).message); return false; } };
    const probe = h('button', { type: 'button', onclick: async () => { probe.disabled = true; melde.textContent = 'Probiere …'; let t: string; try { const a = await fetch(`${netzweg.bruecke}/git/${PROBE}`); t = a.ok ? '✓ Der Weg ins Internet ist frei.' : '✗ ' + await a.text(); await a.body?.cancel().catch(() => 0); } catch { t = '✗ Das Programm antwortet nicht.'; } probe.disabled = false; const n = await zustand(); if (n && n.anmeldung !== z.anmeldung) zeichne(n, true); (el.querySelector('.probe') ?? melde).textContent = t; } }, 'Verbindung testen') as HTMLButtonElement; melde.classList.add('probe');
    const aus = h('button', { type: 'button', onclick: async () => { if (z.server && !confirm('Dein Server läuft gerade. Die Klasse findet sich dann nicht mehr. Trotzdem beenden?')) return; try { const a = await fetch(netzweg.bruecke + '/ende', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: '{}' }); if (!a.ok) throw new Error(await a.text()); zeichne(null); } catch (e) { melde.textContent = e instanceof TypeError ? 'Das Programm antwortet nicht mehr.' : (e as Error).message; } } }, 'Programm beenden');
    const teile: Node[] = [];
    if (z.anmeldung || z.angemeldet) { const n = h('input', { type: 'text', autocomplete: 'username', autocapitalize: 'off', spellcheck: false }) as HTMLInputElement, p = h('input', { type: 'password', autocomplete: 'current-password' }) as HTMLInputElement, f = h('form', { class: 'anmeldung', onsubmit: (e: Event) => { e.preventDefault(); void tu({ name: n.value, passwort: p.value }).then(ok => { if (ok && weiter) fertig(); }); } }, h('label', {}, 'Name', n), h('label', {}, 'Passwort', p), h('button', { type: 'submit' }, 'Anmelden'));
      teile.push(z.anmeldung ? h('div', { class: 'wichtig' }, h('b', {}, z.falsch ? 'Name oder Passwort stimmt nicht.' : `Der Proxy ${z.anmeldung} möchte eine Anmeldung.`), h('p', {}, 'Meist sind es die Zugangsdaten vom Schulcomputer. Sie bleiben auf diesem Rechner und sind vergessen, sobald du das Programm schließt.'), f) : h('details', {}, h('summary', {}, `Angemeldet bei ${z.proxy}`), f)); }
    if (z.gesperrt) teile.push(h('div', { class: 'wichtig' }, h('b', {}, 'Ich finde keinen Weg ins Internet.'), h('p', {}, 'Ist der Computer im Netz? Wenn ja, frag deine Lehrkraft nach der Adresse des Proxys und trag sie unter „Proxy der Schule“ ein.')));
    const adr = h('input', { type: 'text', value: z.adresse, placeholder: '10.1.1.1:8080', 'aria-label': 'Adresse des Proxys', autocapitalize: 'off', spellcheck: false, disabled: z.art !== 'hand' }) as HTMLInputElement, setze = h('button', { type: 'button', disabled: z.art !== 'hand', onclick: () => void tu({ art: 'hand', adresse: adr.value }) }, 'Übernehmen') as HTMLButtonElement; adr.addEventListener('keydown', e => { if (e.key === 'Enter') setze.click(); });
    const wahl = (art: Zustand['art'], t: string, u: string, ...mehr: Node[]) => h('div', { class: 'wahl' }, h('label', {}, h('input', { type: 'radio', name: 'bweg', checked: z.art === art, onchange: () => { adr.disabled = setze.disabled = art !== 'hand'; if (art === 'hand') adr.focus(); else void tu({ art }); } }), h('span', {}, h('b', {}, t), h('small', {}, u))), ...mehr);
    teile.push(h('fieldset', {}, h('legend', {}, 'Weg ins Internet'), wahl('auto', 'Automatisch', z.gefunden ? `selbst gefunden: ${z.proxy}` : 'nimmt die Einstellung dieses Computers oder sucht den Proxy selbst'), wahl('direkt', 'Direkt', 'ohne Proxy, zum Beispiel zu Hause'), wahl('hand', 'Proxy der Schule', 'Adresse und Port von Hand, das Programm fragt einmal nach', h('div', { class: 'leiste' }, adr, setze))), h('div', { class: 'leiste' }, probe, melde, h('span', { class: 'luft' }), aus)); return teile;
  };
  /** Baut nur neu, wenn sich etwas geändert hat, damit beim Tippen nichts verschwindet. */
  function zeichne(z: Zustand | null, sofort = false) {
    const t = !treff.verbunden || treff.leitung ? '' : treff.internet ? 'an' : 'aus', neu = JSON.stringify([t, z, netzweg.erlaubnis]), gleich = neu === bild && !sofort; bild = neu;
    if (t === 'an') { zeige('● Verbunden über euren Treffpunkt', true); if (!gleich) inhalt.replaceChildren(...durchRaum()); return; }
    if (t === 'aus' && !z) { zeige('○ In diesem Raum ausgeschaltet'); if (!gleich) inhalt.replaceChildren(h('p', { class: 'meldung info' }, 'Dein Treffpunkt könnte das übernehmen, aber der Weg ins Internet ist in diesem Raum ausgeschaltet. Deine Lehrkraft schaltet ihn unter „Regeln“ ein.'), h('details', {}, h('summary', {}, 'Stattdessen ein eigenes Programm benutzen'), programmLaden(sys))); return; }
    if (z) zeige(z.anmeldung ? '● Anmeldung nötig' : z.gesperrt ? '● Kein Weg ins Internet' : z.proxy ? `● Verbunden über ${z.proxy}` : '● Verbunden', !z.anmeldung && !z.gesperrt); else zeige(netzweg.erlaubnis ? '○ Bestätige diese Webseite im Programm' : '○ Warte auf das Programm …'); if (gleich) return;
    inhalt.replaceChildren(...(z ? mit(z) : [netzweg.erlaubnis ? brauchtErlaubnis() : programmLaden(sys)])); }
  const durchRaum = (): Node[] => { const melde = h('p', { class: 'leise probe', role: 'status' }), b = h('button', { type: 'button', onclick: async () => { b.disabled = true; melde.textContent = 'Probiere …'; const u = new URL('https://x/git/' + PROBE); try { await treff.holeNetz('GET', u.pathname, u.search.slice(1), new Uint8Array()); melde.textContent = '✓ Der Weg ins Internet ist frei.'; } catch (e) { melde.textContent = '✗ ' + (e as Error).message; } b.disabled = false; } }, 'Verbindung testen') as HTMLButtonElement; return [h('p', {}, 'Dein Treffpunkt holt alles für dich. Du brauchst kein eigenes Programm und musst nichts einstellen.'), h('div', { class: 'leiste' }, b, melde)]; };
  function fertig() { if (war) return; war = true; setTimeout(() => { if (el.isConnected) { el.remove(); weiter!(); } }, 900); }
  let ersteAntwort = true; const schau = async () => { const z = treff.internet ? null : await zustand(); zeichne(z); if (weiter && treff.internet) { fertig(); return; } if (weiter && z && !z.anmeldung && !z.gesperrt && !ersteAntwort) fertig(); ersteAntwort = false; };
  void schau(); let lebte = false; const uhr = setInterval(() => { if (!el.isConnected) { if (lebte) clearInterval(uhr); return; } lebte = true; if (!war && !document.hidden) void schau(); }, 2000); return el;
}
export const brueckeSeite = () => h('div', {}, h('p', {}, 'Manches aus dem Internet gibt der Browser nicht frei, zum Beispiel ', h('code', {}, 'git clone'), ' im Terminal. Das Treffpunkt-Programm auf deinem Computer holt es. Bist du in einem Treffpunkt, kann auch er das übernehmen, wenn deine Lehrkraft es erlaubt.'), brueckeFeld());
