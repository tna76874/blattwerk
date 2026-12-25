/** Merkt sich das Netz, das in diesem Tab gerade läuft, damit auch das Terminal von Blattwerk hineinkommt. Absichtlich winzig: Wer kein Netz hat, lädt sonst nichts. */
export interface Zugang { /** Erster Rechner mit Adresse, von dem aus die Befehle laufen. */ name: string; fuehre(zeile: string): Promise<string> }
export const laufend: { zugang: () => Zugang | null } = { zugang: () => null };
