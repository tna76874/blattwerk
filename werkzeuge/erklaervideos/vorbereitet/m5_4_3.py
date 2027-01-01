"""M5-4.3 Potenzen, Teiler und Primzahlen"""
from bausteine import *


class M5_4_3(Video):
    nummer, titel = "M5-4.3", "Potenzen, Teiler und Primzahlen"
    kurz, code = "Kurz schreiben, zerlegen, sieben", "WJJ9H"

    def inhalt(self):
        self.teil("Kurz geschrieben")
        z = zl(("$5 · 5 · 5 = 5^{3} = 125$", "5·5·5=53=125", ("5", X_), ("5", X_, 1), ("5", X_, 2), ("53", X_)), y=1.9, g=52); farbig(z[0], M_, 7); n = zl(("Grundzahl 5:  der Faktor", ("5", X_)), ("Hochzahl 3:  wie oft er vorkommt", ("3", M_)), y=.5, d=.9, g=38)
        self.sag("Fünf mal fünf mal fünf schreibt man kurz als Potenz: fünf hoch drei.", z[0], unter="5 · 5 · 5 schreibt man kurz als Potenz: 5³.")
        self.sag("Die Grundzahl ist der Faktor. Die Hochzahl zählt, wie oft er vorkommt.", n[0], n[1])
        v = zl("$5^{3}$ ist nicht $5 · 3$!", y=-1.5, g=40, farbe=ROT)
        self.sag("Ein häufiger Fehler: fünf mal drei wäre nur fünfzehn. Das ist etwas ganz anderes.", v, unter="Ein häufiger Fehler: 5 · 3 wäre nur 15. Das ist etwas ganz anderes.")
        self.teil("Quadratzahlen")
        Q = [gitter((x, -.9), n, n, .42, f) for n, x, f in ((2, -6, BLAUFELD), (3, -4.5, OCKERHELL), (4, -2.6, LILAHELL), (5, -.3, PETROLHELL))]; n = [text(t, 36).move_to(pt(x, -1.4)) for t, x in (("$2^{2} = 4$", -5.5), ("$3^{2} = 9$", -3.75), ("$4^{2} = 16$", -1.75), ("$5^{2} = 25$", .85))]; r = zl("$3 · 4^{2} = 3 · 16 = 48$", "$(3 · 4)^{2} = 12^{2} = 144$", x=-5.8, y=-2.2, d=.8, g=34)
        self.sag("Ist die Hochzahl zwei, kannst du ein Quadrat legen. Darum heißen diese Zahlen Quadratzahlen.", *[[FadeIn(a), FadeIn(b)] for a, b in zip(Q, n)], unter="Ist die Hochzahl 2, kannst du ein Quadrat legen. Darum heißen diese Zahlen Quadratzahlen.")
        self.sag("Potenzen kommen noch vor Punkt und Strich. Nur Klammern gehen vor.", r[0], r[1])
        self.teil("Alle Teiler finden")
        z = zl(("$1 · 24$"), "$2 · 12$", "$3 · 8$", "$4 · 6$", x=-5.6, y=1.9, d=.85, g=42); r = zl("Teiler von 24:", "1, 2, 3, 4, 6, 8, 12, 24", x=-1.8, y=1.6, d=.9, g=40) + zl("Vielfache von 24:", "24, 48, 72, 96, …", x=-1.8, y=-.6, d=.9, g=40)
        self.sag("Welche Zahlen teilen vierundzwanzig? Suche alle Produkte, die vierundzwanzig ergeben, und beginne mit der eins.", *z, unter="Welche Zahlen teilen 24? Suche alle Produkte, die 24 ergeben, und beginne mit der 1.")
        self.sag("So findest du die Teiler immer paarweise und vergisst keinen.", [r[0], r[1]])
        self.sag("Vielfache sind etwas anderes: Das ist einfach die Einmaleins-Reihe von vierundzwanzig. Sie hört nie auf.", [r[2], r[3]], unter="Vielfache sind etwas anderes: Das ist einfach die Einmaleins-Reihe von 24. Sie hört nie auf.")
        self.teil("Primzahlen: das Sieb")
        P = [n for n in range(2, 31) if all(n % q for q in range(2, n))]; c = {n: VGroup(feld((-5.9 + (n - 1) % 10 * .85, 1.6 - (n - 1) // 10 * .9), .85, .9), text(str(n), 34).move_to(pt(-5.9 + (n - 1) % 10 * .85, 1.6 - (n - 1) // 10 * .9))) for n in range(1, 31)}; X = {n: Cross(c[n][0], stroke_color=ROT, stroke_width=4).scale(.6) for n in c if n not in P}; erst = lambda n: next(q for q in (2, 3, 5) if n % q == 0); r = zl(("genau zwei Teiler:", "genauzweiTeiler:"), "1 und sich selbst", x=2.9, y=1.6, d=.75, g=34)
        self.sag("Eine Primzahl hat genau zwei Teiler: eins und sich selbst. Die eins hat nur einen, also ist sie keine.", [*c.values(), *r], FadeIn(X[1]), unter="Eine Primzahl hat genau zwei Teiler: 1 und sich selbst. Die 1 hat nur einen, also ist sie keine.")
        self.sag("Jetzt streichst du alle Vielfachen von zwei, dann von drei und dann von fünf, aber nicht zwei, drei und fünf selbst.", *[[FadeIn(X[n]) for n in X if n > 1 and erst(n) == q] for q in (2, 3, 5)], unter="Jetzt streichst du alle Vielfachen von 2, dann von 3 und dann von 5, aber nicht 2, 3 und 5 selbst.")
        self.sag("Übrig bleiben die Primzahlen: zwei, drei, fünf, sieben, elf, dreizehn, siebzehn, neunzehn, dreiundzwanzig und neunundzwanzig.", [c[n][0].animate.set_fill(GELB, 1) for n in P], unter="Übrig bleiben die Primzahlen: 2, 3, 5, 7, 11, 13, 17, 19, 23 und 29.")
        s = zl("$60 = 2 · 2 · 3 · 5$", y=-1.9, g=42)
        self.sag("Jede andere Zahl kannst du in Primzahlen zerlegen, zum Beispiel sechzig ist zwei mal zwei mal drei mal fünf.", s, unter="Jede andere Zahl kannst du in Primzahlen zerlegen, zum Beispiel 60 = 2 · 2 · 3 · 5.")
        self.heft("(1)  Berechne $2^{5}$ und $50 - 2 · 3^{2}$.", "(2)  Bestimme alle Teiler von 28.", "(3)  Ist 51 eine Primzahl?")
        self.sag("Jetzt du: Löse alle drei Aufgaben. Halte das Video dafür an.")
        self.denkpause()
        L = gut("$2^{5} = 32$,   $50 - 2 · 9 = 32$", "1, 2, 4, 7, 14, 28", "nein, $51 = 3 · 17$", y=0, d=1)
        self.sag("Zwei hoch fünf ist zweiunddreißig. Und fünfzig minus zwei mal neun ist auch zweiunddreißig.", L[0], unter="2⁵ ist 32. Und 50 − 2 · 9 ist auch 32.")
        self.sag("Achtundzwanzig hat sechs Teiler. Und einundfünfzig ist keine Primzahl, denn drei mal siebzehn ist einundfünfzig.", L[1], L[2], unter="28 hat 6 Teiler. Und 51 ist keine Primzahl, denn 3 · 17 = 51.")
        k, m = self.kasten("Potenzen und Teiler", "$5^{3} = 5 · 5 · 5$", "Teiler paarweise suchen", "Primzahl: genau zwei Teiler, 1 und sie selbst")
        self.sag("Merke: Die Hochzahl sagt, wie oft der Faktor vorkommt.", k, m[0])
        self.sag("Teiler suchst du in Paaren. Eine Primzahl hat genau zwei.", m[1], m[2], pause=.8)
