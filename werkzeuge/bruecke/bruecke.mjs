/** Blattwerk-Brücke für den Entwicklungsserver, gleiche Regeln wie das Programm in programm/: reicht lesende Git-Zugriffe (clone, fetch, pull) an beliebige öffentliche Git-Server weiter.
 *  Browser dürfen diese Server nicht direkt ansprechen. Alles andere wird abgelehnt, damit daraus kein offener Proxy wird:
 *  nur https, nur Rechnernamen, nur git-upload-pack, keine Anmeldedaten, nur Antworten in Git-Form, begrenzte Größe.
 *  Adresse: <bruecke>/git/github.com/name/projekt.git/info/refs?service=git-upload-pack */
export const GRENZE = 40e6, FRIST = 60000;
const NAME = /^(?=.{4,253}$)([a-z0-9]([a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z][a-z0-9-]{0,61}[a-z0-9]$/, INTERN = /(^|\.)(localhost|local|internal|intranet|lan|home|corp|arpa|test|invalid|onion)$/;
class Nein extends Error { constructor(code, t) { super(t); this.code = code; } }

/** Prüft Ziel und Art des Zugriffs, liefert die Adresse. */
export function pruefe(methode, adresse) {
  const u = new URL(adresse); if (u.protocol !== 'https:' || u.port || u.username || u.password) throw new Nein(400, 'Nur https ohne Anmeldung und ohne eigenen Port');
  if (!NAME.test(u.hostname) || INTERN.test(u.hostname)) throw new Nein(403, 'Dieser Rechnername ist nicht erlaubt');
  const lesen = methode === 'GET' && u.pathname.endsWith('/info/refs') && u.search === '?service=git-upload-pack', packen = methode === 'POST' && u.pathname.endsWith('/git-upload-pack') && !u.search;
  if (!lesen && !packen) throw new Nein(403, 'Hier geht nur git clone, fetch und pull'); return u;
}
const begrenzt = body => { let n = 0; return body?.pipeThrough(new TransformStream({ transform(t, s) { n += t.byteLength; if (n > GRENZE) s.error(new Error('zu groß')); else s.enqueue(t); } })); };

/** @param {Request} q @param {{ pfad?: string, herkunft: string[], hole?: typeof fetch, vorher?: (host: string) => Promise<void> }} e */
export async function bruecke(q, { pfad = '/', herkunft, hole = fetch, vorher = async () => {} }) {
  const von = q.headers.get('origin') ?? '', erlaubt = herkunft.includes(von), kopf = { 'Access-Control-Allow-Origin': erlaubt ? von : 'null', 'Vary': 'Origin', 'X-Content-Type-Options': 'nosniff', 'Cache-Control': 'no-store', 'Access-Control-Allow-Private-Network': 'true' };
  const sag = (code, t) => new Response(t, { status: code, headers: { ...kopf, 'Content-Type': 'text/plain; charset=utf-8' } });
  if (!erlaubt) return sag(403, 'Diese Webseite darf die Brücke nicht benutzen');
  if (q.method === 'OPTIONS') return new Response(null, { status: 204, headers: { ...kopf, 'Access-Control-Allow-Methods': 'GET, POST', 'Access-Control-Allow-Headers': 'content-type, accept, git-protocol', 'Access-Control-Max-Age': '86400' } });
  try {
    const hier = new URL(q.url); if (!hier.pathname.startsWith(pfad)) throw new Nein(404, 'Unbekannte Adresse');
    if (q.method === 'GET' && hier.pathname === pfad && !hier.search) return new Response(JSON.stringify({ name: 'blattwerk-bruecke', version: 'dev', dienste: ['git'], einstellbar: false, art: 'auto', adresse: '', proxy: '', anmeldung: '', falsch: false, angemeldet: false, gefunden: false, gesperrt: false }), { headers: { ...kopf, 'Content-Type': 'application/json' } });
    const git = pfad + 'git/'; if (!hier.pathname.startsWith(git)) throw new Nein(404, 'Diesen Dienst kennt die Brücke nicht');
    let ziel = 'https://' + hier.pathname.slice(git.length) + hier.search; const inhalt = q.method === 'POST' ? await q.arrayBuffer() : undefined; if (inhalt && inhalt.byteLength > 2e6) throw new Nein(413, 'Anfrage zu groß');
    const headers = { 'User-Agent': 'git/2.40 blattwerk', Accept: q.headers.get('accept') ?? '*/*' }; if (inhalt) headers['Content-Type'] = 'application/x-git-upload-pack-request';
    for (let i = 0; i < 4; i++) {   // Umleitungen selbst verfolgen und jedes Ziel neu prüfen
      const u = pruefe(q.method, ziel); await vorher(u.hostname); const a = await hole(u.href, { method: q.method, headers, body: inhalt, redirect: 'manual', signal: AbortSignal.timeout(FRIST) });
      if (a.status >= 300 && a.status < 400 && a.headers.get('location')) { await a.body?.cancel(); ziel = new URL(a.headers.get('location'), u).href; continue; }
      if (!a.ok) { await a.body?.cancel(); return sag([401, 403, 404].includes(a.status) ? a.status : 502, 'Der Git-Server antwortet mit ' + a.status); }
      const art = a.headers.get('content-type') ?? ''; if (!/^application\/x-git-upload-pack-(advertisement|result)$/.test(art)) { await a.body?.cancel(); throw new Nein(502, 'Das ist kein Git-Server'); }
      return new Response(begrenzt(a.body), { status: 200, headers: { ...kopf, 'Content-Type': art } });
    }
    throw new Nein(502, 'Zu viele Umleitungen');
  } catch (e) { return e instanceof Nein ? sag(e.code, e.message) : e instanceof TypeError && /URL/.test(e.message) ? sag(400, 'Unlesbare Adresse') : sag(502, 'Der Git-Server ist nicht erreichbar'); }
}
