/** Räumt den Spielstand von Luanti (src/luanti/lager.ts) mit weg, wenn eine Gruppe von diesem Gerät verschwindet. */
export const vergissWelt = (gruppe: string) => { try { indexedDB.deleteDatabase('blattwerk-welt-' + gruppe); } catch { /* keine Datenbank */ } };
