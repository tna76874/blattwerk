"""P9-1.3 Leistung"""
from physik import *


class P9_1_3(Physik):
    nummer, titel = "P9-1.3", "Leistung"
    kurz, code = "Wie schnell wird Energie übertragen?", "D3RHP"

    def inhalt(self):
        def wagen(x, y, b=1.5, farbe=BLAUHELL): return VGroup(Rectangle(width=b, height=.55, color=DUNKEL, stroke_width=4, fill_color=farbe, fill_opacity=1).move_to(pt(x, y + .45)), *[Circle(.17, color=DUNKEL, stroke_width=4, fill_color=WHITE, fill_opacity=1).move_to(pt(x + d * b * .3, y + .17)) for d in (-1, 1)])
        def mensch(x, y, h=1.3, farbe=DUNKEL, dreh=0): e = h / 1.3; return VGroup(Circle(.17 * e, color=farbe, stroke_width=5, fill_color=WHITE, fill_opacity=1).move_to(pt(x, y + 1.13 * e)), *[Line(pt(x + a * e, y + b * e), pt(x + c * e, y + d * e), color=farbe, stroke_width=6) for a, b, c, d in ((0, .96, 0, .42), (0, .8, -.24, .5), (0, .8, .24, .5), (0, .42, -.18, 0), (0, .42, .18, 0))]).rotate(dreh * DEGREES, about_point=pt(x, y))
        def boden(x0, x1, y): return Line(pt(x0, y), pt(x1, y), color=GRAU, stroke_width=5)
        def ball(x, y, r=.17, farbe=BLAU): return Circle(r, color=DUNKEL, stroke_width=3, fill_color=farbe, fill_opacity=1).move_to(pt(x, y))

        groessen(E=KRAFT, P=GRUEN, t=BLAU, m=ROT, h=LAENGE, g=GRAU)
        self.teil("Gleiche Energie, andere Zeit")
        r = [["", "Energie", "Zeit", "in jeder Sekunde"], ["Kran A", "$6000 J$", "$10 s$", "$600 J$"], ["Kran B", "$6000 J$", "$30 s$", "$200 J$"]]; G, Z = tabelle([["x"] * 4 for _ in r], (0, .9), (2.3, 2.6, 2.1, 4.8), .9, 38); Z = [[ph(a or "Kran", 36, fett=i == 0).move_to(p) for a, p in zip(a_, b_)] for i, (a_, b_) in enumerate(zip(r, Z))]; w = pz("Kran A hat die größere Leistung.", x=-5.6, y=-1.4, g=42, fett=True)
        self.sag("Zwei Kräne heben die gleiche Last gleich hoch. Beide übertragen sechstausend Joule.", [G, *Z[0]], [Z[1][0], Z[1][1], Z[2][0], Z[2][1]], unter="Zwei Kräne heben die gleiche Last gleich hoch. Beide übertragen 6000 Joule.")
        self.sag("Kran A braucht zehn Sekunden, Kran B dreißig.", [Z[1][2], Z[2][2]], unter="Kran A braucht 10 Sekunden, Kran B 30.")
        self.sag("Kran A überträgt also in jeder Sekunde sechshundert Joule, Kran B nur zweihundert. Kran A hat die größere Leistung.", [Z[1][3], Z[2][3]], w[0], unter="Kran A überträgt also in jeder Sekunde 600 Joule, Kran B nur 200. Kran A hat die größere Leistung.")
        self.teil("Die Formel")
        f = pz(r"$P = \dfrac{ΔE}{Δt}$", x=-5.6, y=1.3, g=54); e = pz("$P$:  Leistung in Watt (W)", "$ΔE$:  übertragene Energie", "$Δt$:  Zeitspanne", x=-.6, y=2, d=.8, g=38); w = pz("$1 W$ heißt:  $1 J$ in jeder Sekunde", "Kran A:  $6000 : 10 = 600$,  also $600 W$", "$1 kW = 1000 W$,   $1 MW = 1000 kW$", x=-5.6, y=-.6, d=1, g=42, bis=6)
        self.sag("Leistung ist Energie durch Zeit. Die Einheit heißt Watt.", [f[0], e[0], e[1], e[2]])
        self.sag("Ein Watt bedeutet: In jeder Sekunde wird ein Joule übertragen.", w[0], unter="1 Watt bedeutet: In jeder Sekunde wird 1 Joule übertragen.")
        self.sag("Kran A leistet sechshundert Watt.", w[1], unter="Kran A leistet 600 Watt.")
        self.sag("Große Leistungen gibt man in Kilowatt oder Megawatt an.", w[2])
        self.teil("Die Kilowattstunde")
        A = pz("$ΔE = P · Δt$", "Ein Backofen mit $2,5 kW$ läuft $2 h$.", "$ΔE = 2,5 · 2 = 5$,  also $5 kWh$", x=-5.6, y=1.9, d=.95, g=42); B = pz("$1 kWh = 1000 W · 3600 s$,  also $3,6$ Millionen J", "kWh:  Energie,   kW:  Leistung", x=-5.6, y=-1.2, d=1, g=42, bis=5)
        self.sag("Stellst du um, ist die Energie Leistung mal Zeit.", A[0])
        self.sag("Rechnest du in Kilowatt und Stunden, bekommst du Kilowattstunden. So steht es auf der Stromrechnung.", A[1], A[2])
        self.sag("Eine Kilowattstunde sind drei Komma sechs Millionen Joule.", B[0], unter="Eine Kilowattstunde sind 3,6 Millionen Joule.")
        self.sag("Verwechsle sie nicht: Kilowattstunde ist eine Energie, Kilowatt eine Leistung.", B[1])
        self.teil("Wer leistet mehr?")
        r = [["", "Mika", "Jule"], ["Masse", "$70 kg$", "$50 kg$"], ["Höhe", "$3 m$", "$3 m$"], ["Zeit", "$5 s$", "$3 s$"], ["Energie", "$2100 J$", "$1500 J$"], ["Leistung", "$420 W$", "$500 W$"]]; G, Z = tabelle([["x"] * 3 for _ in r], (-2.6, 0), (2.4, 2.4, 2.4), .78, 36); Z = [[ph(a or "Treppe", 36, fett=i == 0).move_to(p) for a, p in zip(a_, b_)] for i, (a_, b_) in enumerate(zip(r, Z))]; w = pz("$E = m · g · h$", "$70 · 10 · 3 = 2100$", "$50 · 10 · 3 = 1500$", "$2100 : 5 = 420$", "$1500 : 3 = 500$", x=1.9, y=1.6, d=.8, g=38)
        self.sag("Mika und Jule rennen eine Treppe hoch. Wer leistet mehr?", [G, *Z[0]], [*Z[1], *Z[2], *Z[3]])
        self.sag("Zuerst die Lageenergie: Mika zweitausendeinhundert Joule, Jule eintausendfünfhundert Joule.", [w[0], w[1], w[2]], Z[4], unter="Zuerst die Lageenergie: Mika 2100 Joule, Jule 1500 Joule.")
        self.sag("Geteilt durch die Zeit: Mika vierhundertzwanzig Watt, Jule fünfhundert Watt. Jule leistet mehr, weil sie schneller ist.", [w[3], w[4]], Z[5], unter="Geteilt durch die Zeit: Mika 420 Watt, Jule 500 Watt. Jule leistet mehr, weil sie schneller ist.")
        self.heft("Im Haushalt", "(1)  Ein Mixer überträgt in $20 s$ die Energie $9000 J$.", "Berechne seine Leistung.", "(2)  Berechne, wie viel Energie ein Fernseher mit $100 W$", "in $5 h$ überträgt.  Gib sie in kWh an.")
        self.sag("Jetzt du: Halte das Video an und rechne in deinem Heft.")
        self.denkpause()
        L = pz("$P = 9000 : 20 = 450$,  also $450 W$", x=-5.6, y=-1.6, g=38) + pz("$0,1 · 5 = 0,5$,  also $0,5 kWh$", x=-5.6, y=-2.5, g=38)
        self.sag("Neuntausend durch zwanzig ist vierhundertfünfzig. Der Mixer hat vierhundertfünfzig Watt.", L[0], unter="9000 durch 20 ist 450. Der Mixer hat 450 Watt.")
        self.sag("Einhundert Watt sind null Komma eins Kilowatt. Mal fünf Stunden sind das null Komma fünf Kilowattstunden.", L[1], unter="100 Watt sind 0,1 Kilowatt. Mal 5 Stunden sind das 0,5 Kilowattstunden.")
        k, m = self.kasten("Leistung", r"$P = ΔE : Δt$,  Energie durch Zeit", "$1 W$ heißt $1 J$ in jeder Sekunde", "$ΔE = P · Δt$,  oft in kWh")
        self.sag("Merke: Leistung ist Energie durch Zeit.", k, m[0], m[1])
        self.sag("Umgekehrt ist Energie Leistung mal Zeit.", m[2], pause=.8)
