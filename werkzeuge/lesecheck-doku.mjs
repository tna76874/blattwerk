/** Schreibt docs/LESECHECK.md aus src/los/checks.ts, damit Seite und Doku dasselbe sagen: node werkzeuge/lesecheck-doku.mjs */
import { writeFileSync } from 'node:fs'; import { resolve } from 'node:path'; import { runnerImport } from 'vite';
const { ANDERE, LESECHECKS, QUELLEN } = (await runnerImport(resolve('src/los/checks.ts'))).module;
const teil = c => `### ${c.name}\n\n${c.was}${c.beispiel ? ` Beispiel: ${c.beispiel}` : ''}\n\n${c.so}\n\n- Stützt sich auf: ${c.quellen.map(q => `[${q}](#quelle-${q.toLowerCase()})`).join(', ')}\n- Von uns festgelegt: ${c.eigen}\n`;
writeFileSync('docs/LESECHECK.md', `# Was „Wo stehe ich?“ neben dem Fach prüft

<!-- Erzeugt aus src/los/checks.ts mit „node werkzeuge/lesecheck-doku.mjs“. Nicht von Hand ändern. -->

**Das ist keine Diagnose.** Ob eine Lese-Rechtschreib-Störung vorliegt, klärt eine Fachperson. Quellen belegen, **was** sinnvoll zu prüfen ist. Die Grenzwerte haben wir festgelegt. In Blattwerk steht dasselbe unter \`#/stand/lesecheck\`.

## Der Lesecheck

Er zählt nie für das Fach. Alle bekommen zwei kurze Proben, bei Auffälligkeiten höchstens zehn. Einen Hinweis gibt es beim Lesen erst nach vier Proben (davon drei zum Lesen), beim Schreiben nach drei Proben zum Wortbild und einer zum Lesen, und nur, wenn sich das Lernmodell zu mindestens 90 % sicher ist. Sind viele der leichten Sätze falsch oder nutzt jemand oft eine andere Sprache, gibt es keinen Hinweis.

${LESECHECKS.map(teil).join('\n')}
## Sprache, Maus und Pausen

${ANDERE.map(teil).join('\n')}
## Wer den Hinweis sieht

Lernende im eigenen Bericht. Die Lehrkraft im Einzelbericht und, mit der ID statt eines Namens, über dem Klassenbild (wird nicht mitgedruckt). Fachvorsitz und Schulleitung sehen ihn nicht.

## Quellen

${QUELLEN.map(q => `### Quelle ${q.id}\n\n${q.angabe}\n\n- Adresse: <${q.url}>\n- Dort steht: ${q.stelle}${q.hinweis ? `\n- Einschränkung: ${q.hinweis}` : ''}\n`).join('\n')}`);
