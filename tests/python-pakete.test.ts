import { describe, expect, it } from 'vitest'; import { createHash } from 'node:crypto'; import { readdirSync, readFileSync } from 'node:fs'; import { PAKETE, pakete } from '../src/notizbuch/pakete';
const lock = JSON.parse(readFileSync('node_modules/pyodide/pyodide-lock.json', 'utf8')).packages as Record<string, { file_name: string; sha256: string; depends: string[] }>, namen = [...new Set(Object.values(PAKETE).flat())];
describe('Mitgelieferte Python-Pakete', () => {
  it.each(namen)('%s passt zur eingebauten Pyodide-Fassung', n => { expect(createHash('sha256').update(readFileSync('public/python/' + lock[n].file_name)).digest('hex')).toBe(lock[n].sha256); });
  it('alle Abhängigkeiten sind dabei, nichts Altes liegt herum', () => { for (const L of Object.values(PAKETE)) L.forEach((n, i) => { for (const d of lock[n].depends) expect(L.slice(0, i), n).toContain(d); }); expect(readdirSync('public/python').filter(f => f.endsWith('.whl')).sort()).toEqual(namen.map(n => lock[n].file_name).sort()); });
  it('erkennt, was eine Zelle braucht', () => { expect(pakete('import math\nprint("from peewee")')).toEqual([]); expect(pakete('from peewee import *\nimport peewee')).toEqual(['peewee']); expect(pakete('from sqlalchemy.orm import Session')).toEqual(['typing-extensions', 'sqlalchemy']); });
});
