"""M5-1.1 Große Zahlen lesen, ordnen, runden"""
from bausteine import *


class M5_1_1(Video):
    nummer, titel = "M5-1.1", "Große Zahlen lesen, ordnen, runden"
    kurz, code = "Dreierpäckchen, Zahlenstrahl und Runden", "4WR9J"

    def inhalt(self):
        self.teil("Große Zahlen in Dreierpäckchen")
        F = (BLAUFELD, OCKERHELL, LILAHELL); N = ("Millionen", "Tausend", "Einer"); B = [VGroup(karten(c, (-4.1 + i * 3.7, 1.2), 1.0, 1.1, F[i], 50), text(N[i], 34).move_to(pt(-4.1 + i * 3.7, .2))) for i, c in enumerate((("", "3", "8"), ("0", "5", "2"), ("6", "0", "0")))]; roh = text("38052600", 60).move_to(pt(-.4, 1.2))
        self.sag("Diese Zahl hat acht Ziffern. So am Stück kann man sie kaum lesen.", roh)
        self.sag("Darum teilen wir sie von rechts in Dreierpäckchen: Einer, Tausend und Millionen.", FadeOut(roh), B[2], B[1], B[0])
        w = satz("38 Millionen 52 Tausend 600", -5.6, -1.1, g=44)
        self.sag("Jetzt liest du Päckchen für Päckchen: achtunddreißig Millionen zweiundfünfzig Tausend sechshundert.", *[hebe(b[0], 1.1) for b in B], w, unter="Jetzt liest du Päckchen für Päckchen: 38 Millionen 52 Tausend 600.")
        e = satz("Die 5 steht für 50 Tausend.", -5.6, -2.1, ("5", C_), ("50", C_), g=36)
        self.sag("Jede Ziffer hat ihren Stellenwert. Die fünf steht hier für fünfzig Tausend. Und die Null davor hält nur den Platz frei.", [hebe(B[1][0][1]), e], hebe(B[1][0][0]), unter="Jede Ziffer hat ihren Stellenwert. Die 5 steht hier für 50 Tausend. Und die Null davor hält nur den Platz frei.")
        self.teil("Zahlen am Zahlenstrahl")
        S = Strahl(0, 600, 100, (-5.6, 1), 11, klein=20); a = S.marke(240, "?"); r = zl("5 Schritte für 100, also 1 Schritt für 20", ("200 + 20 + 20 = 240", ("240", M_)), y=-.9, g=38)
        self.sag("Auf dem Zahlenstrahl ist zuerst wichtig, was ein kleiner Strich bedeutet.", S, a)
        self.sag("Von null bis einhundert sind es fünf kleine Schritte. Jeder Schritt ist also zwanzig wert.", hebe(VGroup(S.z[0], S.z[100]), 1.4), r[0], unter="Von 0 bis 100 sind es 5 kleine Schritte. Jeder Schritt ist also 20 wert.")
        self.sag("Der Punkt liegt zwei Schritte hinter der zweihundert. Das ist die zweihundertvierzig.", hebe(a, 1.4), r[1], unter="Der Punkt liegt zwei Schritte hinter der 200. Das ist die 240.")
        self.teil("Ordnen: von links vergleichen")
        z = [karten(tuple(t), (-3.2, y), .95, .95, [WHITE if i < k else OCKERHELL for i in range(4)], 46) for t, y, k in (("7390", 2, 1), ("7309", .8, 2), ("7093", -.4, 1))]; r = zl("gleich viele Stellen:", "von links vergleichen", "", ("7093 < 7309 < 7390", ("7093", M_)), x=.2, y=2, d=.8, g=36)
        self.sag("Welche dieser Zahlen ist die kleinste? Alle haben vier Stellen und beginnen mit sieben.", z, unter="Welche dieser Zahlen ist die kleinste? Alle haben 4 Stellen und beginnen mit 7.")
        self.sag("Dann entscheidet die nächste Stelle von links. Die null ist kleiner als die drei, also ist siebentausenddreiundneunzig die kleinste Zahl.", [r[0], r[1]], hebe(z[2][1], 1.4), unter="Dann entscheidet die nächste Stelle von links. Die 0 ist kleiner als die 3, also ist 7093 die kleinste Zahl.")
        self.sag("Bei den beiden anderen ist auch die zweite Stelle gleich. Dort entscheidet die dritte.", hebe(VGroup(z[0][2], z[1][2]), 1.3), r[3])
        self.teil("Runden")
        k = karten("4 2 6 8".split(), (-3.4, 1.4), 1.1, 1.15, [WHITE, LILAHELL, OCKERHELL, WHITE], 52); n = [text("Hunderter", 30, Y_).move_to(pt(-4.2, 2.35)), text("rechts daneben", 30, C_).move_to(pt(-2.85, .45))]; r = zl("0, 1, 2, 3, 4:  abrunden", "5, 6, 7, 8, 9:  aufrunden", x=.6, y=1.8, d=.9, g=36); q = satz("$4268 ≈ 4300$", -5.1, -.6, g=50); male(q, ("4300", Y_))
        self.sag("Runde diese Zahl auf Hunderter. Die Hunderterstelle ist die zwei.", k, n[0], unter="Runde diese Zahl auf Hunderter. Die Hunderterstelle ist die 2.")
        self.sag("Entscheidend ist nur die Ziffer rechts daneben. Bei null bis vier rundest du ab, bei fünf bis neun auf.", [n[1], hebe(k[2])], r[0], r[1], unter="Entscheidend ist nur die Ziffer rechts daneben. Bei 0 bis 4 rundest du ab, bei 5 bis 9 auf.")
        self.sag("Hier steht eine sechs, also aufrunden. Aus der zwei wird eine drei, dahinter kommen Nullen: viertausenddreihundert.", hebe(r[1], 1.1), q, unter="Hier steht eine 6, also aufrunden. Aus der 2 wird eine 3, dahinter kommen Nullen: 4300.")
        v = zl("Telefonnummer, Postleitzahl: nie runden!", y=-1.9, g=34)
        self.sag("Runde nur, wenn es nicht genau sein muss. Eine Telefonnummer rundest du nie.", v)
        self.heft("Runde 59 738", "(1)  auf Zehner     (2)  auf Hunderter     (3)  auf Tausender")
        self.sag("Jetzt du: Runde neunundfünfzigtausendsiebenhundertachtunddreißig auf Zehner, auf Hunderter und auf Tausender. Halte das Video dafür an.", unter="Jetzt du: Runde 59 738 auf Zehner, auf Hunderter und auf Tausender. Halte das Video dafür an.")
        self.denkpause()
        L = gut("$59\\,738 ≈ 59\\,740$", "$59\\,738 ≈ 59\\,700$", "$59\\,738 ≈ 60\\,000$", y=.6, d=1.05)
        self.sag("Auf Zehner sind es neunundfünfzigtausendsiebenhundertvierzig und auf Hunderter neunundfünfzigtausendsiebenhundert.", L[0], L[1], unter="Auf Zehner sind es 59 740 und auf Hunderter 59 700.")
        self.sag("Auf Tausender musst du aufrunden. Aus neunundfünfzig Tausend werden sechzig Tausend.", L[2], unter="Auf Tausender musst du aufrunden. Aus 59 Tausend werden 60 Tausend.")
        k, m = self.kasten("Große Zahlen", "Lesen: von rechts in Dreierpäckchen", "Ordnen: erst Stellen zählen, dann von links vergleichen", "Runden: auf die Ziffer rechts daneben schauen")
        self.sag("Merke: Große Zahlen liest du in Dreierpäckchen und vergleichst sie von links.", k, m[0], m[1])
        self.sag("Beim Runden zählt nur die Ziffer rechts neben der Rundungsstelle.", m[2], pause=.8)
