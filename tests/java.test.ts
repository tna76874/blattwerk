import { describe, expect, it } from 'vitest'; import { baue, meldung, zerlege } from '../src/notizbuch/java';
const arten = (q: string) => zerlege(q).map(s => s.art + (s.name ? ':' + s.name : ''));
describe('Java-Zellen zerlegen', () => {
  it('trennt Klassen, Methoden und Anweisungen', () => {
    expect(arten('import java.util.*;\nclass A { int x; }\npublic abstract class B extends A { void f() { } }\nint plus(int a, int b) { return a + b; }\nstatic int n = 3;\nint[] z = {1, 2};\nif (n > 2) { n++; } else { n--; }\nSystem.out.println(plus(1, 2));')).toEqual(['import', 'typ:A', 'typ:B', 'glied:plus', 'glied', 'anweisung', 'anweisung', 'anweisung', 'anweisung']);
    expect(arten('String s = "} class X {"; // class Y {\n/* ; */ char c = \'}\';')).toEqual(['anweisung', 'anweisung']); expect(arten('record P(int x, int y) { }\nenum F { ROT }\nList<String> namen(Map<String, Integer> m) throws Exception { return null; }')).toEqual(['typ:P', 'typ:F', 'glied:namen']);
  });
  it('behält den Strichpunkt nach geschweiften Klammern', () => { const l = baue('int[] x = {1, 2};\nRunnable r = () -> { x[0]++; };\nr.run();\nSystem.out.println(x[0]);').dateien.get('Zelle')!; expect(l).toContain('int[] x = {1, 2};'); expect(l).toContain('x[0]++; };'); });
  it('behält die Zeilen in jeder Datei', () => {
    const p = baue('class A {\n  int x;\n}\nvoid gruss() {\n}\ngruss();'); expect(p.dateien.get('A')!.split('\n')[1]).toBe('  int x;'); expect(p.dateien.get('ZelleMethoden')!.split('\n')[3]).toContain('static void gruss()'); expect(p.dateien.get('Zelle')!.split('\n')[5]).toContain('gruss();'); expect(p.start).toBe('Zelle.los()');
  });
  it('findet den Start', () => {
    expect(baue('public class Main { public static void main(String[] a) { } }').start).toBe('Main.main(new String[0])'); expect(baue('class A { }').start).toBeNull(); expect(baue('void main() { }').dateien.get('Zelle')).toContain('main();'); expect(baue('A a = new A();', new Map([['A', 'class A { }']])).dateien.has('A')).toBe(true);
  });
  it('zeigt den Wert eines Ausdrucks am Ende', () => {
    const l = (q: string) => baue(q).dateien.get('Zelle')!; expect(l('int a = 7;\na / 2')).toContain('System.out.println(a / 2);'); expect(l('a == 3')).toContain('println(a == 3)'); for (const q of ['int x = 3', 'int x', 'a++;', 'System.out.println(3)']) expect(l(q)).not.toContain('println(' + q);
  });
  it('stellt den eigenen Scanner bereit und spricht in Meldungen von der Zelle', () => {
    expect([...baue('import java.util.Scanner;\nScanner s = new Scanner(System.in);').dateien.keys()]).toContain('Scanner'); expect(meldung(2, 'cannot find symbol\n  symbol:   variable x\n  location: class Zelle')).toBe('Zeile 2: cannot find symbol (variable x)'); expect(meldung(1, "';' expected")).toBe("Zeile 1: ';' expected");
  });
});
