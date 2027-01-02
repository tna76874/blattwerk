"""P10-1.1 Der elektrische Widerstand"""
from physik import *


class P10_1_1(Physik):
    nummer, titel = "P10-1.1", "Der elektrische Widerstand"
    kurz, code = "Spannung durch Stromstärke", "RW3PK"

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

        groessen(U=SPANNUNG, I=STROM, R=GRUEN)
        self.teil("Was hemmt den Strom?")
        ra = rahmen_(-6, -1.3, -2.2, 1.3); bt = [quelle(-4.1, 1.3), widerstand(-4.1, -1.3), geraet(-2.2, 0, "A", STROM)]; zz = [ph("$U = 9 V$", 34).move_to(pt(-4.1, .6)), ph("$I = 0,15 A$", 34).move_to(pt(-3.75, -.1)), ph("$R$", 34).move_to(pt(-4.1, -.85))]; f = pz(r"$R = \dfrac{U}{I}$", x=-.6, y=1.3, g=50); w = pz(r"$R = \dfrac{9 V}{0,15 A} = 60 Ω$", r"$1 Ω = 1 \dfrac{'V'}{'A'}$", x=-.6, y=-.4, d=1.5, g=42)
        self.sag("Ein Bauteil hängt an neun Volt. Durch es fließen null Komma eins fünf Ampere.", [ra, *bt, *zz], unter="Ein Bauteil hängt an 9 Volt. Durch es fließen 0,15 Ampere.")
        self.sag("Der Widerstand sagt, wie stark es den Strom hemmt: Spannung durch Stromstärke.", f[0])
        self.sag("Neun durch null Komma eins fünf ist sechzig. Die Einheit heißt Ohm.", w[0], unter="9 durch 0,15 ist 60. Die Einheit heißt Ohm.")
        self.sag("Ein Ohm bedeutet: Für ein Ampere brauchst du ein Volt.", w[1], unter="1 Ohm bedeutet: Für 1 Ampere brauchst du 1 Volt.")
        self.teil("Drei Formen einer Formel")
        w = pz("$R = U : I$", "$U = R · I$", "$I = U : R$", x=-5.6, y=1.7, d=1.2, g=46); e = pz("$40 Ω$ und $0,3 A$:", "$U = 40 · 0,3 = 12$,  also $12 V$", "$1,5 kΩ$ und $6 V$:", "$I = 6 : 1500 = 0,004$", "also $0,004 A = 4 mA$", x=-1.6, y=1.9, d=.9, g=40)
        self.sag("Aus einer Formel werden drei. Welche du brauchst, hängt davon ab, was gesucht ist.", w[0], w[1], w[2])
        self.sag("Vierzig Ohm und null Komma drei Ampere: Die Spannung ist zwölf Volt.", e[0], e[1], unter="40 Ohm und 0,3 Ampere: Die Spannung ist 12 Volt.")
        self.sag("Bei Kiloohm rechnest du zuerst um: eins Komma fünf Kiloohm sind eintausendfünfhundert Ohm. Es fließen vier Milliampere.", e[2], e[3], e[4], unter="Bei Kiloohm rechnest du zuerst um: 1,5 Kiloohm sind 1500 Ohm. Es fließen 4 Milliampere.")
        self.teil("Das Ohmsche Gesetz")
        r = [["$U$ in V", "3", "6", "9"], ["$I$ in mA", "60", "120", "180"]]; G, Z = tabelle([["x"] * 4 for _ in r], (0, 1.2), (3, 2, 2, 2), .95, 38); Z = [[ph(a, 38, STROM if i and j else SPANNUNG if j else DUNKEL).move_to(p) for j, (a, p) in enumerate(zip(a_, b_))] for i, (a_, b_) in enumerate(zip(r, Z))]; w = pz("doppelte Spannung, doppelte Stromstärke:  proportional", "$R = 3 : 0,06 = 50$,  also immer $50 Ω$", "Ohmsches Gesetz:  $R$ ist konstant.", x=-5.6, y=-.5, d=.95, g=40, bis=5.2)
        self.sag("An einem Draht wurde gemessen. Was fällt dir auf?", [G, *Z[0], *Z[1]])
        self.sag("Doppelte Spannung, doppelte Stromstärke. Die beiden sind proportional.", w[0])
        self.sag("Der Widerstand ist jedes Mal fünfzig Ohm. Dann gilt das Ohmsche Gesetz.", w[1], w[2], unter="Der Widerstand ist jedes Mal 50 Ohm. Dann gilt das Ohmsche Gesetz.")
        self.teil("Lang, dick, aus welchem Stoff?")
        def draht(x, y, L, h, f="#a05f00"): return Rectangle(width=L, height=h, color=DUNKEL, stroke_width=3, fill_color=f, fill_opacity=1).move_to(pt(x + L / 2, y))
        dr = [draht(-6, 1.7, 2.2, .3), draht(-6, .6, 4.4, .3), draht(-6, -.5, 2.2, .6), draht(-6, -1.6, 2.2, .3, GRAU)]; w = pz("Kupfer:  $R$", "doppelt so lang:  $2 · R$", "doppelte Fläche:  $R : 2$", "Eisen:  etwa $6 · R$", x=-1, y=1.7, d=1.1, g=42)
        self.sag("Wovon hängt der Widerstand eines Drahts ab? Das ist ein Stück Kupfer.", [dr[0], w[0]])
        self.sag("Ist der Draht doppelt so lang, müssen die Elektronen weiter. Der Widerstand verdoppelt sich.", [dr[1], w[1]])
        self.sag("Bei doppelter Querschnittsfläche ist mehr Platz. Der Widerstand halbiert sich.", [dr[2], w[2]])
        self.sag("Und ein gleich großer Draht aus Eisen hat etwa den sechsfachen Widerstand.", [dr[3], w[3]])
        self.heft("Widerstand berechnen", "(1)  Bei $12 V$ fließen $80 mA$. Berechne $R$.", "(2)  Bestimme $I$ bei $3 V$, wenn $R$ gleich bleibt.", "(3)  Ein Draht wird dreimal so lang. Gib an, wie sich $R$ ändert.")
        self.sag("Jetzt du: Halte das Video an und rechne in deinem Heft.")
        self.denkpause()
        L = pz("$R = 12 : 0,08 = 150$,  also $150 Ω$", "$I = 3 : 150 = 0,02$,  also $20 mA$", "$R$ verdreifacht sich.", x=-5.6, y=-.9, d=.8, g=38)
        self.sag("Achtzig Milliampere sind null Komma null acht Ampere. Der Widerstand ist einhundertfünfzig Ohm.", L[0], unter="80 Milliampere sind 0,08 Ampere. Der Widerstand ist 150 Ohm.")
        self.sag("Bei einem Viertel der Spannung fließt ein Viertel des Stroms: zwanzig Milliampere.", L[1], unter="Bei einem Viertel der Spannung fließt ein Viertel des Stroms: 20 Milliampere.")
        self.sag("Dreifache Länge heißt dreifacher Widerstand.", L[2])
        k, m = self.kasten("Elektrischer Widerstand", "$R = U : I$  in Ohm", "Ohmsches Gesetz:  $R$ bleibt konstant", "lang:  großes $R$,   dick:  kleines $R$")
        self.sag("Merke: Widerstand ist Spannung durch Stromstärke.", k, m[0])
        self.sag("Bleibt er konstant, gilt das Ohmsche Gesetz. Lange, dünne Drähte haben einen großen Widerstand.", m[1], m[2], pause=.8)
