"""PJ1-1.6 Abi-Training: Kondensator und Elektrofilter"""
from physik import *


class PJ1_1_6(Physik):
    nummer, titel = "PJ1-1.6", "Abi-Training: Kondensator und Elektrofilter"
    kurz, code = "Kurven gerade machen", "D9TNN"

    def inhalt(self):
        groessen(C=LAENGE, R=FELD, U=SPANNUNG, τ=KRAFT, t=KRAFT, E=FELD, F=Y_, q=STROM, d=LAENGE, k=STROM)
        self.teil("Ist das wirklich exponentiell?")
        r = [["$t$ in s", "$0$", "$15$", "$30$", "$45$", "$60$"], ["$U$ in V", "$9,00$", "$5,46$", "$3,31$", "$2,01$", "$1,22$"]]
        G, Z = tabelle(r, (0, 1.3), (2.2, 1.5, 1.5, 1.5, 1.5, 1.5), .8, 34, kopf=False); Z = [[ph(a, 34, SPANNUNG if i and j else KRAFT if j else DUNKEL).move_to(p) for j, (a, p) in enumerate(zip(x, y))] for i, (x, y) in enumerate(zip(r, Z))]
        w = pz("$\\dfrac{5,46}{9,00} = 0,61$    $\\dfrac{3,31}{5,46} = 0,61$    $\\dfrac{2,01}{3,31} = 0,61$    $\\dfrac{1,22}{2,01} = 0,61$", "gleicher Zeitschritt, gleicher Faktor:  exponentiell", x=-5.6, y=-.7, d=1.3, g=36)
        self.sag("Im Labor wird ein Kondensator über zwanzig Kiloohm entladen. Alle fünfzehn Sekunden wird die Spannung gemessen.", [G, *Z[0], *Z[1]], unter="Im Labor wird ein Kondensator über 20 kΩ entladen. Alle 15 s wird die Spannung gemessen.")
        self.sag("Teilen Sie jeden Wert durch den vorherigen. Gerundet kommt immer dasselbe heraus.", w[0])
        self.sag("Gleicher Zeitschritt, gleicher Faktor: Das spricht für eine exponentielle Abnahme.", w[1])
        self.teil("Die Kurve wird zur Geraden")
        D = Diagramm((0, 75, 15), (0, 2.5, .5), ("$t$ in s", "$\\ln(U / 'V')$"), (-5.7, -2.2), 5, 4.2); kz = D.kreuze((0, 15, 30, 45, 60), (2.2, 1.7, 1.2, .7, .2)); ge = D.gerade(-1 / 30, 2.2, STROM, 0, 64)
        w = pz("$\\ln U = \\ln U_0 - \\dfrac{1}{τ} · t$", "Logarithmus über $t$:  eine Gerade", "Steigung:   $k = -\\dfrac{1}{τ}$", "$k = \\dfrac{-2,0}{<t|60 \\,'s'>} = <k|-0,033 \\;'1/s'>$", x=.5, y=1.9, d=1.2, g=36)
        self.sag("Noch überzeugender ist eine Gerade. Dazu berechnen Sie den natürlichen Logarithmus der Spannung.", w[0])
        self.sag("Tragen Sie ihn über der Zeit auf. Die Messpunkte liegen auf einer fallenden Geraden.", [D, w[1]], [kz], [Create(ge)])
        self.sag("Ihre Steigung ist minus eins durch Tau.", w[2])
        self.sag("Lesen Sie ab: In sechzig Sekunden fällt die Gerade um zwei Komma null. Die Steigung ist minus null Komma null drei drei pro Sekunde.", w[3], unter="Lesen Sie ab: In 60 s fällt die Gerade um 2,0. Die Steigung ist minus 0,033 pro Sekunde.")
        self.teil("Die Kapazität bestimmen")
        w = pz("$τ = -\\dfrac{1}{k} = 30 s$", "$C = \\dfrac{τ}{R} = \\dfrac{30 s}{20\\,000 \\;<R|'Ω'>} = 1,5 mF$", "Aufdruck:  $1,3 mF$,  Toleranz $20 %$", "erlaubt bis  $1,3 mF · 1,2 = 1,56 mF$   ✓", x=-5.6, y=1.8, d=1.4, g=40)
        self.sag("Aus der Steigung folgt die Zeitkonstante, hier dreißig Sekunden.", w[0], unter="Aus der Steigung folgt die Zeitkonstante, hier 30 s.")
        self.sag("Geteilt durch den Widerstand ergibt das ein Komma fünf Millifarad.", w[1], unter="Geteilt durch den Widerstand ergibt das 1,5 mF.")
        self.sag("Auf dem Bauteil stehen ein Komma drei Millifarad mit zwanzig Prozent Toleranz. Erlaubt sind also bis zu ein Komma fünf sechs Millifarad.", w[2], w[3], unter="Auf dem Bauteil stehen 1,3 mF mit 20 % Toleranz. Erlaubt sind also bis zu 1,56 mF.")
        self.sag("Der gemessene Wert liegt innerhalb der Toleranz. So ein Vergleich gehört immer zur Auswertung.")
        self.teil("Der Elektrofilter")
        pl = [VGroup(Rectangle(width=.3, height=4, color=DUNKEL, stroke_width=4, fill_color=GELB, fill_opacity=1).move_to(pt(x, 0)), *[text("$+$", 28, DUNKEL, True).move_to(pt(x, y)) for y in (-1.4, 0, 1.4)]) for x in (-6, -2)]; dr = VGroup(Line(pt(-4, -2), pt(-4, 2), color=DUNKEL, stroke_width=5), text("$-$", 40, DUNKEL, True).move_to(pt(-4.35, 1.7))); st = ladung((-3.5, -1.2), "−", .2); fp = vektor((-3.28, -1.2), (.9, 0), "F", Y_, UP, grund=GRUND); ba = DashedVMobject(VMobject(color=DUNKEL, stroke_width=5).set_points_smoothly([pt(-3.5 + 1.3 * s ** 1.5, -1.2 + 2.5 * s) for s in np.linspace(.1, 1, 30)]), num_dashes=14)
        w = pz("$U = 50 kV$,   $d = 20 cm$", "$E = \\dfrac{U}{d} = 250 kV/m$", "Staubteilchen:   $q = 4 fC$", "$F = q · E = 1 nN$", "viel größer als die Gewichtskraft", x=-1.1, y=1.8, d=1, g=36)
        self.sag("Im Abitur kommt oft eine Anwendung. Ein Elektrofilter holt Staub aus dem Abgas.", [*pl, dr])
        self.sag("Der Draht in der Mitte ist stark negativ. Staubteilchen nehmen dort Elektronen auf und wandern zu den positiven Platten. Das Gas strömt dabei nach oben.", [st, fp], Create(ba))
        self.sag("Vereinfacht gilt das Feld als homogen. Fünfzig Kilovolt auf zwanzig Zentimeter ergeben zweihundertfünfzig Kilovolt pro Meter.", w[0], w[1], unter="Vereinfacht gilt das Feld als homogen. 50 kV auf 20 cm ergeben 250 kV/m.")
        self.sag("Auf vier Femtocoulomb wirkt dann eine Kraft von ein Nanonewton. Für ein winziges Staubkorn ist das viel mehr als sein Gewicht.", [w[2], w[3]], w[4], unter="Auf 4 fC wirkt dann eine Kraft von 1 nN. Für ein winziges Staubkorn ist das viel mehr als sein Gewicht.")
        self.sag("Am dünnen Draht ist das Feld in Wirklichkeit viel stärker. Nennen Sie solche Grenzen des Modells.")
        self.heft("Entladung über  $R = 10 kΩ$.  Die Gerade im Diagramm", "$\\ln U$ über $t$  hat die Steigung  $k = -0,02 \\;'1/s'$.", "(1)  Bestimmen Sie Zeitkonstante und Kapazität.", "(2)  Die Werte $8 V$, $6 V$, $4 V$, $2 V$ folgen im gleichen Abstand.", "Prüfen Sie, ob das eine exponentielle Abnahme ist.")
        self.sag("Jetzt Sie: Begründen Sie die zweite Antwort mit einer Rechnung. Halten Sie das Video dafür an.")
        self.denkpause()
        L = pz("$τ = -\\dfrac{1}{k} = 50 s$,    $C = \\dfrac{50 s}{10\\,000 \\;<R|'Ω'>} = 5 mF$", "$\\dfrac{6}{8} = 0,75$,    $\\dfrac{4}{6} = 0,67$,    $\\dfrac{2}{4} = 0,5$:   nicht exponentiell, sondern linear", x=-5.6, y=-1.85, d=1.05, g=34)
        self.sag("Die Zeitkonstante beträgt fünfzig Sekunden, die Kapazität fünf Millifarad.", L[0], unter="Die Zeitkonstante beträgt 50 s, die Kapazität 5 mF.")
        self.sag("Die Quotienten sind verschieden. Die Spannung nimmt hier linear ab, immer um zwei Volt.", L[1], unter="Die Quotienten sind verschieden. Die Spannung nimmt hier linear ab, immer um 2 V.")
        k, m = self.kasten("Messreihen prüfen", "exponentiell:  Quotienten bei gleichem Zeitschritt gleich", "$\\ln U$ über $t$:  Gerade mit Steigung  $-\\dfrac{1}{R · C}$", "Ergebnis mit Aufdruck und Toleranz vergleichen")
        self.sag("Merke: Prüfen Sie mit Quotienten, ob eine Abnahme exponentiell ist.", k, m[0])
        self.sag("Mit dem Logarithmus wird daraus eine Gerade. Die Steigung liefert die Zeitkonstante.", m[1])
        self.sag("Vergleichen Sie Ihr Ergebnis am Ende mit den Angaben.", m[2], pause=.8)
