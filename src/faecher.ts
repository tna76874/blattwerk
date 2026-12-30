/** Neues Fach = ein Eintrag hier und ein Ordner katalog/<id>/<klasse>/. Alles andere ergibt sich daraus. */
export interface Fach { id: string; kuerzel: string; name: string; werkstatt: string; satz: string; symbol: string }
export const FAECHER: Fach[] = [
  { id: 'mathe', kuerzel: 'M', name: 'Mathe', werkstatt: 'Mathe-Werkstatt', satz: 'Graphen bewegen, Zahlen üben, Figuren ziehen', symbol: '<path d="M7 41V7M7 41h34" /><path d="M11 34C18 34 19 12 27 12s8 14 14 14" class="dick"/><circle cx="27" cy="12" r="3.6" class="voll"/>' },
  { id: 'informatik', kuerzel: '', name: 'Informatik', werkstatt: 'Informatik-Werkstatt', satz: 'Programmieren, Codes knacken, sicher im Netz', symbol: '<rect x="7" y="8" width="26" height="9" rx="3" class="voll"/><rect x="14" y="20" width="27" height="9" rx="3"/><rect x="7" y="32" width="20" height="9" rx="3" class="voll"/>' },
  { id: 'physik', kuerzel: 'P', name: 'Physik', werkstatt: 'Physik-Werkstatt', satz: 'Versuche am Bildschirm wiederholen', symbol: '<path d="M12 8v17a12 12 0 0 0 24 0V8h-8v17a4 4 0 0 1-8 0V8z"/><path d="M12 15h8M28 15h8" class="dick"/>' },
  { id: 'biologie', kuerzel: 'B', name: 'Biologie', werkstatt: 'Biologie-Werkstatt', satz: 'Lebewesen erkunden, Daten auswerten', symbol: '<path d="M8 40C8 20 20 8 40 8c0 20-12 32-32 32z"/><path d="M8 40 28 20M18 30v-9M18 30h9" class="dick"/>' },
  { id: 'chemie', kuerzel: 'C', name: 'Chemie', werkstatt: 'Chemie-Werkstatt', satz: 'Stoffe, Teilchen und Reaktionen verstehen', symbol: '<path d="M19 7v13L8 38a3 3 0 0 0 3 4h26a3 3 0 0 0 3-4L29 20V7"/><path d="M16 7h16M14 31h20" class="dick"/><circle cx="24" cy="36" r="2.4" class="voll"/>' },
  { id: 'deutsch', kuerzel: 'D', name: 'Deutsch', werkstatt: 'Deutsch-Werkstatt', satz: 'Texte verstehen, Sätze bauen, richtig schreiben', symbol: '<path d="M24 13C19 9 12 8 6 9v28c6-1 13 0 18 4 5-4 12-5 18-4V9c-6-1-13 0-18 4z"/><path d="M24 13v28M12 18h6M12 26h6M30 18h6M30 26h6" class="dick"/>' },
  { id: 'englisch', kuerzel: 'E', name: 'Englisch', werkstatt: 'Englisch-Werkstatt', satz: 'Lesen, sprechen, schreiben, die Welt verstehen', symbol: '<path d="M9 8h22a4 4 0 0 1 4 4v11a4 4 0 0 1-4 4H20l-8 7v-7H9a4 4 0 0 1-4-4V12a4 4 0 0 1 4-4z"/><path d="M13 15h14M13 20h9" class="dick"/><path d="M40 19a4 4 0 0 1 3 4v10a4 4 0 0 1-4 4h-1v5l-6-5h-8"/>' },
  { id: 'musik', kuerzel: 'N', name: 'Musik', werkstatt: 'Musik-Werkstatt', satz: 'Noten lesen, Klänge hören, selbst musizieren', symbol: '<path d="M19 36V13l20-5v23M19 20l20-5" class="dick"/><circle cx="14" cy="36" r="5" class="voll"/><circle cx="34" cy="31" r="5" class="voll"/>' },
  { id: 'geografie', kuerzel: 'G', name: 'Geografie', werkstatt: 'Geografie-Werkstatt', satz: 'Karten lesen, Räume verstehen, Zukunft gestalten', symbol: '<circle cx="24" cy="24" r="17"/><path d="M7 24h34M24 7c-11 10-11 24 0 34c11-10 11-24 0-34" /><path d="M10 15h28M10 33h28" class="dick"/>' },
  { id: 'gemeinschaftskunde', kuerzel: 'GK', name: 'Gemeinschaftskunde', werkstatt: 'Demokratie-Werkstatt', satz: 'Mitreden, abwägen, mitentscheiden', symbol: '<path d="M7 23h34v18H7zM4 23h40"/><path d="M18 23V7h12v16"/><path d="M20 14l3 3 5-6M18 30h12" class="dick"/>' },
  { id: 'geschichte', kuerzel: 'GE', name: 'Geschichte', werkstatt: 'Zeit-Werkstatt', satz: 'Spuren lesen, Ursachen finden, urteilen', symbol: '<path d="M12 6h24M12 42h24M15 6c0 10 5 12 9 18 4-6 9-8 9-18M15 42c0-10 5-12 9-18 4 6 9 8 9 18"/><path d="M18 38c2-4 4-5 6-5s4 1 6 5z" class="voll"/><path d="M24 25v5" class="dick"/>' },
  { id: 'wbs', kuerzel: 'WB', name: 'WBS', werkstatt: 'Wirtschafts-Werkstatt', satz: 'Wirtschaft verstehen, Berufe entdecken, entscheiden', symbol: '<path d="M8 20l3-11h26l3 11"/><path d="M8 20a4 4 0 0 0 8 0a4 4 0 0 0 8 0a4 4 0 0 0 8 0a4 4 0 0 0 8 0" class="dick"/><path d="M11 25v15h26V25M27 40V30h6v10"/><circle cx="18.500" cy="32" r="4" class="voll"/>' },
  { id: 'ethik', kuerzel: 'ET', name: 'Ethik', werkstatt: 'Ethik-Werkstatt', satz: 'Nachdenken, Gründe prüfen, gut miteinander leben', symbol: '<path d="M24 8v32M15 40h18M9 14h30"/><path d="M9 14 4 27a5 5 0 0 0 10 0zM39 14l-5 13a5 5 0 0 0 10 0z" class="dick"/><circle cx="24" cy="8" r="3.600" class="voll"/>' },
];
export const fach = (id: string) => FAECHER.find(f => f.id === id);
export interface Ort { fach: string; klasse: string; nr: string; teil?: number }
/** „7-2.3“, „M7-3.1“, „E8-2.1“, „PJ1-2.1“, „GK9-1.2“, „ET5-1.1“ und mit Übung „7-2.3-4“. Ohne Buchstabe: Informatik (so steht es auf den Blättern). */
export function liesNummer(s: string): Ort | null {
  const m = s.trim().replace(/\s/g, '').toUpperCase().replace(/^BLATT/, '').replace(',', '.').match(/^([A-Z]{0,2}?)(J?\d+)-(\d+\.\d+)[AB]?(?:-(\d+))?$/); if (!m) return null;
  const f = FAECHER.find(x => x.kuerzel === (m[1] === 'I' ? '' : m[1])); return f ? { fach: f.id, klasse: m[2], nr: m[3], teil: m[4] ? Number(m[4]) : undefined } : null;
}
export const nummer = (o: Ort) => `${fach(o.fach)?.kuerzel ?? ''}${o.klasse}-${o.nr}${o.teil ? '-' + o.teil : ''}`;
