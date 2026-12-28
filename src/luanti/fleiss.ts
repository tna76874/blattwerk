/** Spielzeiten auf dem gewöhnlichen Luanti-Server: was die Lehrkraft festlegt, und welche Übungen dafür zählen. Zeit misst und trennt der Treffpunkt
 *  (blattwerk-treffpunkt/gruppen/zeiten.go). Übungen kennt er nicht, er bekommt nur ihre Zahl. Jeder Versuch wird deshalb auch für die Lehrkraft aufgehoben,
 *  verschlüsselt, und ihr Browser rechnet nach. */
import { liesNummer } from '../faecher'; import type { Vorlage } from '../ueben/ziehen'; import { zieheSicher } from '../ueben/pruefer'; import type { Versuch } from '../ueben/geuebt'; import { wuerfel } from '../uebungen/siegel'; import { pruefe } from '../uebungen/pruefen';
export interface Zeitfenster { /** 0 Sonntag bis 6 Samstag */ tag: number; /** Minuten seit Mitternacht */ von: number; bis: number }
/** Unter lehrkraft/zeiten, für alle lesbar. minuten 0: so lange man will. aufgaben 0: keine nötig. Sonst kosten je so viele Minuten Spielzeit so viele Aufgaben. klasse leer: jede. faecher leer: alle. */
export interface Regel { an: boolean; fenster: Zeitfenster[]; minuten: number; aufgaben: number; je: number; zuerst: boolean; klasse: string; faecher: string[] }
/** Antwort des Treffpunkts: rest in Sekunden, -1 ohne Ende. */
export interface Auskunft { rest: number; grund: '' | 'fenster' | 'tag' | 'aufgaben'; gespielt: number; aufgaben: number; fehlen: number; wieder: number }
const ganz = (x: unknown, von: number, bis: number, sonst: number) => typeof x === 'number' && Number.isFinite(x) ? Math.max(von, Math.min(bis, Math.round(x))) : sonst;
export function regelAus(x: unknown): Regel {
  const o = (x && typeof x === 'object' ? x : {}) as Partial<Regel>; return { an: o.an === true, fenster: (Array.isArray(o.fenster) ? o.fenster : []).slice(0, 50).map(f => ({ tag: ganz(f?.tag, 0, 6, -1), von: ganz(f?.von, 0, 1440, 0), bis: ganz(f?.bis, 0, 1440, 0) })).filter(f => f.tag >= 0 && f.von < f.bis), minuten: ganz(o.minuten, 0, 1440, 0), aufgaben: ganz(o.aufgaben, 0, 100, 0), je: ganz(o.je, 1, 1440, 30), zuerst: o.zuerst === true, klasse: typeof o.klasse === 'string' && /^[\w-]{1,6}$/.test(o.klasse) ? o.klasse : '', faecher: (Array.isArray(o.faecher) ? o.faecher : []).filter(f => typeof f === 'string' && /^[a-z]{2,30}$/.test(f)) };
}
export function auskunftAus(x: unknown): Auskunft | null { const o = x as Partial<Auskunft> | null; if (!o || typeof o !== 'object' || typeof o.rest !== 'number') return null; return { rest: o.rest, grund: o.grund ?? '', gespielt: o.gespielt ?? 0, aufgaben: o.aufgaben ?? 0, fehlen: o.fehlen ?? 0, wieder: o.wieder ?? 0 }; }
/** Was der Treffpunkt davon wissen muss. */
export const fuerTreffpunkt = (r: Regel, person: Record<string, number>) => ({ zone: Intl.DateTimeFormat().resolvedOptions().timeZone || 'Europe/Berlin', ...(r.fenster.length ? { fenster: r.fenster } : {}), ...(r.minuten ? { minuten: r.minuten } : {}), ...(Object.keys(person).length ? { person } : {}), ...(r.aufgaben ? { aufgaben: r.aufgaben, je: r.je, zuerst: r.zuerst } : {}) });

// ---- Welche Übungen zählen. Bloßes Durchklicken soll nichts bringen: Es gilt der erste Versuch, man muss sie gelesen haben können, und wer meist danebenliegt, sammelt nichts.
export const LETZTE = 5, ANTEIL = 0.6, GLEICHE = 3, HOECHSTENS = 600; /** So viele Blitzantworten hintereinander lösen eine Pause aus. */ export const BLITZE = 3, PAUSE = 60_000;
/** Ein aufgehobener Versuch, z: wann. */
export type Beleg = Versuch & { z: number };
export const passt = (r: Regel, n: string) => { const o = liesNummer(n); return !!o && (!r.klasse || o.klasse === r.klasse) && (!r.faecher.length || r.faecher.includes(o.fach)); };
export type Urteil = 'zaehlt' | 'falsch' | 'schnell' | 'geraten' | 'gleich' | 'thema' | 'pause';
/** Geht die Versuche eines Tages der Reihe nach durch. Hängt nur an ihnen, deshalb kommt bei der Lehrkraft dasselbe heraus. */
export function werte(l: Beleg[], r: Regel): Urteil[] {
  const letzte: boolean[] = [], schon = new Set<string>(), oft = new Map<string, number>(); let blitze = 0, frei = 0;
  return l.map(b => {
    if (!passt(r, b.n)) return 'thema'; if (b.z < frei) return 'pause'; const einmal = `${b.q} ${b.q === 'r' ? '' : b.n} ${b.v} ${b.s ?? ''}`; if (schon.has(einmal)) return 'gleich'; schon.add(einmal);
    if (b.d < b.m) { letzte.push(false); if (++blitze >= BLITZE) { blitze = 0; frei = b.z + PAUSE; } return 'schnell'; } blitze = 0; letzte.push(b.ok); if (!b.ok) return 'falsch';
    const w = letzte.slice(-LETZTE); if (w.filter(Boolean).length < w.length * ANTEIL) return 'geraten'; const v = `${b.n} ${b.v}`, k = oft.get(v) ?? 0; if (b.q === 'u' && k >= GLEICHE) return 'gleich'; oft.set(v, k + 1); return 'zaehlt';
  });
}
export const zahl = (l: Beleg[], r: Regel) => werte(l, r).filter(u => u === 'zaehlt').length;
/** Bis wann nach lauter Blitzantworten nichts zählt. */
export function pauseBis(l: Beleg[], r: Regel): number { const u = werte(l, r); for (let i = l.length - 1; i >= BLITZE - 1; i--) if (u[i] !== 'pause') return u.slice(i - BLITZE + 1, i + 1).every(x => x === 'schnell') ? l[i].z + PAUSE : 0; return 0; }
const SATZ: Record<Urteil, string> = { zaehlt: 'Zählt!', falsch: 'Beim ersten Versuch falsch, das zählt nicht. Schau dir den Lösungsweg an.', schnell: 'Das ging zu schnell zum Lesen und zählt nicht.', geraten: `Richtig. Es zählt wieder, sobald von deinen letzten ${LETZTE} Aufgaben ${Math.ceil(LETZTE * ANTEIL)} richtig sind.`, gleich: 'Diese Aufgabe hattest du heute schon oft genug. Nimm eine andere.', thema: 'Dieses Thema zählt nicht für die Spielzeit.', pause: 'Zu viele Blitzantworten. Eine Minute lang zählt nichts: Lies in Ruhe.' };
export const satz = (u: Urteil) => SATZ[u];
/** Nur Beleg, der sich lesen lässt. Die Antworten kommen aus einem fremden Browser. */
export function belegeAus(x: unknown): Beleg[] { return (Array.isArray(x) ? x as Partial<Beleg>[] : []).slice(0, HOECHSTENS).filter((b): b is Beleg => !!b && typeof b === 'object' && (b.q === 'u' || b.q === 'l' || b.q === 'r') && typeof b.n === 'string' && typeof b.v === 'number' && typeof b.ok === 'boolean' && typeof b.d === 'number' && typeof b.m === 'number' && typeof b.z === 'number'); }
/** Rechnet Übungen mit gewürfelten Zahlen nach. null: lässt sich hier nicht nachrechnen (Lektionen und Runden). */
export function rechneNach(b: Beleg, vorlagen: Vorlage[] | undefined): boolean | null { if (b.q !== 'u' || !b.s) return null; const v = vorlagen?.[b.v]; if (!v) return null; try { return pruefe(zieheSicher(v, wuerfel(b.s)).u, b.a).ok; } catch { return false; } }

// ---- Worte
const TAGE = ['Sonntag', 'Montag', 'Dienstag', 'Mittwoch', 'Donnerstag', 'Freitag', 'Samstag'], uhr = (m: number) => `${Math.floor(m / 60)}${m % 60 ? ':' + String(m % 60).padStart(2, '0') : ''}`, auf = (n: number) => `${n} ${n === 1 ? 'Aufgabe' : 'Aufgaben'}`;
export const minuten = (s: number) => { const m = Math.ceil(s / 60); return m >= 120 ? `${Math.floor(m / 60)} Stunden${m % 60 ? ` und ${m % 60} Minuten` : ''}` : `${m} ${m === 1 ? 'Minute' : 'Minuten'}`; };
/** Die Regeln in ganzen Sätzen, für die Klasse und zur Kontrolle für die Lehrkraft. */
export function inWorten(r: Regel, fachname: (id: string) => string): string[] {
  if (!r.an) return []; const s: string[] = [], tage = new Map<string, number[]>(); for (const f of [...r.fenster].sort((a, b) => a.von - b.von)) { const k = `${uhr(f.von)} bis ${uhr(f.bis)} Uhr`; tage.set(k, [...tage.get(k) ?? [], f.tag]); }
  if (tage.size) s.push('Spielen könnt ihr ' + [...tage].map(([z, t]) => `${[...new Set(t)].sort((a, b) => (a + 6) % 7 - (b + 6) % 7).map(x => TAGE[x]).join(', ').replace(/, (?=[^,]*$)/, ' und ')} von ${z}`).join('; ') + '.');
  if (r.minuten) s.push(`Am Tag sind es höchstens ${minuten(r.minuten * 60)}.`);
  if (r.aufgaben) s.push(`${r.zuerst ? 'Vor' : 'Nach'} je ${minuten(r.je * 60)} Spielen ${r.aufgaben === 1 ? 'ist' : 'sind'} ${auf(r.aufgaben)} dran${r.klasse ? `, aus ${/^\d/.test(r.klasse) ? 'Klasse ' : ''}${r.klasse}` : ''}${r.faecher.length ? ' in ' + r.faecher.map(fachname).join(', ').replace(/, (?=[^,]*$)/, ' oder ') : ''}. Auch Duelle zählen.`); return s;
}
export function warum(a: Auskunft): string {
  if (a.rest) return ''; if (a.grund === 'aufgaben') return `Zeit für eine Lernpause: Löse noch ${auf(a.fehlen)}, dann geht es weiter.`; if (a.grund === 'tag') return 'Deine Spielzeit für heute ist um. Morgen geht es weiter.'; return 'Gerade ist keine Spielzeit.' + (a.wieder ? ` Weiter geht es ${new Date(a.wieder).toLocaleString('de-DE', { weekday: 'long', hour: 'numeric', minute: '2-digit' })} Uhr.` : '');
}
export const nochZeit = (a: Auskunft) => a.rest < 0 ? '' : a.rest === 0 ? warum(a) : `Noch ${minuten(a.rest)} Spielzeit${a.grund === 'aufgaben' ? `, danach ${a.fehlen === 1 ? 'ist' : 'sind'} ${auf(a.fehlen)} dran` : a.grund === 'tag' ? ' für heute' : ''}.`;
