"""MJ2-2.3 Funktionenscharen"""
from bausteine import *


class MJ2_2_3(Video):
    nummer, titel = "MJ2-2.3", "Funktionenscharen"
    kurz, code = "Leistungsfach: Ein Parameter, viele Graphen", "WDP3A"

    def inhalt(self):
        rolle(k=M_)
        self.teil("Viele Graphen auf einmal")
        f_ = lambda k: lambda x: -x * x + 2 * k * x
        N = Netz((-2, 5), (-3, 5), .68, .54, ort=(-4.1, -.1)); KK = [N.kurve(f_(1), -1, 3, Y_), N.kurve(f_(1.5), -.79, 3.79, Y_, strich=True), N.kurve(f_(2), -.646, 4.646, Y_, breite=4)]; n = [text(f"$k = {t}$", 28).move_to(N.p(a, b)) for t, a, b in (("1", 2.1, .45), ("1{,}5", 1.5, 2.65), ("2", 2, 4.4))]; r = zl("$f_{k}(x) = -x^{2} + 2kx$", "$k$ steht für eine feste Zahl.", "$f_{k}'(x) = -2x + 2k$", x=-.3, y=1.8, d=1, g=40)
        self.sag("Dieser Term enthält neben x noch ein k. Für jedes k bekommen Sie einen anderen Graphen.", r[0], [N, KK[0]])
        self.sag("Alle zusammen heißen Funktionenschar. Hier sehen Sie drei davon.", KK[1], KK[2])
        self.sag("Beim Ableiten behandeln Sie k wie eine Zahl.", r[1], r[2])
        self.teil("Extrempunkte und Ortskurve")
        N = Netz((-2, 5), (-3, 5), .68, .54, ort=(-4.1, -.1)); KK = [N.kurve(f_(1), -1, 3, Y_, breite=4), N.kurve(f_(1.5), -.79, 3.79, Y_, breite=4), N.kurve(f_(2), -.646, 4.646, Y_, breite=4)]; H = [N.punkt(k, k * k, GRUEN) for k in (1, 1.5, 2)]; ok = N.kurve(lambda x: x * x, -2, 2.2, GRUEN, strich=True); r = zl("$-2x + 2k = 0$,   $x = k$", "$f_{k}(k) = -k^{2} + 2k^{2} = k^{2}$", "Hochpunkt  $H(k\\,|\\,k^{2})$", "$x = k$,  $y = k^{2}$:   $y = x^{2}$", x=-.3, y=1.8, d=1, g=40)
        self.sag("Wo liegt der Hochpunkt? Setzen Sie die Ableitung gleich null. Die Stelle ist k.", [N, *KK], r[0], unter="Wo liegt der Hochpunkt? Setzen Sie die Ableitung gleich 0. Die Stelle ist k.")
        self.sag("Einsetzen ergibt den Hochpunkt in Abhängigkeit von k.", r[1], [r[2], *H])
        self.sag("Alle Hochpunkte liegen auf einer Kurve. Ersetzen Sie k durch x, dann haben Sie ihre Gleichung, die Ortskurve.", r[3], ok)
        self.teil("Gemeinsame Punkte")
        z = zl("$f_{k}(x) = x^{2} + k · (x - 2)$", "$k$ fällt weg für  $x - 2 = 0$", "$f_{k}(2) = 4$:   alle gehen durch $(2|4)$", y=1.7, d=1.05, g=42)
        self.sag("Manche Scharen haben einen Punkt, durch den alle Graphen gehen.", z[0])
        self.sag("Suchen Sie die Stelle, an der k keine Rolle spielt. Hier ist das x gleich zwei.", z[1], unter="Suchen Sie die Stelle, an der k keine Rolle spielt. Hier ist das x gleich 2.")
        self.sag("Der Funktionswert ist dort immer vier.", z[2], unter="Der Funktionswert ist dort immer 4.")
        self.teil("Fälle unterscheiden")
        z = zl("$f_{k}(x) = x^{3} - 3kx$,     $f_{k}'(x) = 3x^{2} - 3k = 0$", "$x^{2} = k$", "$k > 0$:   zwei Extremstellen  $\\pm\\sqrt{k}$", "$k = 0$:   $f'$ ohne Wechsel, keine Extremstelle", "$k < 0$:   keine Lösung, keine Extremstelle", y=1.7, d=.95, g=38)
        self.sag("Die Anzahl der Extremstellen kann von k abhängen. Setzen Sie wieder die Ableitung gleich null.", z[0], z[1], unter="Die Anzahl der Extremstellen kann von k abhängen. Setzen Sie wieder die Ableitung gleich 0.")
        self.sag("Ist k positiv, gibt es zwei Lösungen mit Vorzeichenwechsel.", z[2])
        self.sag("Bei k gleich null wechselt die Ableitung das Vorzeichen nicht, bei negativem k gibt es gar keine Lösung.", z[3], z[4], unter="Bei k gleich 0 wechselt die Ableitung das Vorzeichen nicht, bei negativem k gibt es gar keine Lösung.")
        self.heft("Gegeben ist  $f_{k}(x) = (x - k) · e^{x}$.", "(1)  Zeigen Sie:  $f_{k}'(x) = (x - k + 1) · e^{x}$", "(2)  Bestimmen Sie den Tiefpunkt und die Ortskurve.")
        self.sag("Jetzt Sie: Untersuchen Sie diese Schar. Halten Sie das Video dafür an.")
        self.denkpause()
        L = gut("$1 · e^{x} + (x - k) · e^{x} = (x - k + 1) · e^{x}$", "$x = k - 1$,   $T(k - 1\\,|\\,-e^{k - 1})$", "Ortskurve:   $y = -e^{x}$", y=-.1, d=1)
        self.sag("Die Produktregel liefert die Ableitung. Der Tiefpunkt liegt bei k minus eins.", L[0], L[1], unter="Die Produktregel liefert die Ableitung. Der Tiefpunkt liegt bei k minus 1.")
        self.sag("Die Hochzahl ist genau die x-Koordinate. Die Ortskurve ist deshalb minus e hoch x.", L[2])
        k, m = self.kasten("Funktionenscharen", "$k$ beim Ableiten wie eine Zahl behandeln", "Ortskurve: $k$ durch $x$ ausdrücken, einsetzen", "gemeinsame Punkte: $k$ fällt weg")
        self.sag("Merke: Rechnen Sie mit k wie mit einer festen Zahl.", k, m[0])
        self.sag("Für die Ortskurve ersetzen Sie k durch x.", m[1], m[2], pause=.8)
