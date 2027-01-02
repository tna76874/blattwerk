// @vitest-environment jsdom
import { readFileSync } from 'node:fs'; import { beforeEach, describe, expect, it, vi } from 'vitest';
import { codeSeite, medienSeite } from '../src/seiten/medien'; import { quellAdresse, sichereAdresse, type Allgemein, type Beitrag, type Code, type Quelle } from '../src/medien/daten'; import { anfrage, liesFeed } from '../src/medien/holen'; import { speicher } from '../src/dom'; import { nummer } from '../src/faecher';
const lies = <T,>(n: string) => JSON.parse(readFileSync(`public/medien/${n}.json`, 'utf8')) as T, A = lies<Allgemein>('allgemein'), B = lies<Beitrag[]>('beitraege'), C = lies<Record<string, Code>>('codes');
const RSS = `<?xml version="1.0"?><rss><channel><item><title>Vulkan &lt;img src=x onerror=alert(1)&gt; bricht aus</title><link>https://www.tagesschau.de/a-100.html</link><pubDate>Sat, 26 Dec 2026 10:00:00 GMT</pubDate></item><item><title>Fremd</title><link>https://boese.example/a</link></item><item><title>Skript</title><link>javascript:alert(1)</link></item></channel></rss>`;
let aussen: [string, RequestInit | undefined][] = [], antwort: () => Response = () => new Response(RSS);
const ruhe = async () => { for (let i = 0; i < 12; i++) await new Promise(r => setTimeout(r, 0)); };
beforeEach(() => { localStorage.clear(); aussen = []; antwort = () => new Response(RSS); vi.stubGlobal('fetch', async (u: string, i?: RequestInit) => { if (u.startsWith('medien/')) return new Response(readFileSync('public/' + u, 'utf8')); if (u === 'erklaervideos/liste.json') return new Response('', { status: 404 }); aussen.push([u, i]); return antwort(); }); });
const zeige = async (s: Promise<HTMLElement>) => { const el = await s; document.body.replaceChildren(el); await ruhe(); return el; }, knopf = (el: Element, t: string) => [...el.querySelectorAll('button')].find(b => b.textContent === t)!;
const thema = Object.values(C).find(x => x.a === 's' && x.z === 'geografie/9-1.4')! && Object.entries(C).find(([, x]) => x.a === 's' && x.z === 'geografie/9-1.4')![0];

describe('Medien', () => {
  it('Erklärvideos: ohne eigenen Server geht erst beim Abspielen eine Anfrage an GitHub', async () => {
    const el = await zeige(medienSeite('')), karten = el.querySelectorAll('.erklaervideo'); expect(karten.length).toBeGreaterThan(0); expect(el.querySelector('.erklaervideo video')).toBeNull(); expect(karten[0].textContent).not.toContain('IP-Adresse'); const zeile = karten[0].querySelector<HTMLButtonElement>('.vzeile')!; expect(zeile.getAttribute('aria-expanded')).toBe('false'); zeile.click(); expect(zeile.getAttribute('aria-expanded')).toBe('true'); expect(karten[0].textContent).toContain('IP-Adresse'); expect(aussen).toEqual([]);
    antwort = () => new Response('', { status: 404 }); knopf(karten[0], 'Video abspielen').click(); await ruhe(); expect(aussen.map(x => x[0])).toEqual([expect.stringMatching(/^https:\/\/raw\.githubusercontent\.com\/.*\/liste\.json$/)]); expect(aussen[0][1]).toMatchObject({ credentials: 'omit', referrerPolicy: 'no-referrer' }); expect(karten[0].textContent).toContain('Noch einmal versuchen');
  });
  it('fragt ohne Zustimmung nirgends an und fragt je Seite nur einmal', async () => {
    for (const s of [medienSeite(''), medienSeite('geografie'), medienSeite('geografie/9-1.4'), codeSeite(thema)]) await zeige(s); expect(aussen).toEqual([]);
    expect(document.querySelectorAll('.einwilligung')).toHaveLength(1); knopf(document.body, 'Nein').click(); await ruhe(); expect(aussen).toEqual([]);
  });
  it('sucht nach der Zustimmung, ohne Verweis und ohne Cookies, und lässt sich widerrufen', async () => {
    const el = await zeige(codeSeite(thema)); knopf(el, 'Ja, einverstanden').click(); await ruhe(); const hosts = aussen.map(x => new URL(x[0]).hostname); expect(hosts).toContain('mediathekviewweb.de'); expect(hosts.every(x => ['mediathekviewweb.de', 'www.tagesschau.de', 'www.swr.de', 'www.planet-schule.de'].includes(x))).toBe(true);
    for (const [, i] of aussen) { expect(i!.credentials).toBe('omit'); expect(i!.referrerPolicy).toBe('no-referrer'); } expect(aussen.filter(x => x[0].includes('mediathekviewweb'))).toHaveLength(1);
    knopf(el, 'Erlaubnis für fremde Anbieter zurücknehmen').click(); await ruhe(); expect(speicher.lies('medien-ok', '')).toBe(''); const n = aussen.length; await zeige(codeSeite(thema)); expect(aussen).toHaveLength(n);
  });
  it('setzt fremde Titel als Text ein und nimmt nur freigegebene Adressen', async () => {
    const l = liesFeed(RSS, 'tagesschau', A.hosts); expect(l).toHaveLength(1); expect(l[0].titel).toContain('<img'); speicher.setze('medien-ok', '2026-12-27'); const feed = Object.entries(C).find(([, x]) => x.a === 'm' && x.z === 'swr-wissen')![0]; const el = await zeige(codeSeite(feed)); expect(el.querySelector('.meldungen a')!.textContent).toContain('<img src=x'); expect(el.querySelector('img')).toBeNull();
    for (const u of ['http://www.swr.de/a', 'https://www.swr.de/a']) expect(sichereAdresse(u, A.hosts)).toBe('https://www.swr.de/a'); for (const u of ['javascript:alert(1)', 'https://www.swr.de.boese.example/', 'https://x@www.swr.de/', 'https://www.swr.de:444/', 'https://boese.example/#www.swr.de', '', undefined]) expect(sichereAdresse(u, A.hosts)).toBeNull();
  });
  it('zeigt beim Stöbern überall den Mediencode: Kachel, Themenseite, Karte, Fund und Liste', async () => {
    const MED = /Mediencode (Suche )?[3-9A-Z]{5}/, fund = { id: 'x', channel: 'ZDF', topic: 'Terra X', title: 'Vulkane der Erde', duration: 600, timestamp: 1700000000, url_website: 'https://www.zdf.de/vulkane-100.html' };
    const seite = await zeige(medienSeite('geografie')); const kacheln = [...seite.querySelectorAll('.kachel')]; expect(kacheln.length).toBeGreaterThan(5); expect(kacheln.filter(k => !MED.test(k.textContent!)).map(k => k.textContent)).toEqual([]); expect(seite.querySelector('.maussen .medkopf')!.textContent).toMatch(MED);
    const spaeter = Date.now() + 3_600_000; vi.spyOn(Date, 'now').mockReturnValue(spaeter);   // sonst antwortet der Zwischenspeicher der anderen Tests
    speicher.setze('medien-ok', 'x'); const alt = globalThis.fetch; vi.stubGlobal('fetch', async (u: string, i?: RequestInit) => u.includes('mediathekviewweb') ? new Response(JSON.stringify({ err: null, result: { results: [fund] } })) : alt(u, i));
    const el = await zeige(codeSeite(thema)); expect(el.querySelector('.lektionskopf')!.textContent).toContain('Mediencode ' + thema); const karten = [...el.querySelectorAll('.medium')]; expect(karten.some(k => k.textContent!.includes('Vulkane der Erde') && k.textContent!.includes('Suche ' + thema))).toBe(true); expect(karten.every(k => MED.test(k.textContent!))).toBe(true);
    const frei = await zeige(medienSeite('')); const i = frei.querySelector<HTMLInputElement>('input[type=search]')!; i.value = 'Vulkan'; i.form!.dispatchEvent(new Event('submit', { cancelable: true })); await ruhe(); const l = [...frei.querySelectorAll('.medium')].map(k => k.textContent!); expect(l.filter(t => MED.test(t)).length).toBeGreaterThan(2); expect(l.find(t => t.includes('Vulkane der Erde'))).toContain('ohne Code'); vi.restoreAllMocks();
  });
  it('erklärt Ausfälle des Anbieters', async () => { speicher.setze('medien-ok', 'x'); antwort = () => new Response('', { status: 429 }); const el = await zeige(codeSeite(Object.entries(C).find(([, x]) => x.a === 'm' && x.z === 'swr-swrkultur')![0])); expect(el.textContent).toContain('Gerade fragen dort zu viele'); });
  it('jeder Code führt irgendwohin: Beitrag mit Quelle, Datum, Lizenz und Ziel', async () => {
    const b = B.find(x => x.l === 'CC BY-NC-ND 4.0')!, el = await zeige(codeSeite('med ' + b.c.toLowerCase())); for (const t of [b.t, 'Quelle: ' + b.q, b.l, '2025', 'swr.de'].filter(t => t !== '2025')) expect(el.textContent).toContain(t); const a = el.querySelector<HTMLAnchorElement>('.medium a')!; expect(a.rel).toContain('noreferrer'); expect(el.querySelectorAll('.mthemen a').length).toBeGreaterThan(0);
  });
  it('sagt, wenn ein Beitrag weg ist, und bietet das Thema an', async () => { const [c] = Object.entries(C).find(([, x]) => x.a === 'b' && x.th && !x.v && !x.e)!; const el = await zeige(codeSeite(c)); expect(el.querySelector('h1')!.textContent).toBe('Dieser Beitrag ist nicht mehr da'); expect(el.querySelectorAll('.mthemen a').length).toBeGreaterThan(0); });
  it('nennt bei einem überholten Beitrag den Ersatz oder das Thema', async () => {
    const neu = B.find(b => !b.n)!, [x, y] = Object.keys(C).filter(c => C[c].a === 'b' && c !== neu.c), alt = { a: 'b', t: 'Alter Film', q: 'SWR', th: neu.th, v: 1 }, echt = fetch; vi.resetModules();
    vi.stubGlobal('fetch', async (u: string, i?: RequestInit) => u === 'medien/codes.json' ? new Response(JSON.stringify({ ...C, [x]: { ...alt, e: neu.c }, [y]: alt })) : u === 'medien/beitraege.json' ? new Response(JSON.stringify(B.filter(b => b.c !== x && b.c !== y))) : echt(u, i));
    const { codeSeite: seite } = await import('../src/seiten/medien'); let el = await zeige(seite(x)); expect(el.querySelector('h1')!.textContent).toBe('Dafür gibt es etwas Neueres'); expect(el.querySelector('.medium')!.textContent).toContain(neu.t);
    el = await zeige(seite(y)); expect(el.querySelector('h1')!.textContent).toBe('Dieser Beitrag ist nicht mehr aktuell'); expect(el.querySelectorAll('.mthemen a').length).toBeGreaterThan(0);
  });
  it('jede Quelle eines Blatts ist prüfbar: Titel, Lizenz, Link zum Original und die Blätter', async () => {
    const q = lies<Record<string, Quelle>>('quellen'), alle = Object.entries(q); expect(alle.length).toBeGreaterThan(400); for (const [c, x] of alle) { expect(C[c]?.a, c).toBe('q'); expect(quellAdresse(x.u), x.u).toBeTruthy(); expect(x.t && x.l && x.b.length, c).toBeTruthy(); }
    for (const m of ['text', 'gesetz', 'bild', 'daten', 'karte', 'noten']) { const [c, x] = alle.find(([, y]) => y.m === m)!, el = await zeige(codeSeite(c)); expect(el.textContent).toContain(x.t); expect(el.querySelector<HTMLAnchorElement>('a.haupt')!.href).toBe(quellAdresse(x.u)); expect(el.textContent).toContain(x.b[0]); }
    expect(aussen).toEqual([]); expect(quellAdresse('http://www.zeno.org/nid/1')).toBeTruthy(); for (const u of ['javascript:alert(1)', 'http://a.de/', 'http://www.zeno.org.a.de/', 'http://www.zeno.org:81/', 'https://x@a.de/', 'https://a.de:8/']) expect(quellAdresse(u)).toBeNull();
  });
  it('erklärt falsche Codes', async () => { const el = await zeige(codeSeite('ABCDE')); expect(el.querySelector('h1')!.textContent).toBe('Diesen Mediencode gibt es nicht'); });
  it('Auswahl: Adressen, Lizenz, Codes und Themen stimmen', () => {
    expect(new Set(B.map(b => b.c)).size).toBe(B.length); for (const b of B) { expect(sichereAdresse(b.u, A.hosts), b.u).toBe(new URL(b.u).href); expect(C[b.c]?.a).toBe('b'); expect(b.l && b.w && b.q && (b.d || b.q === 'LEIFIphysik') && b.th.length, b.t).toBeTruthy(); expect(JSON.stringify(b)).not.toContain('mediathekviewweb'); }
    expect(Object.values(C).filter(x => x.a === 'm').every(x => x.a === 'm' && sichereAdresse(x.u, A.hosts))).toBe(true); expect(nummer({ fach: 'geografie', klasse: '9', nr: '1.4' })).toBe('G9-1.4');
  });
  it('LEIFIphysik: eigener Abschnitt mit Mediencodes, jeder Versuch kommt vor, nichts wird vorab geladen', async () => {
    const alle = B.filter(b => b.q === 'LEIFIphysik' && !b.n); expect(alle.length).toBeGreaterThan(90); expect((await zeige(medienSeite(''))).querySelector('a[href="#/medien/leifi"]')).not.toBeNull();
    const el = await zeige(medienSeite('leifi')), da = new Set<string>(), klassen = [...el.querySelectorAll<HTMLButtonElement>('.reiter')]; for (const k of klassen.filter(x => x.textContent !== 'nur mit Film')) { k.click(); const c = [...el.querySelectorAll('.medium .mcode')].map(x => x.textContent!.replace('Mediencode ', '')); expect(new Set(c).size).toBe(c.length); c.forEach(x => da.add(x)); }
    expect([...da].sort()).toEqual(alle.map(b => b.c).sort()); expect(el.textContent).not.toContain('Invalid'); expect(aussen).toEqual([]);
    const film = knopf(el, 'nur mit Film'); film.click(); expect(film.getAttribute('aria-pressed')).toBe('true'); expect([...el.querySelectorAll('.medium .nummer')].every(x => x.textContent === 'Video')).toBe(true);
  });
  it('eine Anfrage bleibt klein', () => { const q = anfrage(['Boden. Klima', 'Vulkan'], ['Quarks'], 2, 30); expect(q.size).toBeLessThanOrEqual(60); expect(q.queries[0]).toEqual({ fields: ['title'], query: 'Boden Klima' }); });
});
