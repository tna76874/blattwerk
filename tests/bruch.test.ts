import { expect, it } from 'vitest'; import { bruch, durch, linear, mal, plus, texX } from '../src/mathe/bruch';
it('rechnet genau und kürzt', () => { expect(bruch(6, -4)).toEqual([-3, 2]); expect(bruch(0, -5)).toEqual([0, 1]); expect(bruch(1.5)).toEqual([3, 2]); expect(plus([1, 3], [1, 6])).toEqual([1, 2]); expect(mal([2, 3], [3, 1])).toEqual([2, 1]); expect(durch([8, 1], [3, 1])).toEqual([8, 3]); });
it.each([[1, 0, 'x'], [-1, 2, '-x + 2'], [3, -4, '3x - 4'], [0, 0, '0'], [0, -7, '-7'], [2, 0, '2x']])('%d x + %d', (a, b, t) => expect(linear(bruch(a), bruch(b))).toBe(t));
it('Brüche als LaTeX', () => { expect(linear([-1, 3], [8, 3])).toBe('-\\frac{1}{3}x + \\frac{8}{3}'); expect(texX([1, 2])).toBe('\\frac{1}{2}x'); });
