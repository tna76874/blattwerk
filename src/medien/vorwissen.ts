/** „Kannst du das noch?“: welche früheren Lektionen man für eine Lektion braucht, das Wichtigste zuerst, höchstens drei.
 *  Gezeigt wird nur, wozu es ein fertiges Erklärvideo gibt. Neue Videos erscheinen dort also von selbst, sobald sie veröffentlicht sind.
 *  Eigene, fachliche Liste. Der Aufbau des Lernmodells bleibt geheim und steht hier nicht. */
import { h } from '../dom'; import { codes } from './daten'; import { erklaervideos, videoKarte } from './erklaervideos';
const LISTE = `
M5-1.3: M5-1.1
M5-1.4: M5-1.3
M5-2.1: M5-1.4
M5-2.2: M5-1.4
M5-2.3: M5-1.1
M5-2.4: M5-2.1 M5-1.4
M5-3.2: M5-3.1
M5-3.3: M5-3.1 M5-3.2
M5-3.4: M5-3.2
M5-4.1: M5-1.3 M5-1.4
M5-4.2: M5-4.1 M5-1.4
M5-4.3: M5-1.4
M5-5.1: M5-3.2 M5-1.1
M5-5.2: M5-5.1 M5-1.3
M5-6.1: M5-2.1 M5-1.4
M5-6.2: M5-6.1 M5-3.2
M5-6.3: M5-6.1 M5-3.4
M5-7.1: M5-5.1 M5-1.4
M5-7.2: M5-4.1
M6-1.1: M5-5.2 M5-7.1 M5-4.2
M6-1.2: M5-4.3 M5-1.4
M6-2.1: M5-1.4
M6-2.2: M6-2.1 M6-1.2
M6-2.3: M6-2.2 M5-1.1
M6-3.1: M6-2.2
M6-3.2: M6-2.3 M5-1.3
M6-3.3: M6-3.1 M5-5.2 M6-1.1
M6-4.1: M5-3.1
M6-4.2: M6-4.1 M6-2.1
M6-5.1: M6-2.2
M6-5.2: M6-2.3 M5-1.4
M6-5.3: M6-5.2 M5-4.3
M6-6.1: M5-6.1 M6-5.2
M6-6.2: M6-6.1 M5-6.2
M6-6.3: M5-3.3 M5-6.1 M6-5.2
M6-7.1: M6-2.3 M5-2.3 M6-4.2
M6-7.2: M6-7.1 M6-5.2
M7-1.1: M5-4.1 M6-5.3
M7-1.2: M7-1.1 M6-3.3 M5-4.2
M7-1.3: M7-1.2 M5-4.2
M7-2.1: M7-1.2 M6-3.3
M7-2.2: M7-2.1 M7-1.1
M7-2.3: M7-2.1 M5-5.1
M7-3.1: M5-3.2 M7-1.1
M7-3.2: M7-3.1 M5-5.1
M7-3.3: M7-3.1 M7-3.2
M7-3.4: M7-3.2 M7-2.1
M7-4.1: M6-2.1 M6-2.3 M6-5.2
M7-4.2: M7-4.1
M7-4.3: M7-4.1 M7-4.2
M7-5.1: M5-3.1 M5-3.3
M7-5.2: M7-5.1 M6-4.1
M7-6.1: M6-4.1 M7-2.1
M7-6.2: M7-6.1 M5-3.3
M7-6.3: M7-5.1 M7-5.2
M7-7.1: M6-7.2 M6-7.1
M8-1.1: M6-2.1 M6-2.3 M6-5.2
M8-1.2: M8-1.1
M8-1.3: M8-1.1 M8-1.2
M8-2.1: M6-7.2 M6-7.1
M8-3.1: M7-1.2 M7-1.1
M8-3.2: M7-1.3 M8-3.1
M8-3.3: M8-3.2 M7-1.3 M7-2.1
M8-4.1: M6-7.1 M6-2.3
M8-4.2: M8-4.1 M6-2.2
M8-4.3: M8-4.2 M6-5.1 M6-3.1
M8-5.1: M5-4.3 M6-5.2
M8-5.2: M8-5.1 M6-3.3
M8-5.3: M8-5.2 M5-4.3
M8-6.1: M5-2.4 M7-6.1
M8-6.2: M8-6.1 M7-2.1 M6-2.2
M8-7.1: M7-3.2 M7-3.4
M8-7.2: M8-7.1 M7-2.1 M7-1.3
M8-7.3: M8-7.2 M7-2.2
M9-1.1: M7-3.1 M8-3.2
M9-1.2: M9-1.1 M8-3.2
M9-1.3: M9-1.2 M7-3.1
M9-2.1: M8-5.1 M8-3.3 M7-2.1
M9-2.2: M9-2.1 M8-5.1
M9-2.3: M9-2.2 M9-1.2 M8-3.3
M9-2.4: M9-2.2 M7-2.3 M6-2.2
M9-3.1: M7-5.2 M7-6.1
M9-3.2: M8-6.1 M8-6.2
M9-4.1: M8-5.1 M6-6.1
M9-4.2: M9-4.1 M8-5.2
M9-4.3: M9-3.2 M7-6.1 M7-2.1
M9-4.4: M9-4.3 M9-4.1
M9-5.1: M6-6.3 M8-5.1
M9-5.2: M9-5.1 M6-2.1
M9-6.1: M8-4.3 M8-4.1
M9-6.2: M9-6.1 M8-4.3
M9-6.3: M8-4.3 M7-7.1
M10-1.1: M6-5.3 M5-4.3
M10-1.2: M10-1.1 M5-4.3
M10-1.3: M10-1.2 M8-5.3
M10-1.4: M10-1.3 M9-2.1
M10-2.1: M5-6.3 M9-5.1
M10-2.2: M10-2.1 M9-4.2
M10-2.3: M10-2.1 M10-2.2
M10-3.1: M10-1.3 M9-1.1
M10-3.2: M10-1.2 M8-1.2
M10-3.3: M10-3.2 M10-1.3
M10-4.1: M9-1.1 M10-3.1
M10-4.2: M10-3.1 M10-4.1
M10-4.3: M9-2.2 M9-2.1 M9-2.3
M10-5.1: M9-4.3 M9-5.2
M10-5.2: M10-5.1 M10-4.1
M10-5.3: M10-5.2
M10-6.1: M7-3.2 M7-3.4
M10-6.2: M10-6.1
M11-1.1: M10-6.2 M10-1.3
M11-1.2: M11-1.1 M7-3.4
M11-1.3: M11-1.1 M9-4.3
M11-2.1: M5-3.2 M9-4.2
M11-2.2: M11-2.1 M9-4.1
M11-2.3: M11-2.2 M7-3.4
M11-2.4: M11-2.3 M8-7.2
M11-3.1: M11-1.1 M10-4.3
M11-3.2: M11-3.1 M11-1.1
M11-3.3: M11-3.1 M11-3.2 M10-4.2
M11-4.1: M8-4.3 M8-4.2
M11-4.2: M11-4.1
M11-4.3: M11-4.2 M9-6.3
MJ1-1.1: M10-3.2 M11-1.1
MJ1-1.2: M11-1.1 MJ1-1.1
MJ1-1.3: MJ1-1.1 M10-3.3
MJ1-1.4: MJ1-1.2 M11-3.3 MJ1-1.3
MJ1-1.5: M7-3.1 MJ1-1.3
MJ1-1.6: MJ1-1.4 MJ1-1.3
MJ1-2.1: M10-6.2 M11-1.1
MJ1-2.2: MJ1-2.1 M11-1.1
MJ1-2.3: MJ1-2.2 M10-4.3
MJ1-2.4: MJ1-2.2 M11-1.3
MJ1-2.5: MJ1-2.3 M10-2.1
MJ1-2.6: MJ1-2.3 MJ1-2.5
MJ1-3.1: M8-7.2
MJ1-3.2: M11-2.2 M9-4.3
MJ1-3.3: MJ1-3.2 M11-2.2
MJ1-3.4: M11-2.3 MJ1-3.3
MJ1-3.5: MJ1-3.4 M11-2.4 MJ1-3.1
MJ1-3.6: MJ1-3.5 MJ1-3.4
MJ2-1.1: MJ1-3.5 MJ1-3.2
MJ2-1.2: MJ1-3.5 MJ2-1.1
MJ2-1.3: MJ2-1.1 M11-2.4
MJ2-1.4: MJ1-3.2 M11-2.2
MJ2-1.5: MJ2-1.1 MJ2-1.3
MJ2-2.1: MJ1-3.1 M11-3.3
MJ2-2.2: M11-3.3 M7-2.2
MJ2-2.3: MJ1-1.4 M11-3.3
MJ2-2.4: MJ1-1.2 M11-1.2
MJ2-2.5: MJ2-2.1 MJ2-2.2
MJ2-3.1: M11-4.3 MJ1-2.3
MJ2-3.2: MJ2-3.1
MJ2-3.3: M11-4.3 M11-4.2
MJ2-3.4: MJ2-3.3
MJ2-3.5: MJ2-3.2 MJ2-3.4
MJ2-4.1: MJ1-2.3 MJ1-3.5 M11-4.2
MJ2-4.2: MJ1-1.4 MJ2-1.1 MJ2-3.3
P7-1.2: P7-1.1
P7-1.4: P7-1.2
P7-2.2: P7-1.3 M5-2.1
P7-3.2: P7-3.1
P7-3.3: P7-3.1
P7-3.4: P7-3.3
P7-4.2: P7-4.1 P7-2.1
P7-4.3: P7-4.2 P7-3.2
P7-4.4: P7-4.1
P8-1.2: P8-1.1
P8-2.1: P7-3.1 P7-3.2 M6-4.1
P8-2.2: P8-2.1
P8-2.3: P8-2.2 P7-3.2
P8-3.2: P8-3.1 M7-2.2 M5-2.2
P8-3.3: P8-3.2 M7-3.1
P8-4.1: P8-3.1
P8-4.2: P8-4.1 M7-3.3
P8-4.3: P8-4.2
P8-4.4: P8-4.1 P8-4.2
P9-1.1: P7-4.1
P9-1.2: P8-4.3 P9-1.1
P9-1.3: P9-1.1 P9-1.2 M7-2.2
P9-1.4: P9-1.3 M8-1.1
P9-2.2: P9-2.1
P9-2.3: P9-2.2 P9-2.1
P9-3.1: P9-1.3 P9-2.2
P9-3.2: P9-2.1 P8-1.2
P9-3.3: P9-2.2 P9-3.1
P9-4.1: P7-2.1 M5-6.3
P9-4.2: P7-4.2 P7-4.3
P10-1.1: P9-2.2 M7-3.3
P10-1.2: P10-1.1 M7-3.1
P10-1.3: P9-2.3 P10-1.1 M6-3.1
P10-2.1: P8-1.2 P9-3.2
P10-2.2: P10-2.1 P9-3.1
P10-3.1: P7-4.1 M7-2.2
P10-3.2: P7-4.3 P7-4.2
P10-3.3: P10-3.2 P9-1.4
P10-4.2: P10-4.1
P10-4.3: P10-4.2 M10-3.2
P10-4.4: P10-4.2
P10-4.5: P10-4.1 P10-4.2
P11-1.1: P8-3.2 P8-3.3
P11-1.2: P11-1.1 P8-3.3 M10-6.1
P11-1.3: P11-1.1 M9-2.1
P11-1.4: P11-1.3 M9-4.1
P11-1.5: P8-3.2 M10-5.1
P11-2.1: P8-4.4 M9-4.3
P11-2.2: P8-4.1 P11-1.1
P11-2.3: P11-1.3 P11-2.2
P11-2.4: P11-1.5 P11-2.2
P11-3.1: P9-1.2 P11-1.1
P11-3.2: P11-3.1 M9-2.1
P11-3.3: P11-2.2
P11-3.4: P11-3.3 P11-3.2
PJ1-1.1: P9-2.2
PJ1-1.2: PJ1-1.1 P11-2.1
PJ1-1.3: PJ1-1.2 P11-1.4 P11-3.2
PJ1-1.4: PJ1-1.2 P9-2.2
PJ1-1.5: PJ1-1.4 P10-1.1 MJ1-1.1
PJ1-1.6: PJ1-1.4 PJ1-1.5 PJ1-1.3
PJ1-2.1: P8-1.2 P9-3.2
PJ1-2.2: PJ1-2.1 P11-2.1
PJ1-2.4: PJ1-2.1 P11-2.1
PJ1-2.5: PJ1-2.2
PJ1-3.1: PJ1-2.2 P11-2.4
PJ1-3.2: PJ1-2.1
PJ1-3.4: PJ1-3.1 PJ1-1.3
PJ1-3.5: PJ1-3.2 PJ1-2.2
PJ1-4.1: PJ1-3.1 P10-2.1
PJ1-4.2: PJ1-4.1 M11-1.1
PJ1-4.3: PJ1-4.2 P10-2.2
PJ1-4.4: PJ1-4.2 P11-2.3
PJ1-5.1: P7-1.2 M10-5.3
PJ1-5.2: PJ1-5.1 P11-3.2 P11-2.2
PJ1-5.3: PJ1-5.2 PJ1-1.4 PJ1-4.2
PJ1-5.4: PJ1-5.2 PJ1-5.3
PJ2-1.1: PJ1-5.1 M10-5.2
PJ2-1.2: PJ2-1.1 P8-2.2
PJ2-1.3: PJ2-1.2 PJ2-1.1
PJ2-1.4: PJ1-5.3 PJ2-1.3
PJ2-1.5: PJ2-1.2 PJ2-1.4
PJ2-2.1: P7-3.1 PJ2-1.2
PJ2-2.2: PJ2-1.2 M9-4.3
PJ2-2.3: PJ2-2.2 P8-2.3
PJ2-2.4: PJ2-2.2 PJ2-2.3
PJ2-3.1: PJ2-2.1 P11-3.1
PJ2-3.2: PJ2-2.2 P11-3.3 PJ1-1.3
PJ2-3.3: PJ2-3.2 PJ2-2.2
PJ2-3.4: PJ2-3.3
PJ2-3.5: PJ2-3.1 PJ2-3.2
PJ2-4.1: PJ2-3.1 P10-4.1
PJ2-4.2: PJ2-4.1 PJ2-3.2
PJ2-4.3: PJ2-4.1 PJ2-2.3
PJ2-5.1: PJ1-5.2 PJ2-2.2 PJ2-3.1
`;
export const VORWISSEN = new Map(LISTE.trim().split('\n').map(z => { const [n, v] = z.split(': '); return [n, v.split(' ')] as const; }));
/** Die fertigen Videos zum Vorwissen, in der Reihenfolge der Liste. Gefragt wird nur, wenn es überhaupt eines gibt. */
export const vorwissenZu = async (n: string) => { const v = VORWISSEN.get(n) ?? [], c = v.length ? Object.values(await codes().catch(() => ({}))) : []; if (!c.some(x => x.a === 'e' && v.includes(x.z))) return []; const l = await erklaervideos(); return v.flatMap(x => l.filter(f => f.n === x)); };
/** Der Block unter den Aufgaben. Ohne passendes Video bleibt er weg. */
export async function kannstDuNoch(n: string): Promise<HTMLElement | null> { const l = await vorwissenZu(n); return l.length ? h('section', { class: 'vorwissen' }, h('h2', {}, 'Kannst du das noch?'), h('p', {}, l.length > 1 ? 'Das brauchst du hier. Wenn etwas hakt, schau kurz rein.' : 'Das brauchst du hier. Wenn es hakt, schau kurz rein.'), ...l.map(videoKarte)) : null; }
