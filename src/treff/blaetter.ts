/** Material für angemeldete Lehrkräfte: Arbeitsblätter, Lösungen, Codes, Sammelbände, Arbeitshefte, Einstiege und was sonst im Katalog steht. Sie liegen nur beim Treffpunkt-Server und kommen von dort,
 *  Blattwerk zeigt sie an den passenden Stellen: beim Fach, in der Lektion, bei den Lösungen und im Regal (#/blaetter, siehe regal.ts). Was es gibt, wie es
 *  heißt und in welcher Reihenfolge es steht, bestimmt allein die Datei, die man ihm beim Start mitgibt (blattwerk-treffpunkt, docs/SERVER.md). */
import { dateiname, h, lade } from '../dom'; import { FAECHER, liesNummer, nummer } from '../faecher'; import { knopf, melder } from '../netz/seite'; import { anmeldung, hatMaterial } from './anmeldung'; import { Abgemeldet, meldeAb, netzZugang } from './verwaltung'; import { COMMIT } from '../marke'; import { ausB64, leereVorrat, Vorrat, vorratGroesse } from './vorrat';
export interface Art { id: string; name: string; mehrzahl: string }
export interface Datei { pfad: string; fach: string; klasse: string; einheit: string; blatt: string; art: string; titel: string; groesse: number; summe: string }
export interface Katalog { format: number; stand: string; arten?: Art[]; dateien: Datei[]; /** fehlt bei älteren Servern und Sammlungen */ quizze?: Quiz[] }
/** Quizrunde für Drehmoment (Abstimmung mit Karten A bis D). Ohne Blatt gehört sie zur ganzen Einheit. Fragen und Lösungen stehen nicht im Katalog, der Server gibt sie erst beim Öffnen heraus. */
export interface Quiz { id: string; fach: string; klasse: string; einheit: string; blatt: string; runde: string; name: string; titel: string; fragen: number }
export interface Wahl { fach: string; klasse: string; einheit: string; /** was nicht dabei sein soll */ ohne: string[] }
export const groesse = (b: number) => b < 1e6 ? `${Math.max(1, Math.round(b / 1e3))} kB` : `${(b / 1e6).toLocaleString('de-DE', { maximumFractionDigits: b < 1e7 ? 1 : 0 })} MB`;
/** Leer heißt: alles. Was zur ganzen Klasse gehört, fällt weg, sobald eine gewählt ist. */
export const waehle = (d: Datei[], w: Wahl) => d.filter(x => (!w.fach || x.fach === w.fach) && (!w.klasse || x.klasse === w.klasse) && (!w.einheit || x.einheit === w.einheit) && !w.ohne.includes(x.art));
export const klassenname = (k: string) => k.startsWith('J') ? k : `Klasse ${k}`;
export const nachKlasse = (a: string, b: string) => { const z = (k: string) => k.startsWith('J') ? 11 + Number(k.slice(1)) : Number(k); return z(a) - z(b); };
/** Kennung des Fachs auf dieser Website. Der Server schreibt „Mathematik“, hier heißt es „Mathe“. */
export const fachId = (d: Datei) => FAECHER.find(f => d.fach.startsWith(f.name))?.id ?? '';
/** „M7-2.3a“, wie es auf dem Blatt steht. Leer bei allem, was kein einzelnes Blatt ist. */
export const blattnummer = (d: Datei) => /^\d/.test(d.blatt) && fachId(d) ? nummer({ fach: fachId(d), klasse: d.klasse, nr: d.blatt }) : '';
/** Alles zu einer Nummer: „M7-2.3“ findet 2.3, 2.3a und 2.3b, „M7-2.3a“ nur dieses. */
export const zuNummer = (D: Datei[], n: string) => D.filter(d => { const b = blattnummer(d); return !!b && (b === n || !/[ab]$/.test(n) && b.replace(/[ab]$/, '') === n); });
export const ansichtVon = (d: Datei) => '#/blatt/' + encodeURIComponent(d.pfad);

/** Arten in der Reihenfolge des Servers. Eine, die er nicht beschreibt, heißt wie ihre Kennung und steht hinten. */
export const artenVon = (k: Katalog): Art[] => { const a = k.arten ?? [], da = new Set(k.dateien.map(d => d.art)); return [...a.filter(x => da.has(x.id)), ...[...da].filter(i => !a.some(x => x.id === i)).map(i => ({ id: i, name: i, mehrzahl: i }))]; };
let arten: Art[] = [], quizze: Quiz[] = []; export const quizzeFuer = (d: Datei) => quizzeZu(quizze, d), artenDa = (D: Datei[]) => arten.filter(a => D.some(d => d.art === a.id)), artName = (d: Datei) => arten.find(a => a.id === d.art)?.name ?? d.art;
export const nachArt = (D: Datei[]) => { const o = (d: Datei) => arten.findIndex(a => a.id === d.art); return [...D].sort((a, b) => o(a) - o(b)); };

let fuer = '', geholt: Promise<Katalog> | null = null, vorrat: Vorrat | null = null;
/** Der Server gibt das Material heraus, das zu diesem Commit der Website gehört. Ältere Server übergehen die Angabe. */
export const mitSeite = (weg: string, c = COMMIT) => /^[0-9a-f]{40}$/.test(c) ? `${weg}${weg.includes('?') ? '&' : '?'}seite=${c}` : weg;
/** Läuft die Anmeldung ab, ist auch das Material weg. Die Seite baut sich dann neu auf. */
async function hole(weg: string, d?: object): Promise<Response> { const z = netzZugang(), pfad = mitSeite(weg); try { if (!z) throw new Abgemeldet('Deine Anmeldung ist abgelaufen. Melde dich noch einmal an.'); return await z.hol(pfad, d); } catch (e) { if (e instanceof Abgemeldet) { await meldeAb(); dispatchEvent(new Event('lehrkraft')); } throw e; } }
export async function katalog(): Promise<Katalog | null> {
  const a = anmeldung(); if (!a || !hatMaterial()) return null; if (fuer !== a.token || !geholt) { fuer = a.token; geholt = (async () => {
    const s = await (await hole('/material/stand')).json() as { kennung: string; schluessel: string; person?: string }, v = vorrat = new Vorrat(ausB64(s.schluessel)), kk = 'katalog-' + s.kennung; person = s.person ?? '';
    const k = JSON.parse(new TextDecoder().decode(await v.nimm(kk, async () => new Uint8Array(await (await hole('/material')).arrayBuffer())))) as Katalog; arten = artenVon(k); quizze = k.quizze ?? []; void v.raeume(new Set([kk, ...k.dateien.map(ort)])).catch(() => 0); return k;
  })(); geholt.catch(() => { geholt = null; }); } return geholt;
}
/** In den PDFs steht, wer sie geladen hat. Deshalb hat jede Person in diesem Browser ihren eigenen Vorrat. */
let person = ''; const ort = (d: Datei) => d.summe + (person && '-' + person);
const vomServer = async (d: Datei) => new Uint8Array(await (await hole('/material/datei?pfad=' + encodeURIComponent(d.pfad))).arrayBuffer());
/** Zum Ansehen kommt jede Datei nur einmal vom Server, danach aus dem Vorrat dieses Browsers. Ändert sie sich dort, ändert sich auch ihre Prüfsumme. */
export const holeDatei = (d: Datei) => vorrat ? vorrat.nimm(ort(d), () => vomServer(d)) : vomServer(d);
/** Codes eines Blatts. Sie werden erst geholt, wenn die Lehrkraft eine Lösung zeigen will. */
export interface Codes { alles: string; aufgaben: string[] }
export const holeCodes = async (blatt: string) => await (await hole('/material/codes?blatt=' + encodeURIComponent(blatt))).json() as Codes;
/** Eine Datei als PDF, mehrere als ZIP. Immer frisch vom Server, denn er trägt Name und Uhrzeit des Herunterladens ein. */
export async function ladeHerunter(D: Datei[], name: string) { if (D.length === 1) lade(D[0].pfad.split('/').pop()!, await vomServer(D[0]), 'application/pdf'); else lade(dateiname('Blattwerk ' + name) + '.zip', new Uint8Array(await (await hole('/material/paket', { pfade: D.map(x => x.pfad) })).arrayBuffer()), 'application/zip'); }
const summe = (D: Datei[]) => groesse(D.reduce((s, x) => s + x.groesse, 0));

const DREHMOMENT = 'https://tna76874.github.io/drehmoment/#/import?z=';
/** Der Teil hinter # bleibt im Browser. Das Paket kommt vom eigenen Server, in den Link darf trotzdem nur, was wie eines aussieht. */
export const quizLink = (paket: unknown) => { if (typeof paket !== 'string' || !/^[\w-]+$/.test(paket)) throw new Error('Dieses Quiz ist beschädigt.'); return DREHMOMENT + paket; };
export const quizzeZu = (Q: Quiz[], d: { fach: string; klasse: string; einheit: string; blatt: string }) => Q.filter(q => q.fach === d.fach && q.klasse === d.klasse && q.einheit === d.einheit && q.blatt === d.blatt);
/** Je Runde ein Knopf, der das Quiz in einem neuen Tab öffnet. Der Tab muss sofort aufgehen, sonst hält ihn der Browser für Werbung. */
export function quizReihe(Q: Quiz[], wozu: string): HTMLElement | null {
  if (!Q.length) return null; const m = melder(), oeffne = (q: Quiz) => { const w = open('', '_blank'); void m.tu(async () => { try { if (!w) throw new Error('Dein Browser hat das neue Fenster verhindert. Erlaube es für diese Seite.'); const u = quizLink((await (await hole('/material/quiz?id=' + encodeURIComponent(q.id))).json() as { paket: unknown }).paket); w.opener = null; const a = w.document.createElement('a'); a.href = u; a.rel = 'noreferrer'; w.document.body.append(a); a.click(); } catch (e) { w?.close(); throw e; } }); };
  return h('div', { class: 'tquiz' }, h('span', { class: 'leise' }, 'Quiz'), ...Q.map(q => knopf(q.name, () => oeffne(q), 'klein')).map((b, i) => { b.setAttribute('aria-label', `Quiz ${Q[i].name} zu ${wozu} in Drehmoment öffnen, neuer Tab`); b.title = `${Q[i].fragen} Fragen, öffnet Drehmoment`; return b; }), m.el);
}

export const wort = (d: Datei) => d.art === 'loesung' ? 'Lösung' : d.art === 'blatt' ? 'Blatt' : 'Ansehen';
export const paketknopf = (D: Datei[], name: string, text = 'Alles als ZIP') => { const m = melder(), b = knopf(`${text} (${summe(D)})`, () => void m.tu(async () => { b.disabled = true; try { m.sag('Lädt …'); await ladeHerunter(D, name); m.sag('Heruntergeladen.'); } finally { b.disabled = false; } }), 'klein'); b.setAttribute('aria-label', `${name}: ${b.textContent}`); return h('div', { class: 'leiste paket' }, b, m.el); };

export async function vorratZeile(): Promise<HTMLElement> {
  const text = h('span', { class: 'leise' }), b = knopf('Leeren', async () => { b.disabled = true; await leereVorrat(); await male(); }, 'klein'), male = async () => { const n = await vorratGroesse().catch(() => 0); b.disabled = !n; text.textContent = n ? `In diesem Browser liegen ${groesse(n)}, verschlüsselt und nur nach der Anmeldung lesbar. Sie werden nicht noch einmal geladen.` : 'In diesem Browser liegt noch nichts. Was du öffnest, wird nur einmal geladen.'; }; await male(); return h('div', { class: 'leiste' }, text, b);
}

/** #/blatt/…: ein PDF auf der Seite. Seiten werden erst gezeichnet, wenn man sie sieht, ein Sammelband hat Hunderte. */
export async function blattSeite(pfad: string): Promise<HTMLElement> {
  const k = await katalog(); if (!k) return (await import('./regal')).regalSeite('', []); const d = k.dateien.find(x => x.pfad === pfad); if (!d) throw new Error('Dieses Blatt gibt es nicht mehr.');
  const n = blattnummer(d), o = n ? liesNummer(n) : null, W = await import('./regal'), O = await import('./ordnen'), e = O.einheiten(k.dateien.filter(x => x.einheit === d.einheit && (O.regalVon(d) === 'querbeet' || x.fach === d.fach && x.klasse === d.klasse)))[0], T = e?.reihen.flatMap(r => r.teile) ?? [], stelle = T.findIndex(t => t.blatt === d.blatt), paar = d.blatt ? T[stelle]?.dateien ?? [] : [], nachbar = (t: (typeof T)[number] | undefined, pfeil: [string, string]) => { const x = t && (t.dateien.find(y => y.art === d.art) ?? t.dateien[0]); return x ? h('a', { class: 'knopf', href: ansichtVon(x), title: t.titel }, `${pfeil[0]}${t.blatt}${pfeil[1]}`) : null; }, m = melder(), flaeche = h('div', { class: 'pdfseiten' }, h('p', { class: 'leise' }, 'Lädt …')), daten = holeDatei(d); daten.catch(() => 0);
  void zeichne(flaeche, daten, d.titel).catch(e => flaeche.replaceChildren(h('p', { class: 'meldung schlecht' }, (e as Error).message)));
  const oeffne = () => { const w = open('', '_blank'); void m.tu(async () => { const u = URL.createObjectURL(new Blob([await daten], { type: 'application/pdf' })); if (w) w.location.href = u; else throw new Error('Dein Browser hat das neue Fenster verhindert. Lade das PDF herunter.'); setTimeout(() => URL.revokeObjectURL(u), 60_000); }); };
  return h('div', { class: 'f-' + fachId(d) }, h('div', { class: 'lektionskopf' }, h('a', { class: 'zurueck', href: e ? W.einheitWeg(e) : W.klassenweg(d.fach, d.klasse) }, `← ${e ? e.titel : `${FAECHER.find(f => f.id === fachId(d))?.name ?? d.fach} ${klassenname(d.klasse)}`}`), h('span', { class: 'nummer' }, n || d.blatt || klassenname(d.klasse)), h('h1', {}, d.blatt ? d.titel : [d.titel, d.einheit].filter(Boolean).join(': '))),
    h('div', { class: 'leiste blattleiste' }, ...(paar.length > 1 ? paar.map(x => h('a', { class: 'knopf reiter', href: ansichtVon(x), ...(x.art === d.art ? { 'aria-current': 'page' } : {}) }, wort(x))) : []), d.blatt ? nachbar(T[stelle - 1], ['← ', '']) : null, d.blatt ? nachbar(T[stelle + 1], ['', ' →']) : null, h('span', { class: 'luft' }), o ? h('a', { class: 'knopf', href: '#/' + n.replace(/[ab]$/, '') }, 'Üben') : null, knopf('Drucken', oeffne), knopf(`Herunterladen (${groesse(d.groesse)})`, () => void m.tu(async () => { m.sag('Lädt …'); await ladeHerunter([d], d.titel); m.sag(''); }), 'haupt')), d.blatt ? quizReihe(quizzeZu(quizze, d), 'Blatt ' + d.titel) : null, m.el, flaeche);
}
async function zeichne(el: HTMLElement, daten: Promise<Uint8Array<ArrayBuffer>>, titel: string) {
  const [b, pdf] = await Promise.all([daten, import('pdfjs-dist/legacy/build/pdf.mjs')]); pdf.GlobalWorkerOptions.workerSrc = (await import('pdfjs-dist/legacy/build/pdf.worker.min.mjs?url')).default;
  const lauf = pdf.getDocument({ data: b.slice(), wasmUrl: new URL('pdfjs/', location.href.split('#')[0]).href, isEvalSupported: false } as Parameters<typeof pdf.getDocument>[0]), d = await lauf.promise, v = (await d.getPage(1)).getViewport({ scale: 1 }), fertig = new Set<number>();
  const S = Array.from({ length: d.numPages }, (_, i) => h('canvas', { role: 'img', 'aria-label': `${titel}, Seite ${i + 1} von ${d.numPages}`, style: `aspect-ratio:${v.width}/${v.height}` }));
  const male = async (i: number) => { if (fertig.has(i)) return; fertig.add(i); const c = S[i], s = await d.getPage(i + 1), a = s.getViewport({ scale: 1 }); c.style.aspectRatio = `${a.width}/${a.height}`; const breite = Math.min(2400, Math.max(700, c.clientWidth) * Math.min(3, devicePixelRatio || 1) * (devicePixelRatio > 1 ? 1 : 1.5)), p = s.getViewport({ scale: breite / a.width }); c.width = Math.round(p.width); c.height = Math.round(p.height); await s.render({ canvas: c, viewport: p }).promise; s.cleanup(); };
  /** Weit entfernte Seiten geben ihren Speicher wieder frei. */
  const leere = (i: number) => { if (fertig.delete(i)) S[i].width = S[i].height = 0; }, nah = new IntersectionObserver(E => { for (const e of E) { const i = S.indexOf(e.target as HTMLCanvasElement); if (e.isIntersecting) void male(i).catch(() => fertig.delete(i)); } }, { rootMargin: '800px' }), fern = new IntersectionObserver(E => { for (const e of E) if (!e.isIntersecting) leere(S.indexOf(e.target as HTMLCanvasElement)); }, { rootMargin: '6000px' });
  el.replaceChildren(...S); S.forEach(c => { nah.observe(c); fern.observe(c); }); addEventListener('hashchange', () => { nah.disconnect(); fern.disconnect(); void lauf.destroy(); }, { once: true });
}
