/** Labore Deutsch: Satz-Zug, Kommas, Wort-Baukasten, Zeitformen, Versmaß, vier Fälle. */
import { h } from '../dom'; import { s } from '../mathe/koord'; import { mdEl } from '../md'; import { auftrag, eins, kasten, type Opt, reihe, wahl, zufall } from './teile'; import { ruhig, schalter, Szene } from './szene'; import { gross, satzzug, type Wagen } from './satzzug';
type L = Record<string, (o: Opt) => HTMLElement>;
const info = () => h('div', { class: 'meldung info', role: 'status' }), sag = (e: HTMLElement, t: string) => e.replaceChildren(mdEl(t, true));

// ——— Satz-Zug ———
/** Reihenfolge der Teile: 0 Subjekt, 1 finites Verb, danach die übrigen */
export const SAETZE: { w: Wagen[]; vorn: number[] }[] = [
  { w: [{ t: 'Mia', art: 'Subjekt' }, { t: 'schenkt', art: 'Prädikat', verb: true }, { t: 'ihrem Bruder', art: 'Dativobjekt' }, { t: 'am Samstag', art: 'Zeit' }, { t: 'ein Buch', art: 'Akkusativobjekt' }], vorn: [3, 2] },
  { w: [{ t: 'der Hund', art: 'Subjekt' }, { t: 'vergräbt', art: 'Prädikat', verb: true }, { t: 'jeden Abend', art: 'Zeit' }, { t: 'im Garten', art: 'Ort' }, { t: 'einen Knochen', art: 'Akkusativobjekt' }], vorn: [2, 3] },
  { w: [{ t: 'Oma', art: 'Subjekt' }, { t: 'erzählt', art: 'Prädikat', verb: true }, { t: 'den Kindern', art: 'Dativobjekt' }, { t: 'nach dem Essen', art: 'Zeit' }, { t: 'eine Geschichte', art: 'Akkusativobjekt' }], vorn: [3, 2] },
  { w: [{ t: 'Tarek', art: 'Subjekt' }, { t: 'repariert', art: 'Prädikat', verb: true }, { t: 'heute', art: 'Zeit' }, { t: 'mit viel Geduld', art: 'Art und Weise' }, { t: 'sein Fahrrad', art: 'Akkusativobjekt' }], vorn: [2, 3] },
];
export type Satzform = 'aussage' | 'frage' | 'neben' | 'keine' | 'offen';
/** Welche Satzform ergibt die Reihenfolge? weil: Der Satz beginnt mit „weil“. */
export const satzform = (f: number[], n: number, weil: boolean): Satzform => { if (f.length < n) return 'offen'; const v = f.indexOf(1); return weil ? (v === n - 1 ? 'neben' : 'keine') : v === 1 ? 'aussage' : v === 0 ? 'frage' : 'keine'; };
/** Steht das Subjekt da, wo man es erwartet? Sonst klingt der Satz meist sperrig. */
export const subjektGut = (f: number[], weil: boolean) => { const p = f.indexOf(0), v = f.indexOf(1); return weil ? p === 0 : Math.abs(p - v) === 1; };

// ——— Kommas ———
/** Teile mit | getrennt, dort steht ein Komma. H Hauptsatz, N Nebensatz, I Infinitivgruppe, B Beisatz, A Anrede, L Glied einer Aufzählung */
export const KOMMA: { t: string; a: string; regel: string }[] = [
  { t: 'Wir bleiben zu Hause|weil es in Strömen regnet', a: 'HN', regel: 'Vor **weil** beginnt ein Nebensatz. Das Verb „regnet“ steht am Ende.' },
  { t: 'Als der Bus endlich kam|waren alle durchgefroren', a: 'NH', regel: 'Der Nebensatz steht vorn. Er endet mit „kam“, danach folgt das Komma.' },
  { t: 'Das Buch|das du mir geliehen hast|ist spannend', a: 'HNH', regel: 'Der Relativsatz ist eingeschoben. Er braucht vorn und hinten ein Komma.' },
  { t: 'Leon packt Brot|Käse|Äpfel und eine Decke ein', a: 'HLL', regel: 'In einer Aufzählung steht zwischen den Gliedern ein Komma, vor **und** nicht.' },
  { t: 'Frau Yilmaz|unsere Trainerin|kennt jeden Trick', a: 'HBH', regel: 'Der Beisatz erklärt das Nomen davor. Kommas schließen ihn ein.' },
  { t: 'Samira|kommst du heute mit', a: 'AH', regel: 'Nach der Anrede steht ein Komma.' },
  { t: 'Ich hoffe|dass du bald gesund wirst', a: 'HN', regel: 'Vor **dass** beginnt ein Nebensatz.' },
  { t: 'Der Film war lang|aber er war nie langweilig', a: 'HH', regel: 'Vor **aber** steht immer ein Komma.' },
  { t: 'Sie ging in die Bibliothek|um in Ruhe zu lesen', a: 'HI', regel: 'Eine Infinitivgruppe mit **um … zu** trennt man mit Komma ab.' },
  { t: 'Ich weiß nicht|ob der Laden noch offen hat', a: 'HN', regel: 'Vor **ob** beginnt ein Nebensatz, hier eine indirekte Frage.' },
  { t: 'Am nächsten Morgen lag überall frischer Schnee', a: 'H', regel: 'Hier steht kein Komma. „Am nächsten Morgen“ ist nur ein Satzglied, kein Nebensatz.' },
  { t: 'Wegen des starken Windes fällt das Fest leider aus', a: 'H', regel: 'Hier steht kein Komma. „Wegen des starken Windes“ hat kein Verb und ist kein Nebensatz.' },
];
const TEILNAME: Record<string, string> = { H: 'Hauptsatz', N: 'Nebensatz', I: 'Infinitivgruppe', B: 'Beisatz', A: 'Anrede', L: 'Aufzählung' };
/** Nummern der Wörter, nach denen ein Komma steht */
export const kommaStellen = (t: string) => { const o: number[] = []; let n = 0; const z = t.split('|'); z.slice(0, -1).forEach(x => { n += x.split(' ').length; o.push(n - 1); }); return o; };

// ——— Wort-Baukasten ———
export const VORN = ['–', 'un', 'be', 'ver', 'miss', 'er'], STAMM = ['freund', 'trau', 'acht', 'les', 'dank', 'brauch'], HINTEN = ['–', 'en', 'ung', 'lich', 'sam', 'bar'], ENDE = ['–', 'keit'];
/** Alle Wörter, die das Labor kennt: Bausteine -> Wortart */
export const WOERTER = new Map<string, 'Nomen' | 'Verb' | 'Adjektiv'>();
for (const [a, l] of [['Nomen', '-freund - freund-lich-keit un-freund-lich-keit -trau-ung -acht-ung be-acht-ung ver-acht-ung miss-acht-ung -acht-sam-keit un-acht-sam-keit -les-ung ver-les-ung -les-bar-keit un-les-bar-keit -dank un-dank -dank-bar-keit un-dank-bar-keit -brauch ver-brauch miss-brauch -brauch-bar-keit un-brauch-bar-keit'], ['Verb', '-trau-en ver-trau-en miss-trau-en be-trau-en -acht-en be-acht-en ver-acht-en miss-acht-en er-acht-en -les-en ver-les-en -dank-en be-dank-en ver-dank-en -brauch-en ver-brauch-en miss-brauch-en'], ['Adjektiv', '-freund-lich un-freund-lich -acht-sam un-acht-sam -les-bar un-les-bar -dank-bar un-dank-bar -brauch-bar un-brauch-bar']] as const) for (const w of l.replace('- freund', '-freund').split(' ')) WOERTER.set(w, a);
export const baue = (t: string[]) => { const x = t.map(y => y === '–' ? '' : y), k = [x[0], ...x.slice(1).filter(Boolean)].join('-'), art = WOERTER.get(k), w = x.join(''); return { art, wort: art === 'Nomen' ? gross(w) : w }; };

// ——— Zeitformen ———
export const VERBEN: { wer: string; was: string; praes: string; praet: string; p2: string; inf: string }[] = [
  { wer: 'Ada', was: 'einen Brief', praes: 'schreibt', praet: 'schrieb', p2: 'geschrieben', inf: 'schreiben' }, { wer: 'Emil', was: 'eine Suppe', praes: 'kocht', praet: 'kochte', p2: 'gekocht', inf: 'kochen' },
  { wer: 'Nuri', was: 'einen Roman', praes: 'liest', praet: 'las', p2: 'gelesen', inf: 'lesen' }, { wer: 'Lena', was: 'ein Lied', praes: 'singt', praet: 'sang', p2: 'gesungen', inf: 'singen' }];
/** Zeitform und Satz zur Stelle auf dem Zeitstrahl. −3 und −2 liegen vor dem Klingeln, −1 danach, 0 ist jetzt, 1 und 2 die Zukunft. */
export const zeitform = (z: number, v: (typeof VERBEN)[number], erzaehlt: boolean): { form: string; satz: string } =>
  z <= -2 ? { form: 'Plusquamperfekt', satz: `Bevor es klingelte, hatte ${v.wer} ${v.was} ${v.p2}.` } : z < 0 ? erzaehlt ? { form: 'Präteritum', satz: `Danach ${v.praet} ${v.wer} ${v.was}.` } : { form: 'Perfekt', satz: `Danach hat ${v.wer} ${v.was} ${v.p2}.` }
    : z === 0 ? { form: 'Präsens', satz: `Gerade ${v.praes} ${v.wer} ${v.was}.` } : { form: 'Futur I', satz: `${z === 1 ? 'Morgen' : 'In zwei Tagen'} wird ${v.wer} ${v.was} ${v.inf}.` };

// ——— Versmaß ———
export const VERSE: { s: string; m: string; von: string }[] = [
  { s: 'Es schlug mein Herz, ge·schwind zu Pfer·de!', m: 'xXxXxXxXx', von: 'Johann Wolfgang von Goethe (1749–1832): Willkommen und Abschied' }, { s: 'Der Mond ist auf·ge·gan·gen', m: 'xXxXxXx', von: 'Matthias Claudius (1740–1815): Abendlied' },
  { s: 'Freu·de, schö·ner Göt·ter·fun·ken', m: 'XxXxXxXx', von: 'Friedrich Schiller (1759–1805): An die Freude' }, { s: 'Hat der al·te He·xen·meis·ter', m: 'XxXxXxXx', von: 'Johann Wolfgang von Goethe (1749–1832): Der Zauberlehrling' },
  { s: 'Pfings·ten, das lieb·li·che Fest, war ge·kom·men', m: 'XxxXxxXxxXx', von: 'Johann Wolfgang von Goethe (1749–1832): Reineke Fuchs' }, { s: 'Und es wal·let und sie·det und brau·set und zischt', m: 'xxXxxXxxXxxX', von: 'Friedrich Schiller (1759–1805): Der Taucher' }];
/** Versmaß aus dem Muster (X betont, x unbetont) */
export const versmass = (m: string) => /^(xX)+x?$/.test(m) ? 'Jambus' : /^(Xx)+X?$/.test(m) ? 'Trochäus' : /^(Xxx)+Xx?$/.test(m) ? 'Daktylus' : /^(xxX)+x?$/.test(m) ? 'Anapäst' : null;
const FUSS: Record<string, string> = { Jambus: 'unbetont – betont', Trochäus: 'betont – unbetont', Daktylus: 'betont – unbetont – unbetont', Anapäst: 'unbetont – unbetont – betont' };
let ctx: AudioContext | null = null; const klopf = (t: number, laut: boolean) => { const c = ctx!, o = c.createOscillator(), g = c.createGain(); o.frequency.setValueAtTime(laut ? 620 : 380, t); o.frequency.exponentialRampToValueAtTime(laut ? 240 : 200, t + .06); g.gain.setValueAtTime(laut ? .6 : .16, t); g.gain.exponentialRampToValueAtTime(.001, t + .11); o.connect(g).connect(c.destination); o.start(t); o.stop(t + .12); };

// ——— Vier Fälle ———
export const FAELLE = ['Nominativ', 'Genitiv', 'Dativ', 'Akkusativ']; const FRAGE = ['Wer oder was?', 'Wessen?', 'Wem?', 'Wen oder was?'];
export const FORMEN: Record<string, Record<string, string[]>> = {
  Hund: { 'der …': ['der Hund', 'des Hundes', 'dem Hund', 'den Hund'], 'ein …': ['ein Hund', 'eines Hundes', 'einem Hund', 'einen Hund'], 'mein kleiner …': ['mein kleiner Hund', 'meines kleinen Hundes', 'meinem kleinen Hund', 'meinen kleinen Hund'] },
  Katze: { 'der …': ['die Katze', 'der Katze', 'der Katze', 'die Katze'], 'ein …': ['eine Katze', 'einer Katze', 'einer Katze', 'eine Katze'], 'mein kleiner …': ['meine kleine Katze', 'meiner kleinen Katze', 'meiner kleinen Katze', 'meine kleine Katze'] },
  Pferd: { 'der …': ['das Pferd', 'des Pferdes', 'dem Pferd', 'das Pferd'], 'ein …': ['ein Pferd', 'eines Pferdes', 'einem Pferd', 'ein Pferd'], 'mein kleiner …': ['mein kleines Pferd', 'meines kleinen Pferdes', 'meinem kleinen Pferd', 'mein kleines Pferd'] },
};
const FALLSATZ = ['Dort schläft …', 'Das ist das Futter …', 'Ich helfe …', 'Alle mögen …'];
export const FALLRATEN: [string, string, number][] = [['Der Ball gehört **dem Hund**.', 'Wem gehört der Ball?', 2], ['Mia bürstet **den Hund**.', 'Wen bürstet Mia?', 3], ['Das Fell **des Hundes** glänzt.', 'Wessen Fell glänzt?', 1], ['Morgen bekommt **die Katze** Besuch.', 'Wer bekommt Besuch?', 0], ['Leise folgen wir **der Katze**.', 'Wem folgen wir?', 2], ['Die Pfoten **der Katze** sind weiß.', 'Wessen Pfoten sind weiß?', 1], ['**Den Hund** mag Tim besonders.', 'Wen mag Tim besonders?', 3], ['Im Stall steht **das Pferd**.', 'Wer oder was steht im Stall?', 0], ['Oma füttert **das Pferd**.', 'Wen oder was füttert Oma?', 3], ['Die Kinder vertrauen **dem Pferd**.', 'Wem vertrauen die Kinder?', 2]];

export const DEUTSCH: L = {
  satzzug(o) {
    let k = 0; const m = info(), W = () => SAETZE[k].w, art = schalter('Satzglieder zeigen', true, () => Z.male()), weil = schalter('„weil“ ankoppeln', false, () => Z.male()), form = () => satzform(Z.folge(), W().length, weil.an());
    const Z = satzzug({ sprache: 'de', leer: 'Tippe unten einen Wagen an.', artAn: () => art.an(), vorn: () => weil.an() ? '… , weil' : '', ende: () => ({ aussage: '.', frage: '?', neben: '.', keine: '', offen: '…' })[form()], male: () => {
      const f = Z.folge(), a = form(), satz = Z.satz(), g = subjektGut(f, weil.an()) ? '' : ' Das ist möglich, klingt aber ungewöhnlich: Meist steht das Subjekt direkt ' + (weil.an() ? 'nach „weil“.' : 'neben dem Prädikat.');
      sag(m, a === 'offen' ? 'Koppel alle Wagen an.' : a === 'aussage' ? `**Aussagesatz:** ${gross(satz)}. Das Prädikat steht an **zweiter** Stelle.${g}` : a === 'frage' ? `**Entscheidungsfrage:** ${gross(satz)}? Das Prädikat steht **vorn**.${g}` : a === 'neben' ? `**Nebensatz:** … , weil ${satz}. Das Prädikat steht am **Ende**.${g}` : weil.an() ? 'Nach „weil“ gehört das Prädikat ans Ende.' : 'So entsteht kein Satz. Das Prädikat steht an erster oder zweiter Stelle. Ganz hinten steht es nur im Nebensatz.'); } });
    const neu = (n: number) => { k = n; weil.setze(false); Z.setze(W(), [0, 1, 2, 3, 4]); }; neu(0);
    return kasten(h('p', {}, 'Tippe einen Wagen an und verschiebe ihn. Der dunkle Wagen ist das Prädikat.'), Z.el, m, reihe(weil.el, art.el, h('button', { type: 'button', onclick: () => neu((k + 1) % SAETZE.length) }, 'Anderer Satz')), auftrag(o, () => { neu(zufall(0, SAETZE.length - 1)); const w = W(), v = eins(SAETZE[k].vorn), da = k, falsch = 'Du hast den Satz gewechselt. Nimm „Neue Aufgabe“.'; return eins([
      { text: `Stelle um: Der Aussagesatz beginnt mit **${gross(w[v].t)}**.`, ok: () => da !== k ? falsch : form() !== 'aussage' ? 'Im Aussagesatz steht das Prädikat an zweiter Stelle. Ein ganzes Satzglied zählt als eine Stelle.' : Z.folge()[0] !== v ? `Ganz vorn soll „${w[v].t}“ stehen.` : subjektGut(Z.folge(), false) || 'Fast. Rücke das Subjekt direkt hinter das Prädikat.' },
      { text: 'Baue eine **Frage**, auf die man mit Ja oder Nein antwortet.', ok: () => da !== k ? falsch : form() !== 'frage' ? 'In dieser Frage steht das Prädikat ganz vorn.' : subjektGut(Z.folge(), false) || 'Fast. Rücke das Subjekt direkt hinter das Prädikat.' },
      { text: 'Baue einen **Nebensatz** mit „weil“.', ok: () => da !== k ? falsch : !weil.an() ? 'Koppel zuerst „weil“ an.' : form() !== 'neben' ? 'Im Nebensatz steht das Prädikat am Ende.' : subjektGut(Z.folge(), true) || 'Fast. Das Subjekt steht am besten direkt nach „weil“.' }]); }));
  },
  kommas(o) {
    let k = 0, an = new Set<number>(), offen = false; const feld = h('div', { class: 'kommasatz' }), m = info(), W = () => KOMMA[k].t.split('|').join(' ').split(' ');
    const richtig = () => { const s = kommaStellen(KOMMA[k].t); return s.length === an.size && s.every(i => an.has(i)); }, male = () => {
      const w = W(), st = kommaStellen(KOMMA[k].t), grenz = [-1, ...st, w.length - 1]; let el: Node[];
      const wort = (i: number) => [h('span', {}, w[i]), i < w.length - 1 ? h('button', { type: 'button', class: 'luecke' + (an.has(i) ? ' an' : ''), 'aria-pressed': String(an.has(i)), 'aria-label': `Komma nach „${w[i]}“`, onclick: () => { if (!an.delete(i)) an.add(i); male(); (feld.querySelectorAll('.luecke')[i] as HTMLElement | undefined)?.focus(); } }, an.has(i) ? ',' : '') : h('b', {}, /^(Samira)/.test(KOMMA[k].t) ? '?' : '.')];
      if (offen) el = grenz.slice(1).map((e, j) => { const a = KOMMA[k].a[j]; return h('span', { class: 'satzteil ' + (a === 'H' ? 'hs' : 'neben') }, h('span', { class: 'woerter' }, ...Array.from({ length: e - grenz[j] }, (_, i) => wort(grenz[j] + 1 + i)).flat()), h('small', {}, TEILNAME[a])); }); else el = w.map((_, i) => wort(i)).flat();
      feld.replaceChildren(...el); sag(m, offen ? KOMMA[k].regel : 'Lies den Satz halblaut. Suche dann die Verben: Zu jedem Verb gehört ein eigener Satz.');
    };
    const neu = (n: number) => { k = n; an = new Set(); offen = false; male(); }; neu(0);
    return kasten(h('p', {}, 'Tippe in die Lücke zwischen zwei Wörtern, um ein Komma zu setzen oder zu löschen.'), feld, m, reihe(h('button', { type: 'button', onclick: () => { offen = !offen; male(); } }, 'Satzbau zeigen oder verstecken'), h('button', { type: 'button', onclick: () => neu((k + 1) % KOMMA.length) }, 'Anderer Satz')), auftrag(o, () => { let n = zufall(0, KOMMA.length - 1); if (n === k) n = (n + 1) % KOMMA.length; neu(n); return { text: 'Setze alle Kommas. Vorsicht: Manche Sätze brauchen gar keins.', ok: () => { if (richtig()) { offen = true; male(); return true; } const s = kommaStellen(KOMMA[k].t), zuviel = [...an].find(i => !s.includes(i)); return zuviel !== undefined ? `Nach „${W()[zuviel]}“ gehört kein Komma hin.` : 'Es fehlt noch mindestens ein Komma. Wo beginnt oder endet ein Teilsatz, ein Einschub oder ein Glied der Aufzählung?'; } }; }));
  },
  wortbau(o) {
    const T = [VORN, STAMM, HINTEN, ENDE], N = ['Vorsilbe', 'Wortstamm', 'Endung', 'Endung 2'], w = [0, 0, 3, 0], m = info(), fund = new Set<string>(), sammel = h('p', { class: 'klein' }), S = new Szene(640, 170, 'Wort aus Bausteinen', 'labor');
    const jetzt = () => baue(w.map((i, j) => T[j][i])), F = ['blau', 'geraet', 'gruen', 'gruen'];
    const rad = N.map((n, j) => { const z = h('output', {}), d = (r: number) => { w[j] = (w[j] + r + T[j].length) % T[j].length; male(); }; return { z, el: h('div', { class: 'rad', role: 'group', 'aria-label': n }, h('small', {}, n), h('button', { type: 'button', 'aria-label': n + ' zurück', onclick: () => d(-1) }, '▲'), z, h('button', { type: 'button', 'aria-label': n + ' weiter', onclick: () => d(1) }, '▼')) }; });
    const male = () => {
      const t = w.map((i, j) => T[j][i]), r = jetzt(); rad.forEach((x, j) => { x.z.textContent = t[j]; }); const da = t.map((x, j) => ({ x, j })).filter(x => x.x !== '–'), br = da.map(x => x.x.length * 17 + 34), ges = br.reduce((a, b) => a + b, 0) - 2; let x = 320 - ges / 2; const g: Element[] = [S.bodenschatten(320, 132, ges * .55)];
      da.forEach(({ x: text, j }, i) => { const b = br[i], n = i < da.length - 1, a = i > 0; g.push(s('path', { d: `M${x} 60h${b}${n ? 'v22a11 11 0 0 1 0 26' : 'v48'}V128h${-b}${a ? 'v-20a11 11 0 0 0 0 -26' : ''}Z`, fill: S.f(F[j]), stroke: '#0a1b2c', 'stroke-opacity': .5, 'stroke-width': 1.5 }), s('text', { x: x + b / 2 + (a ? 5 : 0), y: 103, 'text-anchor': 'middle', style: 'fill:#fff;font-weight:700;font-size:26px' }, text), S.text(x + b / 2, 48, ['Vorsilbe', 'Stamm', 'Endung', 'Endung'][j])); x += b; });
      S.male(...g); if (r.art) fund.add(r.wort); sag(m, r.art ? `**${r.wort}** ist ein **${r.art}**.${r.art === 'Nomen' ? ' Nomen schreibt man groß.' : ''}` : `„${t.filter(x => x !== '–').join('')}“ steht nicht im Wörterbuch dieses Labors.`); sammel.textContent = `Gefunden: ${fund.size} von ${WOERTER.size} Wörtern. ${[...fund].join(', ')}`;
    }; male(); const pass = (g: (r: { art?: string; wort: string }, t: string[]) => boolean, tipp: string) => () => { const r = jetzt(); return !r.art ? 'Dieses Wort steht nicht im Wörterbuch dieses Labors.' : g(r, w.map((i, j) => T[j][i])) || tipp; };
    return kasten(h('p', {}, 'Drehe an den Rädern und baue Wörter. „–“ heißt: Hier steht kein Baustein.'), S.el, h('div', { class: 'raeder' }, ...rad.map(r => r.el)), m, sammel, auftrag(o, () => { w[0] = 0; w[1] = zufall(0, STAMM.length - 1); w[2] = 0; w[3] = 0; male(); return eins([
      { text: 'Baue ein **Adjektiv**, das mit der Vorsilbe **un-** das Gegenteil ausdrückt.', ok: pass((r, t) => r.art === 'Adjektiv' && t[0] === 'un', 'Du brauchst vorn „un“ und hinten eine Endung für Adjektive, zum Beispiel „-lich“ oder „-bar“.') },
      { text: 'Baue ein **Nomen** mit der Endung **-ung**.', ok: pass((_, t) => t[2] === 'ung', 'Das Wort soll auf „-ung“ enden.') },
      { text: 'Baue ein **Nomen** aus **vier Bausteinen**.', ok: pass((_, t) => !t.includes('–'), 'An jeder Stelle muss ein Baustein stehen.') },
      { text: 'Baue ein **Verb** mit der Vorsilbe **miss-**.', ok: pass((r, t) => r.art === 'Verb' && t[0] === 'miss', 'Verben enden hier auf „-en“.') },
      { text: 'Mache aus dem Stamm **les** ein Wort für „nicht zu entziffern“.', ok: pass(r => r.wort === 'unlesbar', 'Gesucht ist ein Adjektiv mit „un-“ und „-bar“.') }]); }));
  },
  zeitformen(o) {
    let z = 0, geheim = false; const X = (v: number) => 320 + v * 100, S = new Szene(640, 230, 'Zeitstrahl von der Vergangenheit bis zur Zukunft', 'himmel'), m = info(), spr = schalter('schriftlich erzählt', true, () => male()), v = wahl('Handlung', VERBEN.map(x => `${x.was} ${x.inf}`), () => male()), V = () => VERBEN[v.s.selectedIndex];
    S.fest.append(S.huegel(170, '#a9d58a', 34, 1), s('rect', { x: 0, y: 160, width: 640, height: 70, fill: S.f('gras') }), s('path', { d: 'M20 176H610', stroke: '#17324d', 'stroke-width': 6, 'stroke-linecap': 'round' }), s('path', { d: 'M632 176l-24 -13v26Z', fill: '#17324d' }), ...[-3, -2, -1, 0, 1, 2].map(i => s('path', { d: `M${X(i)} 168v16`, stroke: '#17324d', 'stroke-width': i ? 2.5 : 5 })), S.schild(X(0), 206, 'jetzt'), S.schild(X(-2.5), 206, 'früher'), S.schild(X(1.5), 206, 'später'));
    const glocke = s('g', { transform: `translate(${X(-1.5)} 120)` }); glocke.append(s('path', { d: 'M0 56V26', stroke: '#8a5a2b', 'stroke-width': 4 }), s('path', { d: 'M-17 16Q-11 12 -11 -2A11 12 0 0 1 11 -2Q11 12 17 16Z', fill: S.f('messing'), stroke: '#6b4c0c' }), s('circle', { cx: 0, cy: 20, r: 4.5, fill: '#6b4c0c' }), S.text(0, -24, 'Es klingelte.')); S.fest.append(glocke);
    const male = () => { const e = zeitform(z, V(), spr.an()), x = X(z), g = s('g', { transform: `translate(${x} 128)` }); g.append(S.bodenschatten(0, 44, 22), s('path', { d: 'M-13 44V8a13 13 0 0 1 26 0V44Z', fill: S.f('blau') }), s('circle', { cx: 0, cy: -14, r: 14, fill: '#f2c7a0', stroke: '#8a5a2b' }), s('path', { d: 'M-14 -16a14 14 0 0 1 28 0q-14 -7 -28 0Z', fill: '#4a2c17' }), s('circle', { cx: -5, cy: -12, r: 1.8, fill: '#222' }), s('circle', { cx: 5, cy: -12, r: 1.8, fill: '#222' }), s('path', { d: 'M-5 -6q5 4 10 0', stroke: '#222', fill: 'none', 'stroke-width': 1.6 })); S.male(g); sag(m, geheim ? e.satz : `**${e.form}:** ${e.satz}${z > 0 ? ' Mit einer Zeitangabe reicht oft auch das Präsens.' : z === -1 ? spr.an() ? ' So erzählt man meist in geschriebenen Texten.' : ' So erzählt man meist mündlich.' : z <= -2 ? ' Es war schon vorbei, als es klingelte.' : ''}`); };
    const setz = (n: number) => { z = Math.max(-3, Math.min(2, n)); male(); }; S.griff({ name: 'Person auf dem Zeitstrahl', ort: () => [X(z), 136], art: 'x', r: 34, setze: x => setz(Math.round((x - 320) / 100)), taste: dx => setz(z + dx) }); male();
    return kasten(h('p', {}, 'Ziehe die Person auf dem Zeitstrahl. Der Satz passt sich an.'), S.el, m, reihe(v.el, spr.el), auftrag(o, () => { geheim = false; setz(0); const f = eins(['Plusquamperfekt', 'Präteritum', 'Perfekt', 'Futur I']); return { text: `Stelle einen Satz im **${f}** ein.`, ok: () => { const e = zeitform(z, V(), spr.an()).form; return e === f || ({ Plusquamperfekt: 'Die Handlung muss schon vorbei sein, bevor es klingelt.', Präteritum: 'Es ist nach dem Klingeln passiert, und es wird schriftlich erzählt.', Perfekt: 'Es ist nach dem Klingeln passiert, und jemand erzählt es mündlich.', 'Futur I': 'Die Handlung liegt noch vor uns.' })[f]!; } }; }));
  },
  versmass(o) {
    let k = 0, an: boolean[] = [], uhr: number[] = []; const feld = h('div', { class: 'silben' }), m = info(), q = h('p', { class: 'klein' }), silben = () => VERSE[k].s.split(' ').flatMap(w => { const t = w.split('·'); return t.map((x, i) => ({ t: x, rand: i === t.length - 1 })); }), muster = () => an.map(x => x ? 'X' : 'x').join('');
    const male = () => { feld.replaceChildren(...silben().map((x, i) => h('button', { type: 'button', class: (an[i] ? 'an' : '') + (x.rand ? ' rand' : ''), 'aria-pressed': String(an[i]), 'aria-label': `${x.t}, ${an[i] ? 'betont' : 'unbetont'}`, onclick: () => { an[i] = !an[i]; male(); (feld.children[i] as HTMLElement).focus(); } }, h('i', {}, an[i] ? '–́' : '⌣'), x.t))); const v = versmass(muster()); sag(m, !an.includes(true) ? 'Welche Silben sprichst du lauter?' : v ? `Dieses Muster heißt **${v}** (${FUSS[v]}).` : 'Das Muster ist noch unregelmäßig.'); q.textContent = VERSE[k].von + '. Gemeinfrei.'; };
    const halt = () => { uhr.forEach(clearTimeout); uhr = []; }, spiel = () => { halt(); ctx ??= new AudioContext(); void ctx.resume(); const t = ctx.currentTime + .08; an.forEach((x, i) => { klopf(t + i * .36, x); uhr.push(window.setTimeout(() => { [...feld.children].forEach((e, j) => e.classList.toggle('jetzt', i === j)); }, 80 + i * 360)); }); uhr.push(window.setTimeout(() => [...feld.children].forEach(e => e.classList.remove('jetzt')), 80 + an.length * 360)); };
    const neu = (n: number) => { halt(); k = n; an = silben().map(() => false); male(); }; neu(0);
    return kasten(h('p', {}, 'Sprich den Vers laut. Tippe alle Silben an, die du betonst.'), feld, m, reihe(h('button', { type: 'button', class: 'haupt', onclick: spiel }, '▶ Klopfen'), h('button', { type: 'button', onclick: () => neu((k + 1) % VERSE.length) }, 'Anderer Vers')), q, auftrag(o, () => { let n = zufall(0, VERSE.length - 1); if (n === k) n = (n + 1) % VERSE.length; neu(n); return { text: 'Markiere alle **betonten** Silben dieses Verses.', ok: () => { const x = [...VERSE[k].m].findIndex((c, i) => (c === 'X') !== an[i]); return x < 0 || (an.includes(true) ? `Sprich den Vers noch einmal ganz normal. Achte besonders auf „${silben()[x].t.replace(/[,!]/, '')}“.` : 'Noch ist keine Silbe markiert.'); } }; }));
  },
  faelle(o) {
    let f = 0; const w = wahl('Nomen', Object.keys(FORMEN), () => male()), b = wahl('Begleiter', Object.keys(FORMEN.Hund), () => male()), m = info(), S = new Szene(640, 300, 'Rad mit den vier Fällen', 'labor'), scheibe = s('g', {}); let dreh = 0;
    S.fest.append(S.bodenschatten(190, 288, 110));
    FAELLE.forEach((n, i) => { const a = (i * 90 - 45) * Math.PI / 180, e = a + Math.PI / 2, P = (r: number, t: number) => `${(Math.sin(t) * r).toFixed(1)} ${(-Math.cos(t) * r).toFixed(1)}`; const g = s('g', {}); g.append(s('path', { d: `M0 0L${P(126, a)}A126 126 0 0 1 ${P(126, e)}Z`, fill: S.f(['blau', 'gruen', 'rot', 'geraet'][i]), stroke: '#fff', 'stroke-width': 3 })); const t = s('g', { transform: `rotate(${i * 90}) translate(0 -88)` }); t.append(s('text', { x: 0, y: 0, 'text-anchor': 'middle', style: 'fill:#fff;font-weight:700;font-size:21px' }, n)); g.append(t); scheibe.append(g); }); scheibe.append(s('circle', { r: 20, fill: S.f('metall'), stroke: '#4b5a68' })); scheibe.style.transition = ruhig() ? '' : 'transform .45s';
    S.fest.append(s('g', { transform: 'translate(190 155)' })); S.fest.lastElementChild!.append(scheibe); S.fest.append(s('path', { d: 'M190 38l-13 -24h26Z', fill: '#e08a00', stroke: '#7a4a00' }));
    const form = () => FORMEN[w.s.value][b.s.value][f], male = () => { scheibe.style.transform = `rotate(${dreh * -90}deg)`; const g = s('g', {}); g.append(s('rect', { x: 345, y: 70, width: 280, height: 170, rx: 14, fill: '#fff', stroke: '#9fb3c4', 'stroke-width': 2 }), s('text', { x: 485, y: 104, 'text-anchor': 'middle', class: 'name' }, FRAGE[f]), s('text', { x: 485, y: 150, 'text-anchor': 'middle', style: 'fill:#17324d;font-size:20px' }, FALLSATZ[f].replace(' …', '')), s('text', { x: 485, y: 184, 'text-anchor': 'middle', style: 'fill:#17324d;font-size:22px;font-weight:700' }, form() + '.'), s('text', { x: 485, y: 222, 'text-anchor': 'middle', class: 'name' }, FAELLE[f])); S.male(g); sag(m, `**${FAELLE[f]}** (${FRAGE[f]}): ${FALLSATZ[f].replace('…', `**${form()}**`)}.`); };
    const d = (r: number) => { dreh += r; f = ((dreh % 4) + 4) % 4; male(); }; male();
    return kasten(h('p', {}, 'Drehe das Rad. Der Pfeil zeigt auf den Fall. Vergleiche, was sich am Begleiter und am Nomen ändert.'), S.el, reihe(h('button', { type: 'button', onclick: () => d(-1) }, '↻ zurück'), h('button', { type: 'button', class: 'haupt', onclick: () => d(1) }, '↺ weiter'), w.el, b.el), m, auftrag(o, () => { const [satz, frage, soll] = eins(FALLRATEN); return { text: `In welchem Fall steht das Fettgedruckte? Drehe das Rad dorthin. ${satz}`, ok: () => f === soll || `Frage so: „${frage}“` }; }));
  },
};
