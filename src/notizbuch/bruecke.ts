/** Verbindung zur Blattwerk-Brücke, dem kleinen Programm auf dem eigenen Rechner (werkzeuge/bruecke).
 *  Alles, was man dazu sieht und einstellt, steckt in einem Baustein: brueckeFeld(). Er steht auf der Seite „Internet-Brücke“ und bei Bedarf unter dem Terminal. */
import type { HttpClient } from 'isomorphic-git'; import { h } from '../dom';
export interface Zustand { name: string; version: string; dienste: string[]; art: 'auto' | 'direkt' | 'hand'; adresse: string; proxy: string; anmeldung: string; falsch: boolean; angemeldet: boolean; gefunden: boolean; gesperrt: boolean }
export const netzweg: { bruecke: string; fehlt: boolean; http?: HttpClient } = { bruecke: 'http://localhost:8765', fehlt: false };
const frage = async (aendern?: object): Promise<Zustand> => { const a = await fetch(netzweg.bruecke + '/', aendern ? { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(aendern) } : {}); if (!a.ok) throw new Error(await a.text()); return await a.json() as Zustand; };
export const zustand = () => frage().catch(() => null);
/** Läuft die Brücke, und kennt sie den Dienst? */
export const bereit = async (dienst = 'git') => { const ja = !!netzweg.http || !!(await zustand())?.dienste?.includes(dienst); netzweg.fehlt = !ja; return ja; };
/** Hat gerade etwas nicht geklappt, was man auf der Einstellungsseite lösen kann? */
export const brauchtHilfe = async () => { const f = netzweg.fehlt; netzweg.fehlt = false; const z = await zustand(); return f || !!z?.anmeldung || !!z?.gesperrt; };
export type System = 'windows' | 'mac' | 'linux' | 'linux-arm' | ''; type Rechner = Exclude<System, ''>;
/** Welches Programm passt? '' heißt: auf diesem Gerät gibt es keines (Tablet, Handy, Chromebook). */
export function system(ua: string, finger = 0): System { if (/Android|iPhone|iPad|CrOS/.test(ua) || /Mac/.test(ua) && finger > 1) return ''; return /Windows/.test(ua) ? 'windows' : /Mac/.test(ua) ? 'mac' : /Linux/.test(ua) ? /aarch64|arm/i.test(ua) ? 'linux-arm' : 'linux' : ''; }
const DATEI: Record<Rechner, [string, string]> = { windows: ['blattwerk-bruecke.exe', 'Windows'], mac: ['blattwerk-bruecke-mac.zip', 'Mac'], linux: ['blattwerk-bruecke-linux.zip', 'Linux'], 'linux-arm': ['blattwerk-bruecke-linux-arm.zip', 'Raspberry Pi'] };
const LINUX = ['ZIP entpacken, dann Doppelklick auf blattwerk-bruecke.', 'Passiert nichts: Rechtsklick auf die Datei, dann „Als Programm ausführen“.'];
const START: Record<Rechner, string[]> = {
  windows: ['Doppelklick auf blattwerk-bruecke.exe.', 'Warnt Windows: „Weitere Informationen“, dann „Trotzdem ausführen“.'],
  mac: ['ZIP öffnen, dann Doppelklick auf blattwerk-bruecke.', 'Warnt der Mac: Systemeinstellungen → Datenschutz & Sicherheit → „Dennoch öffnen“.'],
  linux: LINUX, 'linux-arm': LINUX,
};
const PROBE = 'github.com/octocat/Hello-World/info/refs?service=git-upload-pack';

/** Laden, Zustand, Weg ins Internet, Anmeldung und Probe. weiter() läuft einmal, sobald alles bereit ist (für das Terminal). */
export function brueckeFeld(weiter?: () => void, sys: System = system(navigator.userAgent, navigator.maxTouchPoints)): HTMLElement {
  const licht = h('p', { class: 'wstand', role: 'status' }, '○ Suche die Brücke …'), inhalt = h('div'), el = h('section', { class: 'bruecke', 'aria-label': 'Internet-Brücke' }, h('div', { class: 'leiste' }, h('b', {}, 'Internet-Brücke'), h('span', { class: 'luft' }), licht), inhalt) as HTMLElement;
  if (weiter) el.firstElementChild!.append(h('button', { type: 'button', class: 'klein', 'aria-label': 'Schließen', onclick: () => el.remove() }, '✕'));
  let bild = '', war = false; const zeige = (t: string, da = false) => { licht.textContent = t; licht.classList.toggle('da', da); };
  const laden = (s: Rechner, k = '') => h('a', { class: k, href: './bruecke/' + DATEI[s][0], download: DATEI[s][0] }, k ? `Für ${DATEI[s][1]} laden` : DATEI[s][1]);
  const ohne = () => sys ? [h('p', {}, 'Für manches im Internet braucht der Browser Hilfe: ein kleines Programm auf diesem Computer. Du startest es nur, installiert wird nichts.'), h('ol', {}, h('li', {}, laden(sys, 'knopf haupt')), ...START[sys].map(t => h('li', {}, t)), h('li', {}, 'Es erscheint ein Fenster „Blattwerk-Brücke“. Lass es offen, hier geht es von selbst weiter. Fragt der Browser nach Zugriff auf Geräte oder Apps im lokalen Netz: erlauben.')), h('p', { class: 'leise' }, 'Anderes System? ', ...(Object.keys(DATEI) as Rechner[]).filter(s => s !== sys).flatMap((s, i) => [i ? ', ' : '', laden(s)]))] : [h('p', {}, 'Die Brücke gibt es nur für Computer mit Windows, Mac oder Linux. Alles andere klappt auch hier.')];
  const mit = (z: Zustand): Node[] => {
    const melde = h('p', { class: 'leise', role: 'status' }), tu = async (w: object) => { try { zeichne(await frage(w), true); return true; } catch (e) { melde.textContent = e instanceof TypeError ? 'Die Brücke antwortet nicht mehr.' : String((e as Error).message); return false; } };
    const probe = h('button', { type: 'button', onclick: async () => { probe.disabled = true; melde.textContent = 'Probiere …'; let t: string; try { const a = await fetch(`${netzweg.bruecke}/git/${PROBE}`); t = a.ok ? '✓ Der Weg ins Internet ist frei.' : '✗ ' + await a.text(); await a.body?.cancel().catch(() => 0); } catch { t = '✗ Die Brücke antwortet nicht.'; } probe.disabled = false; const n = await zustand(); if (n && n.anmeldung !== z.anmeldung) zeichne(n, true); (el.querySelector('.probe') ?? melde).textContent = t; } }, 'Verbindung testen') as HTMLButtonElement; melde.classList.add('probe');
    const aus = h('button', { type: 'button', onclick: async () => { try { const a = await fetch(netzweg.bruecke + '/ende', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: '{}' }); if (!a.ok) throw new Error(await a.text()); zeichne(null); } catch (e) { melde.textContent = e instanceof TypeError ? 'Die Brücke antwortet nicht mehr.' : (e as Error).message; } } }, 'Brücke beenden');
    const teile: Node[] = [];
    if (z.anmeldung || z.angemeldet) { const n = h('input', { type: 'text', autocomplete: 'username', autocapitalize: 'off', spellcheck: false }) as HTMLInputElement, p = h('input', { type: 'password', autocomplete: 'current-password' }) as HTMLInputElement, f = h('form', { class: 'anmeldung', onsubmit: (e: Event) => { e.preventDefault(); void tu({ name: n.value, passwort: p.value }).then(ok => { if (ok && weiter) fertig(); }); } }, h('label', {}, 'Name', n), h('label', {}, 'Passwort', p), h('button', { type: 'submit' }, 'Anmelden'));
      teile.push(z.anmeldung ? h('div', { class: 'wichtig' }, h('b', {}, z.falsch ? 'Name oder Passwort stimmt nicht.' : `Der Proxy ${z.anmeldung} möchte eine Anmeldung.`), h('p', {}, 'Meist sind es die Zugangsdaten vom Schulcomputer. Sie bleiben auf diesem Rechner und sind vergessen, sobald du das Programm schließt.'), f) : h('details', {}, h('summary', {}, `Angemeldet bei ${z.proxy}`), f)); }
    if (z.gesperrt) teile.push(h('div', { class: 'wichtig' }, h('b', {}, 'Ich finde keinen Weg ins Internet.'), h('p', {}, 'Ist der Computer im Netz? Wenn ja, frag deine Lehrkraft nach der Adresse des Proxys und trag sie unter „Proxy der Schule“ ein.')));
    const adr = h('input', { type: 'text', value: z.adresse, placeholder: '10.1.1.1:8080', 'aria-label': 'Adresse des Proxys', autocapitalize: 'off', spellcheck: false, disabled: z.art !== 'hand' }) as HTMLInputElement, setze = h('button', { type: 'button', disabled: z.art !== 'hand', onclick: () => void tu({ art: 'hand', adresse: adr.value }) }, 'Übernehmen') as HTMLButtonElement; adr.addEventListener('keydown', e => { if (e.key === 'Enter') setze.click(); });
    const wahl = (art: Zustand['art'], t: string, u: string, ...mehr: Node[]) => h('div', { class: 'wahl' }, h('label', {}, h('input', { type: 'radio', name: 'bweg', checked: z.art === art, onchange: () => { adr.disabled = setze.disabled = art !== 'hand'; if (art === 'hand') adr.focus(); else void tu({ art }); } }), h('span', {}, h('b', {}, t), h('small', {}, u))), ...mehr);
    teile.push(h('fieldset', {}, h('legend', {}, 'Weg ins Internet'), wahl('auto', 'Automatisch', z.gefunden ? `selbst gefunden: ${z.proxy}` : 'nimmt die Einstellung dieses Computers oder sucht den Proxy selbst'), wahl('direkt', 'Direkt', 'ohne Proxy, zum Beispiel zu Hause'), wahl('hand', 'Proxy der Schule', 'Adresse und Port von Hand', h('div', { class: 'leiste' }, adr, setze))), h('div', { class: 'leiste' }, probe, melde, h('span', { class: 'luft' }), aus)); return teile;
  };
  /** Baut nur neu, wenn sich etwas geändert hat, damit beim Tippen nichts verschwindet. */
  function zeichne(z: Zustand | null, sofort = false) { const neu = JSON.stringify(z); if (z) zeige(z.anmeldung ? '● Anmeldung nötig' : z.gesperrt ? '● Kein Weg ins Internet' : z.proxy ? `● Verbunden über ${z.proxy}` : '● Verbunden', !z.anmeldung && !z.gesperrt); else zeige('○ Warte auf das Programm …'); if (neu === bild && !sofort) return; bild = neu; inhalt.replaceChildren(...(z ? mit(z) : ohne())); }
  function fertig() { if (war) return; war = true; setTimeout(() => { if (el.isConnected) { el.remove(); weiter!(); } }, 900); }
  let ersteAntwort = true; const schau = async () => { const z = await zustand(); zeichne(z); if (weiter && z && !z.anmeldung && !z.gesperrt && !ersteAntwort) fertig(); ersteAntwort = false; };
  void schau(); let lebte = false; const uhr = setInterval(() => { if (!el.isConnected) { if (lebte) clearInterval(uhr); return; } lebte = true; if (!war && !document.hidden) void schau(); }, 2000); return el;
}
export const brueckeSeite = () => h('div', {}, h('p', {}, 'Damit holst du Dinge aus dem Internet ins Terminal, zum Beispiel mit ', h('code', {}, 'git clone'), '.'), brueckeFeld());
