/** Programme auf den Geräten: DHCP, DNS, Webserver, Textserver, Mailserver und die Wegeauskunft der Router. Jedes spricht nur über den Netzwerkstapel. */
import { geraeteadresse, hat, imNetz, istIp, istMac, istMaske, istName, netzVon, NULL_IP, punkte, RUNDRUF, zahl } from './adressen'; import { bereich, istPfad } from './plan'; import type { Rechner } from './rechner'; import type { Verbindung } from './tcp';
type Roh = Record<string, unknown>; const json = (t: string): Roh => { try { const x = JSON.parse(t) as unknown; return x && typeof x === 'object' && !Array.isArray(x) ? x as Roh : {}; } catch { return {}; } };
export interface Besuch { zeit: number; von: string; text: string }
export interface Brief { von: string; an: string; betreff: string; text: string }
/** Was die Dienste sich merken, solange das Gerät an ist. */
export class Merker { besuche: Besuch[] = []; vergeben = new Map<string, string>(); post = new Map<string, Brief[]>(); gaeste = new Set<Verbindung>(); }
const MERKER = new WeakMap<Rechner, Merker>(); export const merker = (r: Rechner) => { let m = MERKER.get(r); if (!m) MERKER.set(r, m = new Merker()); return m; };
const notiere = (r: Rechner, von: string, text: string) => { const b = merker(r).besuche; b.push({ zeit: Date.now(), von, text: text.slice(0, 200) }); if (b.length > 60) b.shift(); r.netz.sag('zustand'); };
/** Zerlegt, was ankommt, in Zeilen. */
export function zeilenweise(v: Verbindung, f: (z: string) => void) { let rest = ''; v.nimm = t => { rest += t; let i: number; while ((i = rest.indexOf('\n')) >= 0) { const z = rest.slice(0, i).replace(/\r$/, ''); rest = rest.slice(i + 1); f(z); } if (rest.length > 5000) v.brichAb('Zeile zu lang'); }; }

export function starteDienste(r: Rechner): () => void {
  const d = r.plan.dienste, ab: (() => void)[] = []; merker(r).vergeben.clear(); if (d.dhcp?.an) ab.push(dhcpServer(r)); if (d.dns?.an) ab.push(dnsServer(r)); if (d.web?.an) ab.push(webserver(r)); if (d.text?.an) try { ab.push(textserver(r)); } catch { /* Port belegt */ } if (d.mail?.an && d.mail.domain) ab.push(mailserver(r)); if (r.router && r.plan.rip) ab.push(wegeauskunft(r));
  return () => { ab.forEach(f => f()); merker(r).gaeste.clear(); };
}

// ---- DHCP
function dhcpServer(r: Rechner) {
  const c = r.plan.dienste.dhcp!, vergeben = merker(r).vergeben;
  return r.lauscheUdp(67, (u, _p, karte) => {
    const a = karte >= 0 ? r.adresse(karte) : null, m = json(u.daten), mac = m.mac; if (!a || !istMac(mac) || typeof m.nr !== 'number' || !imNetz(a.ip, c.von, a.maske)) return; const sag = (x: Roh) => { r.sendeUdp(RUNDRUF, 67, 68, JSON.stringify({ ...x, nr: m.nr, mac, server: a.ip }), karte); };
    if (m.t === 'discover' || m.t === 'request' && m.server === a.ip) { const belegt = new Set([...vergeben].filter(([x]) => x !== mac).map(([, ip]) => ip).concat(r.ips)), schon = vergeben.get(mac), ip = schon && !belegt.has(schon) ? schon : bereich(c.von, c.bis).map(punkte).find(x => !belegt.has(x) && geraeteadresse(x, c.maske)); if (!ip) { if (m.t === 'request') sag({ t: 'nak' }); return; } if (m.t === 'discover') { vergeben.set(mac, ip); sag({ t: 'offer', ip, maske: c.maske, gateway: c.gateway, dns: c.dns }); } else if (m.ip === ip) { vergeben.set(mac, ip); sag({ t: 'ack', ip, maske: c.maske, gateway: c.gateway, dns: c.dns }); r.netz.sag('zustand'); } else sag({ t: 'nak' }); }
  });
}
/** Fragt per Rundruf nach einer Adresse. Das erste Angebot gilt. true: Es hat geklappt. */
export async function holeAdresse(r: Rechner, karte: number): Promise<boolean> {
  const lauf = r.lauf, mac = r.plan.karten[karte].mac; for (let versuch = 0; versuch < 4; versuch++) {
    if (lauf !== r.lauf) return false; const nr = Math.floor(r.netz.zufall() * 1e9), ok = await new Promise<boolean>(ja => {
      let server = '', aus = () => {}; const fertig = (x: boolean) => { stopp(); aus(); ja(x); }, stopp = r.netz.uhr.nach(r.netz.geduld(48), () => fertig(false)), sag = (x: Roh) => { r.sendeIp({ an: RUNDRUF, von: NULL_IP, karte, prot: 'udp', d: { vonPort: 68, anPort: 67, daten: JSON.stringify({ ...x, nr, mac }) } }); };
      try { aus = r.lauscheUdp(68, u => { const m = json(u.daten); if (m.nr !== nr || m.mac !== mac || !istIp(m.server)) return; if (m.t === 'nak' && m.server === server) { fertig(false); return; } const { ip, maske } = m; if (!istIp(ip) || !istMaske(maske) || !geraeteadresse(ip, maske)) return; if (m.t === 'offer' && !server) { server = m.server; sag({ t: 'request', ip, server }); } else if (m.t === 'ack' && m.server === server) { r.lease[karte] = { ip, maske, gateway: istIp(m.gateway) ? m.gateway : '', dns: istIp(m.dns) ? m.dns : '', server }; r.stelleVor(karte); r.netz.sag('zustand'); fertig(true); } }); } catch { fertig(false); return; } sag({ t: 'discover' });
    }); if (ok) return true; await r.schlaf(r.netz.geduld(10));
  } return false;
}

// ---- DNS
function dnsServer(r: Rechner) {
  const e = r.plan.dienste.dns!.eintraege; return r.lauscheUdp(53, (u, p) => { const m = json(u.daten); if (!istName(m.frage) || typeof m.nr !== 'number') return; const name = m.frage, tiefe = typeof m.tiefe === 'number' ? m.tiefe : 0, da = e.find(([n]) => n === name), sag = (x: Roh) => { r.sendeUdp(p.von, 53, u.vonPort, JSON.stringify({ nr: m.nr, name, ...x })); }; notiere(r, p.von, `fragt nach ${name}`); if (da) sag({ ip: da[1] }); else if (r.dns && !r.ips.includes(r.dns) && tiefe < 4) void fragDns(r, r.dns, name, tiefe + 1).then(ip => sag({ ip }), () => sag({ fehler: 1 })); else sag({ fehler: 1 }); });
}
let frei = 20000;
function fragDns(r: Rechner, server: string, name: string, tiefe = 0): Promise<string> {
  return new Promise((ja, nein) => { const nr = Math.floor(r.netz.zufall() * 1e9), port = frei = frei >= 40000 ? 20000 : frei + 1; let n = 0, stopp = () => {}; const ende = (f: () => void) => { stopp(); aus(); r.udpFehler.delete(port); f(); }, aus = r.lauscheUdp(port, u => { const m = json(u.daten); if (m.nr === nr) ende(() => istIp(m.ip) ? ja(m.ip) : nein(new Error(`Den Namen ${name} kennt der DNS-Server nicht`))); });
    r.udpFehler.set(port, t => ende(() => nein(new Error(t === 'Port geschlossen' ? `Auf ${server} läuft kein DNS-Server` : `DNS-Server ${server}: ${t}`))));
    const los = () => { const f = r.sendeUdp(server, port, 53, JSON.stringify({ frage: name, nr, ...(tiefe ? { tiefe } : {}) })); if (f) { ende(() => nein(new Error(`DNS-Server: ${f}`))); return; } stopp = r.netz.uhr.nach(r.netz.geduld(60), () => { if (++n < 2) los(); else ende(() => nein(new Error(`Der DNS-Server ${server} antwortet nicht`))); }); }; los(); });
}
/** Macht aus einem Namen eine IP-Adresse. */
export async function loeseAuf(r: Rechner, name: string): Promise<string> { name = name.trim().toLowerCase(); if (zahl(name) !== null) return name; if (name === 'localhost') return '127.0.0.1'; if (!istName(name) || /^[\d.]+$/.test(name)) throw new Error(`„${name.slice(0, 40)}“ ist weder eine IP-Adresse noch ein Name`); if (!r.dns) throw new Error(`Den Namen ${name} kann ich nicht auflösen, es ist kein DNS-Server eingetragen`); return fragDns(r, r.dns, name); }

// ---- Web
export interface Seite { status: number; art: string; text: string; ip: string; ms: number }
const SAGT: Record<number, string> = { 200: 'OK', 400: 'Bad Request', 404: 'Not Found', 405: 'Method Not Allowed' }, sicher = (t: string) => t.replace(/[&<>"']/g, z => `&#${z.charCodeAt(0)};`);
function webserver(r: Rechner) {
  const seiten = r.plan.dienste.web!.seiten; return r.tcp.lausche(80, v => { let kopf = ''; v.nimm = t => {
    kopf += t; const i = kopf.search(/\r?\n\r?\n/); if (i < 0) { if (kopf.length > 6000) v.brichAb('Anfrage zu lang'); return; } v.nimm = () => 0; const m = kopf.match(/^([A-Z]+) (\S{1,300}) HTTP\/1\.[01]\r?\n/), frage = m ? `${m[1]} ${m[2].slice(0, 80)}` : '?', nurKopf = m?.[1] === 'HEAD', antworte = (s: number, art: string, text: string) => { notiere(r, v.fern, `${frage} → ${s}`); v.schreib(`HTTP/1.1 ${s} ${SAGT[s]}\r\nServer: Blattwerk\r\nContent-Type: ${art}; charset=utf-8\r\nContent-Length: ${text.length}\r\nConnection: close\r\n\r\n${nurKopf ? '' : text}`); v.zu(); };
    if (!m) { antworte(400, 'text/plain', 'Diese Anfrage verstehe ich nicht.'); return; } if (m[1] !== 'GET' && m[1] !== 'HEAD') { antworte(405, 'text/plain', 'Nur GET und HEAD.'); return; } let p = ''; try { p = decodeURIComponent(m[2].split(/[?#]/)[0]).replace(/^\/+/, ''); } catch { /* unlesbar */ } if (!p || p.endsWith('/')) p += 'index.html';
    if (istPfad(p) && hat(seiten, p)) antworte(200, p.endsWith('.css') ? 'text/css' : /\.html?$/.test(p) ? 'text/html' : 'text/plain', seiten[p]); else antworte(404, 'text/html', `<h1>404 Nicht gefunden</h1><p>${sicher(p.slice(0, 80))} gibt es auf diesem Server nicht.</p>`); }; });
}
export interface Ziel { name: string; port: number; pfad: string }
/** Zerlegt http://name:80/pfad. Der Pfad enthält danach nur erlaubte Zeichen. */
export function liesUrl(t: string): Ziel | null { const m = t.trim().match(/^(?:http:\/\/)?([^\s/:?#@]{1,80})(?::(\d{1,5}))?(\/[^\s]*)?$/i); if (!m) return null; const name = m[1].toLowerCase(), port = Number(m[2] ?? 80); if (!istIp(name) && (!istName(name) || /^[\d.]+$/.test(name)) || !port || port > 65535) return null; try { return { name, port, pfad: new URL('http://x' + (m[3] ?? '/')).pathname.slice(0, 280) }; } catch { return null; } }
export async function holeSeite(r: Rechner, z: Ziel): Promise<Seite> {
  const start = r.netz.uhr.jetzt(), ip = await loeseAuf(r, z.name), v = await r.tcp.verbinde(ip, z.port); return new Promise((ja, nein) => {
    let alles = '', stopp = () => {}; const warte = () => { stopp(); stopp = r.netz.uhr.nach(7 * r.netz.geduld(30), () => { v.brichAb('zu langsam'); }); }, lies = (zuende: string | null) => { const i = alles.indexOf('\r\n\r\n'), m = alles.match(/^HTTP\/1\.\d (\d{3})/); if (i >= 0 && m) { const n = Number(alles.slice(0, i).match(/content-length: *(\d+)/i)?.[1] ?? -1), t = alles.slice(i + 4); if (n >= 0 && t.length >= n || zuende === '' && n < 0) { stopp(); v.nimm = () => 0; v.ende = () => 0; v.zu(); ja({ status: +m[1], art: alles.slice(0, i).match(/content-type: *([\w/+-]+)/i)?.[1] ?? 'text/plain', text: n >= 0 ? t.slice(0, n) : t, ip, ms: r.netz.uhr.jetzt() - start }); return; } } if (zuende !== null) { stopp(); nein(new Error(zuende || (m ? 'Die Seite kam nicht vollständig an' : 'Die Antwort ist kein HTTP'))); } };
    v.nimm = t => { alles += t; if (alles.length > 100_000) { v.brichAb('Die Seite ist zu groß'); return; } warte(); lies(null); }; v.ende = g => lies(g); warte(); v.schreib(`GET ${z.pfad} HTTP/1.1\r\nHost: ${z.name}\r\nConnection: close\r\n\r\n`);
  });
}

// ---- Texte
function textserver(r: Rechner) { const c = r.plan.dienste.text!, g = merker(r).gaeste; return r.tcp.lausche(c.port, v => { if (g.size >= 20) { v.brichAb('voll'); return; } g.add(v); notiere(r, v.fern, 'ist verbunden'); v.ende = () => { g.delete(v); notiere(r, v.fern, 'hat aufgelegt'); }; zeilenweise(v, z => { notiere(r, v.fern, z); if (c.art === 'echo') v.schreib(z + '\n'); }); }); }

// ---- E-Mail: SMTP zum Abgeben, POP3 zum Abholen
const ADRESSE = /^([^\s@<>]{1,60})@([^\s@<>]{1,80})$/;
export function liesAdresse(t: string): { name: string; domain: string } | null { const m = t.trim().toLowerCase().match(ADRESSE); return m && istName(m[1]) && (istName(m[2]) || istIp(m[2])) ? { name: m[1], domain: m[2] } : null; }
const punktweise = (t: string) => t.replace(/\r?\n/g, '\r\n').replace(/^\./gm, '..'), brief = (von: string, an: string, z: string[]): Brief => { const i = z.indexOf(''), kopf = i < 0 ? [] : z.slice(0, i); return { von, an, betreff: (kopf.find(x => /^subject:/i.test(x)) ?? '').slice(8).trim().slice(0, 120), text: z.slice(i + 1).join('\n') }; };
function mailserver(r: Rechner) {
  const c = r.plan.dienste.mail!, post = merker(r).post, konto = (n: string) => c.konten.find(([k]) => k === n);
  const smtp = r.tcp.lausche(25, v => { let von = '', an: string[] = [], text: string[] | null = null; const sag = (t: string) => v.schreib(t + '\r\n'); sag(`220 ${c.domain} bereit`); zeilenweise(v, z => {
    if (text) { if (z !== '.') { if (text.length < 400) text.push(z.replace(/^\.\./, '.').slice(0, 1000)); return; } const b = text; text = null; for (const a of an) stelleZu(a, von, b); sag('250 Angenommen'); an = []; return; } const m = z.match(/^(HELO|EHLO|MAIL FROM:|RCPT TO:|DATA|QUIT)\s*(.*)$/i), w = m?.[1].toUpperCase(), x = m ? liesAdresse(m[2].replace(/[<>]/g, '')) : null;
    if (w === 'HELO' || w === 'EHLO') sag(`250 ${c.domain} grüßt dich`); else if (w === 'MAIL FROM:') { if (x) { von = `${x.name}@${x.domain}`; sag('250 OK'); } else sag('501 Keine gültige Adresse'); } else if (w === 'RCPT TO:') { if (!von) sag('503 Zuerst MAIL FROM'); else if (!x) sag('501 Keine gültige Adresse'); else if (x.domain === c.domain && !konto(x.name)) sag('550 Dieses Postfach gibt es hier nicht'); else if (an.length >= 10) sag('452 Zu viele Empfänger'); else { an.push(`${x.name}@${x.domain}`); sag('250 OK'); } }
    else if (w === 'DATA') { if (an.length) { text = []; sag('354 Schreib los, ein Punkt allein beendet'); } else sag('503 Zuerst RCPT TO'); } else if (w === 'QUIT') { sag('221 Tschüss'); v.zu(); } else sag('500 Diesen Befehl kenne ich nicht'); }); });
  const lege = (n: string, b: Brief) => { const l = post.get(n) ?? []; l.push(b); if (l.length > 50) l.shift(); post.set(n, l); notiere(r, b.von, `Mail für ${n}`); };
  /** Eigene Postfächer direkt, alles andere bringt dieser Server zum Server der anderen Domain. Der Zähler im Kopf verhindert Kreise. */
  const stelleZu = (a: string, von: string, z: string[]) => { const x = liesAdresse(a)!; if (x.domain === c.domain) { lege(x.name, brief(von, a, z)); return; } const kopf = z.indexOf(''), hops = z.slice(0, Math.max(0, kopf)).filter(y => /^received:/i.test(y)).length, zurueck = (grund: string) => { const w = liesAdresse(von); if (w?.domain === c.domain && konto(w.name)) lege(w.name, { von: `post@${c.domain}`, an: von, betreff: 'Nicht zugestellt', text: `Deine Mail an ${a} kam nicht an: ${grund}` }); }; if (hops > 3) { zurueck('Sie lief im Kreis.'); return; } void sendeSmtp(r, x.domain, von, a, [`Received: ${c.domain}`, ...z]).catch(e => zurueck((e as Error).message)); };
  const pop = r.tcp.lausche(110, v => { let name = '', drin = false; const sag = (t: string) => v.schreib(t + '\r\n'), l = () => post.get(name) ?? []; let weg = new Set<number>(); sag('+OK Postfach bereit'); zeilenweise(v, z => { const [w, x = ''] = z.split(' '), n = Number(x) - 1, b = l()[n]; switch (w.toUpperCase()) {
    case 'USER': name = x.toLowerCase(); drin = false; sag('+OK Passwort?'); break; case 'PASS': drin = !!konto(name) && konto(name)![1] === z.slice(5); sag(drin ? '+OK' : '-ERR Name oder Passwort stimmt nicht'); break; case 'QUIT': if (drin) post.set(name, l().filter((_, i) => !weg.has(i))); weg = new Set(); sag('+OK Tschüss'); v.zu(); break;
    default: if (!drin) sag('-ERR Zuerst anmelden'); else if (w === 'STAT') sag(`+OK ${l().length}`); else if (w === 'RETR' && b) sag(`+OK\r\nFrom: ${b.von}\r\nTo: ${b.an}\r\nSubject: ${b.betreff}\r\n\r\n${punktweise(b.text)}\r\n.`); else if (w === 'DELE' && b) { weg.add(n); sag('+OK'); } else sag('-ERR'); } }); });
  return () => { smtp(); pop(); };
}
/** Führt ein Gespräch: schickt eine Zeile, wenn die vorige Antwort da ist. */
async function gespraech(r: Rechner, server: string, port: number) {
  const v = await r.tcp.verbinde(await loeseAuf(r, server), port), da: string[] = []; let ende: string | null = null, wach = () => {}; zeilenweise(v, z => { da.push(z); wach(); }); v.ende = g => { ende = g; wach(); };
  const lies = async (): Promise<string> => { while (!da.length) { if (ende !== null) throw new Error(ende || 'Der Mailserver hat aufgelegt'); await new Promise<void>((ja, nein) => { const stopp = r.netz.uhr.nach(7 * r.netz.geduld(30), () => nein(new Error('Der Mailserver antwortet nicht'))); wach = () => { stopp(); ja(); }; }); } return da.shift()!; };
  return { lies, zu: () => v.zu(), async sag(t: string, gut: RegExp) { v.schreib(t + '\r\n'); const a = await lies(); if (!gut.test(a)) { v.zu(); throw new Error(a.replace(/^(\d{3}|-ERR) ?/, '') || 'Der Mailserver sagt nein'); } return a; } };
}
async function sendeSmtp(r: Rechner, server: string, von: string, an: string, zeilen: string[]) { const g = await gespraech(r, server, 25); await g.lies(); await g.sag(`HELO ${r.ips[0] ?? 'rechner'}`, /^250/); await g.sag(`MAIL FROM:<${von}>`, /^250/); await g.sag(`RCPT TO:<${an}>`, /^250/); await g.sag('DATA', /^354/); await g.sag(punktweise(zeilen.join('\r\n')) + '\r\n.', /^250/); await g.sag('QUIT', /^221/).catch(() => 0); g.zu(); }
export async function sendeMail(r: Rechner, server: string, b: Brief) { const v = liesAdresse(b.von), a = liesAdresse(b.an); if (!v || !a) throw new Error('Eine Mailadresse sieht aus wie anna@post.de'); await sendeSmtp(r, server, `${v.name}@${v.domain}`, `${a.name}@${a.domain}`, [`From: ${b.von}`, `To: ${b.an}`, `Subject: ${b.betreff.replace(/[\r\n]/g, ' ')}`, '', ...b.text.slice(0, 5000).split(/\r?\n/)]); }
export async function holeMails(r: Rechner, server: string, name: string, passwort: string): Promise<Brief[]> {
  const g = await gespraech(r, server, 110); await g.lies(); await g.sag(`USER ${name}`, /^\+/); await g.sag(`PASS ${passwort.replace(/[\r\n]/g, '')}`, /^\+/); const n = Math.min(50, Number((await g.sag('STAT', /^\+/)).slice(4)) || 0), l: Brief[] = [];
  for (let i = 1; i <= n; i++) { await g.sag(`RETR ${i}`, /^\+/); const z: string[] = []; for (let x = await g.lies(); x !== '.' && z.length < 500; x = await g.lies()) z.push(x.replace(/^\.\./, '.')); const k = (s: string) => (z.slice(0, z.indexOf('')).find(y => y.startsWith(s)) ?? '').slice(s.length).trim(); l.push({ von: k('From:'), an: k('To:'), betreff: k('Subject:'), text: z.slice(z.indexOf('') + 1).join('\n') }); await g.sag(`DELE ${i}`, /^\+/); } await g.sag('QUIT', /^\+/).catch(() => 0); g.zu(); return l;
}

// ---- Router erzählen ihren Nachbarn, welche Netze sie kennen (wie RIP)
function wegeauskunft(r: Rechner) {
  let an = true, stopp = () => {}; const takt = () => Math.max(10_000, r.netz.geduld(60)), aus = r.lauscheUdp(520, (u, p, karte) => {
    const a = karte >= 0 ? r.adresse(karte) : null, n = json(u.daten).netze; if (!a || !Array.isArray(n) || !imNetz(a.ip, p.von, a.maske)) return; let neu = false; for (const e of n.slice(0, 60)) { if (!Array.isArray(e) || !istIp(e[0]) || !istMaske(e[1]) || !Number.isInteger(e[2]) || e[2] < 0) continue; const netz = netzVon(e[0], e[1]), k = `${netz} ${e[1]}`, kosten = Math.min(16, e[2] + 1), alt = r.gelernt.get(k); if (r.tabelle().some(w => w.art === 'direkt' && w.netz === netz && w.maske === e[1])) continue; if (alt && alt.ueber !== p.von && alt.kosten <= kosten) continue; if (kosten >= 16) { if (alt) { r.gelernt.delete(k); neu = true; } continue; } if (r.gelernt.size >= 200 && !alt) continue; r.gelernt.set(k, { netz, maske: e[1], ueber: p.von, kosten, zeit: r.netz.uhr.jetzt() }); if (alt?.kosten !== kosten || alt.ueber !== p.von) neu = true; } if (neu) { r.netz.sag('zustand'); bald(); } });
  /** Einem Nachbarn erzählt man nicht, was man von ihm selbst weiß. */
  const erzaehle = () => r.plan.karten.forEach((_, i) => { const a = r.adresse(i); if (!a) return; const netze = r.tabelle().filter(w => w.art !== 'Gateway' && w.karte !== i && w.karte >= 0).map(w => [w.netz, w.maske, w.art === 'gelernt' ? r.gelernt.get(`${w.netz} ${w.maske}`)!.kosten : 0]).slice(0, 25); r.sendeUdp(RUNDRUF, 520, 520, JSON.stringify({ netze }), i); });
  const runde = () => { if (!an) return; const j = r.netz.uhr.jetzt(); for (const [k, w] of r.gelernt) if (j - w.zeit > 3.5 * takt()) { r.gelernt.delete(k); r.netz.sag('zustand'); } erzaehle(); stopp(); stopp = r.netz.uhr.nach(takt(), runde); }; let gleich = false; const bald = () => { if (gleich) return; gleich = true; r.netz.uhr.nach(300, () => { gleich = false; if (an) erzaehle(); }); }; stopp = r.netz.uhr.nach(200, runde); return () => { an = false; stopp(); aus(); };
}
