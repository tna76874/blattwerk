"""M9-6.3 Zufallsgröße und Erwartungswert"""
from bausteine import *


class M9_6_3(Video):
    nummer, titel = "M9-6.3", "Zufallsgröße und Erwartungswert"
    kurz, code = "Was kommt im Schnitt heraus?", "9RM3W"

    def inhalt(self):
        rolle(X=X_, E=M_, k=X_)
        self.teil("Jedem Ergebnis eine Zahl")
        Ra = rad([("0", WHITE), ("2", BLAUFELD), ("0", WHITE), ("2", BLAUFELD), ("0", WHITE), ("8", OCKERHELL), ("0", WHITE), ("2", BLAUFELD), ("0", WHITE), ("0", WHITE)], pt(-4.6, .1), 1.7); G, Z = tabelle([["Gewinn $k$", "0", "2", "8"], ["$P(X = k)$", "0,6", "0,3", "0,1"]], (1.6, .5), (2.6, 1.4), .9, 36); r = zl("$X$:  Gewinn in Euro", x=-1.6, y=2, g=40); w = zl("Summe:  $0,6 + 0,3 + 0,1 = 1$", x=-1.6, y=-1.2, g=38)
        self.sag("Dieses Glücksrad hat zehn gleiche Felder. Der Gewinn in Euro ist eine Zufallsgröße, kurz X.", Ra, r[0])
        self.sag("Schreibe auf, welche Werte es gibt und wie wahrscheinlich sie sind.", [G, *Z[0], Z[1][0]], *[Z[1][j] for j in (1, 2, 3)])
        self.sag("Das ist die Wahrscheinlichkeitsverteilung. Zusammen muss immer eins herauskommen.", w[0], unter="Das ist die Wahrscheinlichkeitsverteilung. Zusammen muss immer 1 herauskommen.")
        self.teil("Der Erwartungswert")
        z = zl("$E(X) = 0 · 0,6 + 2 · 0,3 + 8 · 0,1$", "$E(X) = 0 + 0,6 + 0,8 = 1,4$", "Im Schnitt 1,40 Euro pro Drehung", "Bei 1000 Drehungen etwa 1400 Euro", y=1.9, d=1.05, g=42)
        self.sag("Was gewinnst du im Schnitt? Multipliziere jeden Wert mit seiner Wahrscheinlichkeit und addiere.", z[0])
        self.sag("Das ergibt eins Komma vier. Diese Zahl heißt Erwartungswert.", z[1], unter="Das ergibt 1,4. Diese Zahl heißt Erwartungswert.")
        self.sag("Ein Euro vierzig steht auf keinem Feld. Es ist der Durchschnitt, wenn du sehr oft drehst.", z[2], z[3], unter="1,40 € steht auf keinem Feld. Es ist der Durchschnitt, wenn du sehr oft drehst.")
        self.teil("Ist das Spiel fair?")
        z = zl("Einsatz 1,50 Euro", "$1,40 - 1,50 = -0,10$   (Euro)", "Du verlierst im Schnitt 10 Cent pro Spiel.", "fair:  Einsatz = Erwartungswert", y=1.9, d=1.05, g=42); faerbe(z[2], ROT); faerbe(z[3], GRUEN)
        self.sag("Eine Drehung kostet ein Euro fünfzig. Lohnt sich das?", z[0], unter="Eine Drehung kostet 1,50 €. Lohnt sich das?")
        self.sag("Zieh den Einsatz vom Erwartungswert ab: Du verlierst im Schnitt zehn Cent.", z[1], z[2], unter="Zieh den Einsatz vom Erwartungswert ab: Du verlierst im Schnitt 10 Cent.")
        self.sag("Fair wäre das Spiel bei einem Einsatz von ein Euro vierzig. Dann gleicht es sich aus.", z[3], unter="Fair wäre das Spiel bei einem Einsatz von 1,40 €. Dann gleicht es sich aus.")
        self.teil("Aus dem Säulenbild ablesen")
        Sa = Saeulen([.1, .3, .3, .2, .1], ort=(-5.8, -1.7), e=.8, hoch=10, marken=(.1, .2, .3), g=28); z = zl("$E(X) = 0 · 0,1 + 1 · 0,3 + 2 · 0,3$", "$\\quad {} + 3 · 0,2 + 4 · 0,1$", "$E(X) = 1,9$", x=-.9, y=1.4, d=.95, g=38); pf = VGroup(Triangle(color=M_, fill_color=M_, fill_opacity=1).scale(.16).move_to(pt(-5.8 + 2.4 * .8, -2.5)), text("1,9", 28, M_).move_to(pt(-5.8 + 2.4 * .8 + .55, -2.55)))
        self.sag("Hier ist die Verteilung als Säulenbild gegeben. X ist die Anzahl der Tore pro Spiel.", Sa)
        self.sag("Lies jede Säule ab, multipliziere und addiere. Es sind im Schnitt eins Komma neun Tore.", z[0], z[1], z[2], unter="Lies jede Säule ab, multipliziere und addiere. Es sind im Schnitt 1,9 Tore.")
        self.sag("Der Erwartungswert ist wie der Punkt, an dem das Säulenbild im Gleichgewicht wäre.", pf)
        self.heft("Ein Los gewinnt 0, 5 oder 20 Euro.", "Die Wahrscheinlichkeiten sind $0,7$,  $0,25$  und  $0,05$.", "(1)  Berechne den Erwartungswert.", "(2)  Ein Los kostet 2,50 Euro. Beurteile das Angebot.")
        self.sag("Jetzt du: Berechne den Erwartungswert und beurteile den Preis. Halte das Video dafür an.")
        self.denkpause()
        L = gut("$0 · 0,7 + 5 · 0,25 + 20 · 0,05 = 2,25$", "Im Schnitt 25 Cent Verlust pro Los", y=-.7, d=1)
        self.sag("Eins Komma zwei fünf und eins ergeben zusammen zwei Euro fünfundzwanzig.", L[0], unter="1,25 und 1 ergeben zusammen 2,25 €.")
        self.sag("Das Los kostet mehr. Im Schnitt verlierst du fünfundzwanzig Cent, das Angebot ist nicht fair.", L[1], unter="Das Los kostet mehr. Im Schnitt verlierst du 25 Cent, das Angebot ist nicht fair.")
        k, m = self.kasten("Erwartungswert", "Zufallsgröße $X$: jedem Ergebnis eine Zahl", "$E(X)$: jeder Wert mal Wahrscheinlichkeit, addieren", "fair: Einsatz = Erwartungswert")
        self.sag("Merke: Der Erwartungswert ist der Durchschnitt auf lange Sicht.", k, m[0], m[1])
        self.sag("Ein Spiel ist fair, wenn du im Schnitt weder gewinnst noch verlierst.", m[2], pause=.8)
