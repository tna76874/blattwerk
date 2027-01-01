// Verbindung zwischen Blattwerk und der Ray Optics Simulation. Der Bau legt diese Datei als src/app/blattwerk.js in die Kopie, main.js ruft beide Teile auf.
import Scene from '../core/Scene.js'
import './blattwerk.css'
const f = (hex, a) => { const [r, g, b] = [1, 3, 5].map(i => parseInt(hex.slice(i, i + 2), 16) / 255); return a === undefined ? { r, g, b } : { r, g, b, a } }, DUNKEL = '#17324d', GRAU = '#52687c', LICHT = '#d9560a', BLAU = '#1f5fc4'
/** Heller Grund wie auf Papier. Was sich unterscheiden muss, unterscheidet sich auch ohne Farbe: durch Strichelung, Breite oder Größe. */
const FARBEN = {
  background: { color: f('#ffffff') }, ray: { color: f(LICHT) }, extendedRay: { color: f(GRAU), dash: [7, 5] }, forwardExtendedRay: { color: f(GRAU), dash: [1, 5] }, observedRay: { color: f(BLAU) },
  realImage: { color: f('#1c7a46'), size: 8 }, virtualImage: { color: f('#8a3ab9'), size: 5 }, virtualObject: { color: f(GRAU), size: 3 }, grid: { color: f(BLAU, .22), dash: [] }, observer: { color: f(BLAU) },
  sourcePoint: { color: f('#b3261e', 1), size: 7 }, directionPoint: { color: f('#b3261e', 1), size: 5 }, centerPoint: { color: f('#b3261e', 1), size: 5 }, lightSource: { color: f('#1c7a46', 1), size: 8 }, beamShield: { color: f(GRAU, 1), width: 3 }, colorSourceCenter: { color: f(DUNKEL, 1) },
  mirror: { color: f(DUNKEL, 1), width: 3 }, beamSplitter: { color: f(BLAU, 1), width: 2 }, idealCurveCenter: { color: f(DUNKEL, 1), size: 3 }, idealCurveArrow: { color: f(BLAU, 1), size: 12 }, glass: { color: f(BLAU) }, glassAbsorption: { color: f('#b3261e') },
  blocker: { color: f('#3b2a1e', 1), width: 6 }, diffractionGrating: { color: f('#7a4a12', 1) }, detector: { color: f(GRAU, 1), width: 2 }, detectorText: { color: f(DUNKEL, 1) }, irradMap: { color: f(BLAU, 1) }, irradMapBorder: { color: f(DUNKEL, 1) },
  ruler: { color: f(GRAU, 1) }, rulerText: { color: f(DUNKEL, 1) }, decoration: { color: f(DUNKEL, 1) }, handlePoint: { color: f(GRAU, 1) }, handleArrow: { color: f(DUNKEL, 1) }, customSurface: { color: f('#8a3ab9', 1) },
}
/** Vor dem ersten Aufbau: Farben und Voreinstellungen */
export function vorher() {
  const t = Scene.serializableDefaults.theme; for (const [k, v] of Object.entries(FARBEN)) { if (!t[k]) throw new Error('Farbe unbekannt: ' + k); Object.assign(t[k], v) }
  try { if (localStorage.getItem('rayOpticsHelp') === null) localStorage.setItem('rayOpticsHelp', 'off') } catch { /* ohne Speicher gilt der Standard */ }      // Erklärungen erst auf Wunsch, sonst verdecken sie den Aufbau
}
/** Danach: window.blattwerk.lade({ b, h, objs, … }) setzt einen Aufbau auf eine Fläche b × h in die Mitte unter die Werkzeugleiste. */
export function nachher(app) {
  window.onbeforeunload = null      // keine Rückfrage beim Verlassen der Seite
  let jetzt = null
  const passe = ({ b, h }) => {
    // lengthScale: auf kleinen Bildschirmen Linien, Punkte und Schrift größer, sonst sind sie nicht zu sehen
    const oben = Math.max(...['toolbar', 'toolbar-mobile'].map(i => document.getElementById(i)?.offsetHeight ?? 0)), rand = 16, W = innerWidth - 2 * rand, H = Math.max(120, innerHeight - oben - 2 * rand - 24), scale = Math.min(W / b, H / h, 2)
    return { scale, lengthScale: Math.max(1, Math.round(7 / scale) / 10), origin: { x: rand + (W - b * scale) / 2, y: oben + rand + (H - h * scale) / 2 } }
  }
  const setze = () => {
    const { b, h, ...aufbau } = jetzt, auf100 = (x, sonst) => Math.ceil((x || sonst) / 100) * 100      // genau die Fläche, die das Programm annimmt: Sonst skaliert es beim Laden noch einmal
    app.editor.loadJSON(JSON.stringify({ version: 2, mode: 'light', rayDensity_light: .1, rayDensity_images: 1, observer: null, ...aufbau, ...passe(jetzt), width: auf100(app.scene.width, 1500), height: auf100(app.scene.height, 900) }))
    app.editor.onActionComplete()
  }
  // Vollbild oder gedrehtes Handy: neu einpassen, ohne den Aufbau anzufassen
  let warte; addEventListener('resize', () => { clearTimeout(warte); warte = setTimeout(() => { if (jetzt) { Object.assign(app.scene, passe(jetzt)); app.simulator.updateSimulation() } }, 150) })
  window.blattwerk = { lade(a) { jetzt = a; setze() }, app }
}
