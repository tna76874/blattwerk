"""P9-3.1 Elektrische Leistung und Energie"""
from physik import *


class P9_3_1(Physik):
    nummer, titel = "P9-3.1", "Elektrische Leistung und Energie"
    kurz, code = "Spannung mal Stromstärke", "K3RC3"

    def inhalt(self):
        def maske(x, y, b=.6, h=.5): return Rectangle(width=b, height=h, stroke_width=0, fill_color=GRUND, fill_opacity=1).move_to(pt(x, y))
        def quelle(x, y, plus=True, hoch=False):
            """Batterie, langer Strich ist Plus. plus: Plus links"""
            d = -1 if plus else 1; G = VGroup(maske(x, y, .3, .9), Line(pt(x + .15 * d, y - .42), pt(x + .15 * d, y + .42), color=DUNKEL, stroke_width=5), Line(pt(x - .15 * d, y - .22), pt(x - .15 * d, y + .22), color=DUNKEL, stroke_width=11)); G.add(text("$+$", 34, DUNKEL, True).move_to(pt(x + .5 * d, y + .35)), text("$-$", 34, DUNKEL, True).move_to(pt(x - .5 * d, y + .35))); return G
        def lampe(x, y, an=False, r=.34, name=None, wo=UP):
            P = pt(x, y); q = r * .707; G = VGroup(Circle(r, color=DUNKEL, stroke_width=5, fill_color=GELB if an else WHITE, fill_opacity=1).move_to(P), *[Line(P + pt(-q, -q * s), P + pt(q, q * s), color=DUNKEL, stroke_width=4) for s in (1, -1)])
            if name: G.add(ph(name, 32).next_to(G[0], wo, buff=.14))
            return G
        def schalter(x, y, zu=False): return VGroup(maske(x, y, .8, .3), Line(pt(x - .4, y), pt(x + .4, y) if zu else pt(x + .3, y + .42), color=DUNKEL, stroke_width=5), *[Dot(pt(x + d, y), .07, color=DUNKEL) for d in (-.4, .4)])
        def widerstand(x, y, hoch=False, name=None, wo=UP):
            G = VGroup(Rectangle(width=.38 if hoch else 1, height=1 if hoch else .38, color=DUNKEL, stroke_width=5, fill_color=WHITE, fill_opacity=1).move_to(pt(x, y)))
            if name: G.add(ph(name, 32).next_to(G[0], wo, buff=.14))
            return G
        def geraet(x, y, t, farbe=DUNKEL, r=.36): return VGroup(Circle(r, color=farbe, stroke_width=5, fill_color=WHITE, fill_opacity=1).move_to(pt(x, y)), text(t, 36, farbe, True).move_to(pt(x, y)))
        def led(x, y): return VGroup(Polygon(pt(x - .25, y + .28), pt(x - .25, y - .28), pt(x + .22, y), color=DUNKEL, stroke_width=5, fill_color=WHITE, fill_opacity=1), Line(pt(x + .24, y + .28), pt(x + .24, y - .28), color=DUNKEL, stroke_width=6), *[pfeil((x + d, y + .38), (x + d + .28, y + .72), DUNKEL, 4, .15) for d in (-.1, .18)])
        def knoten(*P): return VGroup(*[Dot(pt(*p), .09, color=DUNKEL) for p in P])
        def rahmen_(x0, y0, x1, y1): return leitung((x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0), (x0 + .01, y0), w=5)

        groessen(U=SPANNUNG, I=STROM, P=GRUEN, E=KRAFT, t=BLAU)
        self.teil("Die Formel")
        ra = rahmen_(-6, -1.3, -2.2, 1.3); bt = [quelle(-4.1, 1.3), lampe(-4.1, -1.3, True), geraet(-2.2, 0, "A", STROM)]; zz = [ph("$U = 12 V$", 34).move_to(pt(-4.1, .6)), ph("$I = 3 A$", 34).move_to(pt(-3.5, -.15))]; f = pz("$P = U · I$", x=-.6, y=1.5, g=54); w = pz("$P = 12 V · 3 A = 36 W$", "$1 W = 1 V · 1 A$", x=-.6, y=.1, d=1.1, g=42)
        self.sag("Eine Lampe hängt an zwölf Volt. Durch sie fließen drei Ampere. Wie groß ist ihre Leistung?", [ra, *bt, *zz], unter="Eine Lampe hängt an 12 Volt. Durch sie fließen 3 Ampere. Wie groß ist ihre Leistung?")
        self.sag("Elektrische Leistung ist Spannung mal Stromstärke.", f[0])
        self.sag("Zwölf mal drei ist sechsunddreißig. Die Lampe hat sechsunddreißig Watt.", w[0], unter="12 mal 3 ist 36. Die Lampe hat 36 Watt.")
        self.sag("Denn ein Watt ist ein Volt mal ein Ampere.", w[1], unter="Denn 1 Watt ist 1 Volt mal 1 Ampere.")
        self.teil("Das Typenschild lesen")
        ts = VGroup(RoundedRectangle(width=4.8, height=3, corner_radius=.15, color=DUNKEL, stroke_width=5, fill_color=WHITE, fill_opacity=1).move_to(pt(-4, .3)), ph("Toaster T 4", 38, fett=True).move_to(pt(-4, 1.3)), ph("$230 V$", 40).move_to(pt(-4, .35)), ph("$920 W$", 40).move_to(pt(-4, -.55))); w = pz("$230 V$:  Spannung", "$920 W$:  Leistung", r"$I = \dfrac{P}{U} = \dfrac{920}{230} = 4$", "also $4 A$", x=-.8, y=1.6, d=1.15, g=42)
        self.sag("Auf jedem Gerät klebt ein Typenschild. Dieses gehört zu einem Toaster.", ts)
        self.sag("Er gehört an zweihundertdreißig Volt und hat eine Leistung von neunhundertzwanzig Watt.", w[0], w[1], unter="Er gehört an 230 Volt und hat eine Leistung von 920 Watt.")
        self.sag("Wie viel Strom fließt? Stell die Formel um: Leistung durch Spannung. Es sind vier Ampere.", w[2], w[3], unter="Wie viel Strom fließt? Stell die Formel um: Leistung durch Spannung. Es sind 4 Ampere.")
        self.teil("Energie und Kosten")
        A = pz("$E = P · t$", "Ein Spielecomputer mit $300 W$ läuft $3 h$ am Tag.", "$300 W = 0,3 kW$", "$0,3 · 3 = 0,9$,  also $0,9 kWh$ am Tag", "$30$ Tage:  $0,9 · 30 = 27$,  also $27 kWh$", "$27 · 0,40$ € $= 10,80$ €", x=-5.6, y=1.9, d=.83, g=40, bis=5.4)
        self.sag("Wie viel kostet ein Gerät? Dafür brauchst du die Energie, also Leistung mal Zeit.", A[0])
        self.sag("Ein Spielecomputer mit dreihundert Watt läuft jeden Tag drei Stunden.", A[1], unter="Ein Spielecomputer mit 300 Watt läuft jeden Tag 3 Stunden.")
        self.sag("Rechne zuerst in Kilowatt um, dann bekommst du Kilowattstunden.", A[2], A[3])
        self.sag("In dreißig Tagen sind das siebenundzwanzig Kilowattstunden.", A[4], unter="In 30 Tagen sind das 27 Kilowattstunden.")
        self.sag("Kostet eine Kilowattstunde vierzig Cent, zahlst du im Monat zehn Euro und achtzig Cent.", A[5], unter="Kostet eine Kilowattstunde 40 Cent, zahlst du im Monat 10 Euro und 80 Cent.")
        self.teil("Viel Leistung, viel Energie?")
        r = [["Gerät", "Leistung", "Zeit am Tag", "Energie"], ["Föhn", "$2 kW$", "$0,1 h$", "$0,2 kWh$"], ["Router", "$0,01 kW$", "$24 h$", "$0,24 kWh$"]]; G, Z = tabelle([["x"] * 4 for _ in r], (0, .9), (2.4, 2.9, 3.7, 3), .95, 38); Z = [[ph(a, 38, fett=i == 0).move_to(p) for a, p in zip(a_, b_)] for i, (a_, b_) in enumerate(zip(r, Z))]; w = pz("Leistung und Laufzeit zählen.", x=-5.6, y=-1.5, g=42, fett=True)
        self.sag("Ein Föhn hat eine große Leistung, läuft aber nur kurz. Ein Router läuft den ganzen Tag.", [G, *Z[0]], [*Z[1][:3]], [*Z[2][:3]])
        self.sag("Rechne nach: Der Router braucht am Tag sogar etwas mehr Energie als der Föhn.", [Z[1][3], Z[2][3]])
        self.sag("Es kommt also auf beides an: auf die Leistung und auf die Laufzeit.", w[0])
        self.heft("Im Zimmer", "(1)  Ein Ladegerät liefert $5 V$ und $2,4 A$.", "Berechne die Leistung.", "(2)  Ein Heizlüfter mit $2000 W$ läuft $6 h$.", "Berechne Energie und Kosten (1 kWh kostet $0,40$ €).")
        self.sag("Jetzt du: Halte das Video an und rechne in deinem Heft.")
        self.denkpause()
        L = pz("$P = 5 · 2,4 = 12$,  also $12 W$", x=-5.6, y=-1.6, g=38) + pz("$2 · 6 = 12$,  also $12 kWh$,   $12 · 0,40$ € $= 4,80$ €", x=-5.6, y=-2.5, g=38)
        self.sag("Fünf mal zwei Komma vier ist zwölf. Das Ladegerät liefert zwölf Watt.", L[0], unter="5 mal 2,4 ist 12. Das Ladegerät liefert 12 Watt.")
        self.sag("Zwei Kilowatt mal sechs Stunden sind zwölf Kilowattstunden. Das kostet vier Euro und achtzig Cent.", L[1], unter="2 Kilowatt mal 6 Stunden sind 12 Kilowattstunden. Das kostet 4 Euro und 80 Cent.")
        k, m = self.kasten("Elektrische Leistung", "$P = U · I$", "$E = P · t$,  oft in kWh", "Kosten:  Energie mal Preis")
        self.sag("Merke: Leistung ist Spannung mal Stromstärke.", k, m[0])
        self.sag("Energie ist Leistung mal Zeit. Danach berechnet sich die Stromrechnung.", m[1], m[2], pause=.8)
