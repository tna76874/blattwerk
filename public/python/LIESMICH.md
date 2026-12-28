# Python-Pakete für Datenbanken

Zwei ORMs für Python-Zellen im Notizbuch. Sie werden erst geladen, wenn eine Zelle sie importiert, und kommen von hier statt aus dem Internet, damit sie auch hinter einem Schulfilter laufen.

| Datei | Lizenz |
|---|---|
| `peewee-…whl` | MIT |
| `sqlalchemy-…whl` | MIT |
| `typing_extensions-…whl` (braucht SQLAlchemy) | PSF 2.0 |

Die Dateien sind unverändert aus der Paketsammlung von [Pyodide](https://pyodide.org) übernommen (28.12.2026), die Lizenztexte liegen darin. Sie passen nur zur eingebauten Pyodide-Fassung. Wird Pyodide erneuert, müssen sie mit: `tests/python-pakete.test.ts` vergleicht Namen und Prüfsummen mit `pyodide-lock.json` und meldet, was fehlt.
