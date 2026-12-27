/** Alles, was man in einer Gruppe tun kann. Eine neue Anwendung ist eine Datei in diesem Ordner und eine Zeile in dieser Liste: Dann hat sie einen Reiter in
 *  jeder Gruppe und einen Schalter unter „Regeln“. Ihre Daten legt sie mit treff.db(id) in die gemeinsame Datenbank (../gruppe/datenbank.ts). */
import { post } from '../../netz/postfach'; import { chat, geraete, reise, spiel, type Teil, web } from '../../netz/seite'; import type { Eintrag } from '../../main'; import { runden } from '../runde'; import { pinnwand } from './pinnwand'; import { netzwerkTeil } from './netzwerk'; import { luantiTeil } from './luanti';
export interface Anwendung { /** Zugleich der Name des Fachs in der Datenbank und des Schalters. */ id: string; titel: string; /** Erklärung am Schalter. */ text?: string; /** Ohne Schalter, immer da. */ immer?: true; baue(liste: Eintrag[]): Teil & { auf?: (id: string) => void } }
export const ANWENDUNGEN: Anwendung[] = [
  { id: 'runden', titel: 'Zusammen üben', immer: true, baue: l => { const r = runden(l); return { el: r.el, neu: r.neu, zahl: r.zahl, auf: r.auf }; } },
  { id: 'chat', titel: 'Chat', baue: chat },
  { id: 'mail', titel: 'E-Mail', baue: post },
  { id: 'pinnwand', titel: 'Pinnwand', text: 'Zettel für die ganze Gruppe', baue: pinnwand },
  { id: 'spiel', titel: 'Spiel', text: 'Vier gewinnt', baue: spiel },
  { id: 'web', titel: 'Webseiten', text: 'Jedes Gerät kann Webserver sein.', baue: web },
  { id: 'netzwerk', titel: 'Netzwerk', text: 'Rechner, Switches und Router bauen und sich gegenseitig anpingen', baue: netzwerkTeil },
  { id: 'luanti', titel: 'Luanti', text: 'Gemeinsam in einer Welt aus Blöcken bauen. Aus, bis du es einschaltest. Schaltest du aus, enden laufende Spiele sofort.', baue: luantiTeil },
  { id: 'reise', titel: 'Was reist durchs Netz?', immer: true, baue: () => reise() },
  { id: 'geraete', titel: 'Geräte', immer: true, baue: geraete },
];
/** Schalter, zu denen kein eigener Reiter gehört. */
export const WEITERE: [string, string, string][] = [['duell', 'Duelle', 'Schülerinnen und Schüler fordern sich gegenseitig heraus.'], ['text', 'Python und Terminal', 'Texte zwischen eigenen Programmen schicken'], ['internet', 'Weg ins Internet', 'git-Projekte laden über deinen Computer. Dafür müssen das Treffpunkt-Programm und diese Seite bei dir offen sein.']];
/** Was nicht ausdrücklich ausgeschaltet ist, geht. Den Weg ins Internet und Luanti muss man einschalten. */
export { geht as erlaubt } from '../gruppe/regeln';
