import { h } from '../dom';
/** QR-Codes mit der Kamera lesen, einen nach dem anderen. Die Bilder bleiben im Gerät. nimm: true, wenn der Code neu und brauchbar war. */
type Leser = (v: HTMLVideoElement) => Promise<string | null>;
interface Detektor { detect(v: HTMLVideoElement): Promise<{ rawValue: string }[]> }
async function leser(): Promise<Leser> {
  const D = (globalThis as { BarcodeDetector?: { new(o: object): Detektor; getSupportedFormats(): Promise<string[]> } }).BarcodeDetector;
  if (D && (await D.getSupportedFormats().catch(() => [] as string[])).includes('qr_code')) { const d = new D({ formats: ['qr_code'] }); return async v => (await d.detect(v))[0]?.rawValue ?? null; }
  const { default: jsQR } = await import('jsqr'), c = document.createElement('canvas'), x = c.getContext('2d', { willReadFrequently: true })!; let lauf = 0; // Dichte Codes liest jsQR je nach Abstand nur in einer der drei Größen
  return async v => { const s = Math.min(v.videoWidth, v.videoHeight); if (!s) return null; const n = Math.min(s, [420, 640, 900][lauf++ % 3]); c.width = c.height = n; x.drawImage(v, (v.videoWidth - s) / 2, (v.videoHeight - s) / 2, s, s, 0, 0, n, n); return jsQR(x.getImageData(0, 0, n, n).data, n, n, { inversionAttempts: 'dontInvert' })?.data ?? null; };
}
export function scanner(nimm: (text: string) => { ok: boolean; satz: string }): HTMLElement {
  const video = h('video', { playsinline: true, muted: true }), satz = h('p', { role: 'status' }, 'Halte einen Code vor die Kamera.'), rahmen = h('div', { class: 'scanbild' }, video), el = h('section', { class: 'scanner nichtdrucken' }); video.muted = true; let strom: MediaStream | null = null;
  const start = h('button', { type: 'button', class: 'haupt', onclick: () => void an() }, 'Codes mit der Kamera scannen'), aus = () => { strom?.getTracks().forEach(t => t.stop()); strom = null; el.replaceChildren(start); };
  async function an() {
    start.disabled = true; try { strom = await navigator.mediaDevices.getUserMedia({ video: { facingMode: 'environment', width: { ideal: 1280 }, height: { ideal: 1280 } } }); } catch { start.disabled = false; el.replaceChildren(start, h('p', { class: 'meldung warn' }, 'Die Kamera ist nicht freigegeben. Erlaube sie im Browser oder scanne mit der Kamera-App des Handys.')); return; } start.disabled = false;
    video.srcObject = strom; el.replaceChildren(rahmen, satz, h('button', { type: 'button', onclick: aus }, 'Fertig')); await video.play().catch(() => {}); const lies = await leser(); let letzter = '';
    while (strom) { if (!el.isConnected) { aus(); return; } const t = await lies(video).catch(() => null); if (t && t !== letzter) { letzter = t; const r = nimm(t); satz.textContent = r.satz; rahmen.classList.remove('gut', 'schlecht'); void rahmen.offsetWidth; rahmen.classList.add(r.ok ? 'gut' : 'schlecht'); navigator.vibrate?.(r.ok ? 60 : [40, 60, 40]); } await new Promise(f => setTimeout(f, 180)); }
  }
  el.append(start); return el;
}
