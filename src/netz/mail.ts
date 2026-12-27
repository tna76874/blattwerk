/** E-Mail im Treffpunkt ohne Oberfläche: Adressen, Empfängerzeile, Briefe und Ordner. Die Adressen sehen aus wie echte und passen zum Server der Gruppe,
 *  sie gelten aber nur in der Gruppe. Nichts geht nach draußen. */
import { liesServer } from '../treff/adresse';
export interface Anhang { name: string; art: string; /** base64 */ b: string; groesse: number }
export interface Brief { id: string; betreff: string; text: string; /** Namen von Mitgliedern oder Adressen, die es nicht gibt. */ an: string[]; cc: string[]; /** Nur bei eigenen Briefen bekannt. */ bcc?: string[]; bezug?: string[]; anhang?: Anhang[]; wichtig?: boolean; quittung?: boolean; auto?: boolean }
export interface Post { schluessel: string; von: string; zeit: number; weg?: string[]; brief: Brief; /** Kam zu mir, ist von mir oder ist noch ein Entwurf. */ art: 'ein' | 'aus' | 'entwurf' }
/** Was sich jede Person zu einem Brief merkt: gelesen, Stern, Ordner, Lesebestätigung beantwortet. */
export interface Marke { g?: 1; s?: 1; o?: string; q?: 1 }
/** Eigene Sachen im Fach 'mail' der Datenbank, die nur ich lesen kann. */
export interface Privat { art: 'entwurf' | 'ein' | 'aus'; von: string; zeit: number; brief: Brief }
export const ALLE = 'alle', DIENST = 'mailer-daemon', NOTDOMAIN = 'blattwerk.internal', ANHANG_MAX = 500_000;
const VERGEBEN = [ALLE, DIENST, 'postmaster'];

/** Der Name des Servers im Internet. Im Schulnetz hat der Server nur eine IP, dann gilt ein Name, den es im echten Internet nie gibt. */
export function domainVon(server: string[]): string { for (const s of server) { const o = liesServer(s); if (o?.art !== 'internet') continue; const d = o.adressen[0].replace(/:\d+$/, ''); if (d.includes('.') && !/^[\d.]+$/.test(d)) return d; } return NOTDOMAIN; }
export const lokal = (name: string) => name.toLowerCase().replace(/ä/g, 'ae').replace(/ö/g, 'oe').replace(/ü/g, 'ue').replace(/ß/g, 'ss').normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]+/g, '.').replace(/^\.+|\.+$/g, '') || 'mitglied';
/** Name → Adresse. Gleich klingende Namen bekommen eine Zahl, bei allen dieselbe. */
export function adressbuch(namen: string[], domain: string): Map<string, string> { const m = new Map<string, string>(), da = new Set(VERGEBEN); for (const n of [...new Set(namen)].sort()) { const l = lokal(n); let x = l; for (let i = 2; da.has(x); i++) x = l + i; da.add(x); m.set(n, `${x}@${domain}`); } return m; }
/** Was in der Zeile „An“ steht: Adressen, „Name <adresse>“ oder nur Namen, getrennt durch Komma oder Strichpunkt. */
export function liesEmpfaenger(t: string, buch: Map<string, string>, domain: string): { namen: string[]; fremd: string[]; falsch: string[] } {
  const namen: string[] = [], fremd: string[] = [], falsch: string[] = [], zu = new Map([...buch].map(([n, a]) => [a, n])), dazu = (l: string[], x: string) => { if (!l.includes(x)) l.push(x); };
  for (const roh of t.split(/[,;\n]/)) {
    const x = (roh.match(/<([^>]*)>/)?.[1] ?? roh).trim(); if (!x) continue; const k = x.toLowerCase(), name = [...buch.keys()].find(n => n.toLowerCase() === k) ?? zu.get(k) ?? (k.includes('@') ? undefined : zu.get(`${k}@${domain}`));
    if (name) dazu(namen, name); else if (k === ALLE || k === `${ALLE}@${domain}`) dazu(namen, ALLE); else if (/^[^\s@<>]+@([a-z0-9-]+\.)+[a-z][a-z0-9-]*$/i.test(x)) dazu(fremd, k); else dazu(falsch, x);
  } return { namen, fremd, falsch };
}
export const adresse = (n: string, buch: Map<string, string>, domain: string) => n.includes('@') ? n : `${n === ALLE || n === DIENST ? n : buch.get(n)?.split('@')[0] ?? lokal(n)}@${domain}`;
export const schreibe = (n: string, buch: Map<string, string>, domain: string) => n.includes('@') ? n : `${n === ALLE ? 'Alle in der Gruppe' : n === DIENST ? 'Mail-Zustellung' : n} <${adresse(n, buch, domain)}>`;

const texte = (x: unknown) => Array.isArray(x) ? x.filter((y): y is string => typeof y === 'string' && y.length < 200).slice(0, 200) : [];
/** Aus dem Inhalt einer Nachricht. Alles kommt von anderen, darum wird jedes Feld geprüft. Briefe von früher hatten nur Betreff und Text. */
export function pruefeBrief(x: Partial<Record<keyof Brief, unknown>>, ersatz: string, an: string): Brief {
  const anhang = (Array.isArray(x.anhang) ? x.anhang as Partial<Anhang>[] : []).filter(a => a && typeof a.b === 'string' && /^[A-Za-z0-9+/]*={0,2}$/.test(a.b)).slice(0, 10).map(a => ({ name: String(a.name || 'Datei').replace(/[\\/\u0000-\u001f\u202a-\u202e\u2066-\u2069]/g, '_').slice(0, 120), art: String(a.art ?? ''), b: a.b!, groesse: Math.floor(a.b!.length * 3 / 4) }));
  return { id: typeof x.id === 'string' && /^[\w-]{4,40}$/.test(x.id) ? x.id : ersatz, betreff: String(x.betreff || '').slice(0, 200), text: String(x.text ?? ''), an: Array.isArray(x.an) ? texte(x.an) : [an], cc: texte(x.cc), bezug: texte(x.bezug).slice(-20), ...(anhang.length ? { anhang } : {}), ...(x.wichtig === true ? { wichtig: true } : {}), ...(x.quittung === true ? { quittung: true } : {}), ...(x.auto === true ? { auto: true } : {}) };
}
interface Roh { zeit: number; von: string; an: string; dienst: string; inhalt?: string; weg?: string[] }
/** Alle Briefe, das Neueste zuerst. Ein Brief an mehrere ist mehrmals unterwegs und erscheint einmal. Wer dabei weder in An noch in Cc steht, war Blindkopie, das sieht nur, wer ihn schrieb. */
export function briefe(post: Roh[], privat: [string, Privat][], ich: string): Post[] {
  const m = new Map<string, Post>();
  for (const n of post) {
    if (n.dienst !== 'mail' || n.von !== ich && n.an !== ich && n.an !== ALLE) continue; let x: unknown; try { x = JSON.parse(n.inhalt ?? ''); } catch { continue; } if (!x || typeof x !== 'object') continue;
    const b = pruefeBrief(x, `alt-${n.zeit}`, n.an), art = n.von === ich ? 'aus' : 'ein', k = `${art}:${n.von}:${b.id}`, da = m.get(k), offen = b.an.includes(n.an) || b.cc.includes(n.an);
    if (da) { if (art === 'aus' && !offen && !da.brief.bcc?.includes(n.an)) da.brief.bcc = [...da.brief.bcc ?? [], n.an]; continue; } if (art === 'aus' && !offen) b.bcc = [n.an]; m.set(k, { schluessel: k, von: n.von, zeit: n.zeit, weg: n.weg, brief: b, art });
  }
  for (const [k, p] of privat) { const s = p.art === 'entwurf' ? `entwurf:${k}` : `${p.art}:${p.von}:${p.brief.id}`, da = m.get(s); if (da) { if (p.brief.bcc) da.brief.bcc = p.brief.bcc; } else m.set(s, { schluessel: s, von: p.von, zeit: p.zeit, brief: p.brief, art: p.art }); }
  return [...m.values()].sort((a, b) => b.zeit - a.zeit);
}
export const FAECHER = [['ein', 'Posteingang'], ['stern', 'Markiert'], ['aus', 'Gesendet'], ['entwurf', 'Entwürfe'], ['archiv', 'Archiv'], ['spam', 'Spam'], ['korb', 'Papierkorb']] as const;
/** In welchem Fach ein Brief liegt. x: endgültig gelöscht. Eigene Ordner beginnen mit o: */
export const fachVon = (p: Post, m?: Marke) => m?.o || p.art;
export const imFach = (p: Post, m: Marke | undefined, fach: string) => { const f = fachVon(p, m); return fach === 'stern' ? !!m?.s && !['x', 'korb', 'spam'].includes(f) : f === fach; };
export const passt = (p: Post, suche: string, buch: Map<string, string>, domain: string) => { const t = [schreibe(p.von, buch, domain), ...[...p.brief.an, ...p.brief.cc].map(n => schreibe(n, buch, domain)), p.brief.betreff, p.brief.text, ...(p.brief.anhang ?? []).map(a => a.name)].join('\n').toLowerCase(); return suche.toLowerCase().split(/\s+/).every(w => t.includes(w)); };
const vor = (z: string, b: string) => /^(re|aw|wg|fwd?):\s/i.test(b) && b.toLowerCase().startsWith(z.toLowerCase()) ? b : `${z} ${b.replace(/^((re|aw|wg|fwd?):\s*)+/i, '')}`;
export const zitat = (p: Post, wer: string) => `\n\nAm ${new Date(p.zeit).toLocaleString('de-DE', { dateStyle: 'medium', timeStyle: 'short' })} schrieb ${wer}:\n${p.brief.text.split('\n').map(z => '> ' + z).join('\n')}`;
export function antwort(p: Post, ich: string, alle: boolean, wer: string): Partial<Brief> {
  const eigen = p.von === ich, an = eigen ? p.brief.an : [p.von], cc = alle ? [...(eigen ? [] : p.brief.an), ...p.brief.cc].filter((n, i, l) => n !== ich && !an.includes(n) && l.indexOf(n) === i) : []; return { an, cc, betreff: vor('Re:', p.brief.betreff), text: zitat(p, wer), bezug: [...p.brief.bezug ?? [], p.brief.id].slice(-20) };
}
export const weiter = (p: Post, von: string, an: string): Partial<Brief> => ({ an: [], cc: [], betreff: vor('Fwd:', p.brief.betreff), text: `\n\n---------- Weitergeleitete Nachricht ----------\nVon: ${von}\nDatum: ${new Date(p.zeit).toLocaleString('de-DE')}\nBetreff: ${p.brief.betreff}\nAn: ${an}\n\n${p.brief.text}`, ...(p.brief.anhang ? { anhang: p.brief.anhang } : {}) });
/** Briefe, die aufeinander antworten. */
export const verlauf = (l: Post[], p: Post) => { const wurzel = (x: Post) => x.brief.bezug?.[0] ?? x.brief.id, w = wurzel(p); return l.filter(x => x.art !== 'entwurf' && wurzel(x) === w).sort((a, b) => a.zeit - b.zeit); };
/** Wie der Brief unterwegs aussieht: Kopfzeilen, Leerzeile, Text. */
export function quelltext(p: Post, buch: Map<string, string>, domain: string): string {
  const s = (n: string) => schreibe(n, buch, domain), b = p.brief, d = new Date(p.zeit).toUTCString().replace('GMT', '+0000'), id = (x: string) => `<${x}@${domain}>`, weg = p.weg ?? [];
  return [...weg.slice(1).map((n, i) => `Received: from ${lokal(weg[i])} by ${lokal(n)}; ${d}`).reverse(), `Date: ${d}`, `From: ${s(p.von)}`, `To: ${b.an.map(s).join(', ')}`, ...(b.cc.length ? [`Cc: ${b.cc.map(s).join(', ')}`] : []), `Subject: ${b.betreff}`, `Message-ID: ${id(b.id)}`, ...(b.bezug?.length ? [`In-Reply-To: ${id(b.bezug.at(-1)!)}`, `References: ${b.bezug.map(id).join(' ')}`] : []), ...(b.wichtig ? ['Importance: high'] : []), ...(b.quittung ? [`Disposition-Notification-To: ${s(p.von)}`] : []), ...(b.auto ? ['Auto-Submitted: auto-replied'] : []), 'MIME-Version: 1.0', `Content-Type: ${b.anhang ? 'multipart/mixed; boundary="teil"' : 'text/plain; charset=utf-8'}`, '',
    ...(b.anhang ? ['--teil', 'Content-Type: text/plain; charset=utf-8', '', b.text, ...b.anhang.flatMap(a => ['--teil', `Content-Type: ${a.art || 'application/octet-stream'}`, `Content-Disposition: attachment; filename="${a.name}"`, 'Content-Transfer-Encoding: base64', '', a.b.slice(0, 76) + (a.b.length > 76 ? '…' : '')]), '--teil--'] : [b.text])].join('\n');
}
/** Unzustellbar: Das schreibt sonst der Mailserver zurück. */
export const rueckbrief = (id: string, b: Brief, fremd: string[], domain: string): Brief => ({ id, betreff: `Unzustellbar: ${b.betreff}`, an: [], cc: [], auto: true, bezug: [b.id], text: `Dein Brief konnte nicht zugestellt werden.\n\n${fremd.map(a => `${a}\n  ${a.endsWith('@' + domain) ? '550 Dieses Postfach gibt es hier nicht. Prüfe, ob du dich vertippt hast.' : '550 Diese Adresse liegt außerhalb der Gruppe. Post geht hier nicht ins echte Internet.'}`).join('\n\n')}\n\nBetreff deines Briefs: ${b.betreff || '(ohne Betreff)'}` });
