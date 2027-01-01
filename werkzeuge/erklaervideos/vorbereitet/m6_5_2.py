"""M6-5.2 Dezimalzahlen multiplizieren und dividieren"""
from bausteine import *


class M6_5_2(Video):
    nummer, titel = "M6-5.2", "Dezimalzahlen multiplizieren und dividieren"
    kurz, code = "Wo kommt das Komma hin?", "W7PXD"

    def inhalt(self):
        self.teil("Kleiner als erwartet")
        A = gitter((-6.2, -2.1), 10, 10, .42, lambda i, j: LILAHELL if i < 3 and j < 4 else WHITE); n = [text("0,3", 32, X_).move_to(pt(-5.57, 2.4)), text("0,4", 32, C_).move_to(pt(-6.55, -1.26))]; e = zl("Das ganze Quadrat ist 1.", "12 von 100 Feldern sind lila.", ("$0,3 · 0,4 = 0,12$", ("0,3", X_), ("0,4", C_), ("0,12", Y_)), x=-1.3, y=1.4, d=1, g=40)
        self.sag("Dieses Quadrat ist ein Ganzes. Es hat einhundert kleine Felder.", A, e[0], unter="Dieses Quadrat ist ein Ganzes. Es hat 100 kleine Felder.")
        self.sag("Das lila Rechteck ist null Komma drei breit und null Komma vier hoch. Darin liegen zwölf Felder.", [n[0], n[1]], e[1], unter="Das lila Rechteck ist 0,3 breit und 0,4 hoch. Darin liegen 12 Felder.")
        self.sag("Also ist null Komma drei mal null Komma vier nur null Komma eins zwei. Zehntel mal Zehntel ergeben Hundertstel.", e[2], unter="Also ist 0,3 · 0,4 nur 0,12. Zehntel mal Zehntel ergeben Hundertstel.")
        self.teil("Erst ohne Komma rechnen")
        z = zl("$2,3 · 1,4$", "ohne Komma:  $23 · 14 = 322$", "$1 + 1 = 2$ Nachkommastellen", ("$2,3 · 1,4 = 3,22$", ("3,22", Y_)), "Überschlag:  $2 · 1,5 = 3$  ✓", y=2, d=.9, g=42)
        self.sag("Zwei Komma drei mal eins Komma vier. Lass zuerst die Kommas weg und rechne dreiundzwanzig mal vierzehn.", z[0], z[1], unter="2,3 · 1,4. Lass zuerst die Kommas weg und rechne 23 · 14.")
        self.sag("Zähle dann die Nachkommastellen beider Zahlen zusammen. Hier sind es zwei.", z[2])
        self.sag("So viele bekommt das Ergebnis: drei Komma zwei zwei. Der Überschlag passt.", z[3], z[4], unter="So viele bekommt das Ergebnis: 3,22. Der Überschlag passt.")
        self.teil("Wenn Stellen fehlen")
        z = zl("$0,2 · 0,04$", "$2 · 4 = 8$", "$1 + 2 = 3$ Nachkommastellen", ("$0,008$", ("0,008", Y_)), y=1.9, d=.95, g=44)
        self.sag("Null Komma zwei mal null Komma null vier. Ohne Komma ist das nur zwei mal vier ist acht.", z[0], z[1], unter="0,2 · 0,04. Ohne Komma ist das nur 2 · 4 = 8.")
        self.sag("Das Ergebnis braucht aber drei Nachkommastellen. Fülle vorne mit Nullen auf: null Komma null null acht.", z[2], z[3], unter="Das Ergebnis braucht aber drei Nachkommastellen. Fülle vorne mit Nullen auf: 0,008.")
        self.teil("Dividieren: Komma verschieben")
        z = zl(("$1,5 : 0,06$", ("1,5", X_), ("0,06", C_)), ("$= 15 : 0,6$", ("15", X_), ("0,6", C_)), ("$= 150 : 6 = 25$", ("150", X_), ("6", C_)), y=1.9, d=1.05, g=48); n = [text("· 10", 36, M_).move_to(pt(1.3, 1.35)), text("· 10", 36, M_).move_to(pt(1.3, .3))]; w = zl("Beide Zahlen mal 10: Das Ergebnis bleibt gleich.", y=-1.6, g=36)
        self.sag("Durch eine Dezimalzahl zu teilen ist unbequem. Verschiebe das Komma bei beiden Zahlen gleich weit.", z[0], [n[0], z[1]])
        self.sag("Das machst du, bis die zweite Zahl ganz ist. Einhundertfünfzig geteilt durch sechs sind fünfundzwanzig.", [n[1], z[2]], unter="Das machst du, bis die zweite Zahl ganz ist. 150 : 6 sind 25.")
        self.sag("Das ist wie beim Erweitern: Beide Zahlen werden gleich vergrößert, das Ergebnis ändert sich nicht.", w)
        self.heft("Berechne.", "(1)  $0,7 · 0,06$     (2)  $6,4 · 1,5$     (3)  $2,16 : 0,9$")
        self.sag("Jetzt du: Berechne alle drei Aufgaben. Halte das Video dafür an.")
        self.denkpause()
        L = gut("$7 · 6 = 42$,   also $0,042$", "$64 · 15 = 960$,   also $9,60 = 9,6$", "$21,6 : 9 = 2,4$", y=.4, d=1.05)
        self.sag("Die erste hat drei Nachkommastellen: null Komma null vier zwei. Die zweite ergibt neun Komma sechs null, kurz neun Komma sechs.", L[0], L[1], unter="Die erste hat drei Nachkommastellen: 0,042. Die zweite ergibt 9,60, kurz 9,6.")
        self.sag("Bei der dritten verschiebst du das Komma um eine Stelle: einundzwanzig Komma sechs geteilt durch neun ist zwei Komma vier.", L[2], unter="Bei der dritten verschiebst du das Komma um eine Stelle: 21,6 : 9 = 2,4.")
        k, m = self.kasten("Dezimalzahlen mal und geteilt", "Mal: ohne Komma rechnen, Nachkommastellen zusammenzählen", "Geteilt: Komma bei beiden gleich weit verschieben", "Mit einem Überschlag prüfen")
        self.sag("Merke: Beim Malnehmen zählst du die Nachkommastellen beider Zahlen zusammen.", k, m[0])
        self.sag("Beim Teilen verschiebst du beide Kommas gleich weit, bis die zweite Zahl ganz ist.", m[1], m[2], pause=.8)
