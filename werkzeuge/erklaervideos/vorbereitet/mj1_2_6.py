"""MJ1-2.6 Abi-Training: Das Rückhaltebecken"""
from bausteine import *


class MJ1_2_6(Video):
    nummer, titel = "MJ1-2.6", "Abi-Training: Das Rückhaltebecken"
    kurz, code = "Rate, Bestand und größter Wasserstand", "EH7XC"

    def inhalt(self):
        rolle(r=Y_, t=X_, R=ZWEI, B=ZWEI)
        NB = lambda: Netz((0, 12), (-3, 9), .46, .36, ort=(-3.7, -.1), schritt=(3, 3), namen=("$t$", "$r$")); g = lambda t: .3 * (t - 3) * (t - 9)
        self.teil("Was zeigt der Graph?")
        N = NB(); K1 = N.kurve(g, 0, 12, Y_); F = [flaeche(N, g, 0, 3, BLAUFELD), flaeche(N, g, 3, 9, ROTHELL), flaeche(N, g, 9, 12, BLAUFELD)]; r = zl("$r(t) = 0,3 · (t - 3) · (t - 9)$", "$t$ in Stunden,", "$r$ in 1000 m³ pro Stunde", "$r > 0$:  Wasser fließt zu", "$r < 0$:  Wasser fließt ab", x=-.2, y=1.9, d=.9, g=36)
        self.sag("In ein Becken fließt Wasser. r ist die Änderungsrate, und zu Beginn sind vierzig Tausend Kubikmeter darin.", [N, K1], r[0], [r[1], r[2]], unter="In ein Becken fließt Wasser. r ist die Änderungsrate, und zu Beginn sind 40 Tausend Kubikmeter darin.")
        self.sag("Achtung: Der Graph zeigt nicht den Wasserstand, sondern wie schnell er sich ändert.", hebe(r[2], 1.05))
        self.sag("Bis drei Uhr fließt Wasser zu, von drei bis neun Uhr fließt es ab, danach wieder zu.", [F[0], r[3]], [F[1], r[4]], F[2], unter="Bis 3 Uhr fließt Wasser zu, von 3 bis 9 Uhr fließt es ab, danach wieder zu.")
        self.teil("Den Bestand bestimmen")
        z = zl("$r(t) = 0,3t^{2} - 3,6t + 8,1$", "$R(t) = 0,1t^{3} - 1,8t^{2} + 8,1t$", "$B(t) = 40 + R(t)$", "$B(3) = 40 + 10,8 = 50,8$", y=1.8, d=1.05, g=44)
        self.sag("Für den Bestand brauchen Sie eine Stammfunktion. Multiplizieren Sie zuerst aus.", z[0], z[1])
        self.sag("Dazu kommt der Anfangsbestand vierzig.", z[2], unter="Dazu kommt der Anfangsbestand 40.")
        self.sag("Um drei Uhr sind also fünfzig Komma acht Tausend Kubikmeter im Becken.", z[3], unter="Um 3 Uhr sind also 50,8 Tausend Kubikmeter im Becken.")
        self.teil("Wann ist am meisten darin?")
        N = Netz((0, 12), (0, 30), .46, .14, ort=(-3.6, -.1), schritt=(3, 10), namen=("$t$", "$B$"), zahlen=False); zs = [text(str(k), 26, X_).move_to(N.p(k, 0) + DOWN * .25) for k in (3, 6, 9, 12)] + [text(str(k + 30), 26, Y_).move_to(N.p(0, k) + LEFT * .32) for k in (0, 10, 20)]; B = lambda t: 10 + .1 * t ** 3 - 1.8 * t * t + 8.1 * t; K1 = N.kurve(B, 0, 12, ZWEI); p = [N.punkt(t, B(t), M_) for t in (3, 9, 12)]; r = zl("$r(t) = 0$:   $t = 3$,   $t = 9$", "$t = 3$:  Maximum $50,8$", "$t = 9$:  Minimum $40$", "Rand:  $B(0) = 40$,  $B(12) = 50,8$", x=-.2, y=1.7, d=.95, g=37)
        self.sag("Extremstellen des Bestands sind Nullstellen der Rate: drei und neun.", [N, *zs, K1], r[0], unter="Extremstellen des Bestands sind Nullstellen der Rate: 3 und 9.")
        self.sag("Bei drei wechselt die Rate von plus nach minus, also ein Maximum. Bei neun ist es ein Minimum.", [p[0], r[1]], [p[1], r[2]], unter="Bei 3 wechselt die Rate von plus nach minus, also ein Maximum. Bei 9 ist es ein Minimum.")
        self.sag("Prüfen Sie immer die Ränder! Nach zwölf Stunden ist genauso viel Wasser im Becken wie um drei Uhr.", [p[2], r[3]], unter="Prüfen Sie immer die Ränder! Nach 12 Stunden ist genauso viel Wasser im Becken wie um 3 Uhr.")
        self.teil("Weitere typische Fragen")
        z = zl("mittlere Zuflussrate in den ersten 3 Stunden:", "$10,8 : 3 = 3,6$   (1000 m³ pro Stunde)", "Wann fließt es am schnellsten ab?", "$r'(t) = 0,6t - 3,6 = 0$:   $t = 6$,   $r(6) = -2,7$", y=1.8, d=1, g=40); [faerbe(z[i], BLAU) for i in (0, 2)]
        self.sag("Eine mittlere Rate ist Änderung durch Zeit.", z[0], z[1])
        self.sag("Am schnellsten fließt das Wasser ab, wo die Rate am kleinsten ist. Dafür leiten Sie r ab.", z[2])
        self.sag("Das ist nach sechs Stunden. Dann fließen zwei Komma sieben Tausend Kubikmeter pro Stunde ab.", z[3], unter="Das ist nach 6 Stunden. Dann fließen 2,7 Tausend Kubikmeter pro Stunde ab.")
        self.heft("Ohne Hilfsmittel:", "(1)  Berechnen Sie  $\\int^{1}_{0} (4x^{3} - 2x)\\,dx$.", "(2)  $f(x) = 6e^{3x}$: Bestimmen Sie die Stammfunktion", "mit $F(0) = 5$.")
        self.sag("Jetzt Sie, und zwar ohne Taschenrechner. Halten Sie das Video dafür an.")
        self.denkpause()
        L = gut("$[\\,x^{4} - x^{2}\\,]^{1}_{0} = 0$", "$F(x) = 2e^{3x} + c$,   $2 + c = 5$", "$F(x) = 2e^{3x} + 3$", y=-.5, d=.95)
        self.sag("Das Integral ist null.", L[0], unter="Das Integral ist 0.")
        self.sag("Die allgemeine Stammfunktion ist zwei e hoch drei x plus c. Mit F von null gleich fünf wird c zu drei.", L[1], L[2], unter="Die allgemeine Stammfunktion ist 2 e hoch 3x plus c. Mit F von 0 gleich 5 wird c zu 3.")
        k, m = self.kasten("So gehen Sie vor", "Rate und Bestand unterscheiden", "Bestand = Anfangsbestand + Integral", "Maximum: Rate wechselt von $+$ nach $-$, Ränder prüfen")
        self.sag("Merke: Klären Sie zuerst, ob nach der Rate oder nach dem Bestand gefragt ist.", k, m[0], m[1])
        self.sag("Beim größten Bestand prüfen Sie auch die Ränder.", m[2], pause=.8)
