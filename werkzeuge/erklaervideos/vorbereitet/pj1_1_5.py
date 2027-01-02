"""PJ1-1.5 Laden und Entladen"""
from physik import *


class PJ1_1_5(Physik):
    nummer, titel = "PJ1-1.5", "Laden und Entladen"
    kurz, code = "Immer langsamer leer", "443XT"

    def inhalt(self):
        groessen(C=LAENGE, R=FELD, U=SPANNUNG, I=STROM, τ=KRAFT, T=KRAFT, t=KRAFT)
        self.teil("Ein Kondensator entlädt sich")
        kx = -5.2; ko = kondensator((kx, 0), oben="+"); rr = Rectangle(width=.5, height=1.4, color=DUNKEL, stroke_width=5, fill_color=WHITE, fill_opacity=1).move_to(pt(-2.4, 0)); lt = [leitung((kx, .13), (kx, 1.7), (-2.4, 1.7), (-2.4, .7)), leitung((kx, -.13), (kx, -1.7), (-2.4, -1.7), (-2.4, -.7))]; na = [ph("$C$", 36).move_to(pt(-4.45, 0)), ph("$R$", 36).move_to(pt(-1.8, 0))]; ip = [pfeil((-4.4, -2), (-3.2, -2), STROM, 6), ph("$I$", 34).move_to(pt(-3.8, -2.4))]
        w = pz("Spannung treibt Strom durch $R$.", "Ladung fließt ab.", "Die Spannung sinkt.", "Der Strom wird kleiner.", "Das Entladen wird langsamer.", x=-.9, y=1.7, d=.88, g=36)
        self.sag("Ein geladener Kondensator wird mit einem Widerstand verbunden.", [ko, rr, *lt, *na])
        self.sag("Seine Spannung treibt einen Strom durch den Widerstand. Elektronen fließen von der negativen zur positiven Platte.", [*ip, w[0]], w[1])
        self.sag("Dadurch sinkt die Spannung. Eine kleinere Spannung treibt aber nur noch einen kleineren Strom.", w[2], w[3])
        self.sag("Deshalb läuft das Entladen immer langsamer ab.", w[4])
        self.teil("Die Entladekurve")
        D = Diagramm((0, 10, 1), (0, 12, 2), ("$t$ in s", "$U$ in V"), (-5.9, -2.2), 5.4, 4.3); f = lambda t: 10 * np.exp(-t / 2); ku = D.kurve(f, 0, 10, SPANNUNG); h = [VGroup(strecke(D.p(0, y), D.p(x, y), GRAU, 3, True), strecke(D.p(x, 0), D.p(x, y), GRAU, 3, True), Dot(D.p(x, y), .1, color=DUNKEL)) for x, y in ((1.386, 5), (2.773, 2.5))]
        w = pz("Start:  $U_0 = 10 V$", "$1,4 s$:  noch die Hälfte", "$2,8 s$:  noch ein Viertel", "Gleiche Zeit, gleicher Faktor:", "exponentielle Abnahme", x=.8, y=1.6, d=.9, g=36)
        self.sag("So sieht die Spannung im Diagramm aus. Sie startet bei zehn Volt und fällt zuerst steil, dann immer flacher.", [D], [Create(ku), FadeIn(w[0])], unter="So sieht die Spannung im Diagramm aus. Sie startet bei 10 V und fällt zuerst steil, dann immer flacher.")
        self.sag("Nach eine Komma vier Sekunden ist noch die Hälfte da. Nach weiteren eine Komma vier Sekunden wieder die Hälfte davon.", [h[0], w[1]], [h[1], w[2]], unter="Nach 1,4 s ist noch die Hälfte da. Nach weiteren 1,4 s wieder die Hälfte davon.")
        self.sag("In gleichen Zeiten nimmt die Spannung immer um denselben Faktor ab. Das ist eine exponentielle Abnahme.", [w[3], w[4]])
        self.teil("Die Zeitkonstante")
        w = pz("$U(t) = U_0 · e^{-\\frac{t}{τ}}$,    $τ = R · C$", "$R = 20 kΩ$,   $C = 100 μF$", "$τ = 20\\,000 \\;<R|'Ω'> · 100 · 10^{-6} F = 2 s$", "nach $τ$:  noch etwa $37 %$", "Halbwertszeit:   $T_H = τ · \\ln 2 = 1,4 s$", x=-5.6, y=1.9, d=1.05, g=40)
        self.sag("Die Formel enthält eine e-Funktion. Das griechische Tau ist die Zeitkonstante, also Widerstand mal Kapazität.", w[0])
        self.sag("Ein Beispiel: Mit zwanzig Kiloohm und einhundert Mikrofarad beträgt sie zwei Sekunden.", w[1], w[2], unter="Ein Beispiel: Mit 20 kΩ und 100 μF beträgt sie 2 s.")
        self.sag("Nach dieser Zeit sind noch etwa siebenunddreißig Prozent der Spannung übrig.", w[3], unter="Nach dieser Zeit sind noch etwa 37 % der Spannung übrig.")
        self.sag("Die Halbwertszeit ist etwas kürzer. Man multipliziert Tau mit dem natürlichen Logarithmus von zwei.", w[4])
        self.sag("Größerer Widerstand oder größere Kapazität: Beides verlängert das Entladen.")
        self.teil("Und beim Laden?")
        D1 = Diagramm((0, 10, 2), (0, 12, 2), ("$t$ in s", "$U$ in V"), (-5.9, -1.6), 4.6, 3.4); D2 = Diagramm((0, 10, 2), (0, .6, .1), ("$t$ in s", "$I$ in mA"), (.9, -1.6), 4.6, 3.4); k1 = D1.kurve(lambda t: 10 - f(t), 0, 10, SPANNUNG); k2 = D2.kurve(lambda t: f(t) / 20, 0, 10, STROM)
        w = [ph("nähert sich $10 V$", 34).move_to(pt(-3.6, -2.75)), ph("Start:  $I_0 = \\dfrac{U_0}{R} = 0,5 mA$", 34).move_to(pt(3.2, -2.85))]
        self.sag("Beim Laden steigt die Spannung am Kondensator, zuerst schnell, dann immer langsamer.", D1, [Create(k1), FadeIn(w[0])])
        self.sag("Der Strom ist am Anfang am größten und geht gegen null. Der leere Kondensator bremst ihn noch nicht.", D2, [Create(k2), FadeIn(w[1])])
        self.heft("Ein Kondensator mit  $C = 200 μF$  ist auf  $12 V$  geladen.", "Er entlädt sich über  $R = 50 kΩ$.", "(1)  Berechnen Sie die Zeitkonstante.", "(2)  Berechnen Sie die Spannung nach $5 s$.", "(3)  $R$ wird verdoppelt. Geben Sie an, was mit $T_H$ geschieht.")
        self.sag("Jetzt Sie: Setzen Sie Ohm und Farad ein. Halten Sie das Video dafür an.")
        self.denkpause()
        L = pz("$τ = 50\\,000 \\;<R|'Ω'> · 200 · 10^{-6} F = 10 s$", "$U = 12 V · e^{-0,5} = 7,3 V$", x=-5.6, y=-1.75, d=.68, g=36) + pgut("$T_H$ verdoppelt sich", y=-3.1, g=36)
        self.sag("Die Zeitkonstante beträgt zehn Sekunden.", L[0], unter="Die Zeitkonstante beträgt 10 s.")
        self.sag("Im Exponenten steht dann minus null Komma fünf. Es sind noch sieben Komma drei Volt.", L[1], unter="Im Exponenten steht dann minus 0,5. Es sind noch 7,3 V.")
        self.sag("Doppelter Widerstand, halber Strom: Die Halbwertszeit verdoppelt sich.", L[2])
        k, m = self.kasten("Laden und Entladen", "$U(t) = U_0 · e^{-\\frac{t}{τ}}$   mit   $τ = R · C$", "nach $τ$ noch $37 %$,   Halbwertszeit  $T_H = τ · \\ln 2$", "Der Strom ist immer am Anfang am größten.")
        self.sag("Merke: Ein Kondensator entlädt sich exponentiell. Das Tempo bestimmt die Zeitkonstante R mal C.", k, m[0], unter="Merke: Ein Kondensator entlädt sich exponentiell. Das Tempo bestimmt die Zeitkonstante R · C.")
        self.sag("Nach einer Zeitkonstante sind noch siebenunddreißig Prozent da.", m[1], unter="Nach einer Zeitkonstante sind noch 37 % da.")
        self.sag("Der Strom ist beim Laden und beim Entladen am Anfang am größten.", m[2], pause=.8)
