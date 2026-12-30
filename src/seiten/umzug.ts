/** #/umzug „Gerät wechseln“: die eigene Sitzung mit QR-Code oder Einmalcode auf ein anderes Gerät mitnehmen. Verschlüsselung und Ablauf: src/treff/umzug.ts */
import { eigen, h, lade, speicher } from '../dom'; import { zeichen } from '../bilder'; import { knopf, melder } from '../netz/seite'; import { qr } from '../treff/qr'; import { eigenerServer } from '../treff/anmeldung'; import { serverwahl } from '../treff/serverwahl'; import { getippt, kurz, liesServer } from '../treff/adresse'; import { scanner } from '../los/scanner';
import { type Abholung, adresse, alsLink, type Angebot, ausLink, biete, drueck, gehtMit, hole, inhalt, liesAdresse, liesCode, type Paket, packeStand, raeumeHier, uebernimm } from '../treff/umzug';
const basis = () => location.origin + location.pathname, liste = (t: string[]) => t.length > 1 ? t.slice(0, -1).join(', ') + ' und ' + t[t.length - 1] : t[0] ?? '';
const schritt = (...k: (Node | string | null)[]) => h('div', { class: 'uebung umzugkarte' }, ...k), zahlEl = (z: string) => h('p', { class: 'umzugzahl' }, h('b', {}, z));
const zurueck = () => h('p', {}, h('a', { href: '#/umzug' }, '← Gerät wechseln')), warten = (t: string) => h('p', { class: 'umzugwarten', role: 'status' }, t);
let offen: Angebot | null = null, laeuft = 0; const schluss = () => { offen?.zu(); offen = null; laeuft++; };
addEventListener('hashchange', () => { if (!location.hash.startsWith('#/umzug')) schluss(); });
/** Wer schon hier ist und noch einmal auf „Gerät wechseln“ tippt, fängt von vorn an. Die Adresse ändert sich dabei nicht. */
let vorn = () => {}; document.addEventListener('click', e => { if (location.hash === '#/umzug' && (e.target as Element).closest?.('a[href="#/umzug"]')) { e.preventDefault(); schluss(); vorn(); } });

/** Über welchen Treffpunkt? Der zur Website gehört, sonst einer der eigenen Gruppe. */
async function welcher() { if (eigenerServer()) return eigenerServer(); if (!eigen.an) return ''; const { treff } = await import('../treff/treff'), S = treff.gruppe?.server ?? []; return S.find(s => liesServer(s)?.art === 'internet') ?? S[0] ?? ''; }
async function meinPaket(seite: string): Promise<Paket> {
  if (!eigen.an) return packeStand(seite); const [{ treff }, { schreibeEinladung }] = await Promise.all([import('../treff/treff'), import('../treff/gruppe/schluessel')]), g = treff.gruppe; if (!g) throw new Error('Die Verbindung zu deiner Gruppe fehlt noch. Warte einen Moment.');
  await treff.sichere(); const l = await treff.frage<{ k: string; z: number }[]>('stand.liste'); return { v: 1, seite: '#/', werte: [], dateien: [], link: schreibeEinladung(g.e), name: g.e.karte.n, stand: l.map(x => [x.k, x.z]) };
}

// ---- Altes Gerät
function mitnehmen(el: HTMLElement, seite: string) {
  schluss(); const lauf = laeuft, gilt = () => lauf === laeuft && el.isConnected, zeige = (...k: (Node | string | null)[]) => { el.replaceChildren(zurueck(), schritt(...k)); };
  const nochmal = (t: string) => { if (gilt()) zeige(h('h2', {}, 'Mitnehmen'), h('p', { class: 'meldung warn' }, t), knopf('Neuen Code zeigen', () => mitnehmen(el, seite), 'haupt'), h('details', {}, h('summary', {}, 'Es geht ohne Treffpunkt nicht weiter?'), h('div', { class: 'umzugohne' })), null); const o = el.querySelector<HTMLElement>('.umzugohne'); if (o) void ohneServer(o, seite); };
  zeige(warten('Einen Moment …')); void (async () => {
    let paket: Paket; try { paket = await meinPaket(seite); } catch (e) { nochmal((e as Error).message); return; }
    if (!paket.link && !paket.werte.length && !paket.dateien.length) { zeige(h('h2', {}, 'Hier gibt es noch nichts zum Mitnehmen'), h('p', {}, 'In diesem Browser ist noch keine Arbeit gespeichert. Möchtest du etwas hierher holen?'), knopf('Hierher holen', () => holen(el), 'haupt')); return; }
    const server = await welcher(); if (!server) { const o = h('div'); zeige(h('h2', {}, 'Mitnehmen'), o); await ohneServer(o, seite, paket); return; }
    try {
      const a = await biete(server); if (!gilt()) { a.zu(); return; } offen = a; const netz = liesServer(server)?.art === 'netz', link = basis() + adresse(server, a.tuer, a.lang);
      const klein = matchMedia('(max-width: 700px)').matches, scan = h('div', {}, h('p', {}, klein ? 'Oder scanne das hier mit einem anderen Handy oder Tablet.' : 'Öffne die Kamera, halte sie auf den Code und tippe auf den Link.', netz ? ' Es muss dafür im selben WLAN sein.' : ''), h('div', { class: 'umzugqr' }, qr(link, 'QR-Code zum Mitnehmen')));
      const tippen = netz ? null : h('div', { class: 'umzugcode' }, h('p', {}, klein ? 'Öffne dort Blattwerk, klick ganz unten auf ' : 'Oder an einem anderen Computer: Öffne dort Blattwerk, klick ganz unten auf ', h('b', {}, 'Gerät wechseln'), ', dann auf ', h('b', {}, 'Hierher holen'), '.'), h('p', { class: 'umzugzahl' }, h('b', { 'aria-label': [...a.code].join(' ') }, a.code)), eigenerServer() ? null : h('p', { class: 'leise' }, 'Treffpunkt: ' + kurz(server)));
      zeige(h('h2', {}, klein && tippen ? 'Tippe diesen Code am Computer ein' : 'Scanne den Code mit deinem Handy'), ...(klein ? [tippen, scan] : [scan, tippen]), h('p', { class: 'leise' }, 'Der Code gilt einmal und nur wenige Minuten. Zeig ihn niemandem. Lass diese Seite offen.'), h('p', {}, 'Das kommt mit: ', paket.link ? h('span', {}, 'dein Platz in der Gruppe als ', h('b', {}, paket.name ?? '')) : liste(inhalt(paket)) || 'deine Einstellungen', '.'));
      const g = await a.gast(); if (!gilt()) return;
      const ja = await new Promise<boolean>(r => { zeige(h('h2', {}, 'Bist du das?'), h('p', {}, 'Ein Gerät hat sich gemeldet. Steht darauf genau diese Zahl?'), zahlEl(g.zahl), h('div', { class: 'leiste' }, knopf('Ja, schicken', () => r(true), 'haupt'), knopf('Nein, abbrechen', () => r(false)))); el.querySelector<HTMLButtonElement>('.haupt')?.focus(); });
      if (!ja) { await g.ablehnen().catch(() => 0); a.zu(); nochmal('Abgebrochen. Es wurde nichts verschickt.'); return; }
      const w = warten('Wird übertragen …'); zeige(h('h2', {}, 'Einen Moment noch'), w, paket.link ? h('p', {}, 'Tippe auf dem anderen Gerät auf ', h('b', {}, 'Hineingehen'), '. Lass diese Seite offen, bis hier steht, dass alles angekommen ist.') : null);
      await g.schicke(paket, t => { w.textContent = `Wird übertragen … ${Math.round(t * 100)} %`; }); if (paket.link) w.textContent = 'Warte auf dein anderes Gerät …'; await g.fertig(); a.zu(); if (offen === a) offen = null; if (gilt()) angekommen(el);
    } catch (e) { offen?.zu(); offen = null; nochmal((e as Error).message); }
  })();
}
function angekommen(el: HTMLElement) {
  const m = melder(), weg = knopf(eigen.an ? 'Hier abmelden' : 'Hier löschen', () => m.tu(async () => { if (eigen.an) await (await import('../treff/treff')).treff.abmelden(); else await raeumeHier(); el.replaceChildren(schritt(h('h2', {}, '✓ Aufgeräumt'), h('p', {}, 'Von deiner Arbeit ist an diesem Gerät nichts mehr zu sehen.'), h('a', { class: 'knopf', href: '#/' }, 'Zur Startseite'))); }), 'haupt');
  el.replaceChildren(schritt(h('h2', {}, '✓ Alles angekommen'), h('p', {}, 'Du kannst am anderen Gerät weitermachen.'), h('p', {}, h('b', {}, 'Gehört dieses Gerät nicht dir?'), eigen.an ? ' Dann melde dich hier ab.' : ' Dann lösche deine Arbeit hier, damit die Nächsten bei null anfangen.'), h('div', { class: 'leiste' }, weg, h('a', { class: 'knopf', href: '#/' }, 'Es ist mein Gerät, behalten')), m.el));
}
/** Kein Treffpunkt da: Kleines passt in den QR-Code selbst, sonst eine Datei. In einer Gruppe hilft der eigene Link. */
async function ohneServer(el: HTMLElement, seite: string, p?: Paket) {
  try { p ??= await meinPaket(seite); } catch { return; } if (p.link) { const { linkVon } = await import('../treff/leiten'); el.replaceChildren(h('p', {}, 'Mit deinem eigenen Schlüssel kommst du an jedem Gerät in deine Gruppe. Er gilt dauerhaft, zeig ihn also niemandem.'), h('div', { class: 'umzugqr' }, qr(linkVon(p.link), 'Dein eigener Schlüssel'))); return; }
  const t = await alsLink(p), datei = knopf('Als Datei speichern', async () => { lade('mein-stand.blattwerk', await drueck(p!) as Uint8Array<ArrayBuffer>, 'application/octet-stream'); }), sauber = h('details', { class: 'leise' }, h('summary', {}, 'Das ist nicht mein Gerät'), h('p', {}, 'Lösche deine Arbeit hier erst, wenn sie am anderen Gerät da ist.'), knopf('Hier löschen', async () => { if (confirm('Ist am anderen Gerät alles angekommen? Hier ist es danach weg.')) { await raeumeHier(); location.hash = '#/'; } }));
  el.replaceChildren(...(t ? [h('p', {}, 'Scanne den Code mit deinem Handy. Deine Arbeit steckt im Code selbst, nichts geht über einen Server.'), h('div', { class: 'umzugqr' }, qr(`${basis()}#/umzug/d~${t}`, 'QR-Code mit deiner Arbeit')), h('p', { class: 'leise' }, 'Zeig ihn niemandem: Wer ihn scannt, hat eine Kopie.')] : [h('p', {}, 'Für einen QR-Code ist es zu viel. Speichere deine Arbeit als Datei und öffne sie am anderen Gerät unter „Gerät wechseln“.')]), datei, sauber);
}

// ---- Neues Gerät
const hatStand = () => { try { return Object.keys(eigen.an ? sessionStorage : localStorage).some(k => /^iw:(l:|m:|ueb:|los|notizbuch|frei:)/.test(k) && gehtMit(k.slice(3))); } catch { return false; } };
function holen(el: HTMLElement) {
  schluss(); const m = melder(), eigener = eigenerServer(), code = h('input', { type: 'text', class: 'ncode', autocomplete: 'off', autocapitalize: 'characters', spellcheck: false, maxlength: 12, placeholder: 'ABCD-EFGH', 'aria-label': 'Code vom anderen Gerät', required: true, oninput: () => { const c = code.value.toUpperCase().replace(/[^A-Z0-9]/g, '').slice(0, 8); code.value = c.length > 4 ? c.slice(0, 4) + '-' + c.slice(4) : c; } }), wahl = serverwahl({ eigen: eigener, gemerkt: speicher.lies('treffadresse', ''), beispiel: 'z. B. treff.schule.de', titel: 'Treffpunkt (steht unter dem Code)' });
  const datei = h('input', { type: 'file', hidden: true, onchange: () => void m.tu(async () => { const f = datei.files?.[0]; datei.value = ''; if (!f) return; if (f.size > 80e6) throw new Error('Die Datei ist zu groß.'); let p: Paket; try { p = await ausLink(btoa([...new Uint8Array(await f.arrayBuffer())].map(x => String.fromCharCode(x)).join(''))); } catch { throw new Error('Das ist keine Datei mit einem Stand aus Blattwerk.'); } frage(el, p); }) });
  el.replaceChildren(zurueck(), h('form', { class: 'uebung umzugkarte', onsubmit: (e: Event) => { e.preventDefault(); void m.tu(async () => { const c = liesCode(code.value), s = getippt(wahl.wert()); if (!c) throw new Error('Der Code hat acht Zeichen, zum Beispiel ABCD-EFGH.'); if (!s) throw new Error('Diese Adresse verstehe ich nicht. Sie sieht aus wie treff.schule.de.'); m.sag('Einen Moment …'); await abholen(el, s, c.tuer, c.geheim); }); } }, h('h2', {}, 'Hierher holen'), h('ol', {}, h('li', {}, 'Öffne Blattwerk auf dem anderen Gerät.'), h('li', {}, 'Tippe dort unten auf ', h('b', {}, 'Gerät wechseln'), ' und dann auf ', h('b', {}, 'Mitnehmen'), '.'), h('li', {}, 'Gib hier den Code ein, der dort steht.')), code, wahl.el, h('button', { class: 'haupt' }, 'Holen'), m.el),
    h('details', { class: 'uebung' }, h('summary', {}, 'Mit der Kamera scannen oder eine Datei öffnen'), scanner(t => { const i = t.indexOf('#/umzug/'), g = i >= 0 && t.slice(i + 8); if (!g || !liesAdresse(g) && !g.startsWith('d~')) return { ok: false, satz: 'Das ist kein Code zum Mitnehmen.' }; void ausAdresse(el, g); return { ok: true, satz: 'Gefunden.' }; }), datei, knopf('Datei öffnen', () => datei.click()))); code.focus();
}
async function abholen(el: HTMLElement, server: string, tuer: string, geheim: string) {
  schluss(); const lauf = laeuft, a: Abholung = await hole(server, tuer, geheim), gilt = () => lauf === laeuft; const w = warten('Warte auf dein Ja am anderen Gerät …');
  el.replaceChildren(schritt(h('h2', {}, 'Vergleiche die Zahl'), h('p', {}, 'Steht auf dem anderen Gerät dieselbe Zahl? Dann tippe dort auf ', h('b', {}, 'Ja, schicken'), '.'), zahlEl(a.zahl), w));
  try { const p = await a.hole(t => { w.textContent = `Wird übertragen … ${Math.round(t * 100)} %`; }); if (!gilt()) { a.zu(); return; } if (p.link) await inDieGruppe(p, a); else { await a.fertig(); setTimeout(() => a.zu(), 1500); if (hatStand()) frage(el, p); else await nimm(el, p); } } catch (e) { a.zu(); if (gilt()) fehler(el, (e as Error).message); }
}
const fehler = (el: HTMLElement, t: string) => el.replaceChildren(zurueck(), schritt(h('h2', {}, 'Das hat nicht geklappt'), h('p', { class: 'meldung warn' }, t), h('p', {}, 'Lass dir auf dem anderen Gerät einen neuen Code zeigen.'), knopf('Code eintippen', () => holen(el), 'haupt')));
async function nimm(el: HTMLElement, p: Paket) { const zuviel = await uebernimm(p); el.replaceChildren(schritt(h('h2', {}, '✓ Alles da'), h('p', {}, `Mitgekommen: ${liste(inhalt(p)) || 'deine Einstellungen'}.`), zuviel.length ? h('p', { class: 'meldung warn' }, `Zu groß für diesen Browser: ${zuviel.join(', ')}`) : null, h('a', { class: 'knopf haupt', href: p.seite }, 'Weitermachen'))); }
/** Hier gibt es schon Arbeit, oder das Paket kam ohne Rückfrage: erst zeigen, was kommt. */
function frage(el: HTMLElement, p: Paket) { el.replaceChildren(zurueck(), schritt(h('h2', {}, 'Übernehmen?'), h('p', {}, `Es kommt: ${liste(inhalt(p)) || 'nur Einstellungen'}.`), hatStand() ? h('p', {}, 'Hier liegt schon Arbeit. Beides wird zusammengeführt: Was gelöst ist, bleibt gelöst, und keine Datei geht verloren.') : null, h('div', { class: 'leiste' }, knopf('Übernehmen', () => void nimm(el, p).catch(e => fehler(el, (e as Error).message)), 'haupt'), h('a', { class: 'knopf', href: '#/' }, 'Nein')))); }
/** Eigener Platz in einer Gruppe: hineingehen wie mit dem eigenen Link. Das alte Gerät erfährt es, wenn der Stand hier ist. */
async function inDieGruppe(p: Paket, a: Abholung) {
  const [{ treff }, { liesEinladung }] = await Promise.all([import('../treff/treff'), import('../treff/gruppe/schluessel')]), e = await liesEinladung(p.link!); if (!e) throw new Error('Die Einladung ist beschädigt.'); if (treff.angemeldet) throw new Error(`In diesem Tab bist du schon als ${treff.name} in ${treff.gruss?.raum}. Melde dich dort erst ab.`);
  const ab = treff.hoere(() => { if (treff.zustand === 'drin') { ab(); void warteAufStand(); } });
  const warteAufStand = async () => { for (let i = 0; i < 600 && treff.zustand === 'drin'; i++) { const da = new Map((await treff.frage<{ k: string; z: number }[]>('stand.liste').catch(() => [])).map(x => [x.k, x.z])); if ((p.stand ?? []).every(([k, z]) => (da.get(k) ?? 0) >= z)) { await a.fertig().catch(() => 0); break; } await new Promise(r => setTimeout(r, 1000)); } setTimeout(() => a.zu(), 1500); };
  treff.grund = ''; location.hash = '#/treffpunkt'; treff.zeigeEinladung(e);
}
async function ausAdresse(el: HTMLElement, rest: string) {
  if (rest.startsWith('d~')) { try { frage(el, await ausLink(rest.slice(2))); } catch { fehler(el, 'Der Code ist unvollständig.'); } return; }
  const x = liesAdresse(rest); if (!x) { fehler(el, 'Der Link ist unvollständig.'); return; } el.replaceChildren(schritt(warten('Verbinde mit deinem anderen Gerät …'))); try { await abholen(el, x.server, x.tuer, x.geheim); } catch (e) { fehler(el, (e as Error).message); }
}
export function umzugSeite(rest: string, seite: string): HTMLElement {
  const el = h('div', { class: 'umzuginnen' }), wahl = (bild: string, t: string, u: string, f: () => void) => h('button', { type: 'button', class: 'kachel mitbild', onclick: f }, zeichen(bild), h('span', {}, h('b', {}, t), h('small', {}, u)));
  const start = () => el.replaceChildren(h('div', { class: 'kacheln' }, wahl('oeffnen', 'Mitnehmen', 'Von hier auf dein Handy oder einen anderen Computer', () => mitnehmen(el, seite)), wahl('haken', 'Hierher holen', 'Mit dem Code, den dein anderes Gerät zeigt', () => holen(el))), h('details', { class: 'leise' }, h('summary', {}, 'Was passiert mit meinen Daten?'), h('p', {}, 'Mit kommen deine gelösten Aufgaben, dein Stand aus „Wo stehe ich?“, deine Programme und Dateien. In einem Treffpunkt ist es dein Platz in der Gruppe. Ein laufender Test bleibt, wo er ist.'), h('p', {}, 'Alles wird auf deinem Gerät verschlüsselt und erst auf dem anderen wieder lesbar. Der Treffpunkt reicht es nur durch und hebt nichts auf.'))); vorn = start;
  if (rest) { history.replaceState(null, '', '#/umzug'); /* das Geheimnis steht dann nicht mehr in der Adresszeile */ setTimeout(() => void ausAdresse(el, rest)); }
  else start();
  return h('div', { class: 'umzug' }, h('h1', {}, 'Gerät wechseln'), el);
}
