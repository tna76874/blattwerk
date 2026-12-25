/** Kleiner Webserver und Abruf im Treffpunkt. Ausgeliefert werden nur Dateien des gewählten Ordners aus der Dateiablage. */
import { alsText, type Stand as Dateien } from '../notizbuch/ablage'; import { imRaum, kennung, lies, netz } from './netz';
export interface Antwort { status: number; art: string; text: string; b64?: boolean; ms?: number }
interface Paket extends Antwort { id: string; frage: string }
const ART: Record<string, string> = { html: 'text/html', htm: 'text/html', css: 'text/css', js: 'text/javascript', json: 'application/json', csv: 'text/csv', svg: 'image/svg+xml', png: 'image/png', jpg: 'image/jpeg', jpeg: 'image/jpeg', gif: 'image/gif', webp: 'image/webp' };
const MAX = 1_500_000, sicher = (t: string) => t.replace(/[&<>"']/g, z => `&#${z.charCodeAt(0)};`);
const seite = (status: number, t: string): Antwort => ({ status, art: 'text/html', text: `<h1>${status === 200 ? '' : status + ' '}${sicher(t)}</h1>` });
export const base64 = (b: Uint8Array) => { let s = ''; for (let i = 0; i < b.length; i += 8192) s += String.fromCharCode(...b.subarray(i, i + 8192)); return btoa(s); };
/** Beantwortet einen Abruf. Pfade mit .. und versteckte Dateien (Punkt am Anfang) gibt es nicht. */
export function liefere(dateien: Dateien, ordner: string, frage: string): Antwort {
  let w: string; try { w = decodeURIComponent(frage.split(/[?#]/)[0]); } catch { return seite(400, 'Unlesbare Adresse'); }
  const t = w.split('/').filter(Boolean); if (t.some(x => x.startsWith('.') || /[\\\0]/.test(x))) return seite(404, 'Nicht gefunden');
  const vor = ordner ? ordner + '/' : '', p = vor + t.join('/'), da = dateien.get(p) ?? null;
  if (!da || !t.length) { const o = t.length ? p + '/' : vor, i = dateien.get(o + 'index.html'); if (i) return gib(i, 'index.html'); const l = [...new Set([...dateien.keys()].filter(k => k.startsWith(o)).map(k => k.slice(o.length).replace(/\/.*/, '/')))].filter(k => k && !k.startsWith('.')).sort(); if (!l.length) return seite(404, 'Nicht gefunden'); const wo = '/' + t.map(x => x + '/').join(''); return { status: 200, art: 'text/html', text: `<h1>Dateien in ${sicher(wo)}</h1><ul>${l.map(k => `<li><a href="${sicher(wo + k)}">${sicher(k)}</a></li>`).join('')}</ul>` }; }
  return gib(da, p);
}
function gib(i: Uint8Array, name: string): Antwort { if (i.length > MAX) return seite(413, 'Die Datei ist zu groß (höchstens 1,5 MB)'); const art = ART[name.split('.').pop()!.toLowerCase()] ?? 'text/plain', t = alsText(i); return t !== null && !art.startsWith('image/') ? { status: 200, art, text: t } : { status: 200, art: art === 'text/plain' ? 'application/octet-stream' : art, text: base64(i), b64: true }; }

let server: { ordner: string; dateien: Dateien; ende: () => void } | null = null; const wartet = new Map<string, (a: Paket) => void>(); let hoert = 0, halt: (() => void) | null = null;
export const serverOrdner = () => server ? server.ordner || '.' : null; export const abrufe: { zeit: number; von: string; frage: string; status: number }[] = [];
/** Hört auf Webpakete, solange ein Server läuft oder ein Abruf wartet. */
function ohr(n: number) {
  hoert += n; if (hoert && !halt) halt = netz.hoere(neu => { for (const { n } of neu) { if (!n || n.dienst !== 'web' || n.an !== netz.ich) continue; const x = lies<Paket>(n); if (!x || typeof x.id !== 'string') continue;
    if (typeof x.status === 'number') { const w = wartet.get(n.von + x.id); if (w) { wartet.delete(n.von + x.id); w(x as Paket); } }
    else if (typeof x.frage === 'string' && server) { const a = liefere(server.dateien, server.ordner, x.frage.slice(0, 500)); abrufe.push({ zeit: n.zeit, von: n.von, frage: x.frage.slice(0, 80), status: a.status }); if (abrufe.length > 50) abrufe.shift(); void netz.sende(n.von, 'web', { id: x.id, ...a }).catch(() => 0); } } });
  else if (!hoert && halt) { halt(); halt = null; }
}
export function starte(ordner: string, dateien: Dateien) { stoppe(); server = { ordner, dateien, ende: () => ohr(-1) }; ohr(1); }
export function stoppe() { server?.ende(); server = null; }
export async function hole(name: string, frage: string): Promise<Antwort> {
  const s = await imRaum(); if (!s.raum.mitglieder.some(m => m.name === name)) throw new Error(`${name} ist nicht im Raum.`); ohr(1);
  try {
    for (let i = 0; i < 40 && !netz.ich; i++) await new Promise(r => setTimeout(r, 50)); const id = kennung(), start = performance.now();
    const a = new Promise<Paket>((ja, nein) => { wartet.set(name + id, ja); setTimeout(() => { wartet.delete(name + id); nein(new Error(`${name} antwortet nicht. Läuft dort ein Webserver?`)); }, 6000); }); a.catch(() => 0);
    await netz.sende(name, 'web', { id, frage }); const r = await a; return { status: r.status, art: String(r.art), text: String(r.text), b64: !!r.b64, ms: Math.round(performance.now() - start) };
  } finally { ohr(-1); }
}
export function teile(adresse: string): [string, string] | null { const m = adresse.trim().match(/^(?:http:\/\/)?([a-zäöüß][a-zäöüß0-9-]*)(?::80)?(\/.*)?$/i); return m ? [m[1].toLowerCase(), m[2] ?? '/'] : null; }
/** Löst einen Verweis auf einer Seite auf; null heißt: führt aus dem Treffpunkt hinaus. */
export function ziel(name: string, wo: string, verweis: string): [string, string] | null { try { const u = new URL(verweis, `http://${name}${wo}`), v = teile(`http://${decodeURIComponent(u.hostname)}${u.pathname}`); return u.protocol === 'http:' && !u.port ? u.hostname === new URL(`http://${name}`).hostname ? [name, u.pathname] : v : null; } catch { return null; } }
const CSP = "default-src 'none'; style-src 'unsafe-inline'; img-src data:";
/** Macht aus einer fremden Seite eine harmlose: ohne Skripte, Formulare und Nachladen. Bilder und Stile aus dem Raum werden eingesetzt.
 *  Das virtuelle Netzwerk (src/netzwerk) holt und löst Verweise auf eigene Weise auf. */
export async function harmlos(a: Antwort, name: string, wo: string, holeTeil = hole, loese = ziel): Promise<{ html: string; links: { text: string; ziel: [string, string] | null }[] }> {
  const leer = document.implementation.createHTMLDocument('');
  if (a.art !== 'text/html') { if (a.b64 && /^image\/(png|jpeg|gif|webp)$/.test(a.art)) { const b = leer.createElement('img'); b.src = `data:${a.art};base64,${a.text}`; leer.body.append(b); } else { const p = leer.createElement('pre'); p.textContent = a.b64 ? 'Diese Datei lässt sich nicht anzeigen.' : a.text; leer.body.append(p); } }
  else {
    const d = new DOMParser().parseFromString(a.text, 'text/html'); let n = 0; const innen = async (v: string | null) => { const z = v && loese(name, wo, v); if (!z || n++ > 7) return null; try { const r = await holeTeil(...z); return r.status === 200 ? r : null; } catch { return null; } };
    for (const l of d.querySelectorAll('link[rel=stylesheet]')) { const r = await innen(l.getAttribute('href')), s = d.createElement('style'); s.textContent = r && !r.b64 ? r.text : ''; l.replaceWith(s); }
    for (const b of d.querySelectorAll('img')) { const v = b.getAttribute('src'); b.removeAttribute('srcset'); if (v?.startsWith('data:image/')) continue; const r = await innen(v); if (r?.b64 && r.art.startsWith('image/')) b.setAttribute('src', `data:${r.art};base64,${r.text}`); else b.removeAttribute('src'); }
    d.querySelectorAll('script,base,meta,link,iframe,frame,object,embed,form,animate,set,noscript,template,portal').forEach(e => { if (e.matches('form')) e.replaceWith(...e.childNodes); else e.remove(); });
    leer.head.innerHTML = d.head.innerHTML; leer.body.innerHTML = d.body.innerHTML;
  }
  const links = [...leer.querySelectorAll('a,area')].flatMap(l => { const v = l.getAttribute('href') ?? l.getAttribute('xlink:href'); l.removeAttribute('href'); l.removeAttribute('xlink:href'); l.removeAttribute('target'); l.removeAttribute('ping'); return v && !v.startsWith('#') ? [{ text: l.textContent?.trim().slice(0, 40) || v.slice(0, 40), ziel: loese(name, wo, v) }] : []; }).slice(0, 20);
  leer.querySelectorAll('a').forEach(l => { (l as HTMLElement).style.textDecoration = 'underline'; });
  const m = leer.createElement('meta'); m.httpEquiv = 'Content-Security-Policy'; m.content = CSP; leer.head.prepend(m); return { html: '<!doctype html>' + leer.documentElement.outerHTML, links };
}
