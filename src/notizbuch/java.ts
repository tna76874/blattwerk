/** Zerlegt eine Java-Zelle in Dateien für den Übersetzer. Erlaubt sind ganze Klassen, einzelne Methoden und lose Anweisungen, auch gemischt.
 *  Jede Datei behält die Zeilen der Zelle: Was nicht hineingehört, wird zu Leerzeichen. So stimmen die Zeilennummern in den Meldungen. */
export interface Stueck { art: 'import' | 'typ' | 'glied' | 'anweisung'; name: string; von: number; bis: number }
export interface Programm { typen: Map<string, string>; dateien: Map<string, string>; start: string | null }
const VOR = '(?:(?:public|private|protected|abstract|static|final|sealed|non-sealed|synchronized)\\s+|@\\w+(?:\\([^)]*\\))?\\s*)*';
const TYP = new RegExp(`^${VOR}(?:class|interface|enum|record|@interface)\\s+(\\w+)`), KEINE = /^(new|return|else|if|while|for|switch|do|try|throw|synchronized|catch|finally|assert)\b/;
const METHODE = new RegExp(`^${VOR}(?:<[^>]*>\\s*)?[\\w.]+(?:\\s*<[\\w<>,.?\\s]*>)?(?:\\s*\\[\\s*\\])*\\s+(\\w+)\\s*\\([^()]*\\)\\s*(?:throws\\s+[\\w,.\\s]+)?\\{`), FELD = /^(?:(?:private|public|protected|final)\s+)*static\s+(?!class|interface|enum|record)/;
/** Texte und Kommentare durch gleich lange Leerstellen ersetzen, damit Klammern darin nicht zählen. */
export const ohneText = (q: string) => q.replace(/"""[\s\S]*?"""|"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*'|\/\/[^\n]*|\/\*[\s\S]*?(?:\*\/|$)/g, (m: string) => (/^["']/.test(m) ? m[0] : ' ') + m.slice(1, -1).replace(/[^\n]/g, ' ') + (m.length > 1 ? /^["']/.test(m) ? m[0] : ' ' : ''));
export function zerlege(q: string): Stueck[] {
  const t = ohneText(q), aus: Stueck[] = []; let i = 0;
  while (i < t.length) {
    if (/[\s;]/.test(t[i])) { i++; continue; }
    const r = t.slice(i), wort = KEINE.test(r), typ = wort ? null : r.match(TYP), met = wort || typ ? null : r.match(METHODE), feld = !typ && !met && FELD.test(r), art = /^(import|package)\b/.test(r) ? 'import' : typ ? 'typ' : met || feld ? 'glied' : 'anweisung';
    const block = typ || met || /^(if|else|while|for|do|try|switch|synchronized|catch|finally)\b|^\{/.test(r); let k = 0, j = i; for (; j < t.length; j++) { const c = t[j]; if ('({['.includes(c)) k++; else if (')}]'.includes(c)) { k--; if (c === '}' && k <= 0 && block) { j++; break; } } else if (c === ';' && k <= 0) { j++; break; } }
    aus.push({ art, name: (typ ?? met)?.[1] ?? '', von: i, bis: j }); i = j;
  }
  return aus;
}
const leer = (s: string) => s.replace(/[^\n]/g, ' ');
const nur = (q: string, l: Stueck[], f = (s: string) => s) => { let r = '', i = 0; for (const s of l) { r += leer(q.slice(i, s.von)) + f(q.slice(s.von, s.bis)); i = s.bis; } return r + leer(q.slice(i)); };
/** Steht am Ende ein Ausdruck ohne Strichpunkt, wird sein Wert ausgegeben, wie bei Python. */
const AUSDRUCK = (s: string) => !/[;}]\s*$/.test(s) && !/(^|[^=!<>])=(?!=)/.test(ohneText(s)) && !/^[\w.]+(<.*>)?(\[\])*\s+\w+\s*$/.test(s) && !/\bprint(ln|f)?\s*\(/.test(s) && !KEINE.test(s) || /^new\s/.test(s) && !/;\s*$/.test(s);
export function baue(q: string, bekannt: Map<string, string> = new Map()): Programm {
  q = q.replace(/^[ \t]*package\s+[^;]*;/m, leer).replace(/\bimport\s+java\.util\.(Scanner|InputMismatchException)\s*;/g, leer);
  const l = zerlege(q), im = l.filter(s => s.art === 'import'), typen = new Map(l.filter(s => s.art === 'typ').map(s => [s.name, nur(q, [...im, s].sort((a, b) => a.von - b.von))])), glied = l.filter(s => s.art === 'glied'), tun = l.filter(s => s.art === 'anweisung');
  const dateien = new Map([...bekannt, ...typen]), mitMain = l.find(s => s.art === 'typ' && /\bstatic\s+(final\s+)?void\s+main\s*\(/.test(ohneText(q.slice(s.von, s.bis)))), main = glied.find(s => s.name === 'main');
  let start: string | null = null;
  if (tun.length || glied.length) {
    // Methoden und Anweisungen in zwei Dateien: Beide dürfen in denselben Zeilen stehen.
    const kopf = (x: Stueck[], vor: string, nach: string, f?: (s: string) => string) => { const t = nur(q, [...im, ...x].sort((a, b) => a.von - b.von), s => /^import\b/.test(s) || !f ? s : f(s)), e = im.length ? im[im.length - 1].bis : 0; return 'import java.util.*; ' + t.slice(0, e) + vor + t.slice(e) + nach; };
    dateien.set('ZelleMethoden', kopf(glied, ' abstract class ZelleMethoden {', '\n}', s => { const o = s.replace(/^((?:@\w+\s*|public\s+|protected\s+|final\s+)*)private\s+/, '$1'); return /^[^({]*\bstatic\b/.test(o) ? o : 'static ' + o; }));
    const letzte = tun[tun.length - 1]; dateien.set('Zelle', kopf(tun, ' class Zelle extends ZelleMethoden { static void los() throws Exception {', '\n' + (!tun.length && main ? `main(${/\(\s*\)/.test(q.slice(main.von, main.bis).split('{')[0]) ? '' : 'new String[0]'});` : '') + '}}', s => letzte && s === q.slice(letzte.von, letzte.bis) && AUSDRUCK(s.trim()) ? `System.out.println(${s.trimEnd()});` : s));
    if (tun.length || main) start = 'Zelle.los()';
  } else if (mitMain) start = `${mitMain.name}.main(new String[0])`;
  if ([...dateien.values()].some(d => /\bScanner\b/.test(d))) { dateien.set('Scanner', ''); dateien.set('InputMismatchException', ''); }
  dateien.set('BlattwerkStart', `public class BlattwerkStart { @org.teavm.jso.JSBody(script = "globalThis.blattwerkFertig();") private static native void fertig(); public static void main(String[] a) { ${start ? `try { ${start}; } catch (Throwable t) { System.out.flush(); System.err.println("Exception in thread \\"main\\" " + t); } finally { System.out.flush(); fertig(); }` : ''} } }`);
  return { typen, dateien, start };
}
/** Ein Teil der Meldungen spricht von den Hilfsklassen der Zelle. */
export const meldung = (zeile: number, text: string) => `Zeile ${zeile}: ` + text.replace(/\bclass (ZelleMethoden|Zelle)\b/g, 'dieser Zelle').replace(/\n\s*location: .*$/s, '').replace(/\n\s*symbol:\s*/, ' (').replace(/ \((\w+ .*)$/, ' ($1)');
