"""M5-1.3 Addieren und Subtrahieren"""
from bausteine import *


class M5_1_3(Video):
    nummer, titel = "M5-1.3", "Addieren und Subtrahieren"
    kurz, code = "Überschlagen, untereinander rechnen, Probe machen", "C3KMK"

    def inhalt(self):
        self.teil("Die Fachwörter")
        a = [karten((t,), (x, y), b, 1, f, 40) for t, x, y, b, f in (("$350$", -4.6, 1.7, 1.8, BLAUFELD), ("$120$", -2, 1.7, 1.8, BLAUFELD), ("$470$", .8, 1.7, 1.8, LILAHELL), ("$350$", -4.6, -.9, 1.8, BLAUFELD), ("$120$", -2, -.9, 1.8, OCKERHELL), ("$230$", .8, -.9, 1.8, LILAHELL))]; o = [text(t, 46).move_to(pt(x, y)) for t, x, y in (("$+$", -3.3, 1.7), ("$=$", -.6, 1.7), ("$-$", -3.3, -.9), ("$=$", -.6, -.9))]; n = [text(t, 30).move_to(pt(x, y)) for t, x, y in (("Summand", -4.6, .8), ("Summand", -2, .8), ("Wert der Summe", 1, .8), ("Minuend", -4.6, -1.8), ("Subtrahend", -2, -1.8), ("Wert der Differenz", 1.2, -1.8))]
        self.sag("Beim Addieren heißen die beiden Zahlen Summanden. Heraus kommt der Wert der Summe.", [*a[:3], *o[:2]], n[0], n[1], n[2])
        self.sag("Beim Subtrahieren ziehst du den Subtrahenden vom Minuenden ab. Heraus kommt der Wert der Differenz.", [*a[3:], *o[2:]], n[3], n[4], n[5])
        self.teil("Erst überschlagen, dann rechnen")
        Z, S = schriftlich(["5837", "+ 684", " 11  ", "6521"], (-1.9, 1.9), strich=(2,), klein=(2,), e=.75, h=.9, g=54); u = zl("Überschlag:", ("$5800 + 700 = 6500$", ("6500", Y_)), x=.4, y=1.8, d=.8, g=38)
        self.sag("Wir addieren fünftausendachthundertsiebenunddreißig und sechshundertvierundachtzig. Zuerst der Überschlag mit gerundeten Zahlen: Es müssen etwa sechstausendfünfhundert sein.", [Z[0], Z[1]], u[0], u[1], unter="Wir addieren 5837 und 684. Zuerst der Überschlag mit gerundeten Zahlen: Es müssen etwa 6500 sein.")
        self.sag("Jetzt stehen Einer unter Einern und Zehner unter Zehnern. Wir beginnen rechts: sieben plus vier ist elf.", hebe(VGroup(Z[0][3], Z[1][-1])), [S[0], Z[3][3]], unter="Jetzt stehen Einer unter Einern und Zehner unter Zehnern. Wir beginnen rechts: 7 + 4 = 11.")
        self.sag("Die eins schreibst du, die andere eins wird Übertrag bei den Zehnern. So geht es Spalte für Spalte weiter.", FadeIn(Z[2]), [Z[3][2], Z[3][1]], Z[3][0], unter="Die 1 schreibst du, die andere 1 wird Übertrag bei den Zehnern. So geht es Spalte für Spalte weiter.")
        p = zl("6521 liegt nah bei 6500 ✓", x=.4, y=-.4, g=36, farbe=GRUEN)
        self.sag("Das Ergebnis liegt nah am Überschlag. Das passt.", p)
        self.teil("Schriftlich subtrahieren: ergänzen")
        Z, S = schriftlich(["6203", "−2578", "111 ", "3625"], (-1.9, 1.9), strich=(2,), klein=(2,), e=.75, h=.9, g=54); u = zl("8 + 5 = 13", "schreibe 5, Übertrag 1", "7 + 1 = 8,   8 + 2 = 10", "schreibe 2, Übertrag 1", x=.4, y=1.9, d=.85, g=36)
        self.sag("Beim Subtrahieren fragst du: Wie viel fehlt? Von acht bis drei geht nicht, also bis dreizehn.", [Z[0], Z[1], S[0]], hebe(VGroup(Z[0][3], Z[1][-1])), unter="Beim Subtrahieren fragst du: Wie viel fehlt? Von 8 bis 3 geht nicht, also bis 13.")
        self.sag("Von acht bis dreizehn fehlen fünf. Schreibe die fünf und merke dir einen Übertrag für die nächste Spalte.", u[0], [u[1], Z[3][3], Z[2][2]], unter="Von 8 bis 13 fehlen 5. Schreibe die 5 und merke dir einen Übertrag für die nächste Spalte.")
        self.sag("Der Übertrag kommt unten dazu: sieben plus eins ist acht. Von acht bis zehn fehlen zwei. Wieder ein Übertrag.", u[2], [u[3], Z[3][2], Z[2][1]], unter="Der Übertrag kommt unten dazu: 7 + 1 = 8. Von 8 bis 10 fehlen 2. Wieder ein Übertrag.")
        self.sag("So geht es weiter. Heraus kommt dreitausendsechshundertfünfundzwanzig.", [Z[3][1], Z[2][0]], Z[3][0], unter="So geht es weiter. Heraus kommt 3625.")
        p = zl("Probe:  3625 + 2578 = 6203 ✓", x=.4, y=-1.6, g=36, farbe=GRUEN)
        self.sag("Die Probe ist einfach: Ergebnis plus abgezogene Zahl muss wieder die erste Zahl sein.", p)
        self.heft("Berechne mit Überschlag und Probe.", "$7104 - 1856$")
        self.sag("Jetzt du: Berechne siebentausendeinhundertvier minus eintausendachthundertsechsundfünfzig. Mache vorher einen Überschlag und danach die Probe. Halte das Video dafür an.", unter="Jetzt du: Berechne 7104 − 1856. Mache vorher einen Überschlag und danach die Probe. Halte das Video dafür an.")
        self.denkpause()
        L = zl("Überschlag:  $7100 - 1900 = 5200$", y=.7) + gut("$7104 - 1856 = 5248$", y=-.4, g=46) + zl("Probe:  $5248 + 1856 = 7104$", y=-1.5)
        self.sag("Der Überschlag sagt etwa fünftausendzweihundert. Genau sind es fünftausendzweihundertachtundvierzig.", L[0], L[1], unter="Der Überschlag sagt etwa 5200. Genau sind es 5248.")
        self.sag("Und die Probe stimmt: fünftausendzweihundertachtundvierzig plus eintausendachthundertsechsundfünfzig ist siebentausendeinhundertvier.", L[2], unter="Und die Probe stimmt: 5248 + 1856 = 7104.")
        k, m = self.kasten("Addieren und Subtrahieren", "Erst überschlagen", "Einer unter Einer, Überträge mitschreiben", "Probe: Ergebnis + Subtrahend = Minuend")
        self.sag("Merke: Erst überschlagen, dann stellengerecht untereinander rechnen.", k, m[0], m[1])
        self.sag("Bei der Subtraktion prüfst du mit einer Addition.", m[2], pause=.8)
