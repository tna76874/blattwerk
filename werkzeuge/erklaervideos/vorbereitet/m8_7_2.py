"""M8-7.2 Gleichungssysteme rechnerisch lösen"""
from geometrie import *


class M8_7_2(Erklaervideo):
    nummer, titel = "M8-7.2", "Gleichungssysteme rechnerisch lösen"
    kurz, code = "Gleichsetzen, einsetzen, addieren", "TRM7A"

    def inhalt(self):
        Z = lambda *t, x=-2.6, oben=1.1, a=.85, g=44: zeilen(*[gl(q, g) for q in t], x=x, oben=oben, abstand=a)
        def roh(*m):
            for q in m:
                for i, c in enumerate(q.t): faerbe([q[i]], X_ if c == "x" else Y_ if c == "y" else DUNKEL)
            return m
        h = kopf("1. Gleichsetzen"); q = [satz(t, -6, y, g=42) for t, y in (("(I)   $y = 3x - 2$", 2.4), ("(II)  $y = x + 4$", 1.6))]; roh(); z = roh(*Z("3x − 2 = x + 4", "2x = 6", "x = 3", "y = 3 + 4 = 7", x=1.9, oben=2.2, a=.95))
        for w in q: w.t = w.t.replace("$", "")
        self.sag("In beiden Gleichungen steht y allein. Dann müssen die rechten Seiten gleich sein. So verschwindet y.", FadeIn(h), [FadeIn(w) for w in q], [*schick([VGroup(*q[0][5:])], VGroup(*z[0][:4])), FadeIn(z[0][4]), *schick([VGroup(*q[1][6:])], VGroup(*z[0][5:]))])
        self.sag("Jetzt ist es eine normale Gleichung: Zwei x ist sechs, x ist drei.", *[wird(z[i], z[i + 1]) for i in (0, 1)], unter="Jetzt ist es eine normale Gleichung: 2x = 6, x = 3."); self.sag("Den Wert setzt du in eine der beiden Gleichungen ein. y ist sieben.", FadeIn(z[3]), unter="Den Wert setzt du in eine der beiden Gleichungen ein: y = 7."); l = satz("Lösung:  $(3|7)$", -6, -.6, g=42, fett=True); self.sag("Die Lösung ist ein Zahlenpaar.", FadeIn(l)); self.leere()
        # Einsetzen
        h = kopf("2. Einsetzen"); q = [satz(t, -6, y, g=42) for t, y in (("(I)   $y = 2x - 1$", 2.4), ("(II)  $3x + 2y = 12$", 1.6))]; z = roh(*Z("3x + 2 · (2x − 1) = 12", "3x + 4x − 2 = 12", "7x = 14", "x = 2", "y = 2 · 2 − 1 = 3", x=3.2, oben=2.2, a=.9)); faerbe(z[0][5:11], Y_); faerbe(q[0][5:], Y_)
        self.sag("Hier steht nur in einer Gleichung y allein. Diesen Term setzen wir in die andere für y ein, und zwar in Klammern.", FadeIn(h), [FadeIn(w) for w in q], [*schick([VGroup(*q[0][5:])], VGroup(*z[0][5:11])), FadeIn(ohne(z[0], *z[0][5:11]))])
        self.sag("Klammer auflösen, zusammenfassen: Sieben x ist vierzehn, also ist x gleich zwei. Eingesetzt ist y gleich drei.", FadeIn(z[1]), FadeIn(z[2]), FadeIn(z[3]), FadeIn(z[4]), unter="Klammer auflösen, zusammenfassen: 7x = 14, also x = 2. Eingesetzt ist y = 3."); pr = satz("Probe in (II):  $3 · 2 + 2 · 3 = 12$ ✓", -6, -2.7, ("2", X_), ("3", Y_, 1), g=36); farbig(pr, GRUEN, -1); self.sag("Zur Probe nimmst du die andere Gleichung. Sechs plus sechs ist zwölf, das stimmt.", FadeIn(pr), unter="Zur Probe nimmst du die andere Gleichung. 6 + 6 = 12, das stimmt."); self.leere()
        # Addieren
        h = kopf("3. Addieren"); q = [satz(t, -5.8, y, g=46) for t, y in (("(I)    $3x + 2y = 13$", 2.2), ("(II)   $5x - 2y = 11$", 1.3))]; st = Line(pt(-5.9, .8), pt(-.5, .8), color=DUNKEL, stroke_width=4); pl = text("+", 46).move_to([-.1, 1.3, 0]); s = satz("$8x = 24$", -4.5, .2, g=46); z = [satz("$x = 3$", -4.5, -.7, ("3", X_), g=46), satz("$3 · 3 + 2y = 13$,   also   $y = 2$", -4.5, -1.7, ("3", X_, 1), ("2", Y_, 1), g=40)]; ro = [hebe(VGroup(*w[i:i + 3]), 1.25) for w, i in ((q[0], 5), (q[1], 6))]
        s.align_to(q[0][3], LEFT); [w.align_to(s, LEFT) for w in z]; self.sag("Manchmal steht in einer Gleichung plus zwei y und in der anderen minus zwei y. Addierst du beide, fällt y weg.", FadeIn(h), [FadeIn(w) for w in q], ro, unter="Manchmal steht in einer Gleichung +2y und in der anderen −2y. Addierst du beide, fällt y weg.")
        self.sag("Links gegen links, rechts gegen rechts: Acht x ist vierundzwanzig. Also ist x gleich drei, und y gleich zwei.", [Create(st), FadeIn(pl), FadeIn(s)], FadeIn(z[0]), FadeIn(z[1]), unter="Links plus links, rechts plus rechts: 8x = 24. Also x = 3 und y = 2."); self.leere()
        h = kopf("Passt es nicht, mach es passend"); q = [satz(t, -5.8, y, g=44) for t, y in (("(I)    $2x + 3y = 7$", 2), ("(II)   $x - y = 1$", 1.1))]; u = satz("$|\\;·\\,3$", .2, 1.1, g=40, farbe=GRAU); z = [satz("(II)   $3x - 3y = 3$", -5.8, -.2, g=44), satz("(I) + (II):   $5x = 10$,   $x = 2$,   $y = 1$", -5.8, -1.4, g=40)]; self.sag("Passt es noch nicht, multipliziere vorher eine Gleichung. Mal drei, und schon steht dort minus drei y.", [FadeIn(h), *[FadeIn(w) for w in q]], FadeIn(u), FadeIn(z[0]), FadeIn(z[1]), unter="Passt es noch nicht, multipliziere vorher eine Gleichung. Mal 3, und schon steht dort −3y."); self.leere()
        # selbst
        h = text("Im Heft: Wähle ein Verfahren und löse.", 36, DUNKEL, True).move_to([-1.2, 3, 0]); q = [satz(t, -5.8, y, g=46) for t, y in (("(I)    $2x + y = 10$", 1.9), ("(II)   $x - y = 2$", 1))]; self.sag("Jetzt du: Such dir ein Verfahren aus und löse das System. Halte das Video dafür an.", FadeIn(h), [FadeIn(w) for w in q]); self.denkpause()
        L = [satz("addieren:  $3x = 12$,  also  $x = 4$", -5.8, -.2, ("4", X_), g=40), satz("in (II):  $4 - y = 2$,  also  $y = 2$", -5.8, -1.1, ("4", X_), ("2", Y_, 1), g=40), satz("Lösung:  $(4|2)$ ✓", -5.8, -2.2, g=42, farbe=GRUEN, fett=True)]; self.sag("Plus y und minus y: Addieren geht hier am schnellsten. Drei x ist zwölf, x ist vier und y ist zwei.", FadeIn(L[0]), FadeIn(L[1]), FadeIn(L[2]), unter="+y und −y: Addieren geht hier am schnellsten. 3x = 12, x = 4 und y = 2."); self.leere()
        k, m = self.merke("Drei Verfahren", "Beide heißen $y = \\dots$:  gleichsetzen", "Eine heißt $y = \\dots$:  einsetzen", "Gegensätzliche Terme:  addieren", "Danach zweite Variable berechnen, Probe machen"); self.sag("Merke: Alle drei Verfahren haben dasselbe Ziel. Eine Variable soll verschwinden.", FadeIn(k), FadeIn(m[0]), FadeIn(m[1]), FadeIn(m[2])); self.sag("Danach berechnest du die zweite und machst die Probe.", FadeIn(m[3]), pause=.8)
