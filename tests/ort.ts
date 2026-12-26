import { readFileSync } from 'node:fs';
/** Adresse, auf der das Lernmodell öffnet. Auf localhost tut es das nicht, die Website selbst ist immer dabei. */
export const ORT = readFileSync('public/CNAME', 'utf8').trim();
