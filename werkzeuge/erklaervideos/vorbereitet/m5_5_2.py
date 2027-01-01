"""M5-5.2 Ganze Zahlen addieren und subtrahieren"""
from bausteine import *


class M5_5_2(Video):
    nummer, titel = "M5-5.2", "Ganze Zahlen addieren und subtrahieren"
    kurz, code = "Nach rechts, nach links, Vorzeichen zuerst", "TE3DJ"

    def inhalt(self):
        self.teil("Plus nach rechts, minus nach links")
        S = Strahl(-8, 6, 1, (-6.1, .7), 11.6, form=lambda w: f"{w:.0f}"); a = S.marke(-3, None, DUNKEL); b1 = S.bogen(-3, 4, "$+7$", GRUEN); b2 = S.bogen(-3, -8, "$-5$", ROT, True); b2.shift(DOWN * .45); r = zl(("$-3 + 7 = 4$", ("+7", GRUEN)), ("$-3 - 5 = -8$", ("−5", ROT)), y=-1.9, d=.9, g=42)
        self.sag("Stell dir vor, du stehst auf der Zahlengeraden bei minus drei.", S, a, unter="Stell dir vor, du stehst auf der Zahlengeraden bei −3.")
        self.sag("Plus sieben heißt: sieben Schritte nach rechts. Du landest bei der vier.", b1, r[0], unter="Plus 7 heißt: 7 Schritte nach rechts. Du landest bei der 4.")
        self.sag("Minus fünf heißt: fünf Schritte nach links. Du landest bei minus acht.", b2, r[1], unter="Minus 5 heißt: 5 Schritte nach links. Du landest bei −8.")
        self.teil("Aus zwei Zeichen wird eins")
        z = zl(("$6 + (+2) = 6 + 2$"), ("$6 + (-2) = 6 - 2$"), ("$6 - (+2) = 6 - 2$"), ("$6 - (-2) = 6 + 2$"), x=-5.8, y=1.9, d=.95, g=44); [farbig(z[i], GRUEN if i in (0, 3) else ROT, 1, 2, 3, 4, 5, 8) for i in range(4)]; n = zl("gleiche Zeichen: $+$", "verschiedene Zeichen: $-$", x=.9, y=1.5, d=1, g=36); farbig(n[0], GRUEN, -1); farbig(n[1], ROT, -1)
        self.sag("Oft stehen zwei Zeichen hintereinander. Die fasst du zu einem zusammen.", z[0], z[1], z[2], z[3])
        self.sag("Sind die Zeichen gleich, wird daraus plus. Sind sie verschieden, wird daraus minus.", n[0], n[1])
        w = zl("3 € Schulden erlassen:  $-(-3) = +3$", y=-2, g=38)
        self.sag("Warum wird minus minus drei zu plus drei? Nimmt dir jemand drei Euro Schulden weg, hast du drei Euro mehr.", w, unter="Warum wird minus minus drei zu plus drei? Nimmt dir jemand 3 € Schulden weg, hast du 3 € mehr.")
        self.teil("Erst das Vorzeichen, dann rechnen")
        z = zl("$-18 - 25$", ("gleich:  Beträge addieren"), "$= -(18 + 25) = -43$", x=-6.1, y=1.8, d=1, g=40, bis=-.2) + zl("$-18 + 25$", "verschieden:  Unterschied", "$= +(25 - 18) = 7$", x=.5, y=1.8, d=1, g=40)
        self.sag("Bei großen Zahlen hilft kein Zahlenstrahl. Dann bestimmst du zuerst das Vorzeichen.", z[0], z[3])
        self.sag("Links gehen beide ins Minus. Du addierst die Beträge und setzt ein Minus davor.", z[1], z[2])
        self.sag("Rechts ziehen sie in verschiedene Richtungen. Die fünfundzwanzig ist stärker, also ist das Ergebnis positiv.", z[4], z[5], unter="Rechts ziehen sie in verschiedene Richtungen. Die 25 ist stärker, also ist das Ergebnis positiv.")
        self.teil("Geschickt zusammenfassen")
        z = zl(("$-16 + 29 - 14$", ("−16", ROT), ("+29", GRUEN), ("−14", ROT)), ("$= -16 - 14 + 29$", ("−16", ROT), ("−14", ROT), ("+29", GRUEN)), ("$= -30 + 29 = -1$", ("−30", ROT), ("+29", GRUEN)), y=1.7, d=1.1, g=46)
        self.sag("Jede Zahl gehört mit ihrem Vorzeichen zusammen. Dann darfst du vertauschen.", z[0])
        self.sag("Sammle zum Beispiel alle Minuszahlen: minus sechzehn und minus vierzehn sind zusammen minus dreißig.", z[1], unter="Sammle zum Beispiel alle Minuszahlen: −16 und −14 sind zusammen −30.")
        self.sag("Plus neunundzwanzig ergibt minus eins.", z[2], unter="Plus 29 ergibt −1.")
        self.heft("Berechne.", "(1)  $12 - 30$       (2)  $-9 - (-15)$", "(3)  Kontostand $-45\\,$€, Einzahlung 60 €")
        self.sag("Jetzt du: Berechne alle drei Aufgaben. Halte das Video dafür an.")
        self.denkpause()
        L = gut("$12 - 30 = -18$", "$-9 + 15 = 6$", "$-45\\,$€${}+ 60\\,$€ = 15 €", y=0, d=1)
        self.sag("Zwölf minus dreißig ist minus achtzehn. Bei der zweiten wird aus zwei Minuszeichen ein Plus, und minus neun plus fünfzehn ist sechs.", L[0], L[1], unter="12 − 30 = −18. Bei der zweiten wird aus zwei Minuszeichen ein Plus, und −9 + 15 = 6.")
        self.sag("Auf dem Konto sind danach fünfzehn Euro.", L[2], unter="Auf dem Konto sind danach 15 €.")
        k, m = self.kasten("Ganze Zahlen addieren", "$+$ nach rechts,  $-$ nach links", "gleiche Zeichen: $+$,  verschiedene: $-$", "Erst das Vorzeichen, dann die Beträge")
        self.sag("Merke: Plus geht nach rechts, minus nach links.", k, m[0])
        self.sag("Zwei gleiche Zeichen werden zu plus, zwei verschiedene zu minus.", m[1], m[2], pause=.8)
