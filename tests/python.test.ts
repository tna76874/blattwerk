import { describe, expect, it } from 'vitest';
import { lies } from '../src/python/lesen'; import { schreibe } from '../src/python/schreiben';
import { starte } from '../src/uebungen/pruefen'; import { GitterWelt, LeereWelt, TurtleWelt, gleichesBild } from '../src/umgebung/welten';
const aus = (t: string, e: string[] = []) => starte(t, new LeereWelt(), e);
describe('Python-Teilmenge', () => {
  it.each([
    ['print(2 + 3 * 4, 7 // 2, 7 % 3, 7 / 2, 2 ** 3 ** 2, -2 ** 2)', '14 3 1 3.5 512 -4'], ['print(6 / 2, 0.1 + 0.2, -7 // 2, -7 % 3)', '3.0 0.30000000000000004 -4 2'], ["print('a' * 3 + str(5), 'Ab'.lower())", 'aaa5 ab'],
    ['for i in range(2, 9, 3):\n    print(i)', '2\n5\n8'], ['i = 5\nwhile i < 8:\n    i += 1\n    if i == 7:\n        continue_ = 1\n    elif i > 7:\n        print("gross")\n    else:\n        print(i)', '6\ngross'],
    ['def f(a, b):\n    return a * b\nprint(f(3, 4))', '12'], ["print(format(18, '07b'), f'{3.14159:.2f} {2+1}', ord('B'), chr(97))", '0010010 3.14 3 66 a'], ['print(3 == 3.0, not 1 > 2 and True, "a" in "Hallo")', 'True True True'],
    ['l = [1, 2]\nl.append(3)\nprint(l, l[-1], len(l), max(l))', '[1, 2, 3] 3 3 3'], ["for b in 'Hi':\n    print(b)", 'H\ni'],
  ])('%s', (t, s) => { expect(aus(t)).toBe(s); expect(aus(schreibe(lies(t)).text)).toBe(s); });
  it('Eingabe', () => expect(aus("n = int(input('?'))\nprint(n + 1)", ['4'])).toBe('5'));
  it.each([['print(3 + "a")', 'nicht mit +'], ['if 3 = 4:\n    pass', '=='], ['for i in range(3)\n    print(i)', 'Doppelpunkt'], ['for i in range(3):\nprint(i)', 'eingerückt'], ['print(x)', 'gibt es noch nicht'], ['while True:\n    pass', 'Endlosschleife'], ['prnt(3)', 'gibt es nicht'], ['print("a)', 'Anführungszeichen'], ['print((1+2)', 'Klammer']])('Fehler %s', (t, s) => expect(() => aus(t)).toThrow(s));
  it('Klammern bleiben richtig', () => { for (const t of ['a = (1 + 2) * 3', 'a = 1 - (2 - 3)', 'a = (-2) ** 2', 'a = not (x and y)', 'a = 2 ** -1', 'a = (x > 1) == True']) expect(schreibe(lies(t)).text.trim()).toBe(t); });
});
describe('Welten', () => {
  const t = (c: string) => { const w = new TurtleWelt(); starte(c, w); return w.strecken; };
  it('Quadrat rechts- oder linksherum', () => { const a = t('for i in range(4):\n    turtle.forward(60)\n    turtle.left(90)'); expect(gleichesBild(a, t('turtle.left(90)\nfor i in range(4):\n    turtle.forward(60)\n    turtle.right(90)'))).toBe(true); expect(gleichesBild(a, t('for i in range(3):\n    turtle.forward(60)\n    turtle.left(90)'))).toBe(false); });
  it('Roboter', () => { const w = new GitterWelt(['>.*#', '..Z.']); starte('while vorne_frei():\n    vor()\nnimm()\nrechts()\nvor()', w); expect(w.offen()).toBeNull(); expect(() => starte('vor()', w)).toThrow('Wand'); });
});
