/** Was die Lehrkraft für die Welt dauerhaft festlegt. Es liegt unterschrieben in der Datenbank der Gruppe (lehrkraft/ordnung), gilt also auch,
 *  wenn sie nicht da ist, und jeder Browser prüft die Unterschrift selbst. Umgesetzt wird es im Spiel von werkzeuge/luanti/mod/init.lua. */
export interface Ort { x: number; y: number; z: number }
/** Quadrat um x und z mit der halben Breite r, von ganz unten bis ganz oben. darf: wer dort trotzdem bauen kann. */
export interface Gebiet { name: string; x: number; z: number; r: number; darf: string[] }
export interface Ordnung { halt: boolean; bauen: boolean; fliegen: boolean; /** '': wie in dieser Art von Welt üblich */ zeit: '' | 'steht' | 'laeuft'; gruss: string; start: Ort | null; gesperrt: string[]; nichtbauen: string[]; gebiete: Gebiet[]; staat: Staat; /** Wer einzeln angehalten ist. */ steht: string[]; /** Wer fliegen darf, auch wenn es sonst aus ist. */ fliegt: string[]; /** Kämpfen (nur im Abenteuer) */ kampf: boolean; /** Wasser und Lava ausschütten */ giessen: boolean; /** Wie viele Minuten ein Tag im Spiel dauert, wenn die Uhr läuft. */ tag: number; /** So weit darf man sich vom Startpunkt entfernen, 0: überall hin. */ grenze: number; orte: Merkort[] }
export interface Merkort extends Ort { name: string }
/** Der Spielstaat (mod/staat.lua): wie regiert wird, mit wie viel Geld alle beginnen und wie viele Minuten ein Monat dauert. */
export interface Staat { an: boolean; form: typeof FORMEN[number]; start: number; monat: number }
export const FORMEN = ['demokratie', 'los', 'direkt', 'allein'] as const;
export const nameOk = (n: unknown): n is string => typeof n === 'string' && /^[a-z0-9-]{1,20}$/.test(n);
const zahl = (x: unknown) => typeof x === 'number' && Number.isFinite(x) ? Math.max(-31000, Math.min(31000, Math.round(x))) : 0, text = (x: unknown, n: number) => typeof x === 'string' ? x.replace(/\p{Cc}/gu, ' ').slice(0, n) : '', namen = (x: unknown) => Array.isArray(x) ? [...new Set(x.filter(nameOk))].filter(n => n !== 'lehrkraft').slice(0, 60) : [];
const staatAus = (x: unknown): Staat => { const s = (x && typeof x === 'object' ? x : {}) as Record<string, unknown>, zw = (y: unknown, von: number, bis: number, sonst: number) => typeof y === 'number' && Number.isFinite(y) ? Math.max(von, Math.min(bis, Math.round(y))) : sonst; return { an: s.an === true, form: FORMEN.find(f => f === s.form) ?? 'demokratie', start: zw(s.start, 0, 500, 50), monat: zw(s.monat, 1, 60, 5) }; };
/** Macht aus dem, was gespeichert ist, immer etwas Gültiges. */
export function ordne(x: unknown, art: 'bauen' | 'abenteuer'): Ordnung {
  const o = (x && typeof x === 'object' ? x : {}) as Record<string, unknown>, s = o.start as Ort | null | undefined;
  return { halt: o.halt === true, bauen: o.bauen !== false, fliegen: typeof o.fliegen === 'boolean' ? o.fliegen : art !== 'abenteuer', zeit: o.zeit === 'steht' || o.zeit === 'laeuft' ? o.zeit : '', gruss: text(o.gruss, 150), start: s && typeof s === 'object' ? { x: zahl(s.x), y: zahl(s.y), z: zahl(s.z) } : null, gesperrt: namen(o.gesperrt), nichtbauen: namen(o.nichtbauen),
    gebiete: (Array.isArray(o.gebiete) ? o.gebiete as unknown[] : []).filter((g): g is Record<string, unknown> => !!g && typeof g === 'object').slice(0, 30).map(g => ({ name: text(g.name, 40) || 'Gebiet', x: zahl(g.x), z: zahl(g.z), r: Math.max(1, Math.min(200, zahl(g.r))), darf: namen(g.darf) })), staat: staatAus(o.staat),
    steht: namen(o.steht), fliegt: namen(o.fliegt), kampf: o.kampf === true, giessen: o.giessen !== false, tag: o.tag === undefined ? 30 : Math.max(5, Math.min(240, zahl(o.tag) || 30)), grenze: Math.max(0, Math.min(250, zahl(o.grenze))), orte: (Array.isArray(o.orte) ? o.orte as unknown[] : []).filter((x): x is Record<string, unknown> => !!x && typeof x === 'object').slice(0, 20).map(x => ({ name: text(x.name, 40) || 'Ort', x: zahl(x.x), y: zahl(x.y), z: zahl(x.z) })) };
}
/** Ein einmaliger Auftrag ans Spiel. Welche es gibt, steht in der Mod. */
export type Auftrag = { tu: string } & Record<string, unknown>;
export const AUFTRAEGE = ['lage', 'raus', 'holen', 'hin', 'zumstart', 'heilen', 'leeren', 'geben', 'dinge', 'uhr', 'ruf', 'aufraeumen', 'ort', 'verlauf', 'zurueck', 'befehl', 'rucksack', 'bringen', 'sicht', 'staat', 'staatlage'] as const;
export const auftragOk = (x: unknown): x is Auftrag => !!x && typeof x === 'object' && (AUFTRAEGE as readonly unknown[]).includes((x as Auftrag).tu) && JSON.stringify(x).length < 2000;
/** Was der Editor des Bauroboters vom Spiel wollen darf. Den Namen setzt immer der Treffpunkt, nie der Editor. */
export interface Robo { was: string; f?: string; text?: string }
export const roboAus = (x: unknown): Robo | null => { const r = x as Robo; if (!r || typeof r !== 'object' || !['auf', 'zu', 'stand', 'karte', 'text', 'los', 'folge', 'halt', 'leeren', 'hin'].includes(r.was)) return null; return { was: r.was, ...(typeof r.f === 'string' && /^[a-zA-Z]{1,1000}$/.test(r.f) ? { f: r.f } : {}), ...(typeof r.text === 'string' && r.text.length <= 8000 ? { text: r.text } : {}) }; };
export interface Antwort { ok: boolean; t?: string; [k: string]: unknown }
/** Die Antwort kommt vom Browser, in dem die Welt läuft, also vielleicht von einem veränderten Programm. Sie ist nur Text zum Anzeigen, nie etwas, das etwas auslöst. */
export const antwortAus = (x: unknown): Antwort => x && typeof x === 'object' && JSON.stringify(x).length < 100_000 ? { ...x, ok: (x as Antwort).ok === true, t: typeof (x as Antwort).t === 'string' ? (x as Antwort).t!.slice(0, 8000) : undefined } : { ok: false, t: 'Die Antwort war unlesbar.' };
