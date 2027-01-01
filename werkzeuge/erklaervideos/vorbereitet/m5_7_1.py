"""M5-7.1 Ganze Zahlen multiplizieren und dividieren"""
from bausteine import *


class M5_7_1(Video):
    nummer, titel = "M5-7.1", "Ganze Zahlen multiplizieren und dividieren"
    kurz, code = "Warum minus mal minus plus ergibt", "E4P4N"

    def inhalt(self):
        self.teil("Plus mal minus")
        S = Strahl(-12, 2, 1, (-6.1, .9), 11.6, form=lambda w: f"{w:.0f}"); b = [S.bogen(-3 * i, -3 * i - 3, "$-3$", ROT) for i in range(4)]; r = zl(("$4 · (-3) = -12$", ("(−3)", ROT), ("−12", ROT)), "Viermal 3 € Schulden sind 12 € Schulden.", y=-1, d=1, g=42, bis=5.5)
        self.sag("Was ist vier mal minus drei? Das bedeutet: viermal minus drei hintereinander.", S, *b, unter="Was ist 4 · (−3)? Das bedeutet: viermal minus drei hintereinander.")
        self.sag("Du landest bei minus zwölf. Viermal drei Euro Schulden sind eben zwölf Euro Schulden.", r[0], r[1], unter="Du landest bei −12. Viermal 3 € Schulden sind eben 12 € Schulden.")
        self.teil("Und minus mal minus?")
        z = zl("$3 · (-4) = -12$", "$2 · (-4) = -8$", "$1 · (-4) = -4$", "$0 · (-4) = 0$", "$-1 · (-4) = 4$", "$-2 · (-4) = 8$", x=-5.6, y=2.3, d=.8, g=40); pf = [VGroup(CurvedArrow(pt(-1.5, 2.3 - i * .8), pt(-1.5, 1.5 - i * .8), angle=-1.6, color=M_, stroke_width=4, tip_length=.15), text("$+4$", 32, M_).move_to(pt(-.8, 1.9 - i * .8))) for i in range(5)]; n = zl("Der erste Faktor wird", "immer um 1 kleiner,", "das Ergebnis um 4 größer.", x=.5, y=1.6, d=.7, g=36); [faerbe(z[i], GRUEN) for i in (4, 5)]
        self.sag("Schau dir diese Reihe an. Vorn wird die Zahl immer um eins kleiner.", *z[:4], unter="Schau dir diese Reihe an. Vorn wird die Zahl immer um 1 kleiner.")
        self.sag("Das Ergebnis wird jedes Mal um vier größer: minus zwölf, minus acht, minus vier, null.", *pf[:3], n, unter="Das Ergebnis wird jedes Mal um 4 größer: −12, −8, −4, 0.")
        self.sag("Setzt du das Muster fort, kommen vier und acht. Minus mal minus muss also plus ergeben.", [pf[3], z[4]], [pf[4], z[5]], unter="Setzt du das Muster fort, kommen 4 und 8. Minus mal minus muss also plus ergeben.")
        self.teil("Die Vorzeichenregel")
        G, c = tabelle([["Vorzeichen", "Ergebnis", "Beispiel"], ["gleich", "$+$", "$-6 · (-7) = 42$"], ["verschieden", "$-$", "$-6 · 7 = -42$"], ["gleich", "$+$", "$-42 : (-7) = 6$"], ["verschieden", "$-$", "$42 : (-7) = -6$"]], (-1.2, .5), (3, 2.3, 4.6), .9, 36)
        for i in (1, 2, 3, 4): faerbe(c[i][1], GRUEN if i % 2 else ROT); faerbe(c[i][2], DUNKEL)
        self.sag("Gleiche Vorzeichen ergeben plus, verschiedene ergeben minus.", [G, *c[0]], VGroup(*c[1]), VGroup(*c[2]))
        self.sag("Beim Dividieren gilt dieselbe Regel. Du kannst es mit der Umkehraufgabe prüfen.", VGroup(*c[3]), VGroup(*c[4]))
        w = zl(("$-6 - 7 = -13$,   aber   $-6 · (-7) = 42$"), y=-2.4, g=38)
        self.sag("Aber verwechsle das nicht mit dem Addieren. Minus sechs minus sieben ist minus dreizehn, da gilt diese Regel nicht.", w, unter="Aber verwechsle das nicht mit dem Addieren. −6 − 7 ist −13, da gilt diese Regel nicht.")
        self.teil("Alles zusammen")
        z = zl("$-8 + 5 · (-4)$", "$= -8 - 20$", "$= -28$", x=-6, y=1.7, d=1.1, g=46) + zl("$(3 - 9) · (-5)$", "$= -6 · (-5)$", "$= 30$", x=.6, y=1.7, d=1.1, g=46)
        self.sag("Auch hier gilt Punkt vor Strich. Fünf mal minus vier sind minus zwanzig, und minus acht minus zwanzig ist minus achtundzwanzig.", z[0], z[1], z[2], unter="Auch hier gilt Punkt vor Strich. 5 · (−4) sind −20, und −8 − 20 = −28.")
        self.sag("Steht eine Klammer da, kommt sie zuerst: drei minus neun ist minus sechs. Mal minus fünf sind das dreißig.", z[3], z[4], z[5], unter="Steht eine Klammer da, kommt sie zuerst: 3 − 9 = −6. Mal −5 sind das 30.")
        self.heft("Berechne.", "(1)  $-9 · 8$     (2)  $-54 : (-6)$     (3)  $20 - 3 · (-7)$")
        self.sag("Jetzt du: Berechne alle drei Aufgaben. Halte das Video dafür an.")
        self.denkpause()
        L = gut("$-9 · 8 = -72$", "$-54 : (-6) = 9$", "$20 + 21 = 41$", y=.6, d=1.1)
        self.sag("Verschiedene Vorzeichen: minus zweiundsiebzig. Gleiche Vorzeichen: neun.", L[0], L[1], unter="Verschiedene Vorzeichen: −72. Gleiche Vorzeichen: 9.")
        self.sag("Bei der dritten ist das Produkt minus einundzwanzig. Minus minus einundzwanzig wird zu plus einundzwanzig, also einundvierzig.", L[2], unter="Bei der dritten ist das Produkt −21. Minus minus 21 wird zu plus 21, also 41.")
        k, m = self.kasten("Vorzeichenregel", "gleiche Vorzeichen: Ergebnis positiv", "verschiedene Vorzeichen: Ergebnis negativ", "gilt für $·$ und $:$, nicht für $+$ und $-$")
        self.sag("Merke: Beim Multiplizieren und Dividieren ergeben gleiche Vorzeichen plus, verschiedene minus.", k, m[0], m[1])
        self.sag("Für Plus- und Minusaufgaben gilt das nicht.", m[2], pause=.8)
