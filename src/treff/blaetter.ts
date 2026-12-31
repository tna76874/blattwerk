/** Material für angemeldete Lehrkräfte: Arbeitsblätter, Lösungen, Codes, Sammelbände, Arbeitshefte, Einstiege und was sonst im Katalog steht. Sie liegen nur beim Treffpunkt-Server und kommen von dort,
 *  Blattwerk zeigt sie an den passenden Stellen: beim Fach, in der Lektion, bei den Lösungen und als Liste (#/blaetter). Was es gibt, wie es
 *  heißt und in welcher Reihenfolge es steht, bestimmt allein die Datei, die man ihm beim Start mitgibt (blattwerk-treffpunkt, docs/SERVER.md). */
import { dateiname, h, lade, speicher } from '../dom'; import { FAECHER, liesNummer, nummer } from '../faecher'; import { auswahl, feld, knopf, melder } from '../netz/seite'; import { anmeldung, hatMaterial } from './anmeldung'; import { Abgemeldet, meldeAb, netzZugang } from './verwaltung'; import { COMMIT } from '../marke'; import { ausB64, leereVorrat, packe, Vorrat, vorratGroesse } from './vorrat';
export interface Art { id: string; name: string; mehrzahl: string }
export interface Datei { pfad: string; fach: string; klasse: string; einheit: string; blatt: string; art: string; titel: string; groesse: number; summe: string }
export interface Katalog { format: number; stand: string; arten?: Art[]; dateien: Datei[]; /** fehlt bei älteren Servern und Sammlungen */ quizze?: Quiz[] }
/** Quizrunde für Drehmoment (Abstimmung mit Karten A bis D). Ohne Blatt gehört sie zur ganzen Einheit. Fragen und Lösungen stehen nicht im Katalog, der Server gibt sie erst beim Öffnen heraus. */
export interface Quiz { id: string; fach: string; klasse: string; einheit: string; blatt: string; runde: string; name: string; titel: string; fragen: number }
export interface Wahl { fach: string; klasse: string; einheit: string; /** was nicht dabei sein soll */ ohne: string[] }
export const groesse = (b: number) => b < 1e6 ? `${Math.max(1, Math.round(b / 1e3))} kB` : `${(b / 1e6).toLocaleString('de-DE', { maximumFractionDigits: b < 1e7 ? 1 : 0 })} MB`;
/** Leer heißt: alles. Was zur ganzen Klasse gehört, fällt weg, sobald eine gewählt ist. */
export const waehle = (d: Datei[], w: Wahl) => d.filter(x => (!w.fach || x.fach === w.fach) && (!w.klasse || x.klasse === w.klasse) && (!w.einheit || x.einheit === w.einheit) && !w.ohne.includes(x.art));
export const klassenname = (k: string) => k.startsWith('J') ? k : `Klasse ${k}`; const je = <T>(l: T[]) => [...new Set(l)];
export const nachKlasse = (a: string, b: string) => { const z = (k: string) => k.startsWith('J') ? 11 + Number(k.slice(1)) : Number(k); return z(a) - z(b); };
/** Kennung des Fachs auf dieser Website. Der Server schreibt „Mathematik“, hier heißt es „Mathe“. */
export const fachId = (d: Datei) => FAECHER.find(f => d.fach.startsWith(f.name))?.id ?? '';
/** „M7-2.3a“, wie es auf dem Blatt steht. Leer bei allem, was kein einzelnes Blatt ist. */
export const blattnummer = (d: Datei) => d.blatt && fachId(d) ? nummer({ fach: fachId(d), klasse: d.klasse, nr: d.blatt }) : '';
/** Alles zu einer Nummer: „M7-2.3“ findet 2.3, 2.3a und 2.3b, „M7-2.3a“ nur dieses. */
export const zuNummer = (D: Datei[], n: string) => D.filter(d => { const b = blattnummer(d); return !!b && (b === n || !/[ab]$/.test(n) && b.replace(/[ab]$/, '') === n); });
/** Zeilen der Liste: Blatt und Lösung stehen zusammen. */
export function zeilen(d: Datei[]): { titel: string; dateien: Datei[] }[] { const m = new Map<string, { titel: string; dateien: Datei[] }>(); for (const x of d) { const k = x.blatt ? `${x.einheit}|${x.blatt}` : x.pfad, z = m.get(k) ?? { titel: x.blatt ? `${x.blatt} ${x.titel}` : x.titel, dateien: [] }; z.dateien.push(x); m.set(k, z); } return [...m.values()]; }
export const ansichtVon = (d: Datei) => '#/blatt/' + encodeURIComponent(d.pfad);

/** Arten in der Reihenfolge des Servers. Eine, die er nicht beschreibt, heißt wie ihre Kennung und steht hinten. */
export const artenVon = (k: Katalog): Art[] => { const a = k.arten ?? [], da = new Set(k.dateien.map(d => d.art)); return [...a.filter(x => da.has(x.id)), ...[...da].filter(i => !a.some(x => x.id === i)).map(i => ({ id: i, name: i, mehrzahl: i }))]; };
let arten: Art[] = [], quizze: Quiz[] = []; const artName = (d: Datei) => arten.find(a => a.id === d.art)?.name ?? d.art;
const nachArt = (D: Datei[]) => { const o = (d: Datei) => arten.findIndex(a => a.id === d.art); return [...D].sort((a, b) => o(a) - o(b)); };

let fuer = '', geholt: Promise<Katalog> | null = null, vorrat: Vorrat | null = null;
/** Der Server gibt das Material heraus, das zu diesem Commit der Website gehört. Ältere Server übergehen die Angabe. */
export const mitSeite = (weg: string, c = COMMIT) => /^[0-9a-f]{40}$/.test(c) ? `${weg}${weg.includes('?') ? '&' : '?'}seite=${c}` : weg;
/** Läuft die Anmeldung ab, ist auch das Material weg. Die Seite baut sich dann neu auf. */
async function hole(weg: string, d?: object): Promise<Response> { const z = netzZugang(), pfad = mitSeite(weg); try { if (!z) throw new Abgemeldet('Deine Anmeldung ist abgelaufen. Melde dich noch einmal an.'); return await z.hol(pfad, d); } catch (e) { if (e instanceof Abgemeldet) { await meldeAb(); dispatchEvent(new Event('lehrkraft')); } throw e; } }
export async function katalog(): Promise<Katalog | null> {
  const a = anmeldung(); if (!a || !hatMaterial()) return null; if (fuer !== a.token || !geholt) { fuer = a.token; geholt = (async () => {
    const s = await (await hole('/material/stand')).json() as { kennung: string; schluessel: string }, v = vorrat = new Vorrat(ausB64(s.schluessel)), kk = 'katalog-' + s.kennung;
    const k = JSON.parse(new TextDecoder().decode(await v.nimm(kk, async () => new Uint8Array(await (await hole('/material')).arrayBuffer())))) as Katalog; arten = artenVon(k); quizze = k.quizze ?? []; void v.raeume(new Set([kk, ...k.dateien.map(d => d.summe)])).catch(() => 0); return k;
  })(); geholt.catch(() => { geholt = null; }); } return geholt;
}
/** Jede Datei kommt nur einmal vom Server, danach aus dem Vorrat dieses Browsers. Ändert sie sich dort, ändert sich auch ihre Prüfsumme. */
export const holeDatei = (d: Datei) => { const lade = async () => new Uint8Array(await (await hole('/material/datei?pfad=' + encodeURIComponent(d.pfad))).arrayBuffer()); return vorrat ? vorrat.nimm(d.summe, lade) : lade(); };
/** Codes eines Blatts. Sie werden erst geholt, wenn die Lehrkraft eine Lösung zeigen will. */
export interface Codes { alles: string; aufgaben: string[] }
export const holeCodes = async (blatt: string) => await (await hole('/material/codes?blatt=' + encodeURIComponent(blatt))).json() as Codes;
/** Bis hierhin packt der Browser selbst, aus dem Vorrat. Darüber hinaus schickt der Server alles in einem Stück, ohne es aufzuheben. */
const SELBST = 60;
/** Eine Datei als PDF, mehrere als ZIP. */
export async function ladeHerunter(D: Datei[], name: string) { if (D.length === 1) lade(D[0].pfad.split('/').pop()!, await holeDatei(D[0]), 'application/pdf'); else if (D.length <= SELBST) { const T: { name: string; daten: Uint8Array<ArrayBuffer> }[] = []; let i = 0; await Promise.all([1, 2, 3, 4].map(async () => { while (i < D.length) { const n = i++; T[n] = { name: D[n].pfad, daten: await holeDatei(D[n]) }; } })); lade(dateiname('Blattwerk ' + name) + '.zip', packe(T), 'application/zip'); } else lade(dateiname('Blattwerk ' + name) + '.zip', new Uint8Array(await (await hole('/material/paket', { pfade: D.map(x => x.pfad) })).arrayBuffer()), 'application/zip'); }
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

const wort = (d: Datei) => d.art === 'loesung' ? 'Lösung' : d.art === 'blatt' ? 'Blatt' : 'Ansehen';
/** In der Einheit heißt eine Datei wie ihre Art, wenn sie keinen eigenen Titel hat. */
const zeile = (q: { titel: string; dateien: Datei[] }) => { const d = q.dateien[0], z = blattzeile(q), r = d.blatt ? quizReihe(quizzeZu(quizze, d), 'Blatt ' + q.titel) : null; return r ? h('div', { class: 'tmitquiz' }, z, r) : z; };
const blattzeile = (q: { titel: string; dateien: Datei[] }) => h('div', { class: 'tblatt' }, h('span', {}, q.titel), ...q.dateien.map(x => h('a', { class: 'knopf klein', href: ansichtVon(x), 'aria-label': `${q.titel}: ${wort(x)}` }, wort(x))));
/** Karte mit Ansehen und Herunterladen. */
const karte = (d: Datei) => { const m = melder(), b = knopf('Herunterladen', () => void m.tu(async () => { b.disabled = true; try { m.sag('Lädt …'); await ladeHerunter([d], d.titel); m.sag(''); } finally { b.disabled = false; } }), 'klein'); return h('div', { class: 'uebung tkarte' }, h('b', {}, d.titel), artName(d).startsWith(d.titel) ? null : h('span', { class: 'leise' }, artName(d)), h('span', { class: 'leise' }, groesse(d.groesse)), h('div', { class: 'leiste' }, h('a', { class: 'knopf klein', href: ansichtVon(d), 'aria-label': `${d.titel} ansehen` }, 'Ansehen'), b), m.el); };
const paketknopf = (D: Datei[], name: string) => { const m = melder(), b = knopf(`Alles als ZIP (${summe(D)})`, () => void m.tu(async () => { b.disabled = true; try { m.sag('Lädt …'); await ladeHerunter(D, name); m.sag('Heruntergeladen.'); } finally { b.disabled = false; } }), 'klein'); return h('div', { class: 'leiste' }, b, m.el); };
const einheitQuiz = (d: Datei) => d.einheit ? quizReihe(quizzeZu(quizze, { ...d, blatt: '' }), 'Einheit ' + d.einheit) : null;
/** Zugeklappter Block für eine Einheit auf der Seite des Fachs. */
export const einheitBlock = (D: Datei[]) => D.length ? h('details', { class: 'uebung tmaterial' }, h('summary', {}, 'Blätter, Lösungen und Material'), ...zeilen(nachArt(D)).map(zeile), einheitQuiz(D[0]), paketknopf(D, `${D[0].fach} ${D[0].klasse} ${D[0].einheit}`)) : null;
/** Alles, was zur ganzen Klasse gehört: Arbeitsheft, Sammelband, Jahresübersicht, Zusatzmaterial … */
export const klassenBlock = (D: Datei[]) => { const x = D.filter(d => !d.einheit); return x.length ? h('section', {}, h('h2', {}, 'Material für die Klasse'), h('div', { class: 'kacheln' }, ...nachArt(x).map(karte))) : null; };
/** Blätter zu einer Nummer, offen. Für Lektion und Lösungen. */
export const nummerBlock = (D: Datei[], n: string) => { const x = zuNummer(D, n); return x.length ? h('section', { class: 'uebung tmaterial' }, h('h2', {}, 'Für dich als Lehrkraft'), ...zeilen(x).map(zeile)) : null; };
/** Platzhalter, der sich füllt, sobald der Katalog da ist. Wer nicht angemeldet ist, bekommt nichts zu sehen. */
export function spaeter(f: (D: Datei[]) => HTMLElement | null): HTMLElement { const el = h('div'); void katalog().then(k => { const x = k && f(k.dateien); if (x) el.replaceChildren(x); }).catch(e => { el.replaceChildren(h('p', { class: 'meldung warn' }, 'Die Arbeitsblätter fehlen gerade: ' + (e as Error).message)); }); return el; }

/** #/blaetter: der ganze Bestand zum Suchen und Herunterladen */
export async function blaetterSeite(): Promise<HTMLElement> {
  const k = await katalog(); if (!k) return h('div', {}, h('h1', {}, 'Blätter und Lösungen'), h('p', {}, anmeldung() ? 'Dein Server bietet für dein Konto keine Arbeitsblätter an.' : 'Melde dich als Lehrkraft an, dann findest du hier alle Arbeitsblätter mit Lösungen.'), anmeldung() ? null : h('a', { class: 'knopf haupt', href: '#/anmelden' }, 'Anmelden'));
  const m = melder(), w: Wahl = { fach: '', klasse: '', einheit: '', ohne: [], ...speicher.lies<Partial<Wahl>>('treffwahl', {}) }, D = k.dateien;
  const fach = auswahl('Fach'), klasse = auswahl('Klasse'), einheit = auswahl('Lerneinheit'), l = h('div'), alle = knopf('', () => void m.tu(async () => { if (laeuft) return; laeuft = true; alle.disabled = true; try { m.sag(`Lädt ${summe(jetzt)} …`); await ladeHerunter(jetzt, [w.fach, w.klasse && klassenname(w.klasse), w.einheit].filter(Boolean).join(' ')); m.sag('Heruntergeladen.'); } finally { laeuft = false; alle.disabled = !jetzt.length; } }), 'haupt'); let jetzt: Datei[] = [], laeuft = false;
  const haken = arten.map(({ id: a, mehrzahl: t }) => { const i = h('input', { type: 'checkbox', checked: !w.ohne.includes(a), onchange: () => { w.ohne = i.checked ? w.ohne.filter(x => x !== a) : [...w.ohne, a]; male(); } }); return h('label', {}, i, t); });
  for (const [e, n] of [[fach, 'fach'], [klasse, 'klasse'], [einheit, 'einheit']] as const) e.el.addEventListener('change', () => { w[n] = e.el.value; if (n !== 'einheit') w.einheit = ''; male(); });
  function setze(a: ReturnType<typeof auswahl>, n: 'fach' | 'klasse' | 'einheit', leer: string, l: [string, string][]) { a.setze([['', leer], ...l]); if (!l.some(([x]) => x === w[n])) w[n] = ''; a.el.value = w[n]; }
  function male() {
    setze(fach, 'fach', 'Alle Fächer', je(D.map(x => x.fach)).map(f => [f, f])); const F = D.filter(x => !w.fach || x.fach === w.fach); setze(klasse, 'klasse', 'Alle Klassen', je(F.map(x => x.klasse)).sort(nachKlasse).map(f => [f, klassenname(f)]));
    const eng = !!(w.fach && w.klasse); setze(einheit, 'einheit', 'Alle Einheiten', (eng ? je(F.filter(x => x.klasse === w.klasse && x.einheit).map(x => x.einheit)) : []).map(e => [e, e])); einheit.el.disabled = !eng;
    speicher.setze('treffwahl', w); jetzt = waehle(D, w); alle.disabled = laeuft || !jetzt.length; alle.textContent = jetzt.length ? `${jetzt.length === 1 ? 'Eine Datei' : `Alle ${jetzt.length.toLocaleString('de-DE')} Dateien`} laden (${summe(jetzt)})` : 'Nichts ausgewählt';
    l.replaceChildren(...(eng ? je(jetzt.map(x => x.einheit)).map(e => h('section', {}, h('h3', {}, e || 'Ganze Klasse'), ...zeilen(jetzt.filter(x => x.einheit === e)).map(zeile), e ? einheitQuiz(jetzt.find(x => x.einheit === e)!) : null)) : [h('p', { class: 'leise' }, 'Wähle Fach und Klasse, um einzelne Blätter zu sehen.')]));
  }
  male(); return h('div', {}, h('h1', {}, 'Blätter und Lösungen'), h('div', { class: 'uebung tmaterial' }, h('div', { class: 'nreihe' }, feld('Fach', fach.el), feld('Klasse', klasse.el), feld('Lerneinheit', einheit.el)), h('div', { class: 'tarten', role: 'group', 'aria-label': 'Was soll dabei sein?' }, ...haken), h('div', { class: 'leiste' }, alle), m.el, l, h('p', { class: 'leise' }, `Stand ${new Date(k.stand).toLocaleDateString('de-DE')}. Sammelbände enthalten Lösungen und Codes, sie sind nur für Lehrkräfte.`)), await vorratZeile());
}

async function vorratZeile(): Promise<HTMLElement> {
  const text = h('span', { class: 'leise' }), b = knopf('Leeren', async () => { b.disabled = true; await leereVorrat(); await male(); }, 'klein'), male = async () => { const n = await vorratGroesse().catch(() => 0); b.disabled = !n; text.textContent = n ? `In diesem Browser liegen ${groesse(n)}, verschlüsselt und nur nach der Anmeldung lesbar. Sie werden nicht noch einmal geladen.` : 'In diesem Browser liegt noch nichts. Was du öffnest, wird nur einmal geladen.'; }; await male(); return h('div', { class: 'leiste' }, text, b);
}

/** #/blatt/…: ein PDF auf der Seite. Seiten werden erst gezeichnet, wenn man sie sieht, ein Sammelband hat Hunderte. */
export async function blattSeite(pfad: string): Promise<HTMLElement> {
  const k = await katalog(); if (!k) return blaetterSeite(); const d = k.dateien.find(x => x.pfad === pfad); if (!d) throw new Error('Dieses Blatt gibt es nicht mehr.');
  const n = blattnummer(d), o = n ? liesNummer(n) : null, paar = d.blatt ? zuNummer(k.dateien, n) : [], m = melder(), flaeche = h('div', { class: 'pdfseiten' }, h('p', { class: 'leise' }, 'Lädt …')), daten = holeDatei(d); daten.catch(() => 0);
  void zeichne(flaeche, daten, d.titel).catch(e => flaeche.replaceChildren(h('p', { class: 'meldung schlecht' }, (e as Error).message)));
  const oeffne = () => { const w = open('', '_blank'); void m.tu(async () => { const u = URL.createObjectURL(new Blob([await daten], { type: 'application/pdf' })); if (w) w.location.href = u; else throw new Error('Dein Browser hat das neue Fenster verhindert. Lade das PDF herunter.'); setTimeout(() => URL.revokeObjectURL(u), 60_000); }); };
  return h('div', { class: 'f-' + fachId(d) }, h('div', { class: 'lektionskopf' }, h('a', { class: 'zurueck', href: fachId(d) ? '#/fach/' + fachId(d) : '#/' }, `← ${FAECHER.find(f => f.id === fachId(d))?.name ?? 'Start'}`), h('span', { class: 'nummer' }, n || klassenname(d.klasse)), h('h1', {}, d.blatt ? d.titel : [d.titel, d.einheit].filter(Boolean).join(': '))),
    h('div', { class: 'leiste blattleiste' }, ...(paar.length > 1 ? paar.map(x => h('a', { class: 'knopf reiter', href: ansichtVon(x), ...(x === d ? { 'aria-current': 'page' } : {}) }, wort(x))) : []), h('span', { class: 'luft' }), o ? h('a', { class: 'knopf', href: '#/' + n.replace(/[ab]$/, '') }, 'Zur Lektion') : null, knopf('Drucken', oeffne), knopf(`Herunterladen (${groesse(d.groesse)})`, () => void m.tu(async () => lade(d.pfad.split('/').pop()!, await daten, 'application/pdf')), 'haupt')), d.blatt ? quizReihe(quizzeZu(quizze, d), 'Blatt ' + d.titel) : null, m.el, flaeche);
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
