"""M9-1.1 Parabeln strecken und verschieben"""
from bausteine import *


class M9_1_1(Video):
    nummer, titel = "M9-1.1", "Parabeln strecken und verschieben"
    kurz, code = "Was a, d und e bewirken", "WF794"

    def inhalt(self):
        rolle(d=X_, e=Y_)
        self.teil("Die Normalparabel")
        N = Netz((-4, 4), (-1, 6), .56, ort=(-3.7, -.2)); q = lambda x: x * x; K0 = N.kurve(q, -2.4, 2.4); P = [N.punkt(a, a * a, ROT) for a in (-2, -1, 0, 1, 2)]; r = zl("$f(x) = x^{2}$", "$(-2)^{2} = 4$   und   $2^{2} = 4$", "Scheitel  $S(0|0)$", x=.2, y=1.8, d=1.05, g=42)
        self.sag("Quadriere jede Zahl und trage die Punkte ein. So entsteht die Normalparabel.", [N, r[0]], *[FadeIn(p, run_time=.3) for p in P], Create(K0))
        self.sag("Links und rechts kommen dieselben Werte heraus. Darum ist die Parabel symmetrisch.", r[1], hebe(P[0], 2), hebe(P[4], 2))
        self.sag("Ihr tiefster Punkt heißt Scheitel. Er liegt im Ursprung.", r[2], hebe(P[2], 2))
        self.teil("Verschieben")
        N = Netz((-4, 4), (-1, 6), .56, ort=(-3.7, -.2)); K0 = N.kurve(q, -2.4, 2.4, GRAU, strich=True); K1 = N.kurve(lambda x: (x - 2) ** 2, -.4, 4, ROT); K2 = N.kurve(lambda x: (x - 2) ** 2 + 1, -.2, 4, ROT); pf = [N.pfeil((0, 0), (2, 0), X_), N.pfeil((2, 0), (2, 1), Y_)]; S0 = N.punkt(2, 1, ROT); r = zl("$y = (x - 2)^{2}$", "2 nach rechts", "$y = (x - 2)^{2} + 1$", "1 nach oben", "Scheitel  $S(2|1)$", x=.2, y=2, d=.9, g=42); [farbig(z, X_, -3) for z in ()]; faerbe(r[1], X_); faerbe(r[3], Y_)
        self.sag("Ziehe vor dem Quadrieren zwei ab. Dann rutscht die Parabel um zwei nach rechts.", [N, K0], [GrowArrow(pf[0]), Create(K1), FadeIn(r[0])], r[1], unter="Ziehe vor dem Quadrieren 2 ab. Dann rutscht die Parabel um 2 nach rechts.")
        self.sag("Nach rechts, obwohl ein Minus dasteht! Denn null wird die Klammer jetzt erst bei x gleich zwei.", hebe(r[0], 1.1), unter="Nach rechts, obwohl ein Minus dasteht! Denn null wird die Klammer jetzt erst bei x gleich 2.")
        self.sag("Plus eins am Ende hebt alles um eins an. Der Scheitel liegt dann bei zwei und eins.", [GrowArrow(pf[1]), ReplacementTransform(K1, K2), FadeIn(r[2])], r[3], [r[4], S0], unter="Plus 1 am Ende hebt alles um 1 an. Der Scheitel liegt dann bei 2 und 1.")
        self.teil("Strecken und spiegeln")
        N = Netz((-4, 4), (-4, 5), .5, ort=(-3.8, -.3)); G = [(N.kurve(q, -2.2, 2.2, GRAU, strich=True), None), (N.kurve(lambda x: 2 * x * x, -1.55, 1.55, M_), "$a = 2$:  enger"), (N.kurve(lambda x: .5 * x * x, -3.1, 3.1, C_), "$a = 0,5$:  weiter"), (N.kurve(lambda x: -x * x, -2, 2, Y_), "$a = -1$:  nach unten offen")]; r = [satz("$y = a · x^{2}$", 0, 2, g=44)] + [satz(t, 0, .9 - i * 1, g=40) for i, (_, t) in enumerate(G[1:])]; [faerbe(z, f) for z, f in zip(r[1:], (M_, C_, Y_))]
        self.sag("Der Faktor a vor dem Quadrat streckt die Parabel.", [N, G[0][0]], r[0])
        self.sag("Mit zwei wird sie enger, mit null Komma fünf wird sie weiter.", [Create(G[1][0]), FadeIn(r[1])], [Create(G[2][0]), FadeIn(r[2])], unter="Mit 2 wird sie enger, mit 0,5 wird sie weiter.")
        self.sag("Ein negatives a klappt sie nach unten.", [Create(G[3][0]), FadeIn(r[3])])
        self.teil("Die Gleichung ablesen")
        N = Netz((-2, 5), (-1, 5), .62, ort=(-3.9, -.2)); K1 = N.kurve(lambda x: -.5 * (x - 1) ** 2 + 4, -2, 4.1, ROT); p = [N.punkt(1, 4, ROT), N.punkt(3, 2, GRUEN)]; n = [N.schild(text("$S(1|4)$", 32), 1, 4, UP), N.schild(text("$P(3|2)$", 32), 3, 2, RIGHT)]; r = zl("$y = a · (x - 1)^{2} + 4$", "$2 = a · (3 - 1)^{2} + 4$", "$2 = 4a + 4$", "$a = -0,5$", "$y = -0,5 · (x - 1)^{2} + 4$", x=.3, y=2, d=.9, g=40)
        self.sag("Jetzt umgekehrt: Lies zuerst den Scheitel ab und setze ihn ein.", [N, K1], [p[0], n[0]], r[0])
        self.sag("Für a brauchst du einen weiteren Punkt. Setze ihn für x und y ein.", [p[1], n[1]], r[1])
        self.sag("Löse nach a auf. Es ist minus null Komma fünf. Das passt: Die Parabel ist nach unten offen und weiter.", r[2], r[3], r[4], unter="Löse nach a auf. Es ist −0,5. Das passt: Die Parabel ist nach unten offen und weiter.")
        self.heft("Gib den Scheitel an, bei (3) die Gleichung.", "(1)  $y = 3 · (x - 4)^{2} - 2$     (2)  $y = -(x + 1)^{2} + 5$", "(3)  Scheitel $S(2|-3)$,  durch den Punkt $P(4|5)$")
        self.sag("Jetzt du: Bestimme die beiden Scheitel und die Gleichung zu Aufgabe drei. Halte das Video dafür an.", unter="Jetzt du: Bestimme die beiden Scheitel und die Gleichung zu Aufgabe 3. Halte das Video dafür an.")
        self.denkpause()
        L = gut("$S(4|-2)$", "$S(-1|5)$", "$5 = 4a - 3$,   $a = 2$:   $y = 2 · (x - 2)^{2} - 3$", y=0, d=1)
        self.sag("Der erste Scheitel liegt bei vier und minus zwei. Beim zweiten heißt es x plus eins, also liegt er bei minus eins.", L[0], L[1], unter="Der erste Scheitel liegt bei 4 und −2. Beim zweiten heißt es x plus 1, also liegt er bei −1.")
        self.sag("Bei der dritten ist fünf ist vier a minus drei. Also ist a gleich zwei.", L[2], unter="Bei der dritten ist 5 = 4a − 3. Also ist a gleich 2.")
        k, m = self.kasten("Scheitelform", "$y = a · (x - d)^{2} + e$   mit Scheitel $S(d|e)$", "$d$ verschiebt nach rechts, $e$ nach oben", "$a$ streckt; $a < 0$ öffnet nach unten")
        self.sag("Merke: In der Scheitelform liest du den Scheitel direkt ab.", k, m[0], m[1])
        self.sag("Der Faktor a macht die Parabel enger oder weiter. Ist er negativ, zeigt sie nach unten.", m[2], pause=.8)
