"""MJ2-3.3 Hypothesen testen"""
from bausteine import *


class MJ2_3_3(Video):
    nummer, titel = "MJ2-3.3", "Hypothesen testen"
    kurz, code = "Leistungsfach: Zufall oder mehr als Zufall?", "34E7W"

    def inhalt(self):
        from math import comb
        rolle(p=M_, n=C_)
        bn = lambda n, p, a, b: [comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(a, b + 1)]
        self.teil("Kann Mara das wirklich?")
        z = zl("Mara will zwei Apfelsorten am Geschmack unterscheiden.", "20 Proben, 16-mal richtig", "nur geraten:   $p = 0,5$", "$P(X \\geq 16) \\approx 0,006 = 0,6$ %", "zum Vergleich:   $P(X \\geq 12) \\approx 25$ %", y=1.8, d=.95, g=38)
        self.sag("Mara behauptet, sie könne zwei Apfelsorten am Geschmack unterscheiden. Von zwanzig Proben sind sechzehn richtig.", z[0], z[1], unter="Mara behauptet, sie könne zwei Apfelsorten am Geschmack unterscheiden. Von 20 Proben sind 16 richtig.")
        self.sag("Könnte das auch Glück sein? Nehmen wir an, sie rät nur.", z[2])
        self.sag("Dann wären sechzehn oder mehr Treffer sehr selten, unter ein Prozent. Das spricht für Mara.", z[3], unter="Dann wären 16 oder mehr Treffer sehr selten, unter 1 %. Das spricht für Mara.")
        self.sag("Zwölf Treffer dagegen schafft man beim Raten leicht.", z[4], unter="12 Treffer dagegen schafft man beim Raten leicht.")
        self.teil("Der Plan für einen Test")
        z = zl("$H_{0}$:   $p \\leq 0,3$     Das soll widerlegt werden.", "$H_{1}$:   $p > 0,3$     Das wird vermutet.", "$n = 50$,   Signifikanzniveau  $5$ %", "alles vorher festlegen", y=1.7, d=1, g=38)
        self.sag("Ein Test beginnt mit der Nullhypothese. Sie beschreibt das, was Sie widerlegen wollen.", z[0])
        self.sag("Die Gegenhypothese ist das, was Sie vermuten.", z[1])
        self.sag("Stichprobe und Signifikanzniveau legen Sie fest, bevor Sie Daten sehen.", z[2], z[3])
        self.teil("Der Ablehnungsbereich")
        W = Saeulen(bn(50, .3, 4, 28), (-6.4, -1.5), .215, 22, 4, 4); r = zl("$P(X \\geq 20) \\approx 0,085$:  zu viel", "$P(X \\geq 21) \\approx 0,048$:  passt", "$K = \\{21; ...; 50\\}$", "ab 21 Treffern: $H_{0}$ verwerfen", "Irrtumswahrscheinlichkeit  $4,8$ %", x=-.3, y=1.8, d=.9, g=36)
        self.sag("Viele Treffer sprechen gegen die Nullhypothese. Wir suchen also rechts die Werte, die zusammen höchstens fünf Prozent haben.", W, unter="Viele Treffer sprechen gegen die Nullhypothese. Wir suchen also rechts die Werte, die zusammen höchstens 5 % haben.")
        self.sag("Ab zwanzig sind es noch acht Komma fünf Prozent, ab einundzwanzig nur vier Komma acht Prozent.", r[0], [r[1], *W.faerbe(range(21, 29), ROTHELL)], unter="Ab 20 sind es noch 8,5 %, ab 21 nur 4,8 %.")
        self.sag("Das ist der Ablehnungsbereich. Bei einundzwanzig oder mehr Treffern verwerfen Sie die Nullhypothese.", r[2], r[3], unter="Das ist der Ablehnungsbereich. Bei 21 oder mehr Treffern verwerfen Sie die Nullhypothese.")
        self.sag("Die Irrtumswahrscheinlichkeit ist der genaue Wert, vier Komma acht Prozent.", r[4], unter="Die Irrtumswahrscheinlichkeit ist der genaue Wert, 4,8 %.")
        self.teil("Nach links testen")
        W = Saeulen(bn(100, .8, 66, 92), (-6.4, -1.5), .195, 26, 66, 4); r = zl("$H_{0}$:   $p \\geq 0,8$,     $n = 100$", "$P(X \\leq 73) \\approx 0,056$:  zu viel", "$P(X \\leq 72) \\approx 0,034$:  passt", "$K = \\{0; ...; 72\\}$", x=-.3, y=1.7, d=1, g=36)
        self.sag("Jemand verspricht mindestens achtzig Prozent. Dann sprechen wenige Treffer dagegen, und der Ablehnungsbereich liegt links.", W, r[0], unter="Jemand verspricht mindestens 80 %. Dann sprechen wenige Treffer dagegen, und der Ablehnungsbereich liegt links.")
        self.sag("Bis dreiundsiebzig sind es zu viele Prozent, bis zweiundsiebzig passt es.", r[1], [r[2], *W.faerbe(range(66, 73), ROTHELL)], r[3], unter="Bis 73 sind es zu viele Prozent, bis 72 passt es.")
        self.heft("Getestet wird  $H_{0}$:  $p \\leq 0,5$  mit  $n = 30$,  Niveau 5 %.", "(1)  Bestimmen Sie den Ablehnungsbereich.", "(2)  Es gibt 18 Treffer. Wie entscheiden Sie?")
        self.sag("Jetzt Sie, und zwar mit dem Taschenrechner. Halten Sie das Video dafür an.")
        self.denkpause()
        L = gut("$P(X \\geq 20) \\approx 0,049$,   $P(X \\geq 19) \\approx 0,100$", "$K = \\{20; ...; 30\\}$", "18 liegt nicht in $K$:  $H_{0}$ nicht verwerfen", y=-.1, d=1)
        self.sag("Ab zwanzig Treffern sind es vier Komma neun Prozent. Das ist der Ablehnungsbereich.", L[0], L[1], unter="Ab 20 Treffern sind es 4,9 %. Das ist der Ablehnungsbereich.")
        self.sag("Achtzehn Treffer reichen nicht. Das beweist die Nullhypothese aber nicht.", L[2], unter="18 Treffer reichen nicht. Das beweist die Nullhypothese aber nicht.")
        k, m = self.kasten("Hypothesentest", "$H_{0}$: Das soll widerlegt werden", "$K$: unter $H_{0}$ höchstens das Niveau", "nicht verwerfen ist kein Beweis")
        self.sag("Merke: Wir nehmen die Nullhypothese an und fragen, wie selten das Ergebnis dann wäre.", k, m[0], m[1])
        self.sag("Wird sie nicht verworfen, ist sie damit nicht bewiesen.", m[2], pause=.8)
