"""M5-1.2 Römische Zahlen und Zweiersystem"""
from bausteine import *


class M5_1_2(Video):
    nummer, titel = "M5-1.2", "Römische Zahlen und Zweiersystem"
    kurz, code = "Zwei andere Arten, Zahlen zu schreiben", "AD3M7"

    def inhalt(self):
        self.teil("So schrieben die Römer")
        W = karten("I V X L C D M".split(), (-.6, 1.9), 1.35, .95, OCKERHELL, 44); V = VGroup(*[text(t, 36, X_).move_to(c[0].get_center() + DOWN * .85) for t, c in zip(("1", "5", "10", "50", "100", "500", "1000"), W)])
        self.sag("An alten Häusern und Uhren findest du Buchstaben als Zahlen. Jeder Buchstabe hat einen festen Wert.", W, V)
        z = zl(("LXVII  =  50 + 10 + 5 + 1 + 1  =  67", ("67", Y_)), ("XC  =  $100 - 10$  =  90", ("90", Y_)), y=-.3, d=1.1, g=42)
        self.sag("Stehen die größeren Zeichen links, addierst du: fünfzig plus zehn plus fünf plus eins plus eins ist siebenundsechzig.", z[0], unter="Stehen die größeren Zeichen links, addierst du: 50 + 10 + 5 + 1 + 1 = 67.")
        self.sag("Steht ein kleineres Zeichen vor einem größeren, ziehst du es ab. X vor C heißt also einhundert minus zehn.", z[1], unter="Steht ein kleineres Zeichen vor einem größeren, ziehst du es ab. X vor C heißt also 100 − 10.")
        self.teil("Eine Jahreszahl entziffern")
        G = [karten(t.split(), (x, 1.6), .95, 1, f, 44) for t, x, f in (("M", -5, BLAUFELD), ("C M", -3.1, LILAHELL), ("X L", -.7, OCKERHELL), ("V I", 1.7, PETROLHELL))]; W = [text(t, 40).move_to(pt(x, .5)) for t, x in (("1000", -5), ("900", -3.1), ("40", -.7), ("6", 1.7))]; s = satz("1000 + 900 + 40 + 6 = 1946", -5.5, -.9, ("1946", Y_), g=44)
        self.sag("Bei langen Zahlen suchst du zuerst die Paare, bei denen das kleinere Zeichen vorn steht.", G, [hebe(G[1], 1.15), hebe(G[2], 1.15)])
        self.sag("Dann rechnest du jede Gruppe aus: eintausend, neunhundert, vierzig und sechs.", *W, unter="Dann rechnest du jede Gruppe aus: 1000, 900, 40 und 6.")
        self.sag("Zusammen ist das das Jahr neunzehnhundertsechsundvierzig.", s, unter="Zusammen ist das das Jahr 1946.")
        self.teil("Nur 0 und 1: das Zweiersystem")
        K2 = karten("1 1 0 1".split(), (-3, .9), 1.35, 1.1, [GELB, GELB, WHITE, GELB], 50); w2 = VGroup(*[text(t, 38, X_).move_to(c[0].get_center() + UP * .95) for t, c in zip("8421", K2)]); r = zl("Jede Stelle ist doppelt", "so viel wert wie die", "Stelle rechts daneben.", x=.9, y=1.7, d=.65, g=34); s = satz("$8 + 4 + 0 + 1 = 13$", -5.6, -.7, g=46); male(s, ("13", Y_))
        self.sag("Computer kennen nur zwei Zustände: an oder aus, eins oder null. Damit kann man jede Zahl schreiben.", K2, unter="Computer kennen nur zwei Zustände: an oder aus, 1 oder 0. Damit kann man jede Zahl schreiben.")
        self.sag("Die Stellen heißen Einer, Zweier, Vierer, Achter. Jede ist doppelt so viel wert wie die rechts daneben.", *[w2[i] for i in (3, 2, 1, 0)], r)
        self.sag("Du addierst die Stellenwerte, bei denen eine eins steht: acht plus vier plus eins ist dreizehn.", s, unter="Du addierst die Stellenwerte, bei denen eine 1 steht: 8 + 4 + 1 = 13.")
        self.teil("Umgekehrt: 22 im Zweiersystem")
        K3 = karten(("",) * 5, (-2.6, 1.1), 1.35, 1.1, WHITE); w3 = VGroup(*[text(t, 38, X_).move_to(c[0].get_center() + UP * .95) for t, c in zip("16 8 4 2 1".split(), K3)]); Z = [text(t, 50).move_to(c[0]) for t, c in zip("10110", K3)]; r = zl("$22 - 16 = 6$", "$6 - 4 = 2$", "$2 - 2 = 0$", y=-.5, d=.8, g=40)
        self.sag("Willst du zweiundzwanzig im Zweiersystem schreiben, nimmst du immer den größten Stellenwert, der noch passt.", K3, w3, unter="Willst du 22 im Zweiersystem schreiben, nimmst du immer den größten Stellenwert, der noch passt.")
        self.sag("Sechzehn passt, es bleiben sechs. Acht passt nicht, also kommt dort eine null hin.", [Z[0], r[0]], Z[1], unter="16 passt, es bleiben 6. 8 passt nicht, also kommt dort eine 0 hin.")
        self.sag("Vier passt, es bleiben zwei. Zwei passt, es bleibt nichts. Fertig: eins null eins eins null.", [Z[2], r[1]], [Z[3], r[2]], Z[4], unter="4 passt, es bleiben 2. 2 passt, es bleibt nichts. Fertig: 10110.")
        self.heft("Schreibe mit unseren Ziffern.", "(1)  CDXXIX          (2)  10011  im Zweiersystem")
        self.sag("Jetzt du: Schreibe beide Zahlen mit unseren Ziffern. Halte das Video dafür an.")
        self.denkpause()
        L = gut("$400 + 20 + 9 = 429$", "$16 + 2 + 1 = 19$", y=.5, d=1.2, g=44)
        self.sag("Die römische Zahl: vierhundert plus zwanzig plus neun ist vierhundertneunundzwanzig.", L[0], unter="Die römische Zahl: 400 + 20 + 9 = 429.")
        self.sag("Im Zweiersystem stehen Einsen bei sechzehn, bei zwei und bei eins. Das macht neunzehn.", L[1], unter="Im Zweiersystem stehen Einsen bei 16, bei 2 und bei 1. Das macht 19.")
        k, m = self.kasten("Andere Zahlsysteme", "Römisch: addieren, kleines Zeichen vor großem abziehen", "Zweiersystem: Stellen 1, 2, 4, 8, 16, …", "Werte addieren, bei denen eine 1 steht")
        self.sag("Merke: Römische Zeichen addierst du. Steht ein kleineres vorn, ziehst du es ab.", k, m[0])
        self.sag("Im Zweiersystem verdoppelt sich der Stellenwert von rechts nach links.", m[1], m[2], pause=.8)
