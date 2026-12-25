import qrcode from 'qrcode-generator'; import { finde } from './verlauf'; import { FAECHER } from '../faecher';
/** Rückmeldung als PDF: vorn für das Kind, dazu ein anonymer Datensatz in den Angaben zur Datei und im QR-Code. Kein Name, kein Datum, keine Kennung. */
export const MARKE = 'BLATTWERK1:';
/** Fachangabe in Adressen und Dateien. Mathe steht ohne, damit alte Codes gültig bleiben. */
export const vorsatz = (fach: string, trenner: string) => fach === 'mathe' ? '' : fach + trenner;
export const alsText = (b: Uint8Array) => btoa(String.fromCharCode(...b)).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
export function ausText(s: string): Uint8Array { try { return Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/')), c => c.charCodeAt(0)); } catch { throw new Error('Der Code ist unvollständig.'); } }
const SONDER: Record<string, number> = { '–': 150, '—': 151, '„': 132, '“': 147, '”': 148, '‚': 130, '‘': 145, '’': 146, '…': 133, '•': 149, '€': 128 }, ERSATZ: [RegExp, string][] = [[/−/g, '–'], [/→/g, '->'], [/√/g, 'Wurzel '], [/π/g, 'Pi'], [/≤/g, '<='], [/≥/g, '>='], [/≈/g, 'ca.'], [/\u00a0|\u202f/g, ' '], [/\$|\*\*/g, '']];
/** Text in der Zeichenbelegung der eingebauten PDF-Schriften */
const codes = (t: string) => [...ERSATZ.reduce((s, [a, b]) => s.replace(a, b), t)].map(c => SONDER[c] ?? (c.charCodeAt(0) < 256 ? c.charCodeAt(0) : 63));
const BREITE = [278, 278, 355, 556, 556, 889, 667, 191, 333, 333, 389, 584, 278, 333, 278, 278, 556, 556, 556, 556, 556, 556, 556, 556, 556, 556, 278, 278, 584, 584, 584, 556, 1015, 667, 667, 722, 722, 667, 611, 778, 722, 278, 500, 667, 556, 833, 722, 778, 667, 778, 722, 667, 611, 722, 667, 944, 667, 667, 611, 278, 278, 278, 469, 556, 333, 556, 556, 500, 556, 556, 278, 556, 556, 222, 222, 500, 222, 833, 556, 556, 556, 556, 333, 500, 278, 556, 500, 722, 500, 500, 500, 334, 260, 334, 584];
const breit = (t: string, g: number, fett: boolean) => codes(t).reduce((s, c) => s + (BREITE[c - 32] ?? 600), 0) * g / 1000 * (fett ? 1.07 : 1);
export function umbruch(t: string, g: number, max: number, fett = false): string[] { const z: string[] = []; let a = ''; for (const w of t.split(/\s+/)) { const n = a ? a + ' ' + w : w; if (a && breit(n, g, fett) > max) { z.push(a); a = w; } else a = n; } return a ? [...z, a] : z; }
export interface Seite { kann: { name: string; satz?: string }[]; naechstes: { name: string; satz?: string; schritt?: string }[]; antworten: number }
/** daten: kurzer Datensatz für den QR-Code, lang: ausführlicher für die Angaben zur Datei. verlauf: Tabelle aus verlauf.ts, kommt als Anlage in die Datei. adresse: Klassenbild-Seite. Wer den QR-Code mit dem Handy liest, landet dort mit dem Datensatz. */
export function berichtPdf(s: Seite, daten: Uint8Array, adresse: string, verlauf = '', lang = daten, fach = 'mathe'): Uint8Array<ArrayBuffer> {
  const d = alsText(daten), L = 57, W = 481; let y = 780, o = '';
  const text = (t: string, g: number, x = L, fett = false, farbe = '.09 .2 .3') => { o += `BT /F${fett ? 2 : 1} ${g} Tf ${farbe} rg ${x} ${y.toFixed(1)} Td (${codes(t).map(c => c > 126 || c < 32 || c === 40 || c === 41 || c === 92 ? '\\' + c.toString(8).padStart(3, '0') : String.fromCharCode(c)).join('')}) Tj ET\n`; };
  const absatz = (t: string, g: number, x = L, fett = false, farbe?: string) => { for (const z of umbruch(t, g, W - (x - L), fett)) { text(z, g, x, fett, farbe); y -= g * 1.4; } };
  const kasten = (h: number, f: string) => { o += `${f} rg ${L - 12} ${(y - h + 22).toFixed(1)} ${W + 24} ${h + 4} re f\n`; };
  y -= 4; absatz('Das kann ich schon', 26, L, true); y += 6; absatz(`${FAECHER.find(f => f.id === fach)?.name ?? fach}, nach ${s.antworten} Aufgaben in Blattwerk`, 11, L, false, '.32 .41 .49'); y -= 18;
  const block = (titel: string, f: string, P: { name: string; satz?: string; schritt?: string }[], leer: string) => {
    const hoehe = 34 + (P.length ? P.reduce((h, p) => h + umbruch(p.name, 13, W, true).length * 18.2 + [p.satz, p.schritt].reduce((k, t) => k + (t ? umbruch(t, 11, W).length * 15.4 : 0), 0) + 8, 0) : 24); kasten(hoehe, f); absatz(titel, 15, L, true); y -= 4;
    if (!P.length) absatz(leer, 11); for (const p of P) { absatz(p.name, 13, L, true, '.12 .37 .77'); if (p.satz) absatz(p.satz, 11); if (p.schritt) absatz(p.schritt, 11); y -= 8; } y -= 26;
  };
  block('Das klappt', '.87 .95 .9', s.kann, 'Dafür braucht es noch ein paar Aufgaben mehr.'); block('Das übe ich als Nächstes', '1 .95 .82', s.naechstes, 'Mach einfach weiter, dann findet Blattwerk etwas Passendes.');
  const q = qrcode(0, d.length > 300 ? 'L' : 'M'); q.addData(`${adresse}#/klassenbild/${vorsatz(fach, '/')}${d}`); q.make(); const n = q.getModuleCount(), m = Math.min(4, 170 / n), oben = Math.min(y, 300); o += '0 g\n'; for (let r = 0; r < n; r++) for (let c = 0; c < n; c++) if (q.isDark(r, c)) o += `${(L + c * m).toFixed(2)} ${(oben - (r + 1) * m).toFixed(2)} ${(m + .02).toFixed(2)} ${(m + .02).toFixed(2)} re f\n`;
  const x = L + n * m + 22; y = oben - 14; for (const [t, f] of [['Für deine Lehrkraft', true], [`Gib dieses Blatt ab oder schicke die Datei. Im Code steht, welche Aufgaben du zuletzt hattest und ob sie geklappt haben. ${verlauf ? 'In der Datei stehen außerdem deine Antworten und Zeiten. ' : ''}Dein Name steht nicht darin. Ausgewertet wird immer die ganze Klasse zusammen.`, false]] as const) for (const z of umbruch(t, f ? 13 : 11, W + L - x, f)) { text(z, f ? 13 : 11, x, f); y -= f ? 20 : 15.4; }
  const teile = [`<</Type/Catalog/Pages 2 0 R/Lang(de-DE)${verlauf ? '/Names<</EmbeddedFiles<</Names[(verlauf.csv) 8 0 R]>>>>' : ''}>>`, '<</Type/Pages/Kids[3 0 R]/Count 1>>', '<</Type/Page/Parent 2 0 R/MediaBox[0 0 595 842]/Contents 6 0 R/Resources<</Font<</F1 4 0 R/F2 5 0 R>>>>>>', ...['Helvetica', 'Helvetica-Bold'].map(f => `<</Type/Font/Subtype/Type1/BaseFont/${f}/Encoding/WinAnsiEncoding>>`), `<</Length ${o.length}>>\nstream\n${o}endstream`, `<</Title(Das kann ich schon)/Creator(Blattwerk)/Keywords(${MARKE}${vorsatz(fach, '.')}${alsText(lang)})>>`, ...(verlauf ? ['<</Type/Filespec/F(verlauf.csv)/UF(verlauf.csv)/Desc(Aufgabenverlauf ohne Namen)/EF<</F 9 0 R>>>>', `<</Type/EmbeddedFile/Subtype/text#2Fcsv/Length ${verlauf.length}>>\nstream\n${verlauf}endstream`] : [])];
  let p = '%PDF-1.4\n'; const ab: number[] = []; teile.forEach((t, i) => { ab.push(p.length); p += `${i + 1} 0 obj\n${t}\nendobj\n`; }); const xr = p.length; p += `xref\n0 ${teile.length + 1}\n0000000000 65535 f \n${ab.map(a => String(a).padStart(10, '0') + ' 00000 n \n').join('')}trailer\n<</Size ${teile.length + 1}/Root 1 0 R/Info 7 0 R>>\nstartxref\n${xr}\n%%EOF\n`;
  return Uint8Array.from(p, c => c.charCodeAt(0));
}
const suche = (s: string) => s.replace(/\0/g, '').match(/BLATTWERK1:((?:[a-z]+\.)?[\w-]{8,})/)?.[1], latein = (b: Uint8Array) => { let s = ''; for (let i = 0; i < b.length; i += 8192) s += String.fromCharCode(...b.subarray(i, i + 8192)); return s; };
const packeAus = async (b: Uint8Array<ArrayBuffer>) => { const r = new Blob([b]).stream().pipeThrough(new DecompressionStream('deflate')).getReader(), T: Uint8Array[] = []; let n = 0; try { for (;;) { const { done, value } = await r.read(); if (done) break; T.push(value); if ((n += value.length) > 5e6) break; } } catch { /* Rest unlesbar, der Anfang genügt */ } return T.map(latein).join(''); };
/** Datensatz und Aufgabenverlauf aus einem PDF. Auch neu gespeicherte Dateien mit gepackten Angaben werden gefunden. */
export async function liesPdf(b: Uint8Array): Promise<{ daten: Uint8Array; fach: string; verlauf: string | null } | null> {
  const fertig = (x: string, verlauf: string | null) => { const [d, fach = 'mathe'] = x.split('.').reverse(); return { daten: ausText(d), fach, verlauf }; };
  const s = latein(b); let da = suche(s), verlauf = finde(s); if (da && verlauf) return fertig(da, verlauf);
  for (const m of s.matchAll(/stream\r?\n/g)) { const a = m.index + m[0].length, e = s.indexOf('endstream', a); if (e < 0 || e - a > 2e6) continue; const g = await packeAus(new Uint8Array(b.subarray(a, e))); da ??= suche(g); verlauf ??= finde(g); if (da && verlauf) break; }
  return da ? fertig(da, verlauf) : null;
}
