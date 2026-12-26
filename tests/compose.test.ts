import { readFileSync } from 'node:fs';
import { load } from 'js-yaml';
import { describe, expect, it } from 'vitest';
// Das Beispiel in docs/compose verknüpft Blattwerk und Treffpunkt über dieselben zwei Namen. Hier fällt auf, wenn es auseinanderläuft.
const lies = (n: string) => readFileSync('docs/compose/' + n, 'utf8');
type Dienst = { environment: Record<string, string>; volumes?: string[]; ports?: string[] };
const dienste = (n: string) => (load(lies(n)) as { services: Record<string, Dienst> }).services;
describe('Beispiel für Blattwerk mit Treffpunkt', () => {
  it('jede Einstellung steht in .env.beispiel, und keine zu viel', () => {
    const da = [...lies('.env.beispiel').matchAll(/^([A-Z_]+)=/gm)].map(m => m[1]).sort();
    const noetig = [...new Set([...(lies('compose.yaml') + lies('compose.traefik.yaml')).matchAll(/\$\{([A-Z_]+)/g)].map(m => m[1]))].sort();
    expect(da).toEqual(noetig);
  });
  it('beide kennen einander', () => {
    const d = dienste('compose.yaml');
    expect(d.blattwerk.environment.BLATTWERK_TREFFPUNKT).toMatch(/^\$\{TREFF_HOST/); expect(d.treffpunkt.environment.TREFF_DOMAIN).toMatch(/^\$\{TREFF_HOST/); expect(d.treffpunkt.environment.TREFF_WEBSEITEN).toMatch(/^https:\/\/\$\{BLATT_HOST/);
  });
  it('nur der Proxy ist von außen erreichbar', () => { const d = dienste('compose.yaml'); expect(Object.keys(d).filter(n => d[n].ports)).toEqual(['caddy']); for (const n of Object.keys(d).filter(x => x !== 'caddy')) expect(lies('Caddyfile')).toContain(`reverse_proxy ${n}:8080`); });
});
