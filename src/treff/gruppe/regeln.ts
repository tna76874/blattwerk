/** Anwendungen, die die Leitung erst einschalten muss. Fehlt der Eintrag, sind sie aus: auch in Gruppen, die es schon länger gibt. */
export const ERST_AUS = ['internet', 'luanti'];
export const geht = (dienste: Record<string, boolean>, app: string) => { const s = app === 'luanti-welt' ? 'luanti' : app; return ERST_AUS.includes(s) ? dienste[s] === true : dienste[s] !== false; };
