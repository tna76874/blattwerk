"""M6-5.3 Zehnerpotenzen, Perioden und Terme"""
from bausteine import *


class M6_5_3(Video):
    nummer, titel = "M6-5.3", "Zehnerpotenzen, Perioden und Terme"
    kurz, code = "Das Komma wandert", "DR439"

    def inhalt(self):
        self.teil("Das Komma wandert")
        z = zl("$3,47 · 10 = 34,7$", "$3,47 · 100 = 347$", "$3,47 · 1000 = 3470$", x=-6, y=1.8, d=1, g=42, bis=0) + zl("$52,6 : 10 = 5,26$", "$52,6 : 100 = 0,526$", "$52,6 : 1000 = 0,0526$", x=.3, y=1.8, d=1, g=42); n = zl("mal:  nach rechts", x=-6, y=-1.5, g=38, farbe=X_) + zl("geteilt:  nach links", x=.3, y=-1.5, g=38, farbe=C_)
        self.sag("Mal zehn rückt das Komma eine Stelle nach rechts, mal einhundert zwei und mal eintausend drei.", z[0], z[1], z[2], n[0], unter="Mal 10 rückt das Komma eine Stelle nach rechts, mal 100 zwei und mal 1000 drei.")
        self.sag("Beim Teilen rückt es genauso weit nach links.", z[3], z[4], z[5], n[1])
        self.sag("Die Zahl der Nullen verrät dir die Zahl der Stellen. Fehlen Ziffern, ergänzt du Nullen.", hebe(z[2], 1.1), hebe(z[5], 1.1))
        self.teil("Große Zahlen kurz geschrieben")
        z = zl(("$10^{4} = 10 · 10 · 10 · 10 = 10\\,000$"), "$3,5 · 10^{4} = 35\\,000$", "$60\\,000\\,000 = 6 · 10^{7}$", y=1.8, d=1.1, g=46); farbig(z[0], M_, 2); farbig(z[1], M_, 6); farbig(z[2], M_, -1)
        self.sag("Zehnerpotenzen schreiben große Zahlen kurz. Die Hochzahl zählt die Nullen.", z[0])
        self.sag("Drei Komma fünf mal zehn hoch vier: Das Komma rückt vier Stellen nach rechts. Das sind fünfunddreißigtausend.", z[1], unter="3,5 mal 10⁴: Das Komma rückt vier Stellen nach rechts. Das sind 35000.")
        self.sag("Umgekehrt zählst du die Nullen. Bei sechzig Millionen sind es sieben.", z[2], unter="Umgekehrt zählst du die Nullen. Bei 60 Millionen sind es sieben.")
        self.teil("Dezimalzahlen ohne Ende")
        z = [satz(t, -5.6, y, g=46) for t, y in (("$\\dfrac{2}{9} = 2 : 9 = 0,222\\ldots = 0,\\overline{2}$", 1.6), ("$\\dfrac{5}{11} = 5 : 11 = 0,4545\\ldots = 0,\\overline{45}$", 0), ("$\\dfrac{5}{6} = 5 : 6 = 0,8333\\ldots = 0,8\\overline{3}$", -1.6))]
        self.sag("Zwei geteilt durch neun. Beim Teilen bleibt immer wieder Rest zwei. Also kommt immer wieder eine zwei.", z[0], unter="2 : 9. Beim Teilen bleibt immer wieder Rest 2. Also kommt immer wieder eine 2.")
        self.sag("Der Strich heißt Periode. Darunter steht, was sich wiederholt. Bei fünf Elftel sind es zwei Ziffern.", z[1], unter="Der Strich heißt Periode. Darunter steht, was sich wiederholt. Bei 5/11 sind es zwei Ziffern.")
        self.sag("Manchmal beginnt die Periode erst später, wie bei fünf Sechsteln.", z[2])
        self.teil("Punkt vor Strich und geschickt rechnen")
        z = zl(("$2,5 + 0,5 · 7$", ("0,5·7", M_)), ("$= 2,5 + 3,5 = 6$", ("3,5", M_)), x=-6, y=1.7, d=1.05, g=42, bis=0) + zl(("$4 · 1,7 + 4 · 0,3$", ("4", ZWEI), ("4", ZWEI, 1)), ("$= 4 · (1,7 + 0,3)$", ("4", ZWEI)), ("$= 4 · 2 = 8$", ("4", ZWEI)), x=.3, y=1.7, d=1.05, g=42)
        self.sag("Auch bei Dezimalzahlen gilt: Punkt vor Strich. Erst null Komma fünf mal sieben, dann addieren.", z[0], z[1], unter="Auch bei Dezimalzahlen gilt: Punkt vor Strich. Erst 0,5 · 7, dann addieren.")
        self.sag("Und das Ausklammern hilft weiter. Der gemeinsame Faktor ist vier, in der Klammer entsteht zwei.", z[2], z[3], z[4], unter="Und das Ausklammern hilft weiter. Der gemeinsame Faktor ist 4, in der Klammer entsteht 2.")
        self.heft("Berechne.", "(1)  $0,083 · 100$     (2)  $6,2 · 10^{3}$", "(3)  $4 : 9$     (4)  $10 - 0,4 · 5$")
        self.sag("Jetzt du: Berechne alle vier Aufgaben. Halte das Video dafür an.")
        self.denkpause()
        L = gut("$8,3$", "$6200$", "$0,\\overline{4}$", "$10 - 2 = 8$", y=.1, d=.8)
        self.sag("Das Komma rückt zwei Stellen: acht Komma drei. Und bei der zweiten drei Stellen: sechstausendzweihundert.", L[0], L[1], unter="Das Komma rückt zwei Stellen: 8,3. Und bei der zweiten drei Stellen: 6200.")
        self.sag("Vier geteilt durch neun hat die Periode vier. Und bei der letzten rechnest du zuerst das Produkt.", L[2], L[3], unter="4 : 9 hat die Periode 4. Und bei der letzten rechnest du zuerst das Produkt.")
        k, m = self.kasten("Zehnerpotenzen und Perioden", "Mal $10$, $100$, $1000$: Komma nach rechts", "Geteilt: Komma nach links", "Periode: Die Ziffern unter dem Strich wiederholen sich")
        self.sag("Merke: Beim Malnehmen mit Zehnerpotenzen rückt das Komma nach rechts, beim Teilen nach links.", k, m[0], m[1])
        self.sag("Der Periodenstrich zeigt, welche Ziffern sich wiederholen.", m[2], pause=.8)
