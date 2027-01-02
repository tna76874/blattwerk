"""P7-2.2 Größen, Einheiten, gute Messgeräte"""
from physik import *


class P7_2_2(Physik):
    nummer, titel = "P7-2.2", "Größen, Einheiten, gute Messgeräte"
    kurz, code = "Richtig messen und umrechnen", "TM3FE"

    def inhalt(self):
        groessen(l=LAENGE, m=KRAFT)
        self.teil("Was ist eine Größe?")
        f = ph("$l = 25 cm$", 84).move_to(pt(0, 1.3)); pf = [pfeil((-.1, -.1), (.1, .75), DUNKEL, 6), pfeil((2.7, -.1), (1.65, .75), DUNKEL, 6)]; n = [ph(t, 36).move_to(pt(x, -.5)) for x, t in ((-.4, "Zahlenwert"), (3, "Einheit"))]
        w = pz("Länge in Meter,  Masse in Kilogramm,  Zeit in Sekunden", x=-5.6, y=-1.7, g=36)
        self.sag("Eine Größe kann man messen. Zum Beispiel ist ein Heft fünfundzwanzig Zentimeter breit.", f, unter="Eine Größe kann man messen. Zum Beispiel ist ein Heft 25 cm breit.")
        self.sag("Jede Größe hat einen Zahlenwert und eine Einheit. Nur die Zahl allein sagt nichts.", [pf[0], n[0]], [pf[1], n[1]])
        self.sag("Überall auf der Welt verwendet man dieselben Einheiten: Meter, Kilogramm und Sekunde.", w[0])
        self.teil("Einheiten umrechnen")
        r = [["Vorsatz", "Bedeutung", "Beispiel"], ["kilo", "mal $1000$", "$1 km = 1000 m$"], ["centi", "durch $100$", "$1 cm = 0,01 m$"], ["milli", "durch $1000$", "$1 mm = 0,001 m$"]]; G, Z = tabelle(r, (0, .85), (2.2, 3, 4.2), .72, 34); Z = [[ph(a, 34, fett=i == 0).move_to(p) for a, p in zip(a_, b_)] for i, (a_, b_) in enumerate(zip(r, Z))]
        w = pz("$4,5 km = 4500 m$", "$62 mm = 6,2 cm$", x=-5.6, y=-1.35, d=.95, g=42)
        self.sag("Ein Vorsatz macht eine Einheit größer oder kleiner. Kilo heißt tausend.", [G, *Z[0]], [*Z[1]])
        self.sag("Centi heißt ein Hundertstel, milli ein Tausendstel.", [*Z[2]], [*Z[3]])
        self.sag("Vier Komma fünf Kilometer sind also viertausendfünfhundert Meter.", w[0], unter="4,5 km sind also 4500 m.")
        self.sag("Zehn Millimeter sind ein Zentimeter. Darum sind zweiundsechzig Millimeter gleich sechs Komma zwei Zentimeter.", w[1], unter="10 mm sind ein Zentimeter. Darum sind 62 mm gleich 6,2 cm.")
        self.teil("Genau ablesen")
        def zyl(x, v, mx, sch, gr): return VGroup(Rectangle(width=1.1, height=3.6 * v / mx, stroke_width=0, fill_color=BLAU, fill_opacity=.35).move_to(pt(x, -1.7 + 1.8 * v / mx)), Line(pt(x - .55, -1.7 + 3.6 * v / mx), pt(x + .55, -1.7 + 3.6 * v / mx), color=BLAU, stroke_width=5), VMobject(color=DUNKEL, stroke_width=5).set_points_as_corners([pt(x - .55, 2.1), pt(x - .55, -1.7), pt(x + .55, -1.7), pt(x + .55, 2.1)]), *[Line(pt(x + .55, -1.7 + 3.6 * i * sch / mx), pt(x + .55 + (.28 if i % gr == 0 else .15), -1.7 + 3.6 * i * sch / mx), color=DUNKEL, stroke_width=3) for i in range(round(mx / sch) + 1)], *[text(str(round(i * sch)), 24).next_to(pt(x + .85, -1.7 + 3.6 * i * sch / mx), RIGHT, .06) for i in range(0, round(mx / sch) + 1, gr)])
        a, b = zyl(-5, 64, 100, 4, 5), zyl(-2.3, 6.4, 10, .4, 5); nn = [text(t, 32, DUNKEL, True).move_to(pt(x, -2.1)) for x, t in ((-5, "A"), (-2.3, "B"))]
        w = pz("Augen auf Höhe der Flüssigkeit!", "A:  ein Strich sind $4$ ml,  Wert $64$ ml", "B:  ein Strich sind $0,4$ ml,  Wert $6,4$ ml", "B misst genauer.", x=-.2, y=1.5, d=1, g=32)
        self.sag("Lies einen Messzylinder immer auf Augenhöhe ab.", [a, b, *nn], w[0])
        self.sag("Überlege zuerst, was ein Strich bedeutet. Bei A sind es vier Milliliter. Das Wasser steht bei vierundsechzig Milliliter.", w[1], unter="Überlege zuerst, was ein Strich bedeutet. Bei A sind es 4 ml. Das Wasser steht bei 64 ml.")
        self.sag("Bei B ist ein Strich nur null Komma vier Milliliter. Hier sind es sechs Komma vier Milliliter.", w[2], unter="Bei B ist ein Strich nur 0,4 ml. Hier sind es 6,4 ml.")
        self.sag("Je kleiner der Schritt auf der Skala, desto genauer kannst du messen.", w[3])
        self.teil("Das passende Gerät")
        w = pz("Messbereich:  Wie viel passt?", "Skala:  Wie fein ist sie?", "Hund, $20 kg$:  Personenwaage", "Brief, $20 g$:  Briefwaage", x=-5.6, y=1.7, d=1.1, g=42)
        self.sag("Ein gutes Messgerät muss zu deiner Messung passen. Achte auf den Messbereich und auf die Skala.", w[0], w[1])
        self.sag("Einen Hund mit zwanzig Kilogramm wiegst du auf der Personenwaage.", w[2], unter="Einen Hund mit 20 kg wiegst du auf der Personenwaage.")
        self.sag("Für einen Brief ist sie viel zu grob. Dafür gibt es die Briefwaage.", w[3])
        self.heft("Messen und umrechnen", "(1)  Gib $2,4 kg$ in Gramm an.", "(2)  Gib $350 cm$ in Meter an.", "(3)  Du misst $30$ ml Saft. Wähle: Zylinder bis $50$ ml", "oder bis $1000$ ml. Begründe.")
        self.sag("Jetzt du: Halte das Video an und schreibe in dein Heft.")
        self.denkpause()
        L = pz("$2,4 kg = 2400 g$", "$350 cm = 3,5 m$", x=-5.6, y=-1.3, d=.8) + pgut("bis $50$ ml: Die Skala ist feiner.", y=-2.85, g=36)
        self.sag("Kilo heißt tausend, also zweitausendvierhundert Gramm. Dreihundertfünfzig Zentimeter sind drei Komma fünf Meter.", L[0], L[1], unter="Kilo heißt tausend, also 2400 g. 350 cm sind 3,5 m.")
        self.sag("Nimm den kleinen Zylinder. Seine Skala ist feiner.", L[2])
        k, m = self.kasten("Größen messen", "Größe: Zahlenwert und Einheit", "kilo: mal $1000$,  centi: durch $100$,  milli: durch $1000$", "Messbereich und Skala müssen passen.")
        self.sag("Merke: Zu jeder Größe gehören Zahlenwert und Einheit.", k, m[0], m[1])
        self.sag("Wähle ein Messgerät, das groß genug und fein genug ist.", m[2], pause=.8)
