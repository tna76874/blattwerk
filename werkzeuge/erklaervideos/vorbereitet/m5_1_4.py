"""M5-1.4 Multiplizieren und Dividieren"""
from bausteine import *


class M5_1_4(Video):
    nummer, titel = "M5-1.4", "Multiplizieren und Dividieren"
    kurz, code = "Nullen nutzen, schriftlich rechnen, Rest prüfen", "9NP97"

    def inhalt(self):
        self.teil("Zwei Richtungen")
        G = gitter((-6.1, -.6), 6, 4, .62); mz = [masse((-6.1, -.6), (-2.38, -.6), "6", DOWN, X_), masse((-6.1, -.6), (-6.1, 1.88), "", LEFT, C_)]; l4 = text("4", 34, C_).move_to(pt(-6.65, .64)); r = zl(("$4 · 6 = 24$", ("4", C_), ("6", X_), ("24", Y_)), "Faktor mal Faktor ist Produkt", ("$24 : 6 = 4$", ("24", Y_), ("6", X_), ("4", C_, 1)), "Dividend durch Divisor ist Quotient", x=-1, y=1.8, d=.85, g=40)
        self.sag("Vier Reihen mit je sechs Kästchen sind vierundzwanzig Kästchen. Vier und sechs heißen Faktoren, vierundzwanzig ist das Produkt.", G, [mz[0], l4], [r[0], r[1]], unter="4 Reihen mit je 6 Kästchen sind 24 Kästchen. 4 und 6 heißen Faktoren, 24 ist das Produkt.")
        self.sag("Umgekehrt: vierundzwanzig Kästchen in Reihen zu sechs ergeben vier Reihen. Dividieren macht das Multiplizieren rückgängig.", r[2], r[3], unter="Umgekehrt: 24 Kästchen in Reihen zu 6 ergeben 4 Reihen. Dividieren macht das Multiplizieren rückgängig.")
        n = zl("Durch 0 kann man nicht dividieren.", x=-6.1, y=-2.2, g=34, farbe=ROT)
        self.sag("Nur durch null geht es nicht. Keine Zahl mal null ergibt vierundzwanzig.", n, unter="Nur durch 0 geht es nicht. Keine Zahl mal 0 ergibt 24.")
        self.teil("Nullen helfen")
        z = zl(("$60 · 400$", ("6", M_), ("4", M_)), ("$6 · 4 = 24$,  dann drei Nullen", ("24", M_)), ("$= 24\\,000$", ("24", M_)), y=2, d=.85, g=42) + zl("$1800 : 60$", "auf beiden Seiten eine Null streichen", "$= 180 : 6 = 30$", y=-.9, d=.85, g=42)
        self.sag("Bei sechzig mal vierhundert rechnest du zuerst sechs mal vier. Das ist vierundzwanzig.", z[0], z[1], unter="Bei 60 · 400 rechnest du zuerst 6 · 4. Das ist 24.")
        self.sag("Dann hängst du alle Nullen an, hier sind es drei: vierundzwanzigtausend.", z[2], unter="Dann hängst du alle Nullen an, hier sind es drei: 24 000.")
        self.sag("Beim Dividieren darfst du auf beiden Seiten gleich viele Nullen streichen: einhundertachtzig geteilt durch sechs ist dreißig.", z[3], z[4], z[5], unter="Beim Dividieren darfst du auf beiden Seiten gleich viele Nullen streichen: 180 : 6 = 30.")
        self.teil("Schriftlich multiplizieren")
        Z, S = schriftlich(["426·37", "1278 ", "2982", "1", "15762"], (-1.7, 2.2), strich=(0, 3), klein=(3,), e=.72, h=.85, g=50, farben={1: BLAU, 2: C_}); Z[3].move_to(pt(-3.86, Z[3].get_center()[1])); u = zl("$426 · 3$,  Zehner", "$426 · 7$,  Einer", x=.3, y=1.35, d=.85, g=36); faerbe(u[0], BLAU); faerbe(u[1], C_)
        self.sag("Vierhundertsechsundzwanzig mal siebenunddreißig rechnest du in zwei Schritten. Zuerst mal drei, denn die drei steht vorn.", [Z[0], S[0]], [Z[1], u[0]], unter="426 · 37 rechnest du in zwei Schritten. Zuerst mal 3, denn die 3 steht vorn.")
        self.sag("Die drei steht für dreißig. Deshalb bleibt rechts eine Stelle frei. Dann kommt mal sieben, eine Stelle weiter rechts.", hebe(Z[1], 1.1), [Z[2], u[1]], unter="Die 3 steht für 30. Deshalb bleibt rechts eine Stelle frei. Dann kommt mal 7, eine Stelle weiter rechts.")
        self.sag("Beide Zeilen addierst du. Das ergibt fünfzehntausendsiebenhundertzweiundsechzig.", [S[1], Z[3]], Z[4], unter="Beide Zeilen addierst du. Das ergibt 15 762.")
        p = zl("Überschlag:", "$400 · 40 = 16\\,000$ ✓", x=.3, y=-.9, d=.75, g=36)
        self.sag("Der Überschlag passt dazu: vierhundert mal vierzig ist sechzehntausend.", p, unter="Der Überschlag passt dazu: 400 · 40 = 16 000.")
        self.teil("Dividieren mit Rest")
        r = zl("$59 : 7$", "$7 · 8 = 56$,   es bleiben 3", ("$59 : 7 = 8$  Rest  $3$", ("8", Y_), ("3", M_)), ("Probe:  $8 · 7 + 3 = 59$ ✓", ("8", Y_), ("3", M_)), y=1.8, d=1.05, g=44)
        self.sag("Nicht immer geht eine Division auf. Wie oft passt die sieben in die neunundfünfzig?", r[0], unter="Nicht immer geht eine Division auf. Wie oft passt die 7 in die 59?")
        self.sag("Achtmal, denn sieben mal acht ist sechsundfünfzig. Es bleiben drei übrig. Das ist der Rest.", r[1], r[2], unter="8-mal, denn 7 · 8 = 56. Es bleiben 3 übrig. Das ist der Rest.")
        self.sag("Die Probe: Ergebnis mal Divisor plus Rest ergibt wieder den Dividenden. Der Rest ist immer kleiner als der Divisor.", r[3])
        self.heft("Berechne.", "(1)  $90 · 700$       (2)  $815 : 6$  mit Rest")
        self.sag("Jetzt du: Berechne beide Aufgaben und mache bei der zweiten die Probe. Halte das Video dafür an.")
        self.denkpause()
        L = gut("$90 · 700 = 63\\,000$", "$815 : 6 = 135$  Rest  5", y=.6, d=1.1, g=44) + zl("Probe:  $135 · 6 + 5 = 815$", y=-1.5)
        self.sag("Neun mal sieben ist dreiundsechzig, dazu drei Nullen.", L[0], unter="9 · 7 = 63, dazu drei Nullen.")
        self.sag("Achthundertfünfzehn geteilt durch sechs ist einhundertfünfunddreißig, Rest fünf. Die Probe stimmt: einhundertfünfunddreißig mal sechs plus fünf ist achthundertfünfzehn.", L[1], L[2], unter="815 : 6 = 135, Rest 5. Die Probe stimmt: 135 · 6 + 5 = 815.")
        k, m = self.kasten("Multiplizieren und Dividieren", "Nullen: erst ohne rechnen, dann anhängen", "Schriftlich: jede Stelle einzeln, dann addieren", "Probe: Ergebnis mal Divisor plus Rest")
        self.sag("Merke: Nullen helfen beim Kopfrechnen, und große Aufgaben zerlegst du nach Stellen.", k, m[0], m[1])
        self.sag("Divisionen prüfst du mit einer Multiplikation.", m[2], pause=.8)
