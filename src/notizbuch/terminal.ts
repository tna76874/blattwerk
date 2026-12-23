import { brauchtHilfe, brueckeFeld } from './bruecke';
import type { Bash as BashArt } from 'just-bash/browser'; import { h, speicher } from '../dom'; import { type Editor, zusatz } from './befehle'; import { netzBefehle } from '../netz/befehle'; import { nanoFenster } from './nano'; import { type Ablage, type Aenderung, type Inhalt, type Stand, unterschied, wende, WURZEL } from './ablage';
export interface PyErgebnis { aus: string; fehler?: string; svg?: string; bild?: string }
export interface Anschluss { python: (code: string, args: string[], stdin: string, ordner: string) => Promise<PyErgebnis>; oeffne: (p: string) => void; eingaben: () => string }
/** Fehlt noch etwas (done, fi, Anführungszeichen, Ende eines Here-Dokuments)? Dann geht die Eingabe in der nächsten Zeile weiter. */
export const unfertig = (zeile: string, fehler: string) => /got EOF|unexpected EOF|unexpected token `(fi|done|esac)?'\n?$/.test(fehler) || /\\$/.test(zeile) || [...zeile.matchAll(/<<-?\s*(['"]?)(\w+)\1/g)].some(m => !zeile.split('\n').slice(1).some(z => z.trim() === m[2]));
/** Übersetzt die häufigsten Meldungen, damit man weiß, was zu tun ist. */
export const deutsch = (t: string) => t.replace(/^bash: (?:line \d+: )?(.+): command not found$/gm, 'Den Befehl „$1“ gibt es hier nicht. Tippe hilfe.').replace(/: No such file or directory$/gm, ': Datei oder Ordner nicht gefunden').replace(/: Is a directory$/gm, ': Das ist ein Ordner').replace(/^bash: too many commands executed.*$/gm, 'Abgebrochen: Das Programm lief zu lange. Hast du eine Endlosschleife gebaut?').replace(/^bash: syntax error: /gm, 'Tippfehler im Befehl: ');
export const HILFE = `Die wichtigsten Befehle:
  pwd              In welchem Ordner bin ich?
  ls -l            Dateien und Ordner anzeigen
  cd ordner        In einen Ordner wechseln (cd .. geht zurück)
  mkdir ordner     Neuen Ordner anlegen
  cat datei        Inhalt anzeigen
  echo "Text" > datei    In eine Datei schreiben (>> hängt an)
  cp alt neu       Kopieren        mv alt neu   Umbenennen
  rm datei         Löschen, ohne Papierkorb
  grep Wort datei  Zeilen mit diesem Wort
  sort, uniq, wc, head, tail, cut, sed, awk   Texte auswerten
  befehl | befehl  Ausgabe an den nächsten Befehl weitergeben
  bash skript.sh   Skript starten
  python3 datei.py Python-Programm starten
  nano datei       Text ändern (Strg+O speichert, Strg+X beendet)
  less datei       Langen Text ansehen (q beendet)
  git help         Versionen speichern mit git
  ping anna        Klassennetz: Ist anna da? (auch traceroute, curl …)
  man befehl       Beispiele zu einem Befehl
  oeffne datei     Datei im Fenster „Dateien“ öffnen
  clear            Bildschirm leeren
Außerdem: find, tree, diff, tr, seq, tar, bc (rechnen), cal (Kalender),
  shuf (Zufall), factor (Primfaktoren), xxd -b (Bits)
Pfeil hoch holt alte Befehle zurück, Tab ergänzt Namen.
Die Dateien sind dieselben wie im Python-Notizbuch.
`;
const FARBE = /\x1b\[[0-9;?]*[A-Za-z]/g;
export function neueShell(B: typeof import('just-bash/browser'), ab: Ablage, an: Anschluss, zeigBild: (e: PyErgebnis) => void, editor: Editor = async () => undefined) {
  let bash: BashArt, wo = WURZEL, umg: Record<string, string> = { HOME: WURZEL, USER: 'ich', LANG: 'de_DE.UTF-8' }, funk = ''; const stand: Stand = new Map(), voll = (p: string) => `${WURZEL}/${p}`;
  async function hin() { const a = unterschied(stand, ab.dateien); for (const p of a.weg) if (await bash.fs.exists(voll(p))) await bash.fs.rm(voll(p), { recursive: p.endsWith('/'), force: true }).catch(() => 0); for (const [p, i] of a.setze) if (p.endsWith('/')) await bash.fs.mkdir(voll(p), { recursive: true }); else { await bash.fs.mkdir(voll(p).replace(/\/[^/]*$/, ''), { recursive: true }); await bash.fs.writeFile(voll(p), i); } wende(stand, a); }
  async function zurueck() { const neu: Stand = new Map(), orte = bash.fs.getAllPaths().filter(p => p.startsWith(WURZEL + '/')); for (const p of orte) { const r = p.slice(WURZEL.length + 1), s = await bash.fs.stat(p).catch(() => null); if (!s) continue; if (s.isDirectory) { if (!orte.some(x => x.startsWith(p + '/'))) neu.set(r + '/', new Uint8Array()); } else neu.set(r, new Uint8Array(await bash.fs.readFileBuffer(p)) as Inhalt); } const a: Aenderung = unterschied(stand, neu); for (const p of a.weg) if (p.endsWith('/')) stand.delete(p); wende(stand, a); return ab.uebernimm(a); }
  const py = (name: string) => B.defineCommand(name, async (args, c) => {
    const r = (code: number, stdout = '', stderr = '') => ({ stdout, stderr, exitCode: code }); let code: string, rest: string[]; if (args[0] === '-c') { code = args[1] ?? ''; rest = ['-c', ...args.slice(2)]; } else if (args[0] === '--version' || args[0] === '-V') { code = "import sys; print('Python', sys.version.split()[0])"; rest = ['']; } else if (!args[0]) return r(2, '', 'Sag dazu, welches Programm: python3 datei.py. Zum Ausprobieren nimm die Zellen im Notizbuch.\n');
    else { const p = c.fs.resolvePath(c.cwd, args[0]); if (!await c.fs.exists(p)) return r(2, '', `python3: ${args[0]}: Datei nicht gefunden\n`); code = await c.fs.readFile(p); rest = args; }
    await zurueck(); const ordner = c.cwd.startsWith(WURZEL) ? c.cwd : WURZEL, e = await an.python(code, rest, new TextDecoder().decode(Uint8Array.from(String(c.stdin ?? ''), z => z.charCodeAt(0))), ordner); await hin(); if (e.svg || e.bild) zeigBild(e); return r(e.fehler ? 1 : 0, e.aus, e.fehler ? e.fehler + '\n' : '');
  });
  const extra = zusatz(async o => editor({ ...o, speichere: o.speichere && (async (n, t) => { const f = await o.speichere!(n, t); if (!f) await zurueck(); return f; }) })), gibts = new Set<string>(B.getCommandNames()), imNetz = netzBefehle(WURZEL, () => ab.dateien, zurueck);
  bash = new B.Bash({ cwd: WURZEL, env: umg, files: { [WURZEL + '/.da']: '' }, customCommands: [...Object.entries(extra).filter(([n]) => !gibts.has(n)).map(([n, f]) => B.defineCommand(n, (args, c) => f(args, c as never))), ...Object.entries(imNetz).map(([n, f]) => B.defineCommand(n, (args, c) => f(args, c as never))), py('python3'), py('python'), B.defineCommand('git', async (args, c) => (await import('./git')).git(args, c.cwd, c.fs, WURZEL)), B.defineCommand('hilfe', async () => ({ stdout: HILFE, stderr: '', exitCode: 0 })), B.defineCommand('oeffne', async (args, c) => { const p = args[0] && c.fs.resolvePath(c.cwd, args[0]); if (!p || !p.startsWith(WURZEL + '/')) return { stdout: '', stderr: 'Welche Datei? Zum Beispiel: oeffne text.txt\n', exitCode: 1 }; if (!await c.fs.exists(p)) await c.fs.writeFile(p, ''); await zurueck(); an.oeffne(p.slice(WURZEL.length + 1)); return { stdout: '', stderr: '', exitCode: 0 }; })] });
  const da = bash.fs.rm(WURZEL + '/.da');
  return {
    prompt: () => (wo === WURZEL ? '~' : wo.startsWith(WURZEL + '/') ? '~' + wo.slice(WURZEL.length) : wo) + ' $',
    async fuehre(zeile: string, signal?: AbortSignal) {
      await da; await ab.bereit; await hin(); const r = await bash.exec(funk + zeile, { cwd: wo, env: umg, replaceEnv: true, stdin: an.eingaben(), rawScript: true, signal }); umg = r.env ?? umg; const n = umg.PWD || wo; wo = await bash.fs.exists(n) ? n : WURZEL; const zuviel = await zurueck(); if (zuviel.length) r.stderr += `Achtung, zu groß zum Merken, nach dem Neuladen der Seite fehlt: ${zuviel.slice(0, 3).join(', ')}${zuviel.length > 3 ? ` und ${zuviel.length - 3} weitere` : ''}\n`;
      if (!r.stderr.includes('syntax error')) for (const m of zeile.matchAll(/(?:^|[;\n])\s*(?:function\s+)?([\w-]+)\s*\(\)\s*\{[\s\S]*?(?:;|\n)\s*\}/g)) funk += m[0].replace(/^[;\n\s]+/, '') + '\n';
      return { aus: r.stdout, fehler: r.stderr, leere: /\x1b\[2J/.test(r.stdout) };
    },
    async ergaenze(vor: string): Promise<string[]> { await da; await ab.bereit; await hin(); const w = vor.match(/[^\s;|&<>]*$/)![0], erst = /(^|[;|&]\s*)$/.test(vor.slice(0, vor.length - w.length)); if (erst && !w.includes('/')) return [...B.getCommandNames(), 'cd', 'python3', 'git', 'hilfe', 'oeffne', ...Object.keys(imNetz), ...Object.keys(extra).filter(n => !/^(vi|vim|pico)$/.test(n))].filter(n => n.startsWith(w)).sort().map(n => n + ' ').filter((n, i, a) => a.indexOf(n) === i); const i = w.lastIndexOf('/') + 1, d = bash.fs.resolvePath(wo, w.slice(0, i) || '.'); try { return (await bash.fs.readdirWithFileTypes!(d)).filter(e => e.name.startsWith(w.slice(i))).map(e => w.slice(0, i) + e.name + (e.isDirectory ? '/' : ' ')).sort(); } catch { return []; } },
  };
}
const gemeinsam = (a: string[]) => a.reduce((x, y) => { let i = 0; while (i < x.length && x[i] === y[i]) i++; return x.slice(0, i); });
/** Fenster „Terminal“: eine Zeile Eingabe, darüber der Verlauf. */
export function terminal(ab: Ablage, an: Omit<Anschluss, 'python'> & { python: (code: string, args: string[], stdin: string, ordner: string, live: HTMLElement) => Promise<PyErgebnis> }): HTMLElement {
  const verlauf = h('div', { class: 'tverlauf', role: 'log' }), zeichen = h('label', { for: 'tzeile' }, '~ $'), feld = h('input', { id: 'tzeile', type: 'text', autocomplete: 'off', autocapitalize: 'off', spellcheck: false, 'aria-label': 'Befehl' }) as HTMLInputElement, ein = h('div', { class: 'tzeile' }, zeichen, feld), halt = h('button', { type: 'button', class: 'klein', hidden: true, onclick: () => ab1?.abort() }, '■ Abbrechen');
  let sh: ReturnType<typeof neueShell> | null = null, ab1: AbortController | null = null, angefangen = '', alt = speicher.lies<string[]>('nb:befehle', []), stelle = alt.length;
  const schreib = (t: string, k = '') => { t = t.replace(FARBE, ''); if (t) verlauf.append(h('pre', { class: k }, t.length > 50000 ? t.slice(0, 50000) + '\n… gekürzt' : t)); unten(); }, unten = () => { while (verlauf.childElementCount > 400) verlauf.firstElementChild!.remove(); el.scrollTop = el.scrollHeight; };
  const bild = (e: PyErgebnis) => { if (e.svg) verlauf.append(h('img', { alt: 'Turtle-Zeichnung', src: 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(e.svg) })); (e.bild ?? '').split('|').filter(Boolean).forEach(b => verlauf.append(h('img', { alt: 'Diagramm', src: 'data:image/png;base64,' + b }))); };
  const shell = async () => sh ??= neueShell(await import('just-bash/browser'), ab, { ...an, python: async (c, a, s, o) => { const live = h('div', { class: 'tlive' }); verlauf.append(live); const sieh = new MutationObserver(unten); sieh.observe(live, { childList: true, subtree: true }); try { return await an.python(c, a, s, o, live); } finally { sieh.disconnect(); live.remove(); } } }, bild, async o => { halt.hidden = true; try { await nanoFenster(kasten, el)(o); } finally { halt.hidden = !ab1; } });
  async function los() {
    const z = feld.value; feld.value = ''; schreib(`${zeichen.textContent} ${z}`, 'tein'); const ganz = angefangen ? angefangen + '\n' + z : z; if (!ganz.trim()) return; if (z.trim() && alt.at(-1) !== z) { alt = [...alt, z].slice(-100); speicher.setze('nb:befehle', alt); } stelle = alt.length; if (unfertig(ganz, '')) { angefangen = ganz; zeichen.textContent = '>'; return; }
    feld.readOnly = true; ein.classList.add('wartet'); halt.hidden = false; ab1 = new AbortController();
    try { const s = await shell(), r = await s.fuehre(ganz.replace(/\\\n/g, ''), ab1.signal); if (unfertig('', r.fehler)) { angefangen = ganz; zeichen.textContent = '>'; return; } angefangen = ''; if (r.leere) verlauf.replaceChildren(); schreib(r.aus); schreib(deutsch(r.fehler), 'tfehler'); zeichen.textContent = s.prompt(); if (/(^|\W)git\s/.test(ganz) && r.fehler && await brauchtHilfe()) { kasten.querySelector('.bruecke')?.remove(); kasten.append(brueckeFeld(() => { if (!feld.readOnly && !feld.value) { feld.value = z; void los(); } })); } } catch (e) { angefangen = ''; zeichen.textContent = sh?.prompt() ?? '~ $'; schreib(ab1.signal.aborted ? 'Abgebrochen.' : String(e), 'tfehler'); } finally { feld.readOnly = false; ein.classList.remove('wartet'); halt.hidden = true; ab1 = null; unten(); if (kasten.isConnected && (document.activeElement === document.body || kasten.contains(document.activeElement))) feld.focus({ preventScroll: true }); }
  }
  async function tab() { const vor = feld.value.slice(0, feld.selectionStart ?? undefined), t = await (await shell()).ergaenze(vor), w = vor.match(/[^\s;|&<>]*$/)![0]; if (!t.length) return; const g = gemeinsam(t); if (g.length > w.length) { const nach = feld.value.slice(vor.length); feld.value = vor.slice(0, vor.length - w.length) + g + nach; feld.selectionStart = feld.selectionEnd = vor.length - w.length + g.length; } else if (t.length > 1) schreib(t.slice(0, 80).join('  '), 'tleise'); }
  feld.addEventListener('keydown', e => {
    if (feld.readOnly) { if (e.ctrlKey && e.key === 'c') ab1?.abort(); return; }
    if (e.key === 'Enter') { e.preventDefault(); void los(); } else if (e.key === 'ArrowUp' || e.key === 'ArrowDown') { e.preventDefault(); stelle = Math.max(0, Math.min(alt.length, stelle + (e.key === 'ArrowUp' ? -1 : 1))); feld.value = alt[stelle] ?? ''; } else if (e.key === 'Tab' && !e.shiftKey && feld.value.trim()) { e.preventDefault(); void tab(); }
    else if (e.ctrlKey && e.key === 'l') { e.preventDefault(); verlauf.replaceChildren(); } else if (e.ctrlKey && e.key === 'c' && feld.selectionStart === feld.selectionEnd) { schreib(`${zeichen.textContent} ${feld.value}^C`, 'tein'); feld.value = ''; angefangen = ''; zeichen.textContent = sh?.prompt() ?? '~ $'; }
  });
  const el = h('div', { class: 'tfenster', onclick: () => { if (!getSelection()?.toString()) feld.focus({ preventScroll: true }); } }, verlauf, ein) as HTMLElement; schreib('Tippe hilfe für die wichtigsten Befehle.', 'tleise');
  const kasten = h('section', { class: 'terminal', hidden: true, 'aria-label': 'Terminal' }, h('div', { class: 'leiste' }, h('b', {}, 'Terminal (Bash)'), h('span', { class: 'luft' }), halt), el) as HTMLElement; return kasten;
}
