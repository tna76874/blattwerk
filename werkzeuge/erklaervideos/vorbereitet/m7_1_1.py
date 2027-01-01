"""M7-1.1 Terme aufstellen und berechnen"""
from geometrie import *


class M7_1_1(Erklaervideo):
    nummer, titel = "M7-1.1", "Terme aufstellen und berechnen"
    kurz, code = "Mit x rechnen, als wäre es eine Zahl", "9NP3A"

    def inhalt(self):
        K = lambda t, y=3.3: text(t, 38, DUNKEL, True).move_to([-.3, y, 0])
        # aufstellen
        h = K("Bowling: Bahn 8 €, dazu 3 € je Kind"); male(h, ("8€", C_), ("3€", M_)); Q = Tafel(("Kinder", "1", "2", "3", "$x$"), ("Preis in €", "11", "14", "17", "$3 · x + 8$"), ort=(-.5, 1.3), kopf=3, breit=2.1, hoch=.95, g=36); q = Q.z[1][4]; male(q, ("3", M_), ("x", X_), ("8", C_)); faerbe([q[1], q[3]], DUNKEL)
        R = [satz(t, x, -.5, ("3", M_), (k, X_, n), ("8", C_), g=38) for t, x, k, n in (("$3 · 1 + 8$", -4.2, "1", 0), ("$3 · 2 + 8$", -1.2, "2", 0))]
        self.sag("Eine Bowlingbahn kostet acht Euro, dazu kommen drei Euro für jedes Kind. Was kostet das für eine Gruppe?", FadeIn(h), [FadeIn(Q.leer()), *[FadeIn(Q.z[0][j]) for j in (1, 2, 3)]], unter="Eine Bowlingbahn kostet 8 €, dazu kommen 3 € für jedes Kind. Was kostet das für eine Gruppe?")
        self.sag("Ein Kind zahlt drei mal eins plus acht, zwei Kinder drei mal zwei plus acht. Der Rechenweg bleibt immer gleich.", [FadeIn(R[0]), FadeIn(Q.z[1][1])], [FadeIn(R[1]), FadeIn(Q.z[1][2])], FadeIn(Q.z[1][3]), unter="Ein Kind zahlt 3 · 1 + 8, zwei Kinder 3 · 2 + 8. Der Rechenweg bleibt immer gleich.")
        self.sag("Für eine unbekannte Anzahl schreiben wir x. So ein Rechenausdruck heißt Term.", FadeIn(Q.z[0][4]), [*schick([R[1]], q)]); e = satz("$x = 5$:   $3 · 5 + 8 = 23$", -4.2, -1.7, ("3", M_), ("5", X_, 1), ("8", C_), ("23", Y_), g=42); self.sag("Kommen fünf Kinder, setzt du für x die Fünf ein. Das macht dreiundzwanzig Euro.", FadeIn(e), unter="Kommen 5 Kinder, setzt du für x die 5 ein. Das macht 23 €."); self.leere()
        # Reihenfolge
        h = K("In welcher Reihenfolge?"); z = [satz(t, -5.6, y, g=46, z=s) for t, y, s in (("$10 - 3 · (1 - 3)^{2}$", 2.1, "10−3·(1−3)2"), ("$= 10 - 3 · (-2)^{2}$", 1.1, "=10−3·(−2)2"), ("$= 10 - 3 · 4$", .1, "=10−3·4"), ("$= 10 - 12$", -.9, "=10−12"), ("$= -2$", -1.9, "=−2"))]; z[0].align_to(z[1][1], LEFT); W = [satz(t, 1.6, y, g=36, farbe=GRAU) for t, y in (("Klammer", 1.1), ("Potenz", .1), ("Punktrechnung", -.9), ("Strichrechnung", -1.9))]
        S = [VGroup(*z[0][5:10]), VGroup(*z[1][6:11]), VGroup(*z[2][4:7]), VGroup(*z[3][1:])]; Z = [VGroup(*z[1][6:10]), z[2][6], VGroup(*z[3][4:]), VGroup(*z[4][1:])]
        self.sag("Beim Berechnen gibt es eine feste Reihenfolge. Zuerst kommt die Klammer: eins minus drei ist minus zwei.", [FadeIn(h), FadeIn(z[0])], hebe(S[0], 1.2), [*schick([S[0]], Z[0]), FadeIn(ohne(z[1], *z[1][6:10])), FadeIn(W[0])], unter="Beim Berechnen gibt es eine feste Reihenfolge. Zuerst kommt die Klammer: 1 − 3 = −2.")
        self.sag("Dann die Potenz: minus zwei zum Quadrat ist vier. Danach Punktrechnung, und ganz am Schluss Strichrechnung.", [*schick([S[1]], Z[1]), FadeIn(ohne(z[2], z[2][6])), FadeIn(W[1])], [*schick([S[2]], Z[2]), FadeIn(ohne(z[3], *z[3][4:])), FadeIn(W[2])], [*schick([S[3]], Z[3]), FadeIn(z[4][0]), FadeIn(W[3])], unter="Dann die Potenz: (−2)² = 4. Danach Punktrechnung, und ganz am Schluss Strichrechnung."); self.leere()
        # negativ einsetzen
        h = K("Minuszahlen einsetzen: Klammer setzen!"); z = [satz(t, -5.4, y, *m, g=46, z=s) for t, y, s, *m in (("$x^{2} - 2x$   für $x = -3$", 2, "x2−2xfürx=−3", ("−3", X_)), ("$= (-3)^{2} - 2 · (-3)$", .9, "=(−3)2−2·(−3)", ("(−3)", X_), ("(−3)", X_, 1)), ("$= 9 + 6 = 15$", -.2, "=9+6=15", ("15", Y_)))]; f = satz("$-3^{2} = -9$,   aber   $(-3)^{2} = 9$", -5.4, -1.7, g=38)
        self.sag("Setzt du eine negative Zahl ein, gehört sie in eine Klammer. Auch zwischen zwei und x steht ein Malpunkt, den du wieder hinschreibst.", FadeIn(h), FadeIn(z[0]), [*schick([VGroup(*z[0][-2:])], VGroup(*z[1][1:5])), *schick([VGroup(*z[0][-2:])], VGroup(*z[1][9:13])), FadeIn(ohne(z[1], *z[1][1:5], *z[1][9:13]))], hebe(z[1][8], 2))
        self.sag("Minus drei mal minus drei ist neun. Und minus zwei mal minus drei ist plus sechs. Ohne Klammer wäre das Quadrat falsch.", FadeIn(z[2]), FadeIn(f), unter="(−3) · (−3) = 9. Und −2 · (−3) = +6. Ohne Klammer wäre das Quadrat falsch."); self.leere()
        # Wörter
        h = K("Genau lesen"); w = [satz(t, -6.3, y, g=34) for t, y in (("das Doppelte von $x$, vermehrt um 4", 1.9), ("das Doppelte der Summe von $x$ und 4", .1))]; t = [satz(t, 2.2, y, ("2", M_), ("4", C_), g=46) for t, y in (("$2x + 4$", 1.9), ("$2 · (x + 4)$", .1))]; self.sag("Bei Worten kommt es auf Kleinigkeiten an. Das Doppelte von x, vermehrt um vier: Erst verdoppeln, dann vier dazu.", [FadeIn(h), FadeIn(w[0])], FadeIn(t[0]), unter="Bei Worten kommt es auf Kleinigkeiten an. Das Doppelte von x, vermehrt um 4: Erst verdoppeln, dann 4 dazu.")
        self.sag("Das Doppelte der Summe: Erst die Summe bilden, dann verdoppeln. Dafür brauchst du die Klammer.", FadeIn(w[1]), FadeIn(t[1]), hebe(VGroup(*t[1][2:]), 1.15)); self.leere()
        # selbst
        h = text("Im Heft: Berechne $5 - 2x$ für $x = -4$.", 40, DUNKEL, True).move_to([-.9, 2.6, 0]); self.sag("Jetzt du: Berechne fünf minus zwei x für x gleich minus vier. Halte das Video dafür an.", FadeIn(h), unter="Jetzt du: Berechne 5 − 2x für x = −4. Halte das Video dafür an."); self.denkpause()
        z = [satz("$5 - 2 · (-4)$", -4.6, 1, ("(−4)", X_), g=48), satz("$= 5 + 8$", -4.6, 0, g=48), satz("$= 13$ ✓", -4.6, -1, g=48, farbe=GRUEN, fett=True)]; self.sag("Minus zwei mal minus vier ist plus acht. Fünf plus acht ist dreizehn.", FadeIn(z[0]), FadeIn(z[1]), FadeIn(z[2]), unter="−2 · (−4) = +8. 5 + 8 = 13."); self.leere()
        k, m = self.merke("Terme", "Der Buchstabe steht für eine Zahl, die du einsetzt.", "Klammer vor Potenz vor Punkt vor Strich", "Negative Zahlen in Klammern einsetzen"); self.sag("Merke: In einem Term steht ein Buchstabe für eine Zahl.", FadeIn(k), FadeIn(m[0])); self.sag("Rechne erst Klammern, dann Potenzen, dann Punkt und zuletzt Strich. Und negative Zahlen kommen in Klammern.", FadeIn(m[1]), FadeIn(m[2]), pause=.8)
