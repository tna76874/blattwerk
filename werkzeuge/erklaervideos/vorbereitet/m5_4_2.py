"""M5-4.2 Geschickt rechnen mit Rechengesetzen"""
from bausteine import *


class M5_4_2(Video):
    nummer, titel = "M5-4.2", "Geschickt rechnen mit Rechengesetzen"
    kurz, code = "Vertauschen, verbinden, verteilen", "3WA7J"

    def inhalt(self):
        self.teil("Vertauschen und verbinden")
        z = zl(("$47 + 86 + 53$", ("47", M_), ("53", M_)), ("$= 47 + 53 + 86$", ("47", M_), ("53", M_)), ("$= 100 + 86 = 186$", ("100", M_)), x=-6, y=1.9, d=.95, g=42) + zl(("$25 · 19 · 4$", ("25", M_), ("4", M_)), ("$= 25 · 4 · 19$", ("25", M_), ("4", M_)), ("$= 100 · 19 = 1900$", ("100", M_)), x=.3, y=1.9, d=.95, g=42)
        self.sag("Diese Summe ist mühsam, wenn du stur von links rechnest. Aber siebenundvierzig und dreiundfünfzig passen gut zusammen.", z[0], hebe(VGroup(*z[0][:2], *z[0][-2:]), 1.1), unter="Diese Summe ist mühsam, wenn du stur von links rechnest. Aber 47 und 53 passen gut zusammen.")
        self.sag("In einer Summe darfst du vertauschen. Dann stehen die beiden nebeneinander und ergeben einhundert.", z[1], z[2], unter="In einer Summe darfst du vertauschen. Dann stehen die beiden nebeneinander und ergeben 100.")
        self.sag("Bei Produkten geht das auch. Fünfundzwanzig mal vier ist einhundert, der Rest ist leicht.", z[3], z[4], z[5], unter="Bei Produkten geht das auch. 25 · 4 ist 100, der Rest ist leicht.")
        w = zl("Nicht bei $-$ und $:$ !     $9 - 5 \\neq 5 - 9$", x=-6, y=-1.9, g=38, farbe=ROT)
        self.sag("Vorsicht: Bei Minus und Geteilt darfst du nicht einfach vertauschen.", w)
        self.teil("Verteilen: das Distributivgesetz")
        G1 = gitter((-6.2, -.9), 10, 4, .46, BLAUFELD); G2 = gitter((-1.6, -.9), 3, 4, .46, OCKERHELL); n = [text("10", 36, X_).move_to(pt(-3.9, 1.35)), text("3", 36, C_).move_to(pt(-.91, 1.35)), text("4", 36, M_).move_to(pt(-6.55, 0))]; r = zl(("$4 · (10 + 3)$", ("4", M_), ("10", X_), ("3", C_)), ("$= 4 · 10 + 4 · 3$", ("4", M_), ("10", X_), ("4", M_, 1), ("3", C_)), ("$= 40 + 12 = 52$", ("40", X_), ("12", C_)), x=.9, y=1.5, d=1, g=42)
        self.sag("Vier Reihen mit dreizehn Kästchen. Die dreizehn zerlegen wir in zehn und drei.", [G1, G2, *n], r[0], unter="4 Reihen mit 13 Kästchen. Die 13 zerlegen wir in 10 und 3.")
        self.sag("Du kannst die blauen und die gelben Kästchen getrennt zählen: vier mal zehn und vier mal drei.", [hebe(G1, 1.04), r[1]], hebe(G2, 1.08), unter="Du kannst die blauen und die gelben Kästchen getrennt zählen: 4 · 10 und 4 · 3.")
        self.sag("Zusammen sind das vierzig plus zwölf ist zweiundfünfzig. Der Faktor vier wird auf beide Teile verteilt.", r[2], unter="Zusammen sind das 40 + 12 = 52. Der Faktor 4 wird auf beide Teile verteilt.")
        self.teil("Zerlegen hilft beim Kopfrechnen")
        z = zl(("$7 · 98$", ("7", M_)), ("$= 7 · (100 - 2)$", ("7", M_)), ("$= 7 · 100 - 7 · 2$", ("7", M_), ("7", M_, 1)), "$= 700 - 14 = 686$", y=1.9, d=1.05, g=46)
        self.sag("Sieben mal achtundneunzig im Kopf? Achtundneunzig ist fast einhundert, es fehlen nur zwei.", z[0], z[1], unter="7 · 98 im Kopf? 98 ist fast 100, es fehlen nur 2.")
        self.sag("Also rechnest du siebenhundert und ziehst sieben mal zwei wieder ab. Das sind sechshundertsechsundachtzig.", z[2], z[3], unter="Also rechnest du 700 und ziehst 7 · 2 wieder ab. Das sind 686.")
        self.teil("Umgekehrt: Ausklammern")
        z = zl(("$8 · 37 + 8 · 63$", ("8", M_), ("8", M_, 1)), ("$= 8 · (37 + 63)$", ("8", M_)), ("$= 8 · 100 = 800$", ("8", M_)), y=1.8, d=1.1, g=48)
        self.sag("Hier steht in beiden Produkten der gleiche Faktor acht.", z[0], hebe(VGroup(z[0][0], z[0][5]), 1.5), unter="Hier steht in beiden Produkten der gleiche Faktor 8.")
        self.sag("Den schreibst du nur einmal vor eine Klammer. In der Klammer entsteht einhundert. Fertig: achthundert.", z[1], z[2], unter="Den schreibst du nur einmal vor eine Klammer. In der Klammer entsteht 100. Fertig: 800.")
        self.heft("Berechne geschickt.", "(1)  $125 · 7 · 8$     (2)  $6 · 103$     (3)  $12 · 45 - 12 · 35$")
        self.sag("Jetzt du: Berechne alle drei Aufgaben geschickt. Halte das Video dafür an.")
        self.denkpause()
        L = gut("$125 · 8 · 7 = 1000 · 7 = 7000$", "$6 · 100 + 6 · 3 = 618$", "$12 · (45 - 35) = 12 · 10 = 120$", y=.6, d=1.1)
        self.sag("Einhundertfünfundzwanzig mal acht ist eintausend, mal sieben sind das siebentausend. Bei der zweiten zerlegst du einhundertdrei in einhundert und drei.", L[0], L[1], unter="125 · 8 ist 1000, mal 7 sind das 7000. Bei der zweiten zerlegst du 103 in 100 und 3.")
        self.sag("Bei der dritten klammerst du zwölf aus. In der Klammer bleibt zehn.", L[2], unter="Bei der dritten klammerst du 12 aus. In der Klammer bleibt 10.")
        k, m = self.kasten("Rechengesetze", "Vertauschen und verbinden: nur bei $+$ oder nur bei $·$", "Ausmultiplizieren: $4 · (10 + 3) = 4 · 10 + 4 · 3$", "Ausklammern: denselben Weg rückwärts")
        self.sag("Merke: In reinen Summen und in reinen Produkten darfst du die Reihenfolge wählen.", k, m[0])
        self.sag("Mit dem Distributivgesetz verteilst du einen Faktor oder klammerst ihn aus.", m[1], m[2], pause=.8)
