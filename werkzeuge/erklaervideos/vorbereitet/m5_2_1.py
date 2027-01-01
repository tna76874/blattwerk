"""M5-2.1 Längen und Massen"""
from bausteine import *


class M5_2_1(Video):
    nummer, titel = "M5-2.1", "Längen und Massen"
    kurz, code = "Einheiten umwandeln ohne Raten", "RCM3M"

    def inhalt(self):
        self.teil("Welche Einheit passt?")
        Z, c = tabelle([["Länge", "ungefähr so groß wie"], ["1 mm", "Dicke eines Fingernagels"], ["1 cm", "Breite eines Fingers"], ["1 m", "ein großer Schritt"], ["1 km", "eine Viertelstunde zu Fuß"]], (-2.9, .5), (1.8, 5.4), .8, 32); Y, e = tabelle([["Masse", "so schwer wie"], ["1 g", "Büroklammer"], ["1 kg", "1 Liter Milch"], ["1 t", "kleines Auto"]], (3.9, .9), (1.5, 3.5), .8, 32)
        self.sag("Ist eine Tür zwei Meter oder zwanzig Zentimeter hoch? Gut, wenn du zu jeder Einheit ein Bild im Kopf hast.", [Z, *c[0]], *[VGroup(*r) for r in c[1:]], unter="Ist eine Tür 2 Meter oder 20 Zentimeter hoch? Gut, wenn du zu jeder Einheit ein Bild im Kopf hast.")
        self.sag("Auch bei Massen hilft ein Vergleich: eine Büroklammer, eine Packung Milch, ein kleines Auto.", [Y, *e[0]], *[VGroup(*r) for r in e[1:]])
        self.teil("Die Treppe der Längen")
        def treppe(n, f, P, b=2.1, h=.62):
            K = [karten((t,), (P[0] + i * b, P[1] - i * h), 1.5, .8, OCKERHELL, 38) for i, t in enumerate(n)]; return K, [VGroup(Arrow(K[i].get_right() + UP * .1, K[i + 1].get_top() + RIGHT * .1, buff=.06, color=M_, stroke_width=5, tip_length=.2, path_arc=-1), text("$· %s$" % f[i], 32, M_).move_to(K[i].get_right() + pt(.75, .42))) for i in range(len(f))]
        K, P = treppe(("km", "m", "dm", "cm", "mm"), ("1000", "10", "10", "10"), (-5.4, 2)); r = zl(("7 m = 70 dm = 700 cm", ("7", X_), ("70", X_), ("700", X_)), ("3000 m = 3 km", ("3000", X_), ("3km", X_)), y=-1.3, d=.85, g=40, bis=4)
        self.sag("Die Längen stehen auf einer Treppe: Kilometer, Meter, Dezimeter, Zentimeter, Millimeter.", *K)
        self.sag("Nach unten wird die Einheit kleiner, also wird die Zahl größer. Du multiplizierst, meistens mit zehn.", *P, unter="Nach unten wird die Einheit kleiner, also wird die Zahl größer. Du multiplizierst, meistens mit 10.")
        self.sag("Sieben Meter sind siebzig Dezimeter und siebenhundert Zentimeter.", r[0], unter="7 Meter sind 70 Dezimeter und 700 Zentimeter.")
        self.sag("Nach oben dividierst du: dreitausend Meter sind drei Kilometer.", r[1], unter="Nach oben dividierst du: 3000 Meter sind 3 Kilometer.")
        self.teil("Bei Massen immer 1000")
        K, P = treppe(("t", "kg", "g", "mg"), ("1000", "1000", "1000"), (-5.2, 2), 2.5, .7); r = zl(("5 kg 60 g", ("5", X_), ("60", C_)), ("= 5000 g + 60 g = 5060 g", ("5000", X_), ("60", C_), ("5060", Y_)), y=-1.1, d=.95, g=42, bis=4.5)
        self.sag("Bei den Massen ist es noch einfacher. Hier ist der Faktor immer eintausend.", K, P, unter="Bei den Massen ist es noch einfacher. Hier ist der Faktor immer 1000.")
        self.sag("Aufpassen musst du bei gemischten Angaben. Fünf Kilogramm sind fünftausend Gramm.", r[0], hebe(K[1], 1.2), unter="Aufpassen musst du bei gemischten Angaben. 5 Kilogramm sind 5000 Gramm.")
        self.sag("Dazu kommen sechzig Gramm. Das sind fünftausendsechzig Gramm, nicht fünfhundertsechzig.", r[1], unter="Dazu kommen 60 Gramm. Das sind 5060 Gramm, nicht 560.")
        self.teil("Rechnen: erst gleiche Einheit")
        z = zl("Ein Brett ist 2 m lang. Du sägst 35 cm ab.", "$2\\,$m $= 200\\,$cm", "200 cm − 35 cm = 165 cm", "= 1 m 65 cm", y=1.8, d=1, g=42); l = feld((-2.6, -2.3), 6, .5, OCKERHELL); s = feld((-.13, -2.3), 1.05, .5, ROTHELL)
        self.sag("Ein Brett ist zwei Meter lang, und du sägst fünfunddreißig Zentimeter ab. Wie viel bleibt?", [z[0], l], s, unter="Ein Brett ist 2 Meter lang, und du sägst 35 Zentimeter ab. Wie viel bleibt?")
        self.sag("Du darfst nur gleiche Einheiten verrechnen. Also werden aus zwei Metern zweihundert Zentimeter.", z[1], unter="Du darfst nur gleiche Einheiten verrechnen. Also werden aus 2 Metern 200 Zentimeter.")
        self.sag("Übrig bleiben einhundertfünfundsechzig Zentimeter, das sind ein Meter und fünfundsechzig Zentimeter.", z[2], z[3], unter="Übrig bleiben 165 Zentimeter, das sind 1 Meter und 65 Zentimeter.")
        self.heft("Gib in der anderen Einheit an.", "(1)  6 m 4 cm in cm     (2)  8000 g in kg     (3)  2 t 75 kg in kg")
        self.sag("Jetzt du: Wandle die drei Angaben um. Halte das Video dafür an.")
        self.denkpause()
        L = gut("6 m 4 cm = 604 cm", "8000 g = 8 kg", "2 t 75 kg = 2075 kg", y=.6, d=1.05)
        self.sag("Sechshundert Zentimeter und vier Zentimeter sind sechshundertvier Zentimeter. Achttausend Gramm sind acht Kilogramm.", L[0], L[1], unter="600 Zentimeter und 4 Zentimeter sind 604 Zentimeter. 8000 Gramm sind 8 Kilogramm.")
        self.sag("Und zwei Tonnen sind zweitausend Kilogramm, zusammen also zweitausendfünfundsiebzig Kilogramm.", L[2], unter="Und 2 Tonnen sind 2000 Kilogramm, zusammen also 2075 Kilogramm.")
        k, m = self.kasten("Umwandeln", "Kleinere Einheit: Zahl wird größer, multiplizieren", "Größere Einheit: Zahl wird kleiner, dividieren", "Längen meistens 10, Massen immer 1000")
        self.sag("Merke: Wird die Einheit kleiner, wird die Zahl größer. Und umgekehrt.", k, m[0], m[1])
        self.sag("Vor dem Rechnen bringst du alles in dieselbe Einheit.", m[2], pause=.8)
