import { describe, expect, it } from 'vitest'; import { existsSync, readdirSync, readFileSync } from 'node:fs'; import { liesHeft, ziehe } from '../src/ueben/ziehen'; import { skizze } from '../src/ueben/skizze'; import { md } from '../src/md'; import { frageVon } from '../src/los/antworten';
const hefte = readdirSync('training', { recursive: true }).map(String).filter(f => /^[a-z-]+\/(?:\d+|J[12])\.yaml$/.test(f) && existsSync('training/' + f) && readFileSync('training/' + f, 'utf8').includes('(skizze:'));
const zufall = (s: number) => () => { s = (s + 0x6d2b79f5) | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
describe('Zeichnungen in Aufgaben', () => {
  it('Beschreibung wird vorgelesen, Fehler zeigen nur die Beschreibung', () => {
    expect(md('Lies ab. ![Pfeil auf 2,5](skizze:strahl?x=−5;5&p=A:2,5)')).toMatch(/<svg class="skizze"[^>]*role="img" aria-label="Pfeil auf 2,5"/);
    for (const x of ['gibtsnicht?a=1', 'strahl?x=0', 'saeulen?d=Mo:viel', 'kreis?n=4', 'box?x=0;9&d=a:1:2', '__proto__?x=1']) { const s = skizze(x, 'Bild <b>'); expect(s, x).toContain('skizzenfehler'); expect(s).toContain('[Bild &#60;b&#62;]'); expect(s).not.toContain('<b>'); }
    expect(skizze('strahl?x=0;9&p=<script>:3', 'x')).not.toContain('<script>');
  });
  it('Antworten als Bilder bleiben Antworten', () => {
    const v = { s: 1, t: 'x', fragen: [['Welcher?', '![steigt](skizze:graph?x=0;4&y=0;4&f=x)', '![fällt](skizze:graph?x=0;4&y=0;4&f=4-x)', '![bleibt](skizze:graph?x=0;4&y=0;4&f=0*x+2)', '!Erklärung']] } as unknown as Parameters<typeof ziehe>[0], u = ziehe(v, zufall(3)).u as unknown as { optionen: string[]; richtig: number };
    expect(u.optionen).toHaveLength(3); expect(u.optionen[u.richtig]).toContain('steigt');
  });
  it.each(hefte)('%s: jede Zeichnung gelingt', f => {
    for (const [nr, V] of Object.entries(liesHeft(readFileSync('training/' + f, 'utf8')))) for (const [i, v] of V.entries()) { if (!JSON.stringify(v).includes('(skizze:')) continue; for (let s = 1; s <= 25; s++) { const { u } = ziehe(v, zufall(s * 7919)), q = u as unknown as { optionen?: string[] }; for (const t of [frageVon(u), ...(q.optionen ?? [])]) { if (!t.includes('skizze:')) continue; const h = md(t), n = t.split('](skizze:').length - 1; expect(h.split('<svg class="skizze"').length - 1, `${f} ${nr} ${i}: ${t} ${/data-fehler="[^"]*"/.exec(h)?.[0] ?? ''}`).toBe(n); expect(h, `${f} ${nr} ${i}`).not.toMatch(/aria-label="[^"]*[{}]/); } } }
  }, 60000);
});
