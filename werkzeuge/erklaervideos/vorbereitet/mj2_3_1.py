"""MJ2-3.1 Die Normalverteilung"""
from bausteine import *


class MJ2_3_1(Video):
    nummer, titel = "MJ2-3.1", "Die Normalverteilung"
    kurz, code = "Wahrscheinlichkeit als Fläche", "H7HRR"

    def inhalt(self):
        rolle(μ=X_, σ=ZWEI)
        self.teil("Zählen oder messen?")
        G, Z = tabelle([["zählen: diskret", "messen: stetig"], ["Sechser bei 50 Würfen", "Masse eines Apfels"], ["Tore in einem Spiel", "Wartezeit am Bus"], ["nur einzelne Werte", "alle Werte in einem Bereich"]], (-.6, .7), (5, 6.3), .85, 34)
        self.sag("Manche Zufallsgrößen zählt man, zum Beispiel Tore. Es gibt nur einzelne Werte. Das heißt diskret.", [G, *[v[0] for v in Z]])
        self.sag("Andere misst man, zum Beispiel eine Masse. Zwischen zwei Werten liegt immer noch einer. Das heißt stetig.", [*[v[1] for v in Z]])
        self.teil("Die Glockenkurve")
        K1 = Glocke(150, 10); mi = K1.lot(150, X_); wp = [Dot(K1.p(x, K1.hoehe(x)), .1, color=ZWEI) for x in (140, 160)]; si = DoubleArrow(K1.p(150, .6), K1.p(160, .6), buff=0, color=ZWEI, stroke_width=5, tip_length=.16, max_stroke_width_to_length_ratio=99); sn = text("$σ$", 32, ZWEI).move_to(K1.p(155, .95)); r = zl("Masse von Äpfeln in g", "$μ = 150$:   Mitte, Maximum", "$σ = 10$:   bis zur Wendestelle", "ganze Fläche:  $1$", x=-.4, y=1.7, d=1, g=38)
        self.sag("Viele Messwerte häufen sich um eine Mitte. Dann passt die Glockenkurve, zum Beispiel bei der Masse von Äpfeln.", K1, r[0])
        self.sag("Die Mitte ist der Erwartungswert My, hier einhundertfünfzig Gramm.", mi, r[1], unter="Die Mitte ist der Erwartungswert μ, hier 150 g.")
        self.sag("Die Standardabweichung Sigma reicht von der Mitte bis zur Wendestelle.", [*wp, si, sn], r[2], unter="Die Standardabweichung σ reicht von der Mitte bis zur Wendestelle.")
        self.sag("Die ganze Fläche unter der Kurve ist eins.", r[3], unter="Die ganze Fläche unter der Kurve ist 1.")
        self.teil("Flächen sind Wahrscheinlichkeiten")
        K1 = Glocke(150, 10); F2, F1 = K1.flaeche(130, 170, PETROLHELL), K1.flaeche(140, 160, OCKERHELL); r = zl("$μ - σ$  bis  $μ + σ$:   $68,3$ %", "$μ - 2σ$  bis  $μ + 2σ$:   $95,4$ %", "$μ - 3σ$  bis  $μ + 3σ$:   $99,7$ %", "$P(X = 150) = 0$", x=-.4, y=1.7, d=1, g=38)
        self.sag("Eine Wahrscheinlichkeit ist eine Fläche unter der Kurve. Zwischen den Wendestellen liegen gut achtundsechzig Prozent.", K1, [F1, r[0]], unter="Eine Wahrscheinlichkeit ist eine Fläche unter der Kurve. Zwischen den Wendestellen liegen gut 68 %.")
        self.sag("Im doppelten Abstand sind es gut fünfundneunzig Prozent, im dreifachen fast alle.", [F2, r[1]], r[2], unter="Im doppelten Abstand sind es gut 95 %, im dreifachen fast alle.")
        self.sag("Ein einzelner Wert hat die Wahrscheinlichkeit null, denn über einem Punkt liegt keine Fläche.", r[3], unter="Ein einzelner Wert hat die Wahrscheinlichkeit 0, denn über einem Punkt liegt keine Fläche.")
        self.teil("Breit oder schmal, links oder rechts")
        K1 = Glocke(150, 10, marken=(130, 150, 170), h=2.9); K2 = K1.linie(150, 20, M_, True); K3 = K1.linie(165, 10, ZWEI); r = zl(("$μ = 150$,  $σ = 10$", ("μ=150", Y_), ("σ=10", Y_)), ("$μ = 150$,  $σ = 20$", ("μ=150", M_), ("σ=20", M_)), "größeres $σ$: breiter und flacher", ("$μ = 165$,  $σ = 10$", ("μ=165", ZWEI), ("σ=10", ZWEI)), "größeres $μ$: nach rechts verschoben", x=-.4, y=1.9, d=.9, g=36)
        self.sag("Was ändert sich mit einem größeren Sigma? Die gestrichelte Kurve ist breiter und flacher.", [K1, r[0]], [K2, r[1]], r[2], unter="Was ändert sich mit einem größeren σ? Die gestrichelte Kurve ist breiter und flacher.")
        self.sag("Mit einem größeren My rückt die ganze Kurve nach rechts. Die Form bleibt gleich.", [K3, r[3]], r[4], unter="Mit einem größeren μ rückt die ganze Kurve nach rechts. Die Form bleibt gleich.")
        self.heft("$X$ ist normalverteilt mit  $μ = 20$  und  $σ = 2$.", "Geben Sie ohne Rechner an:", "(1)  $P(18 \\leq X \\leq 22)$     (2)  $P(X > 22)$     (3)  $P(X = 20)$")
        self.sag("Jetzt Sie: Nutzen Sie die Symmetrie. Halten Sie das Video dafür an.")
        self.denkpause()
        L = gut("von $μ - σ$ bis $μ + σ$:   $68,3$ %", "die Hälfte vom Rest:   $31,7$ % $: 2 \\approx 15,9$ %", "$P(X = 20) = 0$", y=-.1, d=1)
        self.sag("Achtzehn und zweiundzwanzig sind genau ein Sigma von der Mitte entfernt. Das sind achtundsechzig Komma drei Prozent.", L[0], unter="18 und 22 sind genau ein σ von der Mitte entfernt. Das sind 68,3 %.")
        self.sag("Vom Rest liegt die Hälfte rechts, also etwa fünfzehn Komma neun Prozent. Ein einzelner Wert hat die Wahrscheinlichkeit null.", L[1], L[2], unter="Vom Rest liegt die Hälfte rechts, also etwa 15,9 %. Ein einzelner Wert hat die Wahrscheinlichkeit 0.")
        k, m = self.kasten("Normalverteilung", "Wahrscheinlichkeit: Fläche unter der Kurve", "$μ$: Mitte,  $σ$: Abstand zur Wendestelle", "$68,3$ % im Abstand $σ$,  $95,4$ % im Abstand $2σ$")
        self.sag("Merke: Bei stetigen Größen sind Wahrscheinlichkeiten Flächen.", k, m[0])
        self.sag("My legt die Mitte fest, Sigma die Breite.", m[1], m[2], pause=.8, unter="μ legt die Mitte fest, σ die Breite.")
