import qrcode from 'qrcode-generator';
/** QR-Code als SVG, wird im Browser gerechnet. */
export function qr(text: string, name = 'QR-Code der Einladung'): SVGSVGElement {
  const q = qrcode(0, text.length > 300 ? 'L' : 'M'); q.addData(text); q.make(); const n = q.getModuleCount(), r = 4; let d = ''; for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) if (q.isDark(y, x)) d += `M${x + r} ${y + r}h1v1h-1z`;
  const NS = 'http://www.w3.org/2000/svg', s = document.createElementNS(NS, 'svg'), b = document.createElementNS(NS, 'rect'), p = document.createElementNS(NS, 'path'); s.setAttribute('viewBox', `0 0 ${n + 2 * r} ${n + 2 * r}`); s.setAttribute('role', 'img'); s.setAttribute('aria-label', name); s.setAttribute('class', 'qr'); s.setAttribute('shape-rendering', 'crispEdges'); b.setAttribute('width', '100%'); b.setAttribute('height', '100%'); b.setAttribute('fill', '#fff'); p.setAttribute('d', d); p.setAttribute('fill', '#000'); s.append(b, p); return s;
}
