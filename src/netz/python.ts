/** Was das Python-Modul „klassennetz“ im Browser braucht. Python läuft in einem eigenen Arbeiter und fragt hier nach. */
import { imRaum, netz } from './netz';
export function netzFuerPython() {
  const da: { von: string; text: string }[] = []; let ab: (() => void) | null = null, wach: (() => void) | null = null;
  const tu = async (art: string, d: Record<string, unknown>): Promise<unknown> => {
    const s = await imRaum(); ab ??= netz.hoere(neu => { for (const { n } of neu) if (n?.dienst === 'text' && n.von !== netz.ich) { da.push({ von: n.von, text: n.inhalt ?? '' }); wach?.(); } });
    if (art === 'stand') return { ich: s.ich, namen: s.raum.mitglieder.filter(m => m.pub).map(m => m.name) }; if (art === 'sende') return void await netz.sende(String(d.an), 'text', String(d.text)); if (art === 'ping') return netz.ping(String(d.ziel));
    if (!da.length) await new Promise<void>(r => { const uhr = setTimeout(r, Math.min(600, Math.max(0, Number(d.warte))) * 1000); wach = () => { clearTimeout(uhr); r(); }; }); wach = null; return da.shift() ?? null;
  };
  return { frage: async (art: string, d: string) => { try { return JSON.stringify({ wert: await tu(art, JSON.parse(d) as Record<string, unknown>) }); } catch (e) { return JSON.stringify({ fehler: (e as Error).message }); } }, ende: () => { ab?.(); ab = null; wach?.(); } };
}
