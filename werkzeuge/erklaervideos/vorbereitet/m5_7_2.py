"""M5-7.2 Zahlenmuster und gesuchte Zahlen"""
from bausteine import *


class M5_7_2(Video):
    nummer, titel = "M5-7.2", "Zahlenmuster und gesuchte Zahlen"
    kurz, code = "Regeln entdecken und rückwärts rechnen", "N3DN7"

    def inhalt(self):
        self.teil("Welche Regel steckt dahinter?")
        def folge(t, y, s, f): K_ = karten(t, (-1.6, y), 1.5, .95, WHITE, 42); return K_, [VGroup(CurvedArrow(K_[i].get_top() + RIGHT * .15, K_[i + 1].get_top() + LEFT * .15, angle=-1.3, color=f, stroke_width=4, tip_length=.15), text(s[i], 28, f).move_to(K_[i].get_top() + pt(.75, .55))) for i in range(len(s))]
        A, a = folge(("5", "9", "13", "17", "21"), 1.3, ("$+4$",) * 4, M_); B, b = folge(("3", "6", "12", "24", "48"), -.9, ("$· 2$",) * 4, ZWEI); n = [text("immer $+4$", 34, M_).move_to(pt(4.1, 1.3)), text("immer $· 2$", 34, ZWEI).move_to(pt(4.1, -.9))]
        self.sag("Wie geht es weiter? Vergleiche immer zwei Nachbarn.", A, a)
        self.sag("Hier kommen jedes Mal vier dazu. Nach der einundzwanzig folgt also die fünfundzwanzig.", n[0], unter="Hier kommen jedes Mal 4 dazu. Nach der 21 folgt also die 25.")
        self.sag("Die zweite Folge wächst schneller. Hier wird immer verdoppelt. Nach achtundvierzig kommt sechsundneunzig.", B, b, n[1], unter="Die zweite Folge wächst schneller. Hier wird immer verdoppelt. Nach 48 kommt 96.")
        self.teil("Ein Muster aus Hölzchen")
        def dreiecke(k, x, y, s=.8):
            P = [pt(x + i * s / 2, y + (i % 2) * s * .87) for i in range(k + 2)]; return VGroup(*[Line(P[i], P[j], color=C_ if (i, j) == (0, 1) else DUNKEL, stroke_width=7) for i in range(k + 2) for j in (i + 1, i + 2) if j < k + 2])
        F = [dreiecke(k, x, .7) for k, x in ((1, -6), (2, -4.4), (3, -2.3), (4, .2))]; n = [text(str(2 * k + 1), 40, Y_).next_to(q, DOWN, buff=.3) for k, q in zip((1, 2, 3, 4), F)]; r = zl(("jedes Dreieck: 2 neue Hölzchen", ("2", M_)), ("Figur 20:   $1 + 20 · 2 = 41$", ("1", C_), ("20", X_, 1), ("2", M_, 2), ("41", Y_)), y=-1.2, d=.95, g=40, bis=5.2)
        self.sag("Aus Hölzchen entsteht eine Kette aus Dreiecken. Zähle mit: drei, fünf, sieben, neun.", *[[FadeIn(q), FadeIn(t)] for q, t in zip(F, n)], unter="Aus Hölzchen entsteht eine Kette aus Dreiecken. Zähle mit: 3, 5, 7, 9.")
        self.sag("Für jedes neue Dreieck brauchst du nur zwei Hölzchen, weil eins schon da ist.", r[0], unter="Für jedes neue Dreieck brauchst du nur 2 Hölzchen, weil eins schon da ist.")
        self.sag("Mit der Regel kannst du springen: Figur zwanzig besteht aus eins plus zwanzig mal zwei, also einundvierzig Hölzchen.", r[1], unter="Mit der Regel kannst du springen: Figur 20 besteht aus 1 + 20 · 2, also 41 Hölzchen.")
        self.teil("Die gesuchte Zahl: rückwärts rechnen")
        K1 = karten(("$x$", "", ""), (-1.9, 1.2), 3.5, 1, WHITE, 42); [q.shift(RIGHT * (i - 1) * .0) for i, q in enumerate(K1)]; X3 = [feld((-5.4, 1), 1.5, 1, GELB), feld((-1.5, 1), 1.5, 1), feld((2.4, 1), 1.5, 1)]; t0 = text("?", 46).move_to(X3[0]); t2 = text("47", 42).move_to(X3[2]); t1 = text("42", 42).move_to(X3[1]); t3 = text("7", 42).move_to(X3[0]); pf = lambda a, b, t, o, f: VGroup(CurvedArrow(pt(a, 1 + .6 * o), pt(b, 1 + .6 * o), angle=-.9, color=f, stroke_width=5, tip_length=.2), text(t, 36, f).move_to(pt((a + b) / 2, 1 + 1.45 * o))); v = [pf(-5.2, -1.7, "$· 6$", 1, M_), pf(-1.3, 2.2, "$+ 5$", 1, M_)]; u = [pf(2.2, -1.3, "$- 5$", -1, ZWEI), pf(-1.7, -5.2, "$: 6$", -1, ZWEI)]; p = zl("Probe:  $7 · 6 + 5 = 47$ ✓", y=-2, g=40)
        self.sag("Ich denke mir eine Zahl, multipliziere sie mit sechs und addiere fünf. Heraus kommt siebenundvierzig.", [X3[0], t0], [v[0], X3[1]], [v[1], X3[2], t2], unter="Ich denke mir eine Zahl, multipliziere sie mit 6 und addiere 5. Heraus kommt 47.")
        self.sag("Gehe den Weg rückwärts und drehe jeden Schritt um. Aus plus fünf wird minus fünf: Das sind zweiundvierzig.", u[0], t1, unter="Gehe den Weg rückwärts und drehe jeden Schritt um. Aus plus 5 wird minus 5: Das sind 42.")
        self.sag("Aus mal sechs wird geteilt durch sechs. Die gedachte Zahl ist sieben.", u[1], [FadeOut(t0), FadeIn(t3)], unter="Aus mal 6 wird geteilt durch 6. Die gedachte Zahl ist 7.")
        self.sag("Mach immer die Probe.", p)
        self.teil("Doppelt so viel?")
        G, c = tabelle([["Stunden", "1", "2", "3", "4"], ["Preis in €", "8", "13", "18", "23"]], (-1.7, 1.5), (2.8, 1.3), .9, 36, kopf=False); r = zl("Bootsverleih: 3 € Grundpreis, 5 € je Stunde", ("2 Stunden: 13 €,   4 Stunden: 23 €, nicht 26 €"), y=-.2, d=1, g=38)
        self.sag("Ein Boot kostet drei Euro Grundpreis und fünf Euro je Stunde.", [G, *[q for z_ in c for q in z_]], r[0], unter="Ein Boot kostet 3 € Grundpreis und 5 € je Stunde.")
        self.sag("Verdoppelt sich der Preis bei doppelter Zeit? Nein, denn den Grundpreis zahlst du nur einmal.", hebe(VGroup(c[1][2], c[1][4]), 1.3), r[1])
        self.heft("(1)  Setze fort:  40, 33, 26, 19, …", "(2)  Ich dividiere meine Zahl durch 4 und", "subtrahiere 6. Ich erhalte 3. Bestimme die Zahl.")
        self.sag("Jetzt du: Setze die Folge fort und finde die gedachte Zahl. Halte das Video dafür an.")
        self.denkpause()
        L = gut("immer $-7$:   12, 5, $-2$", "$(3 + 6) · 4 = 36$", y=-.1, d=1.15, g=42)
        self.sag("Es wird immer sieben abgezogen. Nach der fünf geht es unter null weiter.", L[0], unter="Es wird immer 7 abgezogen. Nach der 5 geht es unter null weiter.")
        self.sag("Rückwärts heißt: erst plus sechs, dann mal vier. Die Zahl ist sechsunddreißig.", L[1], unter="Rückwärts heißt: erst plus 6, dann mal 4. Die Zahl ist 36.")
        k, m = self.kasten("Muster und gesuchte Zahlen", "Nachbarn vergleichen, Regel an allen prüfen", "Gesuchte Zahl: rückwärts rechnen", "Aus $+$ wird $-$, aus $·$ wird $:$")
        self.sag("Merke: Eine Regel findest du, indem du Nachbarn vergleichst.", k, m[0])
        self.sag("Eine gesuchte Zahl findest du rückwärts, mit der Umkehrung jedes Schritts.", m[1], m[2], pause=.8)
