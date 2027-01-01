"""MJ2-3.2 Mit der Normalverteilung rechnen"""
from bausteine import *


class MJ2_3_2(Video):
    nummer, titel = "MJ2-3.2", "Mit der Normalverteilung rechnen"
    kurz, code = "Fläche gesucht oder Grenze gesucht", "MNP3M"

    def inhalt(self):
        rolle(μ=X_, σ=ZWEI)
        self.teil("Die Fläche links von einer Grenze")
        K1 = Glocke(80, 8, marken=(64, 72, 80, 90)); F = K1.flaeche(None, 90, BLAUFELD); r = zl("$μ = 80$,   $σ = 8$", "$P(X \\leq 90) \\approx 0,894$", "untere Grenze: sehr klein, etwa $-10^{99}$", "$P(X > 90) = 1 - 0,894 = 0,106$", x=-.4, y=1.7, d=1, g=37)
        self.sag("Diese Zufallsgröße hat den Erwartungswert achtzig und die Standardabweichung acht.", K1, r[0], unter="Diese Zufallsgröße hat den Erwartungswert 80 und die Standardabweichung 8.")
        self.sag("Gesucht ist die Wahrscheinlichkeit für höchstens neunzig. Geben Sie im Rechner beide Grenzen, My und Sigma ein.", [F, r[1]], r[2], unter="Gesucht ist die Wahrscheinlichkeit für höchstens 90. Geben Sie im Rechner beide Grenzen, μ und σ ein.")
        self.sag("Für mehr als neunzig rechnen Sie eins minus dieses Ergebnis.", r[3], unter="Für mehr als 90 rechnen Sie 1 minus dieses Ergebnis.")
        self.teil("Zwischen zwei Grenzen")
        K1 = Glocke(80, 8, marken=(64, 75, 90)); F = K1.flaeche(75, 90, OCKERHELL); r = zl("$P(75 \\leq X \\leq 90) \\approx 0,628$", "kleiner oder kleiner gleich:", "hier kein Unterschied", x=-.4, y=1.6, d=1, g=38)
        self.sag("Zwischen fünfundsiebzig und neunzig geben Sie einfach diese beiden Grenzen ein.", K1, [F, r[0]], unter="Zwischen 75 und 90 geben Sie einfach diese beiden Grenzen ein.")
        self.sag("Ob die Grenze selbst dazugehört, ist egal. Ein einzelner Wert hat ja die Wahrscheinlichkeit null.", r[1], r[2], unter="Ob die Grenze selbst dazugehört, ist egal. Ein einzelner Wert hat ja die Wahrscheinlichkeit 0.")
        self.teil("Die Grenze ist gesucht")
        K1 = Glocke(80, 8, marken=(64, 72, 80)); F = K1.flaeche(None, 90.25, BLAUFELD); c = text("$c$", 34, C_).move_to(K1.p(90.25, -.33)); pz = text("90 %", 34).move_to(K1.p(80, 1)); r = zl("$P(X \\leq c) = 0,9$", "Umkehrung: invNorm", "$c \\approx 90,25$", "die besten 10 %: über $90,25$", x=-.4, y=1.7, d=1, g=38)
        self.sag("Jetzt umgekehrt: Die Fläche ist bekannt, die Grenze c ist gesucht.", K1, [F, c, pz, r[0]])
        self.sag("Dafür gibt es im Rechner die Umkehrfunktion. Sie braucht immer die Fläche links von der Grenze.", r[1], r[2])
        self.sag("Zu den besten zehn Prozent gehört also, wer mehr als neunzig Komma zwei fünf Punkte hat.", r[3], unter="Zu den besten 10 % gehört also, wer mehr als 90,25 Punkte hat.")
        self.teil("Erst normal, dann binomial")
        z = zl("Einer von 10 hat mehr als 90 Punkte:   $p = 0,106$", "$Y$: Anzahl,   binomial mit  $n = 10$,   $p = 0,106$", "$P(Y \\geq 2) = 1 - P(Y \\leq 1) \\approx 0,286$", y=1.6, d=1.1, g=38)
        self.sag("Oft folgt eine zweite Frage: Wie wahrscheinlich ist es, dass von zehn Personen mindestens zwei über neunzig liegen?", z[0], unter="Oft folgt eine zweite Frage: Wie wahrscheinlich ist es, dass von 10 Personen mindestens 2 über 90 liegen?")
        self.sag("Jetzt zählen Sie Treffer. Das ist eine Binomialverteilung mit der eben berechneten Wahrscheinlichkeit.", z[1])
        self.sag("Mit dem Gegenereignis ergibt sich knapp neunundzwanzig Prozent.", z[2], unter="Mit dem Gegenereignis ergibt sich knapp 29 %.")
        self.heft("Füllmengen in ml: normalverteilt mit  $μ = 500$,  $σ = 4$.", "(1)  Wie viel Prozent der Flaschen haben weniger als 493 ml?", "(2)  Welche Menge unterschreiten nur 5 % der Flaschen?")
        self.sag("Jetzt Sie, und zwar mit dem Taschenrechner. Halten Sie das Video dafür an.")
        self.denkpause()
        L = gut("$P(X < 493) \\approx 0,040 = 4$ %", "$P(X \\leq c) = 0,05$:   $c \\approx 493,4$ (ml)", y=-.1, d=1.1)
        self.sag("Etwa vier Prozent der Flaschen haben zu wenig Inhalt.", L[0], unter="Etwa 4 % der Flaschen haben zu wenig Inhalt.")
        self.sag("Die Fläche links ist null Komma null fünf. Die gesuchte Grenze liegt bei vierhundertdreiundneunzig Komma vier Milliliter.", L[1], unter="Die Fläche links ist 0,05. Die gesuchte Grenze liegt bei 493,4 ml.")
        k, m = self.kasten("Rechnen mit der Normalverteilung", "Grenzen bekannt: Fläche berechnen", "Fläche bekannt: invNorm, immer von links", "danach zählen: binomial")
        self.sag("Merke: Skizzieren Sie die Glocke und färben Sie die Fläche ein.", k, m[0])
        self.sag("Dann sehen Sie, ob die Fläche oder die Grenze gesucht ist.", m[1], m[2], pause=.8)
