"""MJ1-2.2 Stammfunktionen und Hauptsatz"""
from bausteine import *


class MJ1_2_2(Video):
    nummer, titel = "MJ1-2.2", "Stammfunktionen und Hauptsatz"
    kurz, code = "Integrale ausrechnen ohne Streifen", "AC4E7"

    def inhalt(self):
        self.teil("Rückwärts ableiten")
        z = fz("$F'(x) = f(x)$:   $F$ ist Stammfunktion von $f$", y=2, g=42); faerbe([z[0][-1]], Y_); faerbe([z[0][11]], ZWEI); G, Z = tabelle([["$f(x)$", "$x^{2}$", "$4x^{3}$", "$e^{x}$", "$\\sin(x)$", "$\\cos(x)$"], ["$F(x)$", "$\\frac{1}{3}x^{3}$", "$x^{4}$", "$e^{x}$", "$-\\cos(x)$", "$\\sin(x)$"]], (-.5, .2), (1.5, 1.9), 1, 36, kopf=False); fnamen(Z[0][0]); fnamen(Z[1][0]); w = zl("Hochzahl plus 1, dann durch die neue Hochzahl teilen", y=-1.6, g=36)
        self.sag("Eine Stammfunktion ist eine Funktion, deren Ableitung f ergibt. Sie gehen also rückwärts.", z[0])
        self.sag("Aus x Quadrat wird ein Drittel x hoch drei. Die Probe durch Ableiten geht immer.", [G, *[Z[i][j] for i in (0, 1) for j in (0, 1, 2)]], w[0], unter="Aus x² wird ein Drittel x hoch 3. Die Probe durch Ableiten geht immer.")
        self.sag("Beim Sinus und Kosinus müssen Sie auf das Vorzeichen achten.", [Z[0][3], Z[1][3]], [Z[0][4], Z[1][4], Z[0][5], Z[1][5]])
        self.teil("Der Hauptsatz")
        z = [satz("$\\int^{b}_{a} f(x)\\,dx = F(b) - F(a)$", -5.6, 1.8, g=46), satz("$\\int^{3}_{1} (2x + 1)\\,dx = [\\,x^{2} + x\\,]^{3}_{1}$", -5.6, .5, g=44), satz("$= (9 + 3) - (1 + 1)$", -3.1, -.5, g=44), satz("$= 12 - 2 = 10$", -3.1, -1.4, g=44)]; [faerbe(q, DUNKEL) for q in z]; farbig(z[0], ZWEI, 10, 11, 12, 13, 15, 16, 17, 18); farbig(z[0], Y_, 3, 4, 5, 6)
        self.sag("Der Hauptsatz spart die Streifen: Stammfunktion oben minus Stammfunktion unten.", z[0])
        self.sag("Ein Beispiel. Die Stammfunktion kommt in eckige Klammern, die Grenzen dahinter.", z[1])
        self.sag("Setzen Sie zuerst drei ein, dann eins. Zwölf minus zwei ist zehn.", z[2], z[3], unter="Setzen Sie zuerst 3 ein, dann 1. 12 minus 2 ist 10.")
        self.teil("Warum stimmt das?")
        N = Netz((0, 4), (0, 8), .95, .46, ort=(-4.2, -.2), zahlen=True, schritt=(1, 2)); g = lambda x: 2 * x + 1; K1 = N.gerade(2, 1, Y_); F1 = flaeche(N, g, 1, 3, BLAUFELD); F2 = flaeche(N, g, 3, 3.3, OCKERHELL); r = zl("$f$ ist die Änderungsrate von $F$.", "Integral = Änderung von $F$", "von $F(1)$ bis $F(3)$", "also  $F(3) - F(1)$", x=-1.1, y=1.7, d=1, g=38); [fnamen(q) for q in r]
        self.sag("Denken Sie an den Tank. f ist die Rate, und F ist der Bestand dazu.", [N, K1], r[0])
        self.sag("Die Fläche ist die Änderung des Bestands zwischen eins und drei.", F1, r[1], r[2], unter="Die Fläche ist die Änderung des Bestands zwischen 1 und 3.")
        self.sag("Gehen Sie ein kleines Stück weiter, kommt ein Streifen mit der Höhe f dazu. Genau so schnell wächst F.", F2, r[3])
        self.teil("Innen linear")
        z = fz("$f(x) = e^{3x}$:   $F(x) = \\frac{1}{3}e^{3x}$", "$f(x) = (2x + 1)^{3}$:   $F(x) = \\frac{1}{4}(2x + 1)^{4} · \\frac{1}{2}$", "$F(x) = \\frac{1}{8}(2x + 1)^{4}$", y=1.8, d=1.2, g=44); w = zl("Zusätzlich durch die innere Ableitung teilen", y=-1.8, g=38)
        self.sag("Steht innen etwas wie drei x, liefert das Ableiten einen Faktor drei. Den müssen Sie ausgleichen.", z[0], unter="Steht innen etwas wie 3x, liefert das Ableiten einen Faktor 3. Den müssen Sie ausgleichen.")
        self.sag("Hier ist die innere Ableitung zwei. Also kommt noch ein Halb dazu.", z[1], z[2], unter="Hier ist die innere Ableitung 2. Also kommt noch ein Halb dazu.")
        self.sag("Das klappt nur, wenn innen eine lineare Funktion steht.", w[0])
        self.heft("(1)  Berechnen Sie  $\\int^{1}_{0} 6x^{2}\\,dx$.", "(2)  Geben Sie eine Stammfunktion von $f(x) = \\cos(2x)$ an.", "(3)  Berechnen Sie  $\\int^{2}_{0} (3x^{2} - 4x)\\,dx$.")
        self.sag("Jetzt Sie: Bearbeiten Sie die drei Aufgaben. Halten Sie das Video dafür an.")
        self.denkpause()
        L = gut("$[\\,2x^{3}\\,]^{1}_{0} = 2$", "$F(x) = \\frac{1}{2} · \\sin(2x)$", "$[\\,x^{3} - 2x^{2}\\,]^{2}_{0} = 8 - 8 = 0$", y=-.1, d=1.05)
        self.sag("Die erste Stammfunktion ist zwei x hoch drei. Beim Kosinus kommt ein Halb nach vorn.", L[0], L[1], unter="Die erste Stammfunktion ist 2 x hoch 3. Beim Kosinus kommt ein Halb nach vorn.")
        self.sag("Das dritte Integral ist null. Die Flächen über und unter der Achse heben sich auf.", L[2], unter="Das dritte Integral ist 0. Die Flächen über und unter der Achse heben sich auf.")
        k, m = self.kasten("Hauptsatz", "$F$ ist Stammfunktion von $f$:  $F'(x) = f(x)$", "Integral:  $F(b) - F(a)$", "innen linear: durch die innere Ableitung teilen")
        self.sag("Merke: Suchen Sie eine Stammfunktion und prüfen Sie sie durch Ableiten.", k, m[0])
        self.sag("Dann rechnen Sie oben minus unten.", m[1], m[2], pause=.8)
