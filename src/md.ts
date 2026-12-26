import { Marked } from 'marked'; import { skizze } from './ueben/skizze';
const esc = (s: string) => s.replace(/[&<>"']/g, c => `&#${c.charCodeAt(0)};`);
const gut = (u: string) => /^(https?:|mailto:|#|data:image\/(png|jpeg|gif|webp|svg\+xml);)/i.test(u.trim());
/** Markdown ohne eingebettetes HTML; unbekannte Linkarten werden zu Text (Material kann von überall kommen). */
const m = new Marked({ gfm: true, renderer: {
  html: t => esc(t.raw), code: t => `<pre class="quell"><code>${esc(t.text)}</code></pre>`,
  link(t) { const x = this.parser.parseInline(t.tokens); return gut(t.href) ? `<a href="${esc(t.href)}"${t.href.startsWith('#') ? '' : ' target="_blank" rel="noopener noreferrer"'}>${x}</a>` : x; },
  image: t => t.href.startsWith('skizze:') ? skizze(t.href.slice(7), t.text) : gut(t.href) ? `<img src="${esc(t.href)}" alt="${esc(t.text)}">` : esc(t.text),
  blockquote(t) { return `<aside class="merke">${this.parser.parse(t.tokens)}</aside>`; },
} });
import katex from 'katex'; import 'katex/dist/katex.min.css';
/** Formeln zwischen $…$ */
m.use({ extensions: [{ name: 'formel', level: 'inline', start: (t: string) => t.indexOf('$'), tokenizer(t: string) { const x = t.match(/^\$([^$\n]+)\$/); return x ? { type: 'formel', raw: x[0], text: x[1] } : undefined; }, renderer: t => katex.renderToString(String(t.text), { throwOnError: false, output: 'htmlAndMathml' }) }] });
/** Formeln in fertigem HTML setzen (span.fm enthält LaTeX). */
export function setzeFormeln(e: HTMLElement) { e.querySelectorAll<HTMLElement>('.fm').forEach(f => katex.render(f.textContent ?? '', f, { throwOnError: false, output: 'htmlAndMathml', displayMode: f.classList.contains('gross') })); return e; }
export const md = (s: string) => m.parse(s, { async: false });
export const mdZeile = (s: string) => m.parseInline(s, { async: false });
export function mdEl(s: string, zeile = false) { const e = document.createElement(zeile ? 'span' : 'div'); e.className = 'md'; e.innerHTML = zeile ? mdZeile(s) : md(s); return e; }
