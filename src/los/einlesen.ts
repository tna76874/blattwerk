import { liesAdresse, packeCode } from './kodierung'; import { alsText, liesPdf } from './bericht';
/** Liest Berichte aus Dateien: Original-PDFs, eingescannte Stapel mit vielen Seiten und Fotos. Alles geschieht im Browser. */
export interface Fund { art: 'einzel' | 'gruppe'; fach: string; code: string; verlauf?: string | null }
/** Ganze Sammlung einer Lehrkraft als eine Datei: alle Codes und Verläufe unverändert, damit jede Zahl auch Jahre später bis zur Antwort zurückverfolgt werden kann. */
export interface Sammlung { blattwerk: 'sammlung'; fassung: 1; fach: string; stufe: number; berichte: { code: string; verlauf?: string }[] }
async function sammlungsdatei(f: File): Promise<Gelesen> { const s = JSON.parse(await f.text()) as Sammlung; if (s.blattwerk !== 'sammlung' || !Array.isArray(s.berichte)) throw new Error('keine Sammlung'); return { name: f.name, seiten: 1, funde: s.berichte.filter(b => typeof b?.code === 'string').map(b => ({ art: 'einzel', fach: String(s.fach), code: b.code, verlauf: typeof b.verlauf === 'string' ? b.verlauf : null })), ohne: [] }; }
export interface Gelesen { name: string; seiten: number; funde: Fund[]; /** Seiten ohne lesbaren Code */ ohne: number[]; fehler?: string }
type Lies = (b: ImageData) => { data: string; location: Record<'topLeftCorner' | 'topRightCorner' | 'bottomRightCorner' | 'bottomLeftCorner', { x: number; y: number }> } | null;
let jsqr: Promise<Lies> | undefined; const leser = () => jsqr ??= import('jsqr').then(m => { const f = m.default; return b => f(b.data, b.width, b.height, { inversionAttempts: 'dontInvert' }); });
const flaeche = (w: number, h: number) => { const c = document.createElement('canvas'); c.width = Math.max(1, Math.round(w)); c.height = Math.max(1, Math.round(h)); return c; };
/** Alle QR-Codes eines Bildes. Ein gefundener Code wird übermalt und dann weitergesucht. Schwache Scans gelingen oft erst in einer anderen Größe oder in einem Ausschnitt. */
export async function codesIm(bild: CanvasImageSource, w: number, h: number): Promise<string[]> {
  const lies = await leser(), aus = new Set<string>(), quelle = flaeche(w, h), q = quelle.getContext('2d', { willReadFrequently: true })!; q.fillStyle = '#fff'; q.fillRect(0, 0, w, h); q.drawImage(bild, 0, 0, w, h);
  const suche = (x: number, y: number, b: number, t: number, breite: number) => { const f = breite / b, c = flaeche(breite, t * f), k = c.getContext('2d', { willReadFrequently: true })!; for (let i = 0; i < 8; i++) { k.imageSmoothingQuality = 'high'; k.drawImage(quelle, x, y, b, t, 0, 0, c.width, c.height); const r = lies(k.getImageData(0, 0, c.width, c.height)); if (!r) return; if (r.data) aus.add(r.data); const E = r.location; q.beginPath(); for (const p of [E.topLeftCorner, E.topRightCorner, E.bottomRightCorner, E.bottomLeftCorner]) q.lineTo(x + p.x / f, y + p.y / f); q.closePath(); q.fill(); q.lineWidth = 8; q.strokeStyle = '#fff'; q.stroke(); } };
  for (const b of [1654, 1240, 2200]) { suche(0, 0, w, h, b); if (aus.size) break; await new Promise(f => setTimeout(f)); }
  if (!aus.size) for (const [x, y] of [[0, 0], [.4, 0], [0, .2], [.4, .2], [0, .4], [.4, .4], [0, .55], [.4, .55]]) { suche(x * w, y * h, .6 * w, .45 * h, 1300); if (aus.size) break; }
  return [...aus];
}
const ausTexten = (T: string[]): Fund[] => T.map(liesAdresse).filter(x => x !== null);
async function bilddatei(f: File): Promise<Gelesen> { const b = await createImageBitmap(f), k = Math.min(1, 3000 / Math.max(b.width, b.height)), funde = ausTexten(await codesIm(b, b.width * k, b.height * k)); b.close(); return { name: f.name, seiten: 1, funde, ohne: funde.length ? [] : [1] }; }
async function pdfdatei(f: File, melde: (t: string) => void): Promise<Gelesen> {
  const bytes = new Uint8Array(await f.arrayBuffer()), direkt = await liesPdf(bytes).catch(() => null), pdf = await import('pdfjs-dist/legacy/build/pdf.mjs'); pdf.GlobalWorkerOptions.workerSrc = (await import('pdfjs-dist/legacy/build/pdf.worker.min.mjs?url')).default;
  const lade = pdf.getDocument({ data: bytes, wasmUrl: new URL('pdfjs/', location.href.split('#')[0]).href, isEvalSupported: false } as Parameters<typeof pdf.getDocument>[0]), funde: Fund[] = [], ohne: number[] = []; try {
    const d = await lade.promise; if (d.numPages === 1 && direkt) return { name: f.name, seiten: 1, funde: [{ art: 'einzel', fach: direkt.fach, code: direkt.sitzung ? packeCode(direkt.daten, [], direkt.sitzung) : alsText(direkt.daten), verlauf: direkt.verlauf }], ohne: [] };
    for (let i = 1; i <= d.numPages; i++) { melde(`${f.name}: Seite ${i} von ${d.numPages}`); const s = await d.getPage(i), v1 = s.getViewport({ scale: 1 }), v = s.getViewport({ scale: 2200 / Math.max(300, Math.min(v1.width, v1.height)) }), c = flaeche(v.width, v.height); await s.render({ canvas: c, viewport: v }).promise; s.cleanup(); const F = ausTexten(await codesIm(c, c.width, c.height)); c.width = c.height = 0; if (F.length) funde.push(...F); else ohne.push(i); }
    return { name: f.name, seiten: d.numPages, funde, ohne };
  } finally { void lade.destroy(); }
}
export async function liesDateien(D: File[], melde: (t: string) => void = () => {}): Promise<Gelesen[]> {
  const aus: Gelesen[] = []; for (const [i, f] of D.entries()) { melde(D.length > 1 ? `Datei ${i + 1} von ${D.length}: ${f.name}` : f.name); try { aus.push(/^image\//.test(f.type) ? await bilddatei(f) : /\.json$/i.test(f.name) ? await sammlungsdatei(f) : await pdfdatei(f, melde)); } catch (e) { console.warn(e); aus.push({ name: f.name, seiten: 0, funde: [], ohne: [], fehler: 'Diese Datei lässt sich nicht öffnen.' }); } } return aus;
}
/** Ein Satz je Datei, bei der etwas zu sagen ist */
export const lueckenText = (G: Gelesen[]): string[] => G.flatMap(g => g.fehler ? [`${g.name}: ${g.fehler}`] : !g.funde.length ? [`${g.name}: kein Code gefunden. Scanne mit mindestens 200 dpi oder nimm die Kamera.`] : g.ohne.length ? [`${g.name}: auf ${g.ohne.length === 1 ? 'Seite' : 'den Seiten'} ${g.ohne.join(', ')} von ${g.seiten} steht kein lesbarer Code. Bei Folgeseiten eines Berichts ist das normal.`] : []);
