/** Rechnen mit IP-Adressen, Netzmasken und MAC-Adressen. */
export const ALLE = 'ff:ff:ff:ff:ff:ff', NULL_IP = '0.0.0.0', RUNDRUF = '255.255.255.255', MASKE = '255.255.255.0';
/** null: keine gültige Adresse. Führende Nullen gelten nicht, sie bedeuten je nach System etwas anderes. */
export function zahl(ip: unknown): number | null { const t = typeof ip === 'string' && ip.length < 16 ? ip.match(/^(\d{1,3})\.(\d{1,3})\.(\d{1,3})\.(\d{1,3})$/) : null; if (!t) return null; let n = 0; for (const x of t.slice(1)) { if (+x > 255 || x.length > 1 && x[0] === '0') return null; n = n * 256 + +x; } return n; }
export const punkte = (n: number) => [24, 16, 8, 0].map(s => n / 2 ** s & 255).join('.');
export const istIp = (x: unknown): x is string => zahl(x) !== null;
/** Anzahl der Einsen, null: Einsen und Nullen durcheinander. */
export function bits(maske: string): number | null { const n = zahl(maske); if (n === null) return null; const b = n.toString(2).padStart(32, '0'); return /^1*0*$/.test(b) ? b.lastIndexOf('1') + 1 : null; }
export const istMaske = (x: unknown): x is string => typeof x === 'string' && bits(x) !== null;
const und = (a: number, b: number) => (a & b) >>> 0;
export const netzVon = (ip: string, maske: string) => punkte(und(zahl(ip) ?? 0, zahl(maske) ?? 0));
export const imNetz = (a: string, b: string, maske: string) => istIp(a) && istIp(b) && istMaske(maske) && netzVon(a, maske) === netzVon(b, maske);
export const rundruf = (ip: string, maske: string) => punkte((zahl(ip)! | ~zahl(maske)!) >>> 0);
/** Kann ein Gerät diese Adresse haben? Netzadresse und Rundruf gehören niemandem. */
export const geraeteadresse = (ip: string, maske: string) => istIp(ip) && ip !== NULL_IP && +ip.split('.')[0] < 224 && !ip.startsWith('127.') && (bits(maske) ?? 32) < 31 && istMaske(maske) && ip !== netzVon(ip, maske) && ip !== rundruf(ip, maske);
export const istMac = (x: unknown): x is string => typeof x === 'string' && /^[0-9a-f]{2}(:[0-9a-f]{2}){5}$/.test(x);
/** 02 am Anfang: selbst vergeben, gehört keinem Hersteller. */
export const neueMac = (zufall: () => number) => '02:' + Array.from({ length: 5 }, () => Math.floor(zufall() * 256).toString(16).padStart(2, '0')).join(':');
export const istName = (x: unknown): x is string => typeof x === 'string' && x.length <= 80 && /^[a-z0-9äöüß]([a-z0-9äöüß-]*[a-z0-9äöüß])?(\.[a-z0-9äöüß]([a-z0-9äöüß-]*[a-z0-9äöüß])?)*$/.test(x);
/** Ohne die Einschränkung auf die Schlüssel, die Object.hasOwn mitbringt. */
export const hat = (o: object, k: string): boolean => Object.hasOwn(o, k);
