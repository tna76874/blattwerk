import { readFileSync } from 'node:fs';
import { load } from 'js-yaml';
import { describe, expect, it } from 'vitest';
// Das Beispiel in docs/compose verknüpft Blattwerk und Treffpunkt über dieselben zwei Namen. Hier fällt auf, wenn es auseinanderläuft.
const lies = (n: string) => readFileSync('docs/compose/' + n, 'utf8');
type Dienst = { environment: Record<string, string>; volumes?: string[]; ports?: string[]; networks?: string[]; network_mode?: string };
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
  it('den eigenen Luanti-Server erreicht nur der Treffpunkt', () => {
    const o = load(lies('compose.luanti.yaml')) as { services: Record<string, Dienst>; networks: Record<string, { internal?: boolean } | null> }, l = o.services.luanti;
    expect(l.ports).toBeUndefined(); expect(l.network_mode).toBeUndefined(); expect(l.networks).toEqual(['spiel']); expect(o.networks).toEqual({ spiel: { internal: true } });
    for (const n of ['compose.yaml', 'compose.traefik.yaml', 'compose.luanti.yaml']) for (const [name, d] of Object.entries(dienste(n))) if (d.networks?.includes('spiel')) expect(['treffpunkt', 'luanti']).toContain(name);
    expect(o.services.treffpunkt.networks).toEqual(['default', 'spiel']); expect(o.services.treffpunkt.environment.TREFF_LUANTI).toMatch(/\| luanti:30000 \| intern$/);
    const c = readFileSync('docs/compose/luanti/luanti.conf', 'utf8'); expect(c).toMatch(/^disallow_empty_password = true$/m); expect(c).toMatch(/^server_announce = false$/m);
  });
});
