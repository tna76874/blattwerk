/** Labore Gemeinschaftskunde: Sitzverteilung, Wahlkreise, Sicherheitsrat, Umverteilung, Zinspolitik. */
import { h } from '../dom'; import { s } from '../mathe/koord'; import { de } from '../mathe/term'; import { Szene, tippteil } from './szene'; import { auftrag, eins, kasten, type Opt, reihe, werte, zug } from './teile';
const fest = (x: number, a: number, b: number) => Math.max(a, Math.min(b, x)), eine = (x: number) => de(Math.round(x * 10) / 10), summe = (l: number[]) => l.reduce((a, b) => a + b, 0);
/** Sitze nach Sainte-Laguë mit Sperrklausel in Prozent */
export const sitze = (stimmen: number[], n: number, huerde = 5) => { const g = summe(stimmen), z = stimmen.map(() => 0), dabei = stimmen.map(x => g > 0 && x > 0 && x / g * 100 >= huerde); if (!dabei.includes(true)) return z; for (let i = 0; i < n; i++) { let b = -1; stimmen.forEach((x, k) => { if (dabei[k] && (b < 0 || x / (2 * z[k] + 1) > stimmen[b] / (2 * z[b] + 1))) b = k; }); z[b]++; } return z; };
/** Wahlkreise: 25 Wohnblocks, 1 = Mehrheit für Partei Kreis (10 Blocks), 0 = Partei Quadrat (15 Blocks) */
export const BLOCKS = Array.from({ length: 25 }, (_, i) => i % 5 < 2 ? 1 : 0);
/** Ergebnis einer Einteilung: Kreise mit falscher Größe oder ohne Zusammenhang und die Zahl der Siege von Partei Kreis */
export const kreise = (e: number[]) => { let schlecht = 0, siege = 0; for (let k = 0; k < 5; k++) { const l = e.map((x, i) => x === k ? i : -1).filter(i => i >= 0), da = new Set(l.slice(0, 1)), st = l.slice(0, 1); while (st.length) { const i = st.pop()!; for (const j of [i - 5, i + 5, i % 5 ? i - 1 : -1, i % 5 < 4 ? i + 1 : -1]) if (l.includes(j) && !da.has(j)) { da.add(j); st.push(j); } } if (l.length !== 5 || da.size !== 5) schlecht++; else if (summe(l.map(i => BLOCKS[i])) > 2) siege++; } return { schlecht, siege }; };
/** Sicherheitsrat: die ersten fünf sind ständige Mitglieder; 0 = Enthaltung, 1 = Ja, −1 = Nein */
export const beschluss = (v: number[]) => { const ja = v.filter(x => x === 1).length, veto = v.slice(0, 5).includes(-1); return { ja, veto, ok: ja >= 9 && !veto }; };
/** fünf Haushalte, Einkommen im Monat in Euro */
export const LOHN = [800, 1600, 2600, 4000, 11000];
/** Netto: Steuersatz in % auf alles über dem Freibetrag, die Einnahmen werden gleich verteilt */
export const netto = (satz: number, frei: number) => { const st = LOHN.map(x => Math.max(0, x - frei) * satz / 100), je = summe(st) / 5; return LOHN.map((x, i) => x - st[i] + je); };
export const gini = (l: number[]) => { const a = [...l].sort((x, y) => x - y), n = a.length; return summe(a.map((x, i) => (2 * (i + 1) - n - 1) * x)) / (n * summe(a)); };
/** Armutsgrenze: 60 % des mittleren Einkommens (Median) */
export const grenze = (l: number[]) => .6 * [...l].sort((x, y) => x - y)[2];
/** ein Halbjahr weiter: i Leitzins, p Inflation, y Auslastung der Wirtschaft (0 = normal), Arbeitslosenquote 5 − y */
export const weiter = (p: number, y: number, i: number): [number, number] => { const y2 = .5 * y - .35 * (i - p - 1); return [p + .35 * y2, y2]; };
const FARBE = ['#1f5fa8', '#e08a00', '#2f8f5b', '#b23a6b', '#6b4fa0', '#7a8590'], NAME = ['A', 'B', 'C', 'D', 'E', 'F'];
const RAT = ['China', 'Frankreich', 'Großbrit.', 'Russland', 'USA', ...Array.from({ length: 10 }, (_, i) => `gewählt ${i + 1}`)];
export const GEMEINSCHAFTSKUNDE: Record<string, (o: Opt) => HTMLElement> = {
  sitzverteilung(o) {
    const z = new Szene(660, 350, 'Links die Stimmen der Parteien, rechts die 100 Sitze im Parlament', '#fbfdff'), st = [310, 240, 170, 130, 110, 40], K = new Set<number>(), x = (i: number) => 38 + i * 46, y = (v: number) => 290 - v * .55, tafel = h('div');
    z.fest.append(s('path', { d: 'M12 290H290', stroke: '#17324d', 'stroke-width': 2 }), z.text(150, 24, 'Stimmen in Tausend'), z.text(480, 24, 'Sitze im Parlament'));
    const platz: [number, number, number][] = []; for (const [r, n] of [[70, 14], [95, 20], [120, 28], [146, 38]]) for (let i = 0; i < n; i++) { const a = Math.PI * i / (n - 1); platz.push([480 - r * Math.cos(a), 235 - r * Math.sin(a), a]); } platz.sort((a, b) => a[2] - b[2]);
    const S = () => sitze(st, 100), mehr = () => summe(S().filter((_, i) => K.has(i))), kipp = (i: number) => { if (K.has(i)) K.delete(i); else K.add(i); male(); };
    const male = () => {
      const q = S(), g = s('g', {}), G = summe(st) || 1; let n = 0;
      st.forEach((v, i) => { const drin = q[i] > 0; g.append(s('rect', { x: x(i) - 16, y: y(v), width: 32, height: 290 - y(v), fill: FARBE[i], opacity: drin ? 1 : .4 }), s('text', { x: x(i), y: y(v) - 31, 'text-anchor': 'middle', style: 'font-size:14px;font-weight:700' }, `${eine(v / G * 100)} %`)); });
      const L = st.map((v, i) => tippteil(`Partei ${NAME[i]} ${K.has(i) ? 'aus der Koalition nehmen' : 'in die Koalition holen'}`, () => kipp(i), s('rect', { x: x(i) - 19, y: 297, width: 38, height: 34, rx: 8, fill: K.has(i) ? FARBE[i] : '#fff', stroke: FARBE[i], 'stroke-width': 3 }), s('text', { x: x(i), y: 320, 'text-anchor': 'middle', style: `font-size:18px;font-weight:700;fill:${K.has(i) ? '#fff' : '#17324d'}` }, NAME[i])));
      q.forEach((k, i) => { for (let j = 0; j < k; j++, n++) { const [a, b] = platz[n]; g.append(s('circle', { cx: a, cy: b, r: 8.6, fill: FARBE[i], stroke: K.has(i) ? '#111' : 'none', 'stroke-width': 2.6 })); if (j === Math.floor(k / 2)) g.append(s('text', { x: a, y: b + 5, 'text-anchor': 'middle', style: 'font-size:13px;font-weight:700;fill:#fff' }, NAME[i])); } });
      z.male(g, ...L, s('text', { x: 480, y: 228, 'text-anchor': 'middle', style: 'font-size:30px;font-weight:700' }, String(mehr())), s('text', { x: 480, y: 262, 'text-anchor': 'middle', style: 'font-size:15px' }, mehr() > 50 ? 'Sitze: Mehrheit' : 'Sitze: keine Mehrheit'));
      tafel.replaceChildren(werte(...NAME.map((a, i) => [`Partei ${a}`, q[i] ? `${q[i]} Sitze` : 'unter 5 %'] as [string, string])));
    };
    st.forEach((_, i) => z.griff({ name: `Stimmen für Partei ${NAME[i]}`, ort: () => [x(i), y(st[i])], setze: (_a, b) => { st[i] = Math.round(fest((290 - b) / .55, 0, 440) / 10) * 10; male(); }, taste: (_a, d) => { st[i] = fest(st[i] + d * 10, 0, 440); male(); }, r: 11, art: 'y' })); male();
    const G = () => summe(st), klein = () => [...K].every(i => mehr() - S()[i] <= 50), weg = () => summe(st.filter((v, i) => v > 0 && !S()[i])) / (G() || 1) * 100;
    return kasten(h('p', {}, 'Ziehe die Balken und tippe auf die Buchstaben, um eine Koalition zu bilden. Wer weniger als 5 % der Stimmen hat, bekommt keinen Sitz.'), z.el, tafel, auftrag(o, () => eins([
      { text: 'Bilde eine Koalition mit **Mehrheit**, in der keine Partei überflüssig ist.', ok: () => mehr() <= 50 ? 'Es braucht mindestens 51 Sitze.' : klein() || 'Eine Partei könnte gehen und es würde immer noch reichen.' },
      { text: 'Gib einer Partei **weniger als 50 % der Stimmen**, aber **mehr als die Hälfte der Sitze**.', ok: () => st.some((v, i) => v / (G() || 1) < .5 && S()[i] > 50) || 'Lass mehrere kleine Parteien an der Hürde scheitern.' },
      { text: 'Bilde eine Mehrheit **ohne die stärkste Partei**.', ok: () => { const m = st.indexOf(Math.max(...st)); return K.has(m) ? 'Die stärkste Partei soll in die Opposition.' : mehr() > 50 || 'Es fehlen noch Sitze.'; } },
      { text: 'Lass **mehr als 10 %** aller Stimmen ohne Sitz bleiben.', ok: () => weg() > 10 || `Bis jetzt sind es ${eine(weg())} %. Jede dieser Parteien muss unter 5 % bleiben.` }])));
  },
  wahlkreise(o) {
    const z = new Szene(620, 330, 'Stadt mit 25 Wohnblocks und fünf Wahlkreisen', '#fbfdff'), e = Array.from({ length: 25 }, (_, i) => i % 5), tafel = h('div'), info = h('p', { role: 'status' }), W = 58, X = 20, Y = 20, F = ['#fbe3a6', '#bfe0f5', '#cdeac0', '#f3c6d3', '#d9cdf0']; let k = 0;
    const male = () => {
      const g = s('g', {}), r = kreise(e), T = e.map((w, i) => { const a = X + i % 5 * W, b = Y + Math.floor(i / 5) * W; return tippteil(`Block ${i + 1}, Partei ${BLOCKS[i] ? 'Kreis' : 'Quadrat'}, Wahlkreis ${w + 1}`, () => { e[i] = k; male(); }, s('rect', { x: a, y: b, width: W, height: W, fill: F[w] }), BLOCKS[i] ? s('circle', { cx: a + 24, cy: b + 32, r: 14, fill: '#1f5fa8' }) : s('rect', { x: a + 11, y: b + 19, width: 26, height: 26, fill: '#c2571a' }), s('text', { x: a + 47, y: b + 19, 'text-anchor': 'middle', style: 'font-size:15px;font-weight:700' }, String(w + 1))); });
      let d = ''; e.forEach((w, i) => { const a = X + i % 5 * W, b = Y + Math.floor(i / 5) * W; if (i % 5 === 4 || e[i + 1] !== w) d += `M${a + W} ${b}v${W}`; if (i > 19 || e[i + 5] !== w) d += `M${a} ${b + W}h${W}`; if (i % 5 === 0) d += `M${a} ${b}v${W}`; if (i < 5) d += `M${a} ${b}h${W}`; });
      g.append(s('path', { d, fill: 'none', stroke: '#111', 'stroke-width': 4.5, 'stroke-linecap': 'square', style: 'pointer-events:none' }));
      const wahl = [0, 1, 2, 3, 4].map(i => { const l = e.map((w, j) => w === i ? j : -1).filter(j => j >= 0), a = summe(l.map(j => BLOCKS[j])), b = 30 + i * 56; return tippteil(`Wahlkreis ${i + 1} auswählen`, () => { k = i; male(); }, s('rect', { x: 340, y: b, width: 255, height: 46, rx: 9, fill: F[i], stroke: k === i ? '#111' : '#0002', 'stroke-width': k === i ? 4 : 1.5 }), s('text', { x: 354, y: b + 29, style: 'font-size:16px;font-weight:700' }, `Wahlkreis ${i + 1}`), s('text', { x: 582, y: b + 29, 'text-anchor': 'end', style: 'font-size:16px' }, `● ${a}  ■ ${l.length - a}`)); });
      z.male(...T, g, ...wahl); tafel.replaceChildren(werte(['● Partei Kreis', `${r.siege} von 5 Sitzen, 40 % der Stimmen`], ['■ Partei Quadrat', `${5 - r.siege - r.schlecht} von 5 Sitzen, 60 % der Stimmen`]));
      info.textContent = r.schlecht ? `${r.schlecht} ${r.schlecht === 1 ? 'Wahlkreis passt' : 'Wahlkreise passen'} noch nicht: Jeder braucht genau 5 Blocks, die zusammenhängen.` : 'Die Einteilung ist gültig.';
    }; male();
    const neu = (f: (i: number) => number) => () => { for (let i = 0; i < 25; i++) e[i] = f(i); male(); }, ziel = (n: number, t: string) => () => { const r = kreise(e); return r.schlecht ? 'Die Einteilung ist noch nicht gültig.' : r.siege === n || t; };
    return kasten(h('p', {}, 'Wähle rechts einen Wahlkreis und tippe dann auf Blocks, die dazugehören sollen. In jedem Wahlkreis gewinnt die stärkere Partei den Sitz. Die Stimmen ändern sich nie, nur die Grenzen.'), z.el, info, reihe(h('button', { type: 'button', onclick: neu(i => i % 5) }, 'Senkrecht teilen'), h('button', { type: 'button', onclick: neu(i => Math.floor(i / 5)) }, 'Waagerecht teilen')), tafel, auftrag(o, () => eins([
      { text: 'Ziehe die Grenzen so, dass **Partei Kreis drei von fünf Sitzen** gewinnt, obwohl sie weniger Stimmen hat.', ok: ziel(3, 'Gewinne knapp und verliere hoch: Drei Kreise brauchen je mindestens drei ●.') },
      { text: 'Teile so ein, dass **Partei Kreis keinen einzigen Sitz** bekommt.', ok: ziel(0, 'Verteile die ● gleichmäßig.') },
      { text: 'Finde eine Einteilung, bei der die Sitze **genau zu den Stimmen** passen (40 % zu 60 %).', ok: ziel(2, '40 % von fünf Sitzen sind zwei Sitze.') },
      { text: 'Teile so ein, dass **Partei Kreis nur einen Sitz** gewinnt.', ok: ziel(1, 'Packe viele ● in einen Kreis.') }])));
  },
  sicherheitsrat(o) {
    const z = new Szene(660, 360, 'Runder Tisch mit den 15 Mitgliedern des Sicherheitsrats', '#eef3f8'), v = Array(15).fill(0) as number[], tafel = h('div'), ART: Record<string, [string, string]> = { 1: ['#2f8f5b', '✓'], '-1': ['#b8321f', '✗'], 0: ['#7a8590', '–'] };
    z.fest.append(s('ellipse', { cx: 330, cy: 185, rx: 205, ry: 92, fill: '#d9b98c', stroke: '#8a6a3c', 'stroke-width': 3 }), s('ellipse', { cx: 330, cy: 185, rx: 135, ry: 50, fill: '#eef3f8', stroke: '#8a6a3c', 'stroke-width': 2 }), z.text(330, 352, 'unten: zehn gewählte Mitglieder'));
    const male = () => {
      const r = beschluss(v); z.male(...v.map((w, i) => { const a = Math.PI * (-.5 + (i - 2) / 7.5), x = 330 + 262 * Math.cos(a), y = 180 + 135 * Math.sin(a), [f, t] = ART[w], st = i < 5; return tippteil(`${RAT[i]}: ${w === 1 ? 'Ja' : w ? 'Nein' : 'Enthaltung'}, ändern`, () => { v[i] = w === 0 ? 1 : w === 1 ? -1 : 0; male(); }, s('circle', { cx: x, cy: y, r: 22, fill: f, stroke: st ? '#111' : '#fff', 'stroke-width': st ? 4.5 : 2 }), s('text', { x, y: y + 8, 'text-anchor': 'middle', style: 'font-size:23px;font-weight:700;fill:#fff' }, t), s('text', { x, y: y + 38, 'text-anchor': 'middle', style: 'font-size:13.5px;font-weight:700' }, st ? RAT[i] : '')); }),
        s('text', { x: 330, y: 182, 'text-anchor': 'middle', style: 'font-size:21px;font-weight:700' }, r.ok ? 'angenommen' : 'gescheitert'), s('text', { x: 330, y: 205, 'text-anchor': 'middle', style: 'font-size:15px' }, r.veto ? 'durch ein Veto' : `${r.ja} von 9 nötigen Ja`));
      tafel.replaceChildren(werte(['Ja', String(r.ja)], ['Nein', String(v.filter(x => x < 0).length)], ['Enthaltung', String(v.filter(x => !x).length)]));
    }; male();
    const alle = (w: number) => () => { v.fill(w); male(); }, B = () => beschluss(v), nein = () => v.filter(x => x < 0).length;
    return kasten(h('p', {}, 'Tippe auf ein Mitglied: Ja, Nein, Enthaltung. Die fünf ständigen Mitglieder haben einen schwarzen Rand. Ein Beschluss braucht neun Ja-Stimmen und kein Nein von ihnen.'), z.el, reihe(h('button', { type: 'button', onclick: alle(1) }, 'Alle Ja'), h('button', { type: 'button', onclick: alle(0) }, 'Alle enthalten sich')), tafel, auftrag(o, () => eins([
      { text: 'Lass einen Beschluss scheitern, obwohl **14 Mitglieder Ja** sagen.', ok: () => B().ja !== 14 ? 'Es sollen genau 14 Ja-Stimmen sein.' : !B().ok || 'Er ist angenommen. Wer muss Nein sagen?' },
      { text: 'Bringe einen Beschluss durch, **ohne dass ein ständiges Mitglied Ja** sagt.', ok: () => v.slice(0, 5).includes(1) ? 'Noch sagt ein ständiges Mitglied Ja.' : B().ok || 'Enthaltung ist kein Veto. Neun Ja-Stimmen müssen von den anderen kommen.' },
      { text: 'Lass einen Beschluss scheitern, **ohne dass jemand Nein** sagt.', ok: () => nein() ? 'Niemand soll Nein sagen.' : !B().ok || 'Zu viele Ja-Stimmen.' },
      { text: 'Bringe einen Beschluss **gegen möglichst viele Nein-Stimmen** durch.', ok: () => !B().ok ? 'Der Beschluss ist gescheitert.' : nein() === 6 || `Es sind ${nein()} Nein-Stimmen. Mehr sind möglich.` }])));
  },
  umverteilung(o) {
    const z = new Szene(640, 340, 'Einkommen von fünf Haushalten vor und nach der Umverteilung', '#fbfdff'), x = (i: number) => 92 + i * 112, y = (v: number) => 285 - v / 11000 * 235, tafel = h('div'), satz = zug('Steuersatz', 0, 100, 0, 5, '%', () => male()), frei = zug('Freibetrag', 0, 5000, 1000, 500, '€', () => male()), N = () => netto(satz.v(), frei.v());
    for (let v = 0; v <= 10000; v += 2500) z.fest.append(s('path', { d: `M42 ${y(v)}H625`, stroke: v ? '#d5dde5' : '#17324d', 'stroke-width': v ? 1 : 2 }), s('text', { x: 38, y: y(v) + 5, 'text-anchor': 'end', style: 'font-size:12px' }, String(v))); z.fest.append(z.text(262, 24, 'hell: vor Steuern, dunkel: danach (Euro im Monat)'));
    const male = () => {
      const n = N(), g = s('g', {}), c = y(grenze(n)); LOHN.forEach((v, i) => { g.append(s('rect', { x: x(i) - 42, y: y(v), width: 40, height: 285 - y(v), fill: '#cfe0f3', stroke: '#1f5fa8' }), s('rect', { x: x(i) + 2, y: y(n[i]), width: 40, height: 285 - y(n[i]), fill: '#1f5fa8' }), s('text', { x: x(i) + 22, y: y(n[i]) - (Math.abs(y(n[i]) - 12 - c) < 9 ? 20 + y(n[i]) - 12 - c : 7), 'text-anchor': 'middle', style: 'font-size:14px;font-weight:700' }, de(Math.round(n[i]))), s('text', { x: x(i), y: 306, 'text-anchor': 'middle', style: 'font-size:14px' }, `Haushalt ${i + 1}`)); });
      z.male(g, s('path', { d: `M42 ${c}H625`, stroke: '#b8321f', 'stroke-width': 2.5, 'stroke-dasharray': '8 5' }), s('text', { x: 46, y: 328, style: 'font-size:14px' }, 'gestrichelt: Armutsgrenze, 60 % des mittleren Einkommens'));
      tafel.replaceChildren(werte(['Gini vorher', de(Math.round(gini(LOHN) * 100) / 100)], ['Gini nachher', de(Math.round(gini(n) * 100) / 100)], ['Unter der Armutsgrenze', String(n.filter(v => v < grenze(n) - .5).length)]));
    }; male(); const arm = () => N().filter(v => v < grenze(N()) - .5).length;
    return kasten(h('p', {}, 'Der Staat nimmt den Steuersatz auf alles über dem Freibetrag und verteilt das Geld gleichmäßig an alle fünf Haushalte. Gini 0 heißt: Alle haben gleich viel. Das Modell nimmt an, dass alle gleich viel weiterarbeiten.'), z.el, satz.el, frei.el, tafel, auftrag(o, () => eins([
      { text: 'Bringe **alle Haushalte über die Armutsgrenze** und lass Haushalt 5 mindestens **8000 €**.', ok: () => arm() ? 'Es liegt noch jemand unter der gestrichelten Linie.' : N()[4] >= 8000 || 'Haushalt 5 hat zu wenig. Senke den Steuersatz.' },
      { text: 'Halbiere den Gini-Wert auf **höchstens 0,23**.', ok: () => gini(N()) <= .23 || 'Die Unterschiede sind noch größer.' },
      { text: 'Belaste **nur Haushalt 5**: Alle anderen sollen am Ende mehr haben als vorher.', ok: () => satz.v() === 0 ? 'Ohne Steuer ändert sich nichts.' : N().slice(0, 4).every((v, i) => v > LOHN[i]) || 'Haushalt 4 verliert noch. Erhöhe den Freibetrag.' },
      { text: 'Stelle **völlige Gleichheit** her. Überlege, was daran problematisch wäre.', ok: () => gini(N()) < .001 || 'Der Gini-Wert muss 0 sein. Was darf niemand behalten?' }])));
  },
  zinspolitik(o) {
    const z = new Szene(640, 330, 'Verlauf von Inflation und Arbeitslosigkeit', '#fbfdff'), x = (n: number) => 55 + n * 46, y = (v: number) => 250 - v * 17, tafel = h('div'), zins = zug('Leitzins', 0, 12, 2, .25, '%', () => undefined), V: [number, number, number][] = [[6, 1, 2]];
    for (let v = -2; v <= 12; v += 2) z.fest.append(s('path', { d: `M50 ${y(v)}H615`, stroke: v ? '#d5dde5' : '#17324d', 'stroke-width': v ? 1 : 2 }), s('text', { x: 44, y: y(v) + 5, 'text-anchor': 'end', style: 'font-size:13px' }, String(v).replace('-', '−'))); z.fest.append(s('rect', { x: 50, y: y(2.5), width: 565, height: y(1.5) - y(2.5), fill: '#cdeac0' }), z.text(560, y(2) + 5, 'Ziel 2 %'), z.text(330, 20, 'Prozent, jeder Schritt ist ein halbes Jahr'));
    const quote = (w: number) => fest(5 - w, 1, 20), bild = (f: (a: [number, number, number]) => number, c: string, d = '') => s('path', { d: V.map((a, i) => `${i ? 'L' : 'M'}${x(i)} ${y(fest(f(a), -3, 13)).toFixed(1)}`).join(''), fill: 'none', stroke: c, 'stroke-width': 4, 'stroke-dasharray': d });
    const male = () => { const [p, w] = V[V.length - 1], n = V.length - 1; z.male(bild(a => a[0], '#b8321f'), bild(a => quote(a[1]), '#1f5fa8', '9 6'), s('circle', { cx: x(n), cy: y(fest(p, -3, 13)), r: 7, fill: '#b8321f' }), s('circle', { cx: x(n), cy: y(quote(w)), r: 7, fill: '#1f5fa8' }), s('text', { x: 60, y: 322, style: 'font-size:14px' }, 'durchgezogen: Inflation, gestrichelt: Arbeitslosenquote')); tafel.replaceChildren(werte(['Halbjahr', `${n} von 12`], ['Inflation', `${eine(p)} %`], ['Arbeitslosenquote', `${eine(quote(w))} %`])); };
    const schritt = () => { if (V.length > 12) return; const [p, w] = V[V.length - 1]; V.push([...weiter(p, w, zins.v()), zins.v()]); male(); }, neu = () => { V.length = 1; male(); }; male();
    const P = () => V[V.length - 1][0], max = () => Math.max(...V.map(a => quote(a[1]))), ziel = () => V.length < 4 ? 'Lass zuerst einige Halbjahre vergehen.' : Math.abs(P() - 2) <= .5 || 'Die Inflation liegt nicht im grünen Streifen.';
    return kasten(h('p', {}, 'Du leitest die Zentralbank. Die Preise steigen um 6 %. Stelle den Leitzins ein und geh ein halbes Jahr weiter. Das Modell ist stark vereinfacht: Hohe Zinsen bremsen die Wirtschaft, dann steigen die Preise langsamer.'), z.el, zins.el, reihe(h('button', { type: 'button', class: 'haupt', onclick: schritt }, 'Halbes Jahr weiter'), h('button', { type: 'button', onclick: neu }, 'Von vorn')), tafel, auftrag(o, () => eins([
      { text: 'Bringe die Inflation in den **grünen Streifen** (1,5 bis 2,5 %).', ok: ziel },
      { text: 'Bringe die Inflation ins Ziel, **ohne dass die Arbeitslosenquote über 7 %** steigt.', ok: () => max() > 7 ? 'Die Quote war zu hoch. Beginne von vorn und bremse sanfter.' : ziel() },
      { text: 'Zeige, was bei **zu hohen Zinsen** passiert: Lass die Preise **sinken** (Deflation).', ok: () => P() < 0 || 'Die Preise steigen noch.' },
      { text: 'Zeige, was bei **zu niedrigen Zinsen** passiert: Lass die Inflation **über 10 %** steigen.', ok: () => P() > 10 || 'Noch nicht. Was macht billiges Geld mit der Nachfrage?' }])));
  },
};
