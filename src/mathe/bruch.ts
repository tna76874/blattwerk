/** Genaue Brüche [Zähler, Nenner], gekürzt und mit positivem Nenner, dazu lineare Terme als LaTeX. */
export type Bruch = readonly [number, number];
const ggt = (a: number, b: number): number => b ? ggt(b, a % b) : Math.abs(a) || 1;
export const bruch = (z: number, n = 1): Bruch => { while (!Number.isInteger(z) || !Number.isInteger(n)) { z = Math.round(z * 1e6) / 1e5; n = Math.round(n * 1e6) / 1e5; } const t = ggt(z, n) * (n < 0 ? -1 : 1); return [z / t || 0, n / t]; };
export const plus = (a: Bruch, b: Bruch) => bruch(a[0] * b[1] + b[0] * a[1], a[1] * b[1]);
export const mal = (a: Bruch, b: Bruch) => bruch(a[0] * b[0], a[1] * b[1]);
export const durch = (a: Bruch, b: Bruch) => bruch(a[0] * b[1], a[1] * b[0]);
export const gleich = (a: Bruch, z: number) => a[0] === z && a[1] === 1;
const betrag = ([z, n]: Bruch) => n === 1 ? String(Math.abs(z)) : `\\frac{${Math.abs(z)}}{${n}}`;
export const tex = (a: Bruch) => (a[0] < 0 ? '-' : '') + betrag(a);
/** Vielfaches von x: x, −x, 3x, 2/3 x */
export const texX = (a: Bruch) => (a[0] < 0 ? '-' : '') + (Math.abs(a[0]) === 1 && a[1] === 1 ? '' : betrag(a)) + 'x';
/** a·x + b */
export const linear = (a: Bruch, b: Bruch) => !a[0] ? tex(b) : texX(a) + (b[0] ? (b[0] < 0 ? ' - ' : ' + ') + betrag(b) : '');
