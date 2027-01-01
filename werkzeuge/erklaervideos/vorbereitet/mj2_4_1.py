"""MJ2-4.1 Abi-Training: ohne Hilfsmittel"""
from bausteine import *


class MJ2_4_1(Video):
    nummer, titel = "MJ2-4.1", "Abi-Training: ohne Hilfsmittel"
    kurz, code = "Kurze Aufgaben sicher lösen", "3H4H3"

    def inhalt(self):
        self.teil("Ableiten und integrieren")
        z = fz("$f(x) = 3x · e^{2x}$", "$f'(x) = 3 · e^{2x} + 3x · 2e^{2x} = (3 + 6x) · e^{2x}$", "$\\int^{2}_{0} (3x^{2} + 2x)\\,dx = [\\,x^{3} + x^{2}\\,]^{2}_{0} = 12$", y=1.6, d=1.2, g=40)
        self.sag("Ein Produkt mit e-Funktion: Sie brauchen Produktregel und Kettenregel.", z[0], z[1])
        self.sag("Klammern Sie die e-Potenz am Ende aus.")
        self.sag("Beim Integral bilden Sie zuerst die Stammfunktion. Eingesetzt ergibt das acht plus vier, also zwölf.", z[2], unter="Beim Integral bilden Sie zuerst die Stammfunktion. Eingesetzt ergibt das 8 plus 4, also 12.")
        self.teil("Gleichungen mit Produkten")
        z = zl("$(x^{2} - 9) · (e^{x} - 2) = 0$", "$x^{2} = 9$:   $x = 3$  oder  $x = -3$", "$e^{x} = 2$:   $x = \\ln(2)$", "Ein Produkt ist 0, wenn ein Faktor 0 ist.", y=1.7, d=1, g=42)
        self.sag("Diese Gleichung sieht schwer aus, ist aber ein Produkt.", z[0], z[3])
        self.sag("Also setzen Sie jede Klammer einzeln gleich null.", z[1], z[2], unter="Also setzen Sie jede Klammer einzeln gleich 0.")
        self.sag("Es gibt drei Lösungen. Multiplizieren Sie so etwas nie aus.")
        self.teil("Vom Graphen zur Stammfunktion")
        N = Netz((-3, 5), (-3, 4), .6, .58, ort=(-4, -.1)); g = lambda x: .5 * (x + 1) * (x - 3); K1 = N.kurve(g, -2.46, 4.46, Y_); pu = [N.punkt(-1, 0, GRUEN), N.punkt(3, 0, GRUEN), N.punkt(1, -2, M_)]; F = flaeche(N, g, -1, 3, ROTHELL); r = zl("Graph von $f$,   $F' = f$", "$x = -1$:  $f$ wechselt von $+$ nach $-$", "also hat $F$ einen Hochpunkt", "$F(3) < F(0)$:  Fläche unter der Achse", "$x = 1$:  Wendestelle von $F$", x=-1, y=1.9, d=.95, g=35)
        self.sag("Sie sehen den Graphen von f. Was wissen Sie über eine Stammfunktion F?", [N, K1], r[0])
        self.sag("F ist die Ableitung von F. Bei minus eins wechselt f von plus nach minus, dort hat F einen Hochpunkt.", pu[0], r[1], r[2], unter="f ist die Ableitung von F. Bei −1 wechselt f von plus nach minus, dort hat F einen Hochpunkt.")
        self.sag("Zwischen minus eins und drei ist f negativ. F nimmt dort ab.", [F, pu[1]], r[3], unter="Zwischen −1 und 3 ist f negativ. F nimmt dort ab.")
        self.sag("Am Tiefpunkt von f hat F eine Wendestelle.", pu[2], r[4])
        self.teil("Gerade und Ebene")
        q = reihe(-6, 1.7, "$g$:", vek("x"), "$=\\; t ·$", spalte("2", "2", "1", farbe=GRUEN), g=38); z = koord("$2x_{1} + 2x_{2} + x_{3} = 18$", x=-.5, y=1.7, g=40) + zl("$4t + 4t + t = 18$,   $t = 2$,   $S(4|4|2)$", "$g$ steht senkrecht auf der Ebene:", "Abstand vom Ursprung  $2 · 3 = 6$", "Spiegelpunkt  $(8|8|4)$", x=-6, y=.4, d=.85, g=38)
        self.sag("Eine Gerade durch den Ursprung und eine Ebene. Einsetzen liefert den Schnittpunkt.", q, z[0], z[1])
        self.sag("Sehen Sie es? Die Richtung ist genau der Normalenvektor. S ist also der Lotfußpunkt.", z[2])
        self.sag("Damit haben Sie den Abstand sechs und den Spiegelpunkt des Ursprungs geschenkt bekommen.", z[3], z[4], unter="Damit haben Sie den Abstand 6 und den Spiegelpunkt des Ursprungs geschenkt bekommen.")
        self.heft("(1)  Leiten Sie  $f(x) = x^{2} · e^{x}$  ab.", "(2)  Lösen Sie  $x^{3} - 4x = 0$.", "(3)  Gewinnchance $\\frac{1}{3}$, drei Spiele: Wie wahrscheinlich", "ist genau ein Gewinn?")
        self.sag("Jetzt Sie, und zwar ohne Taschenrechner. Halten Sie das Video dafür an.")
        self.denkpause()
        L = gut("$f'(x) = (x^{2} + 2x) · e^{x}$", "$x · (x^{2} - 4) = 0$:   $0$,  $2$  und  $-2$", "$3 · \\frac{1}{3} · \\frac{2}{3} · \\frac{2}{3} = \\frac{4}{9}$", y=-.6, d=.95)
        self.sag("Produktregel und ausklammern.", L[0])
        self.sag("X ausklammern ergibt drei Lösungen. Genau ein Gewinn hat die Wahrscheinlichkeit vier Neuntel.", L[1], L[2], unter="x ausklammern ergibt drei Lösungen. Genau ein Gewinn hat die Wahrscheinlichkeit vier Neuntel.")
        k, m = self.kasten("Ohne Hilfsmittel", "erst hinschauen: Produkt? Symmetrie?", "ausklammern statt ausmultiplizieren", "Ergebnis kurz prüfen")
        self.sag("Merke: Schauen Sie erst genau hin. Oft ist die Aufgabe kürzer, als sie aussieht.", k, m[0], m[1])
        self.sag("Eine kurze Probe kostet wenig Zeit.", m[2], pause=.8)
