"""MJ2-3.5 Abi-Training: Fliesen nach Maß"""
from bausteine import *


class MJ2_3_5(Video):
    nummer, titel = "MJ2-3.5", "Abi-Training: Fliesen nach Maß"
    kurz, code = "Normal und binomial in einer Aufgabe", "9CW4P"

    def inhalt(self):
        rolle(μ=X_, σ=ZWEI, p=M_, n=C_)
        self.teil("Wie viele Fliesen sind brauchbar?")
        K1 = Glocke(200, .6, marken=(198.8, 200, 201.2)); F = K1.flaeche(199.1, 200.9, PETROLHELL); r = zl("Länge in mm:   $μ = 200$,   $σ = 0,6$", "brauchbar:  $199,1$ bis $200,9$", "$P(199,1 \\leq X \\leq 200,9) \\approx 0,866$", "also rund $86,6$ %", x=-.4, y=1.7, d=1, g=36)
        self.sag("Eine Firma stellt Fliesen her, zweihundert Millimeter lang. Die Länge ist normalverteilt.", K1, r[0], unter="Eine Firma stellt Fliesen her, 200 mm lang. Die Länge ist normalverteilt.")
        self.sag("Brauchbar sind Fliesen, die höchstens null Komma neun Millimeter abweichen.", [F, r[1]], unter="Brauchbar sind Fliesen, die höchstens 0,9 mm abweichen.")
        self.sag("Die Fläche dazwischen berechnet der Rechner: rund sechsundachtzig Komma sechs Prozent.", r[2], r[3], unter="Die Fläche dazwischen berechnet der Rechner: rund 86,6 %.")
        self.teil("Ein Karton mit 100 Fliesen")
        z = zl("$Y$: brauchbare Fliesen,   $n = 100$,   $p = 0,866$", "Erwartungswert:   $100 · 0,866 = 86,6$", "$P(Y \\geq 90) = 1 - P(Y \\leq 89) \\approx 0,203$", y=1.6, d=1.1, g=38)
        self.sag("Jetzt werden Fliesen gezählt. Die Anzahl der brauchbaren ist binomialverteilt.", z[0])
        self.sag("Im Schnitt sind von einhundert Fliesen etwa siebenundachtzig brauchbar.", z[1], unter="Im Schnitt sind von 100 Fliesen etwa 87 brauchbar.")
        self.sag("Mindestens neunzig brauchbare gibt es nur in gut zwanzig Prozent der Kartons.", z[2], unter="Mindestens 90 brauchbare gibt es nur in gut 20 % der Kartons.")
        self.teil("Die Maschine besser einstellen")
        K1 = Glocke(200, .45, r=4.4, marken=(199.1, 200, 200.9), h=2.8); K2 = K1.linie(200, .6, GRAU, True); F = K1.flaeche(199.1, 200.9, PETROLHELL); r = zl("Ziel: $95,4$ % brauchbar", "$95,4$ % liegen im Abstand $2σ$.", "$2σ = 0,9$", "$σ = 0,45$", x=-.4, y=1.7, d=1, g=38)
        self.sag("Die Firma möchte fünfundneunzig Komma vier Prozent brauchbare Fliesen. Wie genau muss die Maschine dafür sein?", r[0], unter="Die Firma möchte 95,4 % brauchbare Fliesen. Wie genau muss die Maschine dafür sein?")
        self.sag("Diese Zahl kennen Sie: Sie gehört zum doppelten Sigma.", r[1], unter="Diese Zahl kennen Sie: Sie gehört zum doppelten σ.")
        self.sag("Also muss das doppelte Sigma null Komma neun Millimeter sein. Sigma sinkt auf null Komma vier fünf, und die Glocke wird schmaler.", [K1, F], K2, r[2], r[3], unter="Also muss das doppelte σ 0,9 mm sein. σ sinkt auf 0,45, und die Glocke wird schmaler.")
        self.teil("Eine Grenze finden")
        K1 = Glocke(200, .6, marken=(198.8, 200, 201.2)); F = K1.flaeche(199.01, 200.99, OCKERHELL); r = zl("In der Mitte liegen 90 %.", "links und rechts bleiben je 5 %", "$P(X \\leq c) = 0,95$", "$c \\approx 200,99$", x=-.4, y=1.7, d=1, g=38)
        self.sag("In welchem Bereich um die Mitte liegen neunzig Prozent der Fliesen?", [K1, F], r[0], unter="In welchem Bereich um die Mitte liegen 90 % der Fliesen?")
        self.sag("Außen bleiben zehn Prozent, also auf jeder Seite fünf.", r[1], unter="Außen bleiben 10 %, also auf jeder Seite 5.")
        self.sag("Links von der oberen Grenze liegen deshalb fünfundneunzig Prozent. Die Umkehrfunktion liefert zweihundert Komma neun neun Millimeter.", r[2], r[3], unter="Links von der oberen Grenze liegen deshalb 95 %. Die Umkehrfunktion liefert 200,99 mm.")
        self.heft("Ohne Hilfsmittel:", "(1)  $X$ ist normalverteilt mit $μ = 30$, $σ = 5$ und  $P(X \\leq 35) \\approx 0,84$.", "Bestimmen Sie  $P(X > 35)$  und  $P(25 \\leq X \\leq 35)$.", "(2)  $Y$ ist binomialverteilt mit $n = 400$, $p = 0,1$.  $μ$ und $σ$?")
        self.sag("Jetzt Sie, und zwar ohne Taschenrechner. Halten Sie das Video dafür an.")
        self.denkpause()
        L = gut("$1 - 0,84 = 0,16$,     $1 - 2 · 0,16 = 0,68$", "$μ = 400 · 0,1 = 40$,     $σ = \\sqrt{40 · 0,9} = 6$", y=-.7, d=1.05)
        self.sag("Rechts bleiben null Komma eins sechs. Links ist es wegen der Symmetrie genauso viel, in der Mitte also null Komma sechs acht.", L[0], unter="Rechts bleiben 0,16. Links ist es wegen der Symmetrie genauso viel, in der Mitte also 0,68.")
        self.sag("Bei der Binomialverteilung ist My gleich vierzig und Sigma die Wurzel aus sechsunddreißig, also sechs.", L[1], unter="Bei der Binomialverteilung ist μ gleich 40 und σ die Wurzel aus 36, also 6.")
        k, m = self.kasten("So gehen Sie vor", "messen: normalverteilt,  zählen: binomialverteilt", "Skizze mit gefärbter Fläche", "Symmetrie und Sigma-Regeln nutzen")
        self.sag("Merke: Wird gemessen oder gezählt? Das entscheidet über die Verteilung.", k, m[0])
        self.sag("Eine kleine Skizze schützt vor Fehlern mit den Grenzen.", m[1], m[2], pause=.8)
