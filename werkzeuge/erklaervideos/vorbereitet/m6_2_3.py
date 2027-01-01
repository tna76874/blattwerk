"""M6-2.3 Brüche und Dezimalzahlen ordnen"""
from bausteine import *


class M6_2_3(Video):
    nummer, titel = "M6-2.3", "Brüche und Dezimalzahlen ordnen"
    kurz, code = "Welche Zahl ist größer?", "KP3WW"

    def inhalt(self):
        self.teil("Jede Zahl hat ihren Platz")
        Z = Strahl(-1, 2, 1, (-5.4, 1), 10.5, klein=.25); q = [Z.marke(w, t, f) for w, t, f in ((.75, "$\\frac{3}{4}$", ROT), (-.5, "$-\\frac{1}{2}$", BLAU), (1.25, "$\\frac{5}{4}$", GRUEN))]; r = zl("Jedes Ganze ist in 4 Teile geteilt: Viertelschritte.", "Weiter links heißt kleiner.", y=-1, g=38)
        self.sag("Auch Brüche haben einen Platz auf der Zahlengeraden. Hier ist jedes Ganze in Viertel geteilt.", Z, r[0])
        self.sag("Drei Viertel liegen kurz vor der eins. Fünf Viertel liegen einen Schritt hinter der eins.", q[0], q[2], unter="Drei Viertel liegen kurz vor der 1. Fünf Viertel liegen einen Schritt hinter der 1.")
        self.sag("Minus ein Halb liegt links von der Null. Und wie immer gilt: Weiter links heißt kleiner.", q[1], r[1])
        self.teil("Bruch und Dezimalzahl")
        z = [satz("$\\dfrac{3}{5} = \\dfrac{6}{10} = 0,6$", -5.6, 1.5, g=46), satz("$\\dfrac{7}{20} = \\dfrac{35}{100} = 0,35$", -5.6, -.3, g=46), satz("$\\dfrac{3}{8} = 3 : 8 = 0,375$", -5.6, -2.1, g=46)]; [male(a, (b, Y_)) for a, b in zip(z, ("0,6", "0,35", "0,375"))]; n = [text(t, 36).move_to(pt(1.4, y), aligned_edge=LEFT) for t, y in (("mit 2 erweitert", 1.5), ("mit 5 erweitert", -.3), ("dividiert", -2.1))]
        self.sag("Brüche und Dezimalzahlen sind zwei Schreibweisen. Erweitere auf Zehntel, dann kannst du die Dezimalzahl ablesen.", z[0], n[0])
        self.sag("Oder auf Hundertstel. Aus sieben Zwanzigstel werden fünfunddreißig Hundertstel.", z[1], n[1], unter="Oder auf Hundertstel. Aus 7/20 werden 35 Hundertstel.")
        self.sag("Klappt das nicht leicht, teilst du den Zähler durch den Nenner.", z[2], n[2])
        self.teil("Vergleichen")
        z = zl("$0,8$ und $0,65$:", ("$0,80 > 0,65$", ("0,80", Y_)), y=1.9, d=.9, g=44); e = [satz(t, x, -.7, g=46) for t, x in (("$\\dfrac{5}{8} = \\dfrac{15}{24}$", -5.6), ("$\\dfrac{7}{12} = \\dfrac{14}{24}$", -1.4), ("$\\dfrac{5}{8} > \\dfrac{7}{12}$", 2.8))]; [male(a, ("24", C_)) for a in e[:2]]
        self.sag("Was ist größer: null Komma acht oder null Komma sechs fünf? Viele tippen auf die längere Zahl. Das ist falsch.", z[0], unter="Was ist größer: 0,8 oder 0,65? Viele tippen auf die längere Zahl. Das ist falsch.")
        self.sag("Hänge eine Null an. Dann siehst du: achtzig Hundertstel sind mehr als fünfundsechzig Hundertstel.", z[1], unter="Hänge eine Null an. Dann siehst du: 80 Hundertstel sind mehr als 65 Hundertstel.")
        self.sag("Brüche bringst du auf den gleichen Nenner. Dann entscheidet der Zähler.", e[0], e[1], e[2])
        self.teil("Negative Zahlen: Die Ordnung dreht sich um")
        Z = Strahl(-1, 1, 1, (-5.4, 1), 10.5, klein=.25); q = [Z.marke(w, t, f) for w, t, f in ((-.75, "$-\\frac{3}{4}$", ROT), (-.25, "$-\\frac{1}{4}$", ROT), (.25, "$\\frac{1}{4}$", BLAU), (.75, "$\\frac{3}{4}$", BLAU))]; e = [satz("$\\dfrac{1}{4} < \\dfrac{3}{4}$", -5.4, -1.3, g=46, farbe=BLAU), satz("$-\\dfrac{3}{4} < -\\dfrac{1}{4}$", -.8, -1.3, g=46, farbe=ROT)]
        self.sag("Ein Viertel ist kleiner als drei Viertel. Das kennst du.", [Z, q[2], q[3]], e[0])
        self.sag("Bei den negativen Zahlen liegt minus drei Viertel weiter links. Also ist minus drei Viertel die kleinere Zahl.", [q[0], q[1]], e[1], unter="Bei den negativen Zahlen liegt −3/4 weiter links. Also ist −3/4 die kleinere Zahl.")
        self.heft("Ordne. Beginne mit der kleinsten Zahl.", "$0,7$     $-0,9$     $\\frac{3}{4}$     $0,65$     $-\\frac{1}{2}$")
        self.sag("Jetzt du: Ordne die fünf Zahlen. Halte das Video dafür an.")
        self.denkpause()
        L = gut("$\\frac{3}{4} = 0,75$   und   $-\\frac{1}{2} = -0,5$", "$-0,9 < -\\frac{1}{2} < 0,65 < 0,7 < \\frac{3}{4}$", y=.3, d=1.2)
        self.sag("Schreibe zuerst alles als Dezimalzahl.", L[0])
        self.sag("Dann ordnest du: zuerst die negativen Zahlen, minus null Komma neun ganz links.", L[1], unter="Dann ordnest du: zuerst die negativen Zahlen, −0,9 ganz links.")
        k, m = self.kasten("Zahlen ordnen", "Gleicher Nenner oder Dezimalzahl, dann vergleichen", "Dezimalzahlen: Nullen anhängen", "Weiter links auf der Zahlengeraden ist kleiner")
        self.sag("Merke: Bring die Zahlen in die gleiche Schreibweise. Dann kannst du sie vergleichen.", k, m[0], m[1])
        self.sag("Bei negativen Zahlen hilft der Blick auf die Zahlengerade.", m[2], pause=.8)
