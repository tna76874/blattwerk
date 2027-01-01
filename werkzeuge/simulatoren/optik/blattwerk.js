// Verbindung zwischen Blattwerk und der Ray Optics Simulation: Aufbau laden und in die freie Fläche unter der Werkzeugleiste einpassen.
window.blattwerk = {
  lade({ b, h, ...aufbau }) {
    const oben = document.getElementById('toolbar').offsetHeight, rand = 16, W = innerWidth - 2 * rand, H = Math.max(120, innerHeight - oben - 2 * rand), scale = Math.floor(Math.min(W / b, H / h, 2) * 100) / 100;
    document.getElementById('textarea1').value = JSON.stringify({ version: 2, mode: 'light', rayDensity_light: .1, rayDensity_images: 1, observer: null, ...aufbau, scale, origin: { x: rand + (W - b * scale) / 2, y: oben + rand + (H - h * scale) / 2 } });
    JSONInput(); createUndoPoint(); toolbtn_clicked('');
    const t = window.toolBarViewModel; t.tools.selected('Move View'); t.zoom.value(Math.round(scale * 100));
  },
};
// Auf schmalen Bildschirmen liegt die Werkzeugleiste hinter einem Knopf, sonst bliebe kein Platz für den Aufbau.
addEventListener('load', () => {
  const k = document.createElement('button'), leiste = document.getElementById('toolbar'); k.id = 'klappe'; k.type = 'button'; k.textContent = '☰ Werkzeuge'; k.setAttribute('aria-expanded', 'false');
  const zeig = an => { leiste.classList.toggle('offen', an); k.setAttribute('aria-expanded', String(an)); }; k.onclick = () => zeig(!leiste.classList.contains('offen')); leiste.prepend(k);
  document.addEventListener('pointerdown', e => { if (e.target instanceof HTMLCanvasElement) zeig(false); });
});
addEventListener('load', () => { $('#help').trigger('click'); });   // Erklärfenster erst auf Wunsch, sonst verdecken sie den Aufbau
