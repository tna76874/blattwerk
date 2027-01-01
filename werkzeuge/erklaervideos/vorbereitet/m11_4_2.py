"""M11-4.2 Binomialverteilung"""
from zufall import *


class M11_4_2(Erklaervideo):
    nummer, titel = "M11-4.2", "Binomialverteilung"
    kurz, code = "Höchstens, mindestens und dazwischen", "NP979"

    def inhalt(self):
        from math import comb
        pk = lambda n, p: [comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(n + 1)]

        rolle(n=C_, k=Y_, p=M_); w = pk(10, .4); H = lambda: Saeulen(w, ort=(-6, -2.1), e=.56, hoch=15, marken=(.1, .2), name="$k$")
        def satz_(t, x, y, *m, g=36): return satz(t, x, y, *m, g=g)
        h = kopf("Alle Trefferzahlen auf einen Blick"); S = H(); z = [satz("$n = 10$,   $p = 0{,}4$", 1, 2, ("10", C_), ("0,4", M_), g=40), satz("$P(X = 4) ≈ 0{,}251$", 1, .9, g=38), satz("alle Säulen zusammen: 1", 1, -.2, g=34)]
        self.sag("Zehn Versuche, Trefferwahrscheinlichkeit vierzig Prozent. Zu jeder Trefferzahl von null bis zehn gehört eine Säule.", FadeIn(h), [FadeIn(S), FadeIn(z[0])], unter="10 Versuche, Trefferwahrscheinlichkeit 40 %. Zu jeder Trefferzahl von 0 bis 10 gehört eine Säule."); self.sag("Ihre Höhe ist die Wahrscheinlichkeit. Vier Treffer sind am wahrscheinlichsten, etwa fünfundzwanzig Prozent. Alle zusammen ergeben eins.", [*S.faerbe([4], ROTHELL), FadeIn(z[1])], FadeIn(z[2]), unter="Ihre Höhe ist die Wahrscheinlichkeit. 4 Treffer sind am wahrscheinlichsten, etwa 25 %. Alle zusammen ergeben 1."); self.leere()
        # höchstens
        h = kopf("Höchstens 3 Treffer"); S = H(); z = [satz(t, .6, y, g=g) for t, y, g in (("$P(X ≤ 3)$", 2, 44), ("$= P(X = 0) + \\dots + P(X = 3)$", 1, 34), ("$≈ 0{,}382$", .1, 42), ("Der Rechner addiert von", -1.1, 32), ("0 bis $k$ (kumuliert).", -1.7, 32))]
        self.sag("Höchstens drei Treffer heißt: null, eins, zwei oder drei. Du addierst diese Säulen.", FadeIn(h), [FadeIn(S), FadeIn(z[0])], [*S.faerbe(range(4), ROTHELL), FadeIn(z[1])], unter="Höchstens 3 Treffer heißt: 0, 1, 2 oder 3. Du addierst diese Säulen."); self.sag("Dafür hat der Taschenrechner eine eigene Funktion, die kumulierte Wahrscheinlichkeit. Sie zählt immer von null an zusammen.", FadeIn(z[2]), FadeIn(z[3]), FadeIn(z[4]), unter="Dafür hat der Taschenrechner eine eigene Funktion, die kumulierte Wahrscheinlichkeit. Sie zählt immer von 0 an zusammen."); self.leere()
        # mindestens
        h = kopf("Mindestens 5 Treffer"); S = H(); z = [satz(t, .6, y, g=g) for t, y, g in (("$P(X ≥ 5)$", 2, 44), ("$= 1 - P(X ≤ 4)$", 1, 42), ("$≈ 1 - 0{,}633 = 0{,}367$", 0, 40))]; u = satz("4, nicht 5!", .6, -1.3, g=36, farbe=ROT, fett=True)
        self.sag("Mindestens fünf heißt: fünf oder mehr. Nimm das Gegenteil, das sind höchstens vier.", FadeIn(h), [FadeIn(S), FadeIn(z[0])], S.faerbe(range(5, 11), ROTHELL), FadeIn(z[1]), unter="Mindestens 5 heißt: 5 oder mehr. Nimm das Gegenteil, das sind höchstens 4."); self.sag("Eins minus null Komma sechs drei drei sind rund siebenunddreißig Prozent. Achte auf die Grenze: Abgezogen wird bis vier, nicht bis fünf.", FadeIn(z[2]), FadeIn(u), unter="1 − 0,633 sind rund 37 %. Achte auf die Grenze: Abgezogen wird bis 4, nicht bis 5."); self.leere()
        # zwischen
        h = kopf("Von 3 bis 5 Treffer"); S = H(); z = [satz(t, .6, y, g=g) for t, y, g in (("$P(3 ≤ X ≤ 5)$", 2, 44), ("$= P(X ≤ 5) - P(X ≤ 2)$", 1, 38), ("$≈ 0{,}834 - 0{,}167 = 0{,}667$", 0, 38))]
        self.sag("Für drei bis fünf Treffer nimmst du alle bis fünf und ziehst alle bis zwei wieder ab. Übrig bleiben genau die drei Säulen in der Mitte.", FadeIn(h), [FadeIn(S), FadeIn(z[0])], S.faerbe(range(6), OCKERHELL), [*S.faerbe(range(3), WHITE), FadeIn(z[1])], FadeIn(z[2]), unter="Für 3 bis 5 Treffer nimmst du alle bis 5 und ziehst alle bis 2 wieder ab. Übrig bleiben genau die drei Säulen in der Mitte."); self.leere()
        # selbst
        h = VGroup(text("Im Heft: $n = 20$, $p = 0{,}3$.", 36, DUNKEL, True), text("Bekannt:  $P(X ≤ 3) ≈ 0{,}107$   und   $P(X ≤ 7) ≈ 0{,}772$", 33), text("Berechne $P(X ≥ 8)$ und $P(4 ≤ X ≤ 7)$.", 33)).arrange(DOWN, buff=.25, aligned_edge=LEFT); links(h, -6.4, 1.9); self.sag("Jetzt du: Berechne mit diesen beiden Werten die Wahrscheinlichkeit für mindestens acht und für vier bis sieben Treffer. Halte das Video dafür an.", FadeIn(h), unter="Jetzt du: Berechne mit diesen beiden Werten die Wahrscheinlichkeit für mindestens 8 und für 4 bis 7 Treffer. Halte das Video dafür an."); self.denkpause()
        L = [satz(t, -5.6, y, g=40, farbe=GRUEN, fett=True) for t, y in (("$P(X ≥ 8) = 1 - 0{,}772 = 0{,}228$ ✓", -.3), ("$P(4 ≤ X ≤ 7) = 0{,}772 - 0{,}107 = 0{,}665$ ✓", -1.4))]; self.sag("Mindestens acht ist das Gegenteil von höchstens sieben. Und vier bis sieben heißt: alle bis sieben minus alle bis drei.", FadeIn(L[0]), FadeIn(L[1]), unter="Mindestens 8 ist das Gegenteil von höchstens 7. Und 4 bis 7 heißt: alle bis 7 minus alle bis 3."); self.leere()
        k, m = self.merke("Binomialverteilung", "höchstens $k$:  $P(X ≤ k)$", "mindestens $k$:  $1 - P(X ≤ k-1)$", "von $a$ bis $b$:  $P(X ≤ b) - P(X ≤ a-1)$"); self.sag("Merke: Führe alles auf höchstens zurück, denn das kann der Taschenrechner.", FadeIn(k), FadeIn(m[0])); self.sag("Bei mindestens hilft das Gegenteil, dazwischen die Differenz. Die untere Grenze ist immer eins kleiner.", FadeIn(m[1]), FadeIn(m[2]), pause=.8, unter="Bei mindestens hilft das Gegenteil, dazwischen die Differenz. Die untere Grenze ist immer 1 kleiner.")
