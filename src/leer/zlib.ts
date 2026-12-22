/** Ersatz für node:zlib im Browser: Das Terminal lädt das Modul mit, packen und entpacken kann es dort nicht. */
const geht = (): never => { throw new Error('Packen und Entpacken geht im Browser nicht'); };
export const gunzipSync = geht, gzipSync = geht, constants = {};
