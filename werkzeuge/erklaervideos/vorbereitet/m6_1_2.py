"""M6-1.2 Teilbarkeitsregeln"""
from bausteine import *


class M6_1_2(Video):
    nummer, titel = "M6-1.2", "Teilbarkeitsregeln"
    kurz, code = "Letzte Ziffer und Quersumme", "7KC94"

    def inhalt(self):
        self.teil("Ein Blick auf die letzte Ziffer")
        A = karten("7 4 3 0".split(), (-4.2, 1.5), 1, 1.1, [WHITE] * 3 + [GELB], 50); r = zl("durch 2:   0, 2, 4, 6, 8", "durch 5:   0 oder 5", "durch 10:  nur 0", x=-.6, y=1.9, d=.9, g=40); [farbig(q, M_, *([5] if i < 2 else [5, 6])) for i, q in enumerate(r)]
        self.sag("Ist siebentausendvierhundertdreißig durch zwei teilbar? Dafür musst du nicht rechnen. Die letzte Ziffer verrät es.", A, r[0], unter="Ist 7430 durch 2 teilbar? Dafür musst du nicht rechnen. Die letzte Ziffer verrät es.")
        self.sag("Durch fünf geht es bei null oder fünf, und durch zehn nur bei der null.", r[1], r[2], unter="Durch 5 geht es bei 0 oder 5, und durch 10 nur bei der 0.")
        b = zl("$7430 = 743 · 10 + 0$", "743 Zehner sind immer durch 2, 5 und 10 teilbar.", y=-1, d=.95, g=38)
        self.sag("Warum reicht die letzte Ziffer? Ganze Zehner sind immer durch zwei, fünf und zehn teilbar. Nur der Rest entscheidet.", b[0], b[1], unter="Warum reicht die letzte Ziffer? Ganze Zehner sind immer durch 2, 5 und 10 teilbar. Nur der Rest entscheidet.")
        self.teil("Die Quersumme verrät die 3 und die 9")
        A = karten("5 8 2 3".split(), (-4.2, 1.5), 1, 1.1, OCKERHELL, 50); r = zl(("$5 + 8 + 2 + 3 = 18$", ("18", Y_)), ("18 ist durch 3 teilbar  ✓", ("18", Y_)), ("18 ist durch 9 teilbar  ✓", ("18", Y_)), x=-.9, y=1.9, d=.95, g=40)
        self.sag("Bei drei und neun hilft die letzte Ziffer nicht. Dort addierst du alle Ziffern. Das heißt Quersumme.", A, r[0], unter="Bei 3 und 9 hilft die letzte Ziffer nicht. Dort addierst du alle Ziffern. Das heißt Quersumme.")
        self.sag("Achtzehn ist durch drei und durch neun teilbar. Also ist es auch fünftausendachthundertdreiundzwanzig.", r[1], r[2], unter="18 ist durch 3 und durch 9 teilbar. Also ist es auch 5823.")
        b = zl("$100 = 99 + 1$,   $10 = 9 + 1$", "Von jedem Hunderter und Zehner bleibt Rest 1.", y=-1.3, d=.85, g=36, bis=5.2)
        self.sag("Der Grund: einhundert ist neunundneunzig plus eins, und neunundneunzig ist durch neun teilbar. Von jedem Hunderter bleibt also nur eine eins übrig.", b[0], b[1], unter="Der Grund: 100 ist 99 + 1, und 99 ist durch 9 teilbar. Von jedem Hunderter bleibt also nur eine 1 übrig.")
        self.teil("Und durch 6?")
        v = [VGroup(Circle(1.65, color=f, stroke_width=6, fill_color=h, fill_opacity=.45).move_to(pt(x, -.1)), text(t, 36, f).move_to(pt(x + d, 1.95))) for x, d, t, f, h in ((-4.5, -.7, "durch 2", X_, BLAUFELD), (-2.6, .7, "durch 3", C_, OCKERHELL))]; z = [text(t, 36).move_to(pt(*p)).set_z_index(3) for t, p in (("14", (-5.3, .2)), ("28", (-5.2, -.8)), ("15", (-1.7, .2)), ("81", (-1.9, -.8)), ("12", (-3.55, .35)), ("54", (-3.55, -.6)))]; r = zl("durch 6 teilbar:", "durch 2 und durch 3", x=.6, y=.6, d=.85, g=40)
        self.sag("Diese Zahlen sind durch zwei teilbar, die anderen durch drei.", [v[0], z[0], z[1]], [v[1], z[2], z[3]], unter="Diese Zahlen sind durch 2 teilbar, die anderen durch 3.")
        self.sag("In der Mitte liegen die Zahlen, die beides können. Sie sind durch sechs teilbar.", [z[4], z[5]], r, unter="In der Mitte liegen die Zahlen, die beides können. Sie sind durch 6 teilbar.")
        self.teil("Eine Ziffer ist verwischt")
        A = karten(["4", "?", "7"], (-4.5, 1.5), 1, 1.1, [WHITE, GELB, WHITE], 50); r = zl("durch 3 teilbar", ("Quersumme ohne Lücke:  $4 + 7 = 11$", ("11", Y_)), "$11 + 1 = 12$,   $11 + 4 = 15$,   $11 + 7 = 18$", "also 417, 447 oder 477", x=-2.4, y=2, d=.95, g=36)
        self.sag("Eine Ziffer ist nicht lesbar, aber die Zahl soll durch drei teilbar sein.", A, r[0], unter="Eine Ziffer ist nicht lesbar, aber die Zahl soll durch 3 teilbar sein.")
        self.sag("Die anderen Ziffern ergeben elf. Bis zur nächsten Dreierzahl fehlt eins.", r[1], r[2], unter="Die anderen Ziffern ergeben 11. Bis zur nächsten Dreierzahl fehlt 1.")
        self.sag("Danach geht es in Dreierschritten weiter. Es passen eins, vier und sieben.", r[3], unter="Danach geht es in Dreierschritten weiter. Es passen 1, 4 und 7.")
        self.heft("Gib an, welche Zahlen durch 2, 3, 5, 6 oder 9", "teilbar sind:   (1)  846     (2)  735     (3)  910")
        self.sag("Jetzt du: Prüfe die drei Zahlen mit den Regeln. Halte das Video dafür an.")
        self.denkpause()
        L = gut("846:  durch 2, 3, 6 und 9", "735:  durch 3 und 5", "910:  durch 2 und 5", y=.5, d=1.05)
        self.sag("Achthundertsechsundvierzig ist gerade und hat die Quersumme achtzehn. Es geht also durch zwei, drei, sechs und neun.", L[0], unter="846 ist gerade und hat die Quersumme 18. Es geht also durch 2, 3, 6 und 9.")
        self.sag("Siebenhundertfünfunddreißig hat die Quersumme fünfzehn und endet auf fünf. Neunhundertzehn endet auf null, die Quersumme ist zehn.", L[1], L[2], unter="735 hat die Quersumme 15 und endet auf 5. 910 endet auf 0, die Quersumme ist 10.")
        k, m = self.kasten("Teilbarkeitsregeln", "Letzte Ziffer: durch 2, 5 und 10", "Quersumme: durch 3 und 9", "Durch 6: durch 2 und durch 3")
        self.sag("Merke: Für zwei, fünf und zehn schaust du auf die letzte Ziffer, für drei und neun auf die Quersumme.", k, m[0], m[1], unter="Merke: Für 2, 5 und 10 schaust du auf die letzte Ziffer, für 3 und 9 auf die Quersumme.")
        self.sag("Durch sechs ist eine Zahl teilbar, wenn beides klappt: durch zwei und durch drei.", m[2], pause=.8, unter="Durch 6 ist eine Zahl teilbar, wenn beides klappt: durch 2 und durch 3.")
