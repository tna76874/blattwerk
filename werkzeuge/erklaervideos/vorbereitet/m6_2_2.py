"""M6-2.2 Erweitern und Kürzen"""
from bausteine import *


class M6_2_2(Video):
    nummer, titel = "M6-2.2", "Erweitern und Kürzen"
    kurz, code = "Andere Zahlen, gleicher Wert", "TN4PX"

    def inhalt(self):
        self.teil("Gleich viel, nur feiner geteilt")
        A = balken(3, 2, (-6, 1.6), 6, .9); B = balken(6, 4, (-6, .2), 6, .9); C = balken(12, 8, (-6, -1.2), 6, .9); b = [satz(t, .8, y, g=46) for t, y in (("$\\dfrac{2}{3}$", 1.6), ("$= \\dfrac{4}{6}$", .1), ("$= \\dfrac{8}{12}$", -1.4))]; l = DashedLine(pt(-2, 2.3), pt(-2, -1.9), color=ROT, stroke_width=5)
        self.sag("Zwei Drittel von diesem Streifen sind gefärbt.", A, b[0])
        self.sag("Teile jedes Stück noch einmal in der Mitte. Jetzt sind es vier von sechs Teilen.", B, b[1], unter="Teile jedes Stück noch einmal in der Mitte. Jetzt sind es 4 von 6 Teilen.")
        self.sag("Und noch einmal: acht von zwölf. Gefärbt ist immer gleich viel. Der Wert ändert sich nicht.", C, b[2], Create(l), unter="Und noch einmal: 8 von 12. Gefärbt ist immer gleich viel. Der Wert ändert sich nicht.")
        self.teil("Erweitern und Kürzen")
        z = [satz("$\\dfrac{2}{3} = \\dfrac{2 · 4}{3 · 4} = \\dfrac{8}{12}$", -5.6, 1.4, g=50), satz("$\\dfrac{18}{24} = \\dfrac{18 : 6}{24 : 6} = \\dfrac{3}{4}$", -5.6, -1, g=50)]; farbig(z[0], M_, 6, 10); farbig(z[1], M_, 9, 14); n = zl(("erweitern mit 4", ("4", M_)), x=1.6, y=1.4, g=38) + zl(("kürzen mit 6", ("6", M_)), x=1.6, y=-1, g=38)
        self.sag("Erweitern heißt: Zähler und Nenner mit derselben Zahl multiplizieren.", z[0], n[0])
        self.sag("Kürzen ist die Umkehrung. Du dividierst beide durch dieselbe Zahl.", z[1], n[1])
        w = zl("Nie nur oben oder nur unten, und nie mit $+$ oder $-$.", y=-2.5, g=34, farbe=ROT)
        self.sag("Immer beide zugleich. Und niemals plus oder minus rechnen, das ändert den Wert.", w)
        self.teil("Vollständig kürzen mit dem ggT")
        z = zl("Teiler von 36:   1, 2, 3, 4, 6, 9, 12, 18, 36", "Teiler von 48:   1, 2, 3, 4, 6, 8, 12, 16, 24, 48", "größter gemeinsamer Teiler:  12", y=2, d=.9, g=38); [male(q, ("12", M_)) for q in z]; e = [satz("$\\dfrac{36}{48} = \\dfrac{36 : 12}{48 : 12} = \\dfrac{3}{4}$", -5.6, -1.3, g=46)]
        self.sag("Sechsunddreißig Achtundvierzigstel soll in einem Schritt gekürzt werden. Suche alle Teiler beider Zahlen.", z[0], z[1], unter="36 Achtundvierzigstel soll in einem Schritt gekürzt werden. Suche alle Teiler beider Zahlen.")
        self.sag("Die größte Zahl in beiden Listen ist zwölf. Das ist der größte gemeinsame Teiler.", z[2], unter="Die größte Zahl in beiden Listen ist 12. Das ist der größte gemeinsame Teiler.")
        self.sag("Damit gekürzt, ist der Bruch sofort fertig: drei Viertel.", e[0])
        self.teil("Der gleiche Nenner")
        z = zl("Vielfache von 6:   6, 12, 18, 24", "Vielfache von 8:   8, 16, 24", y=2, d=.9, g=38); e = [satz("$\\dfrac{5}{6} = \\dfrac{20}{24}$", -5.6, -.5, g=48), satz("$\\dfrac{3}{8} = \\dfrac{9}{24}$", -1.6, -.5, g=48)]; [male(q, ("24", C_)) for q in z + e]; r = zl(("kleinster gemeinsamer Nenner:  24", ("24", C_)), y=-2, g=36)
        self.sag("Fünf Sechstel und drei Achtel sollen den gleichen Nenner bekommen. Suche in beiden Reihen.", z[0], z[1])
        self.sag("Die erste gemeinsame Zahl ist vierundzwanzig. Das ist der kleinste gemeinsame Nenner.", hebe(VGroup(*z[1][-2:]), 1.2), r, unter="Die erste gemeinsame Zahl ist 24. Das ist der kleinste gemeinsame Nenner.")
        self.sag("Jetzt erweiterst du den ersten Bruch mit vier und den zweiten mit drei.", e[0], e[1], unter="Jetzt erweiterst du den ersten Bruch mit 4 und den zweiten mit 3.")
        self.heft("(1)  Kürze $\\frac{45}{60}$ vollständig.", "(2)  Bestimme die fehlende Zahl:  $\\frac{4}{7} = \\frac{?}{35}$")
        self.sag("Jetzt du: Kürze den ersten Bruch vollständig und bestimme die fehlende Zahl. Halte das Video dafür an.")
        self.denkpause()
        L = gut("$\\dfrac{45}{60} = \\dfrac{3}{4}$", "$\\dfrac{4}{7} = \\dfrac{20}{35}$", y=.2, d=1.5, g=44)
        self.sag("Du kürzt mit fünfzehn und bekommst drei Viertel.", L[0], unter="Du kürzt mit 15 und bekommst drei Viertel.")
        self.sag("Aus sieben wird fünfunddreißig, also mit fünf erweitert. Oben steht dann vier mal fünf, das ist zwanzig.", L[1], unter="Aus 7 wird 35, also mit 5 erweitert. Oben steht dann 4 · 5, das ist 20.")
        k, m = self.kasten("Erweitern und Kürzen", "Erweitern: oben und unten mal dieselbe Zahl", "Kürzen: oben und unten durch dieselbe Zahl", "Der Wert bleibt gleich")
        self.sag("Merke: Beim Erweitern multiplizierst du oben und unten mit derselben Zahl, beim Kürzen dividierst du.", k, m[0], m[1])
        self.sag("Der Wert des Bruchs bleibt dabei gleich.", m[2], pause=.8)
