"""MJ2-3.4 Fehler beim Testen"""
from bausteine import *


class MJ2_3_4(Video):
    nummer, titel = "MJ2-3.4", "Fehler beim Testen"
    kurz, code = "Leistungsfach: Zwei Arten, sich zu irren", "9HTN7"

    def inhalt(self):
        from math import comb
        rolle(p=M_, n=C_)
        bn = lambda n, p, a, b: [comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(a, b + 1)]
        self.teil("Zwei Arten, sich zu irren")
        G, Z = tabelle([["", "$H_{0}$ ist wahr", "$H_{0}$ ist falsch"], ["$H_{0}$ verworfen", "Fehler 1. Art", "richtig"], ["nicht verworfen", "richtig", "Fehler 2. Art"]], (-1, 1), (3.8, 3.6, 3.8), .9, 34); faerbe(Z[1][1], ROT); faerbe(Z[2][2], BLAU); w = zl("Rauchmelder,  $H_{0}$:  Es brennt nicht.", "1. Art: Fehlalarm     2. Art: Er bleibt still.", y=-1.1, d=.85, g=36)
        self.sag("Ein Test kann falsch entscheiden, und zwar auf zwei Arten.", [G, *Z[0], Z[1][0], Z[2][0], Z[1][2], Z[2][1]])
        self.sag("Fehler erster Art: Die Nullhypothese stimmt, wird aber verworfen.", Z[1][1])
        self.sag("Fehler zweiter Art: Sie ist falsch, und Sie merken es nicht.", Z[2][2])
        self.sag("Beim Rauchmelder ist das eine ein Fehlalarm, beim anderen bleibt er still, obwohl es brennt.", w[0], w[1])
        self.teil("Beide Fehler berechnen")
        W1 = Saeulen(bn(50, .2, 0, 32), (-6.4, .4), .155, 11, 0, 4); W2 = Saeulen(bn(50, .4, 0, 32), (-6.4, -2), .155, 11, 0, 4); r = zl("$H_{0}$:  $p \\leq 0,2$,   $n = 50$,   $K = \\{16; ...; 50\\}$", "1. Art  ($p = 0,2$):", "$P(X \\geq 16) \\approx 3,1$ %", "2. Art  (in Wahrheit $p = 0,4$):", "$P(X \\leq 15) \\approx 9,6$ %", x=-.6, y=1.9, d=.92, g=34)
        self.sag("Ein Beispiel: Die Nullhypothese wird ab sechzehn Treffern verworfen.", r[0], W1, unter="Ein Beispiel: Die Nullhypothese wird ab 16 Treffern verworfen.")
        self.sag("Für den Fehler erster Art rechnen Sie mit null Komma zwei. Der Bereich ab sechzehn hat etwa drei Komma eins Prozent.", [*W1.faerbe(range(16, 33), ROTHELL)], r[1], r[2], unter="Für den Fehler erster Art rechnen Sie mit 0,2. Der Bereich ab 16 hat etwa 3,1 %.")
        self.sag("Für den Fehler zweiter Art brauchen Sie den wahren Wert. Angenommen, er ist null Komma vier.", W2, r[3], unter="Für den Fehler zweiter Art brauchen Sie den wahren Wert. Angenommen, er ist 0,4.")
        self.sag("Der Test merkt nichts, wenn es höchstens fünfzehn Treffer gibt. Das passiert in neun Komma sechs Prozent der Fälle.", [*W2.faerbe(range(0, 16), BLAUFELD)], r[4], unter="Der Test merkt nichts, wenn es höchstens 15 Treffer gibt. Das passiert in 9,6 % der Fälle.")
        self.teil("Kann man beide klein machen?")
        G, Z = tabelle([["$n$", "$K$ ab", "1. Art", "2. Art bei $0{,}4$"], ["$50$", "$16$", "$3,1$ %", "$9,6$ %"], ["$100$", "$28$", "$3,4$ %", "$0,5$ %"]], (-1.4, .9), (1.8, 2, 2.4, 3.8), .85, 36); w = zl("strengeres Niveau: 2. Art wird größer", "größere Stichprobe: beide klein", y=-1.1, d=.85, g=38)
        self.sag("Ein strengeres Niveau senkt den ersten Fehler, aber der zweite wird größer.", [G, *Z[0], *Z[1]], w[0])
        self.sag("Mit einer größeren Stichprobe wird der zweite Fehler viel kleiner: nur noch ein halbes Prozent.", [*Z[2]], w[1])
        self.teil("Niveau und Irrtumswahrscheinlichkeit")
        z = zl("Signifikanzniveau: Obergrenze, vorher festgelegt  ($5$ %)", "Irrtumswahrscheinlichkeit: der genaue Wert  ($3,1$ %)", "Treffer sind ganze Zahlen,", "genau $5$ % gelingt deshalb fast nie.", y=1.6, d=1, g=36)
        self.sag("Diese zwei Begriffe werden oft verwechselt. Das Niveau ist eine Obergrenze.", z[0])
        self.sag("Die Irrtumswahrscheinlichkeit ist der Wert, der wirklich herauskommt.", z[1])
        self.sag("Weil es nur ganze Trefferzahlen gibt, liegt er meistens unter dem Niveau.", z[2], z[3])
        self.heft("Getestet wird  $H_{0}$:  $p \\leq 0,1$  mit  $n = 50$.", "$H_{0}$ wird ab 10 Treffern verworfen.", "(1)  Berechnen Sie den Fehler 1. Art für  $p = 0,1$.", "(2)  Berechnen Sie den Fehler 2. Art, wenn  $p = 0,3$  gilt.")
        self.sag("Jetzt Sie, und zwar mit dem Taschenrechner. Halten Sie das Video dafür an.")
        self.denkpause()
        L = gut("$P(X \\geq 10) \\approx 0,025 = 2,5$ %", "$P(X \\leq 9) \\approx 0,040 = 4,0$ %", y=-.7, d=1)
        self.sag("Mit null Komma eins sind zehn oder mehr Treffer nur zu zwei Komma fünf Prozent wahrscheinlich.", L[0], unter="Mit 0,1 sind 10 oder mehr Treffer nur zu 2,5 % wahrscheinlich.")
        self.sag("Mit null Komma drei gibt es zu vier Prozent höchstens neun Treffer. Dann bleibt der Fehler unbemerkt.", L[1], unter="Mit 0,3 gibt es zu 4 % höchstens 9 Treffer. Dann bleibt der Fehler unbemerkt.")
        k, m = self.kasten("Fehler beim Testen", "1. Art: $H_{0}$ wahr, aber verworfen", "2. Art: $H_{0}$ falsch, aber nicht verworfen", "größere Stichprobe hilft")
        self.sag("Merke: Der Fehler erster Art ist der Fehlalarm, der zweite die übersehene Gefahr.", k, m[0], m[1])
        self.sag("Den zweiten können Sie nur berechnen, wenn Sie einen wahren Wert annehmen.", m[2], pause=.8)
