"""M6-3.3 Rechenregeln für rationale Zahlen"""
from bausteine import *


class M6_3_3(Video):
    nummer, titel = "M6-3.3", "Rechenregeln für rationale Zahlen"
    kurz, code = "Klammern auflösen und geschickt ordnen", "M9T9D"

    def inhalt(self):
        self.teil("Weg mit den Klammern")
        z = zl("$-4,6 + (-2,7) = -4,6 - 2,7 = -7,3$", "$5,2 - (-1,9) = 5,2 + 1,9 = 7,1$", y=1.8, d=1.1, g=46); farbig(z[0], M_, 4, 6, 16); farbig(z[1], M_, 3, 5, 14); n = zl("verschiedene Zeichen:  $-$", "gleiche Zeichen:  $+$", y=-.9, d=.9, g=38)
        self.sag("Treffen zwei Zeichen aufeinander, wird daraus eins. Plus und minus ergeben minus.", z[0], n[0])
        self.sag("Minus und minus ergeben plus. Das gilt für Dezimalzahlen und Brüche genauso wie für ganze Zahlen.", z[1], n[1])
        self.teil("Passende Partner suchen")
        z = zl(("$-1,8 + 6,3 - 3,2$", ("−1,8", M_), ("−3,2", M_)), ("$= -1,8 - 3,2 + 6,3$", ("−1,8", M_), ("−3,2", M_)), ("$= -5 + 6,3 = 1,3$", ("−5", M_)), y=1.8, d=1.1, g=48)
        self.sag("Minus eins Komma acht und minus drei Komma zwei passen gut zusammen. Zusammen sind sie minus fünf.", z[0], unter="−1,8 und −3,2 passen gut zusammen. Zusammen sind sie −5.")
        self.sag("Beim Umstellen nimmt jede Zahl ihr Vorzeichen mit.", z[1])
        self.sag("Übrig bleibt eine leichte Aufgabe: minus fünf plus sechs Komma drei, das sind eins Komma drei.", z[2], unter="Übrig bleibt eine leichte Aufgabe: −5 + 6,3, das sind 1,3.")
        self.teil("Das Minus vor der Klammer")
        z = zl("$9,4 - (2,4 + 3,5) = 9,4 - 2,4 - 3,5$", "$= 7 - 3,5 = 3,5$", "$9,4 - (2,4 - 3,5) = 9,4 - 2,4 + 3,5$", "$= 7 + 3,5 = 10,5$", y=1.9, d=.95, g=42); [farbig(q, M_, 3, 8) for q in (z[0], z[2])]; [farbig(q, M_, 17, 21) for q in (z[0], z[2])]; n = zl("In der Klammer dreht sich jedes Zeichen um.", y=-2.1, g=36)
        self.sag("Hier wird die ganze Klammer abgezogen. Also ziehst du beide Zahlen einzeln ab.", z[0], z[1])
        self.sag("Steht in der Klammer ein Minus, wird daraus ein Plus. Du hast sonst zu viel abgezogen.", z[2], z[3])
        self.sag("Kurz: Bei einem Minus vor der Klammer drehen sich innen alle Zeichen um.", n)
        self.teil("Bruch trifft Dezimalzahl")
        z = [satz(t, -5.6, y, g=46) for t, y in (("$\\dfrac{1}{4} + 0,6 = 0,25 + 0,6 = 0,85$", 1.5), ("$\\dfrac{1}{3} + 0,5 = \\dfrac{1}{3} + \\dfrac{1}{2} = \\dfrac{2}{6} + \\dfrac{3}{6} = \\dfrac{5}{6}$", -.7))]; n = zl("$\\frac{1}{3} = 0,333\\ldots$ ist nie zu Ende: Nimm Brüche.", y=-2.2, g=36)
        self.sag("Kommen Bruch und Dezimalzahl zusammen, brauchst du eine gemeinsame Schreibweise.", z[0])
        self.sag("Ein Drittel hat keine endliche Dezimalzahl. Dann rechnest du lieber mit Brüchen.", n, z[1])
        self.heft("Berechne geschickt.", "(1)  $-0,7 + (-1,6)$     (2)  $-2,9 + 7,4 - 0,1$", "(3)  $8 - (5 - 1,5)$")
        self.sag("Jetzt du: Berechne alle drei Aufgaben. Halte das Video dafür an.")
        self.denkpause()
        L = gut("$-0,7 - 1,6 = -2,3$", "$-3 + 7,4 = 4,4$", "$8 - 5 + 1,5 = 4,5$", y=0, d=1)
        self.sag("Die erste ergibt minus zwei Komma drei. Bei der zweiten sind minus zwei Komma neun und minus null Komma eins zusammen minus drei.", L[0], L[1], unter="Die erste ergibt −2,3. Bei der zweiten sind −2,9 und −0,1 zusammen −3.")
        self.sag("Bei der dritten wird aus dem Minus in der Klammer ein Plus: vier Komma fünf.", L[2], unter="Bei der dritten wird aus dem Minus in der Klammer ein Plus: 4,5.")
        k, m = self.kasten("Regeln für rationale Zahlen", "$a + (-b) = a - b$     $a - (-b) = a + b$", "Umstellen: Vorzeichen mitnehmen", "Minus vor der Klammer dreht die Zeichen um")
        self.sag("Merke: Zwei Zeichen hintereinander werden zu einem.", k, m[0])
        self.sag("Beim Umstellen wandert das Vorzeichen mit, und ein Minus vor der Klammer dreht innen alles um.", m[1], m[2], pause=.8)
