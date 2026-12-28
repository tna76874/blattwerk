/** Python-Pakete, die Blattwerk selbst mitliefert (public/python): je Modul die Pakete aus pyodide-lock.json, Abhängigkeiten zuerst. */
export const PAKETE: Record<string, string[]> = { peewee: ['peewee'], playhouse: ['peewee'], sqlalchemy: ['typing-extensions', 'sqlalchemy'] };
/** Welche davon braucht dieser Quelltext? */
export const pakete = (code: string): string[] => [...new Set([...code.matchAll(/^[ \t]*(?:from|import)[ \t]+(peewee|playhouse|sqlalchemy)\b/gm)].flatMap(m => PAKETE[m[1]]))];
