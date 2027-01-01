"""M9-2.3 Linearfaktoren und Schnittpunkte"""
from bausteine import *


class M9_2_3(Video):
    nummer, titel = "M9-2.3", "Linearfaktoren und Schnittpunkte"
    kurz, code = "Nullstellen in der Gleichung sehen", "EMN4N"

    def inhalt(self):
        self.teil("Die Nullstellen stehen schon da")
        N = Netz((-4, 3), (-5, 4), .52, ort=(-4, -.3)); K1 = N.kurve(lambda x: (x - 1) * (x + 3), -3.85, 1.85, ROT); p = [N.punkt(1, 0, GRUEN), N.punkt(-3, 0, GRUEN)]; r = zl(("$f(x) = (x - 1) · (x + 3)$", ("(x−1)", C_), ("(x+3)", Y_)), ("$x - 1 = 0$:   $x_{1} = 1$", ("x−1", C_)), ("$x + 3 = 0$:   $x_{2} = -3$", ("x+3", Y_)), x=-.6, y=1.7, d=1.05, g=42)
        self.sag("Diese Funktion ist als Produkt geschrieben. Das nennt man Linearfaktordarstellung.", [N, K1], r[0])
        self.sag("Null wird sie, wenn eine Klammer null wird. Also bei eins und bei minus drei.", [r[1], p[0]], [r[2], p[1]], unter="Null wird sie, wenn eine Klammer null wird. Also bei 1 und bei −3.")
        self.sag("Achte auf das Vorzeichen: Bei x plus drei liegt die Nullstelle bei minus drei.", hebe(r[2], 1.1), unter="Achte auf das Vorzeichen: Bei x plus 3 liegt die Nullstelle bei −3.")
        self.teil("Vom Graphen zur Gleichung")
        N = Netz((-3, 5), (-4, 3), .56, ort=(-3.8, -.2)); K1 = N.kurve(lambda x: .5 * (x + 2) * (x - 3), -3, 4, ROT); p = [N.punkt(-2, 0, GRUEN), N.punkt(3, 0, GRUEN), N.punkt(0, -3, BLAU)]; n = N.schild(text("$P(0|-3)$", 30), 0, -3, DR); r = zl("$f(x) = a · (x + 2) · (x - 3)$", "$-3 = a · 2 · (-3)$", "$-3 = -6a$,   $a = 0,5$", "$f(x) = 0,5 · (x + 2) · (x - 3)$", x=-.5, y=1.8, d=1.05, g=40)
        self.sag("Umgekehrt: Lies die Nullstellen minus zwei und drei ab und schreibe die Klammern hin.", [N, K1], [p[0], p[1]], r[0], unter="Umgekehrt: Lies die Nullstellen −2 und 3 ab und schreibe die Klammern hin.")
        self.sag("Der Faktor a fehlt noch. Setze dafür einen weiteren Punkt ein, hier null und minus drei.", [p[2], n], r[1], unter="Der Faktor a fehlt noch. Setze dafür einen weiteren Punkt ein, hier 0 und −3.")
        self.sag("Daraus folgt a gleich null Komma fünf. Fertig.", r[2], r[3], unter="Daraus folgt a gleich 0,5. Fertig.")
        self.teil("In Linearfaktoren zerlegen")
        z = zl("$f(x) = 2x^{2} - 4x - 16$", "Nullstellen mit der Formel:  $x_{1} = -2$,   $x_{2} = 4$", "$f(x) = 2 · (x + 2) · (x - 4)$", y=1.9, d=1.1, g=44); farbig(z[0], M_, 5); farbig(z[2], M_, 5); w = zl("Nur eine Nullstelle:  $a · (x - x_{1})^{2}$", "Keine Nullstelle: keine Zerlegung", y=-1.5, d=.8, g=36)
        self.sag("Aus der Normalform kommst du über die Nullstellen. Die Lösungsformel liefert minus zwei und vier.", z[0], z[1], unter="Aus der Normalform kommst du über die Nullstellen. Die Lösungsformel liefert −2 und 4.")
        self.sag("Den Faktor zwei übernimmst du aus der Normalform. Vergiss ihn nicht.", z[2], unter="Den Faktor 2 übernimmst du aus der Normalform. Vergiss ihn nicht.")
        self.sag("Gibt es nur eine Nullstelle, steht die Klammer im Quadrat. Ohne Nullstelle geht es nicht.", w[0], w[1])
        self.teil("Wo treffen sie sich?")
        N = Netz((-3, 4), (-4, 7), .46, ort=(-4.3, -.3), schritt=(1, 2)); K1 = N.kurve(lambda x: x * x - 3, -3, 3.15, ROT); K2 = N.gerade(2, 0, BLAU, strich=True); p = [N.punkt(-1, -2, GRUEN), N.punkt(3, 6, GRUEN)]; r = zl("$x^{2} - 3 = 2x$", "$x^{2} - 2x - 3 = 0$", "$x_{1} = -1$,   $x_{2} = 3$", "$y = 2 · (-1) = -2$,   $y = 2 · 3 = 6$", "$S_{1}(-1|-2)$,   $S_{2}(3|6)$", x=-1.9, y=1.9, d=.95, g=42)
        self.sag("Wo schneiden sich die Parabel y ist x Quadrat minus drei und die Gerade y ist zwei x?", [N, K1, K2], unter="Wo schneiden sich die Parabel y = x² − 3 und die Gerade y = 2x?")
        self.sag("An den Schnittpunkten haben beide denselben Wert. Also setzt du die Terme gleich.", r[0], r[1])
        self.sag("Du bekommst minus eins und drei. Das sind erst die x-Werte.", r[2], unter="Du bekommst −1 und 3. Das sind erst die x-Werte.")
        self.sag("Setze sie in die Gerade ein. Dann hast du beide Schnittpunkte.", r[3], [r[4], p[0], p[1]])
        self.heft("(1)  Nullstellen von $f(x) = -3 · (x - 5) · (x + 1)$", "(2)  Zerlege in Linearfaktoren:  $2x^{2} - 18$", "(3)  Berechne die Schnittpunkte:  $f(x) = x^{2}$  und  $g(x) = x + 6$")
        self.sag("Jetzt du: Bearbeite die drei Aufgaben. Halte das Video dafür an.")
        self.denkpause()
        L = gut("$x_{1} = -1$,   $x_{2} = 5$", "$2 · (x - 3) · (x + 3)$", "$x^{2} - x - 6 = 0$:   $S_{1}(-2|4)$,   $S_{2}(3|9)$", y=0, d=1)
        self.sag("Die Nullstellen sind minus eins und fünf. Die zweite hat die Nullstellen drei und minus drei.", L[0], L[1], unter="Die Nullstellen sind −1 und 5. Die zweite hat die Nullstellen 3 und −3.")
        self.sag("Gleichsetzen liefert minus zwei und drei. Die Schnittpunkte liegen auf den Höhen vier und neun.", L[2], unter="Gleichsetzen liefert −2 und 3. Die Schnittpunkte liegen auf den Höhen 4 und 9.")
        k, m = self.kasten("Linearfaktoren", "$f(x) = a · (x - x_{1}) · (x - x_{2})$", "Faktor $a$: aus der Normalform oder mit einem Punkt", "Schnittpunkte: Terme gleichsetzen")
        self.sag("Merke: In der Linearfaktordarstellung siehst du die Nullstellen sofort.", k, m[0], m[1])
        self.sag("Schnittpunkte findest du durch Gleichsetzen. Danach fehlt noch der y-Wert.", m[2], pause=.8)
