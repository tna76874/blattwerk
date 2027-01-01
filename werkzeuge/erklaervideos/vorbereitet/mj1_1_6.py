"""MJ1-1.6 Abi-Training: Ein Medikament wirkt"""
from bausteine import *


class MJ1_1_6(Video):
    nummer, titel = "MJ1-1.6", "Abi-Training: Ein Medikament wirkt"
    kurz, code = "Maximum und stärkste Abnahme im Sachzusammenhang", "NM3TX"

    def inhalt(self):
        rolle(K=ROT, t=X_)
        self.teil("Die Aufgabe lesen")
        NK = lambda: Netz((0, 14), (0, 10), .4, .36, ort=(-3.6, -.1), schritt=(2, 2), namen=("$t$", "$K$")); N = NK(); f = lambda t: 10 * t * np.exp(-.4 * t); K1 = N.kurve(f, 0, 14, ROT); r = zl("$K(t) = 10t · e^{-0,4t}$", "$t$ in Stunden, $K$ in mg/l", "$K(2) = 20 · e^{-0,8} \\approx 9,0$", "nach 2 Stunden: 9 mg/l", x=.1, y=1.9, d=.95, g=38)
        self.sag("Ein Wirkstoff wird eingenommen. K gibt an, wie viel Milligramm pro Liter nach t Stunden im Blut sind.", r[0], r[1], [N, K1])
        self.sag("Erst einsetzen: Nach zwei Stunden sind es rund neun Milligramm pro Liter. Antworten Sie immer mit Einheit.", [r[2], N.punkt(2, f(2), DUNKEL)], r[3], unter="Erst einsetzen: Nach 2 Stunden sind es rund 9 mg pro Liter. Antworten Sie immer mit Einheit.")
        self.teil("Wann ist es am meisten?")
        z = zl("$K'(t) = 10 · e^{-0,4t} + 10t · (-0,4) · e^{-0,4t}$", "$K'(t) = (10 - 4t) · e^{-0,4t}$", "$10 - 4t = 0$,   $t = 2,5$", "vorher steigend, nachher fallend: Maximum", "$K(2,5) = 25 · e^{-1} \\approx 9,2$", y=1.9, d=.95, g=40)
        self.sag("Gesucht ist das Maximum. Ableiten mit Produkt- und Kettenregel, dann ausklammern.", z[0], z[1])
        self.sag("Die Klammer ist bei zwei Komma fünf null. Davor ist die Ableitung positiv, danach negativ.", z[2], z[3], unter="Die Klammer ist bei 2,5 null. Davor ist die Ableitung positiv, danach negativ.")
        self.sag("Nach zwei Komma fünf Stunden ist die Konzentration mit neun Komma zwei Milligramm pro Liter am höchsten.", z[4], unter="Nach 2,5 Stunden ist die Konzentration mit 9,2 mg pro Liter am höchsten.")
        self.teil("Wann nimmt es am stärksten ab?")
        N = NK(); K1 = N.kurve(f, 0, 14, ROT); p = N.punkt(5, f(5), DUNKEL); ta = N.kurve(lambda t: f(5) - 10 * np.exp(-2) * (t - 5), 1.8, 9, BLAU, breite=5); r = zl("$K''(t) = (1,6t - 8) · e^{-0,4t}$", "$1,6t - 8 = 0$,   $t = 5$", "$K'(5) = -10 · e^{-2} \\approx -1,35$", "Nach 5 Stunden sinkt", "sie am schnellsten.", x=.1, y=1.9, d=.9, g=37)
        self.sag("Die stärkste Abnahme liegt an der Wendestelle. Dafür brauchen Sie die zweite Ableitung.", [N, K1], r[0])
        self.sag("Sie wird bei t gleich fünf null und wechselt dort das Vorzeichen.", [r[1], p], unter="Sie wird bei t gleich 5 null und wechselt dort das Vorzeichen.")
        self.sag("Die Steigung ist dort minus eins Komma drei fünf. Pro Stunde nimmt die Konzentration also um etwa ein Komma drei fünf Milligramm pro Liter ab.", [r[2], Create(ta)], [r[3], r[4]], unter="Die Steigung ist dort −1,35. Pro Stunde nimmt die Konzentration also um etwa 1,35 mg pro Liter ab.")
        self.teil("Wann wirkt es nicht mehr?")
        N = NK(); K1 = N.kurve(f, 0, 14, ROT); h_ = N.kurve(lambda t: 1, 0, 14, C_, strich=True); r = zl("Wirkung ab 1 mg/l:", "$10t · e^{-0,4t} = 1$", "nicht auflösbar, also Rechner", "$t_{1} \\approx 0,1$,   $t_{2} \\approx 12,0$", "Wirkdauer: fast 12 Stunden", x=.1, y=1.9, d=.9, g=37)
        self.sag("Das Mittel wirkt ab ein Milligramm pro Liter. Zeichnen Sie diese Grenze ein.", [N, K1], [r[0], h_], unter="Das Mittel wirkt ab 1 mg pro Liter. Zeichnen Sie diese Grenze ein.")
        self.sag("Die Gleichung lässt sich nicht von Hand auflösen, weil t zweimal vorkommt. Hier hilft der Rechner.", r[1], r[2])
        self.sag("Die beiden Schnittstellen liegen bei null Komma eins und zwölf Stunden. Dazwischen wirkt das Mittel.", r[3], r[4], unter="Die beiden Schnittstellen liegen bei 0,1 und 12 Stunden. Dazwischen wirkt das Mittel.")
        self.heft("Ohne Hilfsmittel:  $f(x) = (x - 3) · e^{x}$", "(1)  Bestimmen Sie $f'(x)$.", "(2)  Bestimmen Sie die Tangente im Schnittpunkt mit der $y$-Achse.", "(3)  Lösen Sie  $e^{2x} - 4e^{x} = 0$.")
        self.sag("Jetzt Sie, und zwar ohne Taschenrechner. Halten Sie das Video dafür an.")
        self.denkpause()
        L = gut("$f'(x) = (x - 2) · e^{x}$", "$f(0) = -3$,  $f'(0) = -2$:   $y = -2x - 3$", "$e^{x} · (e^{x} - 4) = 0$:   $x = \\ln(4)$", y=-.6, d=.9)
        self.sag("Produktregel und ausklammern. Für die Tangente brauchen Sie Höhe und Steigung bei null.", L[0], L[1], unter="Produktregel und ausklammern. Für die Tangente brauchen Sie Höhe und Steigung bei 0.")
        self.sag("Bei der Gleichung klammern Sie e hoch x aus. Es bleibt der Logarithmus von vier.", L[2], unter="Bei der Gleichung klammern Sie e hoch x aus. Es bleibt der Logarithmus von 4.")
        k, m = self.kasten("So gehen Sie vor", "Maximum: erste Ableitung null", "Stärkste Änderung: zweite Ableitung null", "Ergebnis mit Einheit im Sachzusammenhang")
        self.sag("Merke: Übersetzen Sie die Frage zuerst. Am meisten heißt Maximum, am schnellsten heißt Wendestelle.", k, m[0], m[1])
        self.sag("Und schreiben Sie am Ende einen Antwortsatz mit Einheit.", m[2], pause=.8)
