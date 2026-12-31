/** Name der Plattform: nur hier ändern. */
export const NAME = 'Blattwerk';
export const LEITSATZ = 'Papier & Pixel';
/** Adresse der Website für Einladungen, die auf dem Entwicklungsserver entstehen. Sonst zählt immer die Adresse, unter der die Seite gerade läuft. Kommt beim Bauen aus public/CNAME oder aus der Umgebungsvariable BLATTWERK_SEITE (vite.config.ts). */
declare const __SEITE__: string;
export const SEITE = __SEITE__;
declare const __COMMIT__: string;
/** Commit, aus dem diese Website gebaut ist, sonst leer. */
export const COMMIT = __COMMIT__;
