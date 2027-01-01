// Was Blattwerk am Quelltext der Simulatoren ändert: [Datei, wozu, Original, Ersatz]. So wenig wie möglich, damit neue Fassungen passen.
// Sprache, Farben, Widerstand als Rechteck und Gatter nach IEC brauchen keine Änderung: Das sind Startoptionen (src/labor/simulatoren.ts).
const KREUZ = `        // Blattwerk: Lampe nach DIN EN 60617, Kreis mit Kreuz. Je heller, desto gelber.
        const hell = Math.max(0, Math.min(1, (this.temp - 800) / 1800)), k = this.bulbR * Math.SQRT1_2, b = this.bulb;
        g.setColor(\`rgb(255,\${Math.round(255 - 55 * hell)},\${Math.round(255 - 194 * hell)})\`);
        g.fillOval(b.x - this.bulbR, b.y - this.bulbR, this.bulbR * 2, this.bulbR * 2);
        g.setColor(hell > 0 ? '#000' : CircuitElm.whiteColor);
        CircuitElm.drawThickCircle(g, b.x, b.y, this.bulbR);
        CircuitElm.drawThickLine(g, new Point(b.x - k, b.y - k), new Point(b.x + k, b.y + k));
        CircuitElm.drawThickLine(g, new Point(b.x - k, b.y + k), new Point(b.x + k, b.y - k));
        this.updateDotCount();
        if (!this.isCreating()) {
            this.drawDots(g, this.point1, this.lead1!, this.curcount);
            this.drawDots(g, this.lead2!, this.point2, this.curcount);
        }
`;
const ALTE_LAMPE = `        g.setColor(this.getTempColor());
        g.fillOval(this.bulb.x - this.bulbR, this.bulb.y - this.bulbR, this.bulbR * 2, this.bulbR * 2);
        g.setColor(CircuitElm.whiteColor);
        CircuitElm.drawThickCircle(g, this.bulb.x, this.bulb.y, this.bulbR);
        this.setVoltageColor(g, v1);
        CircuitElm.drawThickLine(g, this.lead1!, this.filament[0]);
        this.setVoltageColor(g, v2);
        CircuitElm.drawThickLine(g, this.lead2!, this.filament[1]);
        this.setVoltageColor(g, (v1 + v2) * .5);
        CircuitElm.drawThickLine(g, this.filament[0], this.filament[1]);
        this.updateDotCount();
        if (!this.isCreating()) {
            this.drawDots(g, this.point1, this.lead1!, this.curcount);
            let cc = this.addCurCount(this.curcount, (this.dn - 16) / 2);
            this.drawDots(g, this.lead1!, this.filament[0], cc);
            cc = this.addCurCount(cc, this.filament_len);
            this.drawDots(g, this.filament[0], this.filament[1], cc);
            cc = this.addCurCount(cc, 16);
            this.drawDots(g, this.filament[1], this.lead2!, cc);
            cc = this.addCurCount(cc, this.filament_len);
            this.drawDots(g, this.lead2!, this.point2, this.curcount);
        }
`;
const LED = `    draw(g: Graphics): void {
        // Blattwerk: Leuchtdiode nach DIN EN 60617, Diode mit zwei Pfeilen. Sie leuchtet in ihrer Farbe.
        const m = this.ledCenter, n = Math.max(1, this.dn), ux = (this.x2 - this.x) / n, uy = (this.y2 - this.y) / n, px = uy, py = -ux;
        const w = Math.max(0, Math.min(1, 1 + .2 * Math.log(Math.max(1e-9, this.current / this.maxBrightnessCurrent))));
        if (w > 0) {
            g.setColor(\`rgba(\${[this.colorR, this.colorG, this.colorB].map(f => Math.round(f * 255)).join()},\${(w * .45).toFixed(2)})\`);
            g.fillOval(m.x - 20, m.y - 20, 40, 40);
        }
        super.draw(g);
        g.setColor(this.needsHighlight() ? CircuitElm.selectColor : CircuitElm.whiteColor);
        const punkt = (laengs: number, quer: number) => new Point(m.x + ux * laengs + px * quer, m.y + uy * laengs + py * quer);
        for (const a of [-5, 4]) {
            CircuitElm.drawThickLine(g, punkt(a, 12), punkt(a + 8, 23), 2);
            CircuitElm.drawThickLine(g, punkt(a + 8, 23), punkt(a + 7.5, 17.5), 2);
            CircuitElm.drawThickLine(g, punkt(a + 8, 23), punkt(a + 3, 20.5), 2);
        }
    }

    drawOriginal(g: Graphics): void {
        if (this.needsHighlight()`;
export const AENDERUNGEN = {
  schaltung: [
    ['LampElm.ts', 'Lampe als Kreis mit Kreuz', ALTE_LAMPE, KREUZ],
    ['LampElm.ts', 'Lampe sitzt auf der Leitung', 'const llen = 16;', 'const llen = 32;'],
    ['LampElm.ts', 'Größe der Lampe', 'this.bulbR = 20;', 'this.bulbR = 16;'],
    ['LampElm.ts', 'Mitte der Lampe', 'this.bulb = this.interpPoint(this.filament[0], this.filament[1], .5);', 'this.bulb = this.interpPoint(this.lead1!, this.lead2!, .5);'],
    ['LampElm.ts', 'keine Glühwendel', 'const br = this.filament_len - Math.sqrt(this.bulbR * this.bulbR - llen * llen);', 'const br = 0;'],
    ['LampElm.ts', 'neue Lampe passt zur Batterie (6 V, 2,4 W)', 'this.nom_pow  = 100;', 'this.nom_pow  = 2.4;'],
    ['LampElm.ts', 'neue Lampe passt zur Batterie (6 V, 2,4 W)', 'this.nom_v    = 120;', 'this.nom_v    = 6;'],
    ['LEDElm.ts', 'Leuchtdiode als Diode mit Pfeilen', `    draw(g: Graphics): void {
        if (this.needsHighlight()`, LED],
    ['LEDElm.ts', 'Linien für die Pfeile', 'import { Point } from "./Point";', 'import { Point } from "./Point";\nimport { CircuitElm } from "./CircuitElm";'],
    ['UIManager.ts', 'deutscher Hinweis', 'info[i++] = "(saved)";', 'info[i++] = Locale.LS("(saved)");'],
    ['UIManager.ts', 'deutscher Startknopf', `this.runStopButton = document.createElement('button');
        this.runStopButton.innerHTML = '<strong>RUN</strong>&nbsp;/&nbsp;Stop';`, `this.runStopButton = document.createElement('button');
        this.runStopButton.textContent = 'Anhalten';`],
    ['UIManager.ts', 'deutscher Startknopf', `            this.runStopButton.innerHTML = '<strong>RUN</strong>&nbsp;/&nbsp;Stop';`, `            this.runStopButton.textContent = 'Anhalten';`],
    ['UIManager.ts', 'deutscher Startknopf', `this.runStopButton.innerHTML = 'Run&nbsp;/&nbsp;<strong>STOP</strong>';`, `this.runStopButton.textContent = 'Weiterlaufen';`],
    ['UIManager.ts', 'kein Werbefeld in der Seitenleiste', `        this.iFrame = document.createElement('iframe');
        this.iFrame.src = 'iframe.html';
        this.iFrame.style.width = '100%';   // height: style.css (the rest of the sidebar)
        this.iFrame.scrolling = 'no';
        this.verticalPanel.appendChild(this.iFrame);
`, ''],
    ['main.ts', 'kein eigener Zwischenspeicher im Browser', `} else if (import.meta.env.PROD && 'serviceWorker' in navigator) {`, `} else if (import.meta.env.PROD && 'serviceWorker' in navigator && !location.pathname.includes('/simulatoren/')) {`],
    ['public/locale/locale_de.txt', 'deutscher Knopf', '\n"Reset"="Reset"', '\n"Reset"="Neustart"'],
    ['ExportAsUrlDialog.ts', 'kein Kurzlink-Dienst', 'static readonly shortRelaySupported = true;', 'static readonly shortRelaySupported: boolean = false; // Blattwerk: ohne fremden Dienst'],
  ],
  optik: [
    ['src/app/main.js', 'eigene Farben und Voreinstellungen', "import { app } from './services/app'", "import { app } from './services/app'\nimport { vorher, nachher } from './blattwerk.js'"],
    ['src/app/main.js', 'eigene Farben vor dem ersten Aufbau', '  app.initScene()\n', '  vorher()\n  app.initScene()\n'],
    ['src/app/main.js', 'Aufbauten von Blattwerk laden', '  app.initAppService()\n', '  app.initAppService()\n  nachher(app)\n'],
    ['src/app/components/Sidebar.vue', 'kein KI-Assistent: Knopf', `          <button
            type="button"
            class="sidebar-tab"
            :class="{ active: activeTab === 'ai' }"
            role="tab"
            :aria-selected="activeTab === 'ai'"
            @click="setActiveTab('ai')"
          >
            AI <sup class="sidebar-beta-badge">Beta</sup>
          </button>
`, ''],
    ['src/app/components/Sidebar.vue', 'kein KI-Assistent: Feld', `        <AiTab v-if="aiOpened" v-show="showSidebar && activeTab === 'ai'" />\n`, ''],
    ['src/app/components/Sidebar.vue', 'kein KI-Assistent: Programm', ", AiTab: defineAsyncComponent(() => import('./sidebar/AiTab.vue'))", ''],
    ['src/app/store/preferences.js', 'kein KI-Assistent: Einstellung', "['visual', 'code', 'ai']", "['visual', 'code']"],
    ['src/app/components/VirtualKeyboard.vue', 'deutsche Tasten', '>Ctrl</button>', '>Strg</button>'],
    ['src/app/components/VirtualKeyboard.vue', 'deutsche Tasten', '>Shift</button>', '>Umschalt</button>'],
    ['src/app/components/toolbar/SettingsList.vue', 'keine Adresse mitführen: Im Rahmen sieht man sie nicht', `  <ToggleControl
    :label="$t('simulator:settings.autoSyncUrl.title')"
    :popoverContent="$t('simulator:settings.autoSyncUrl.description')"
    v-model="autoSyncUrl"
    :layout="layout"
  />
`, ''],
    ['webpack.config.mjs', 'keine Quelltextkarten ausliefern', "devtool: isProduction ? 'source-map' : 'eval-source-map'", 'devtool: false'],
  ],
};
