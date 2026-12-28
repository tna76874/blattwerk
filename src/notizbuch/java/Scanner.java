// Eingaben für Java-Zellen: Die Bibliothek im Browser hat keinen Scanner. Er liegt im selben Paket wie das Programm und gilt damit vor java.util.*.
import java.util.NoSuchElementException; import org.teavm.jso.JSBody; import org.teavm.jso.core.JSPromise; import org.teavm.jso.core.JSString;
public class Scanner implements AutoCloseable {
    @JSBody(script = "return globalThis.blattwerkZeile();") private static native JSPromise<JSString> hole();
    private static String zeile() { JSString s = hole().await(); return s == null ? null : s.stringValue(); }
    private String rest; private boolean ende;
    public Scanner(java.io.InputStream in) { }
    public Scanner(String text) { rest = text; ende = true; }
    private boolean nach() { if (ende) return false; System.out.flush(); rest = zeile(); if (rest == null) { ende = true; return false; } rest += "\n"; return true; }
    public String nextLine() { if (rest == null || rest.isEmpty()) if (!nach()) throw new NoSuchElementException("No line found"); int i = rest.indexOf('\n'); String z = i < 0 ? rest : rest.substring(0, i); rest = i < 0 ? "" : rest.substring(i + 1); return z; }
    public boolean hasNextLine() { return rest != null && !rest.isEmpty() || nach(); }
    private boolean wort() { while (true) { if (rest != null) { int i = 0; while (i < rest.length() && rest.charAt(i) <= ' ') i++; if (i < rest.length()) { rest = rest.substring(i); return true; } } if (!nach()) return false; } }
    private String schau() { int i = 0; while (i < rest.length() && rest.charAt(i) > ' ') i++; return rest.substring(0, i); }
    public boolean hasNext() { return wort(); }
    public String next() { if (!wort()) throw new NoSuchElementException(); String s = schau(); rest = rest.substring(s.length()); return s; }
    private <T> T lies(java.util.function.Function<String, T> f) { if (!wort()) throw new NoSuchElementException(); String s = schau(); T t; try { t = f.apply(s); } catch (NumberFormatException e) { throw new InputMismatchException("For input string: \"" + s + "\""); } rest = rest.substring(s.length()); return t; }
    public int nextInt() { return lies(Integer::parseInt); }
    public long nextLong() { return lies(Long::parseLong); }
    public double nextDouble() { return lies(s -> Double.parseDouble(s.replace(',', '.'))); }
    public boolean nextBoolean() { return lies(Boolean::parseBoolean); }
    public boolean hasNextInt() { if (!wort()) return false; try { Integer.parseInt(schau()); return true; } catch (NumberFormatException e) { return false; } }
    public void close() { }
}
