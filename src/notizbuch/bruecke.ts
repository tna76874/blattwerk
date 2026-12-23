/** Verbindung zur Blattwerk-Brücke: im Entwicklungsserver eingebaut, sonst das kleine Programm auf dem eigenen Rechner (werkzeuge/bruecke). */
import type { HttpClient } from 'isomorphic-git'; import { h } from '../dom';
export const netzweg: { bruecke: string; fehlt: boolean; http?: HttpClient } = { bruecke: import.meta.env.DEV && typeof location !== 'undefined' ? location.origin + '/bruecke' : 'http://localhost:8765', fehlt: false };
/** Läuft die Brücke, und kennt sie den Dienst? */
export const bereit = async (dienst = 'git') => { const ja = !!netzweg.http || await fetch(netzweg.bruecke + '/').then(async a => a.ok && ((await a.json()) as { dienste?: string[] }).dienste?.includes(dienst) === true).catch(() => false); netzweg.fehlt = !ja; return ja; };
export type System = 'windows' | 'mac' | 'linux' | 'linux-arm' | '';
/** Welches Programm passt? '' heißt: auf diesem Gerät gibt es keines (Tablet, Handy, Chromebook). */
export function system(ua: string, finger = 0): System { if (/Android|iPhone|iPad|CrOS/.test(ua) || /Mac/.test(ua) && finger > 1) return ''; return /Windows/.test(ua) ? 'windows' : /Mac/.test(ua) ? 'mac' : /Linux/.test(ua) ? /aarch64|arm/i.test(ua) ? 'linux-arm' : 'linux' : ''; }
const DATEI: Record<Exclude<System, ''>, [string, string]> = { windows: ['blattwerk-bruecke.exe', 'Windows'], mac: ['blattwerk-bruecke-mac.zip', 'Mac'], linux: ['blattwerk-bruecke-linux.zip', 'Linux'], 'linux-arm': ['blattwerk-bruecke-linux-arm.zip', 'Raspberry Pi'] };
const START: Record<Exclude<System, ''>, string[]> = {
  windows: ['Doppelklick auf blattwerk-bruecke.exe.', 'Warnt Windows: „Weitere Informationen“, dann „Trotzdem ausführen“.'],
  mac: ['ZIP öffnen, dann Doppelklick auf blattwerk-bruecke.', 'Warnt der Mac: Systemeinstellungen → Datenschutz & Sicherheit → „Dennoch öffnen“.'],
  linux: ['ZIP entpacken und im Terminal des Computers starten: ./blattwerk-bruecke'], 'linux-arm': ['ZIP entpacken und im Terminal des Computers starten: ./blattwerk-bruecke'],
};
/** Kasten unter dem Terminal: Programm laden, starten, danach geht es von selbst weiter. */
export function brueckeKasten(verbunden: () => void, sys: System = system(navigator.userAgent, navigator.maxTouchPoints)): HTMLElement {
  const zu = h('button', { type: 'button', class: 'klein', 'aria-label': 'Schließen', onclick: () => el.remove() }, '✕'), kopf = h('div', { class: 'leiste' }, h('b', {}, 'Internet für das Terminal einschalten'), h('span', { class: 'luft' }), zu), lade = (s: Exclude<System, ''>, k: string) => h('a', { class: k, href: './bruecke/' + DATEI[s][0], download: DATEI[s][0] }, k ? `Blattwerk-Brücke für ${DATEI[s][1]} laden` : DATEI[s][1]);
  const el = h('section', { class: 'bruecke', 'aria-label': 'Blattwerk-Brücke' }, kopf) as HTMLElement; if (!sys) { el.append(h('p', {}, 'Das geht nur an einem Computer mit Windows, Mac oder Linux. Alles andere im Terminal klappt auch hier.')); return el; }
  const stand = h('p', { class: 'wstand', role: 'status' }, '○ Warte auf die Blattwerk-Brücke …');
  el.append(h('p', {}, 'Dafür braucht es ein kleines Programm auf diesem Computer. Es muss nichts installiert werden.'), h('ol', {}, h('li', {}, lade(sys, 'knopf')), ...START[sys].map(t => h('li', {}, t)), h('li', {}, 'Fenster offen lassen. Fragt der Browser nach Zugriff auf Geräte oder Apps im lokalen Netz: erlauben.')), stand, h('p', { class: 'leise' }, 'Anderes System? ', ...(Object.keys(DATEI) as Exclude<System, ''>[]).filter(s => s !== sys).flatMap((s, i) => [i ? ', ' : '', lade(s, '')])));
  const uhr = setInterval(async () => { if (!el.isConnected) { clearInterval(uhr); return; } if (!await bereit() || !el.isConnected) return; clearInterval(uhr); stand.textContent = '● Verbunden'; stand.classList.add('da'); setTimeout(() => { el.remove(); verbunden(); }, 900); }, 2000); return el;
}
