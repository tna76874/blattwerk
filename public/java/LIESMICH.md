# Java im Browser

Der Übersetzer für Java-Zellen im Notizbuch. Die vier Dateien sind unverändert von https://teavm.org/playground/4/ übernommen (28.12.2026) und werden erst geladen, wenn jemand eine Java-Zelle startet.

| Datei | Inhalt | SHA-256 |
|---|---|---|
| `compiler.wasm` | javac aus dem OpenJDK und TeaVM | `f266a67498ca3ac190be2c447e509ca132494feac5061c4c7e8ddc8fc12c6cbd` |
| `compiler.wasm-runtime.js` | Laufzeit von TeaVM | `82975b5e1ee8b97e563974b7906578892a12b1d6c9d7666b93e808884c7ecf91` |
| `compile-classlib-teavm.bin` | Java-Bibliothek für den Übersetzer | `b97852e0294463ad1ab4854391b92d74bed421e8af34e024c9ee803d385a73c9` |
| `runtime-classlib-teavm.bin` | Java-Bibliothek für die Ausführung | `9527cbab986c4f87cd64eb9eeaa73b44aa035484548103a4df18cea172e8138b` |

Quelltext und Lizenz:

- [teavm-javac](https://github.com/konsoletyper/teavm-javac), der Übersetzer für den Browser
- [TeaVM](https://github.com/konsoletyper/teavm), Apache License 2.0
- [OpenJDK](https://github.com/openjdk/jdk) (javac), GPL 2 mit Classpath Exception
