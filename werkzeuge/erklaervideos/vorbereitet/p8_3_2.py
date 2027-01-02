"""P8-3.2 Geschwindigkeit berechnen"""
from physik import *


class P8_3_2(Physik):
    nummer, titel = "P8-3.2", "Geschwindigkeit berechnen"
    kurz, code = "Strecke durch Zeit, mit Einheiten", "99XAH"

    def inhalt(self):
        def wagen(x, y, b=1.5, farbe=BLAUHELL): return VGroup(Rectangle(width=b, height=.55, color=DUNKEL, stroke_width=4, fill_color=farbe, fill_opacity=1).move_to(pt(x, y + .45)), *[Circle(.17, color=DUNKEL, stroke_width=4, fill_color=WHITE, fill_opacity=1).move_to(pt(x + d * b * .3, y + .17)) for d in (-1, 1)])
        def mensch(x, y, h=1.3, farbe=DUNKEL, dreh=0): e = h / 1.3; return VGroup(Circle(.17 * e, color=farbe, stroke_width=5, fill_color=WHITE, fill_opacity=1).move_to(pt(x, y + 1.13 * e)), *[Line(pt(x + a * e, y + b * e), pt(x + c * e, y + d * e), color=farbe, stroke_width=6) for a, b, c, d in ((0, .96, 0, .42), (0, .8, -.24, .5), (0, .8, .24, .5), (0, .42, -.18, 0), (0, .42, .18, 0))]).rotate(dreh * DEGREES, about_point=pt(x, y))
        def boden(x0, x1, y): return Line(pt(x0, y), pt(x1, y), color=GRAU, stroke_width=5)
        def ball(x, y, r=.17, farbe=BLAU): return Circle(r, color=DUNKEL, stroke_width=3, fill_color=farbe, fill_opacity=1).move_to(pt(x, y))

        groessen(s=LAENGE, t=BLAU, v=KRAFT)
        self.teil("Was heißt schnell?")
        bo = boden(-6.3, 6.2, 0); X = [-5.6 + 3.6 * i for i in range(4)]; wg = [wagen(x, 0, 1.3) for x in X]; ms = [masse((a, 0), (b, 0), "6 m", DOWN, LAENGE, 34, .2) for a, b in zip(X, X[1:])]; uh = [ph(f"${i} s$", 34, BLAU).move_to(pt(x, 1.3)) for i, x in enumerate(X)]; w = pz("$18 m$ in $3 s$,  also $6 m$ in jeder Sekunde", x=-5.6, y=-1.7, g=42)
        self.sag("Ein Wagen rollt gleichförmig. Nach jeder Sekunde machen wir ein Bild.", [bo, wg[0], uh[0]], [wg[1], uh[1]], [wg[2], uh[2]], [wg[3], uh[3]])
        self.sag("In jeder Sekunde kommt er sechs Meter weiter.", ms, unter="In jeder Sekunde kommt er 6 Meter weiter.")
        self.sag("In drei Sekunden sind es achtzehn Meter.", w[0], unter="In 3 Sekunden sind es 18 Meter.")
        self.teil("Die Formel")
        f = pz(r"$v = \dfrac{Δs}{Δt}$", x=-5.6, y=1.2, g=54); e = pz("$Δs$:  Strecke", "$Δt$:  Zeitspanne", "$v$:  Geschwindigkeit", x=.6, y=1.9, d=.85, g=38); r1 = pz(r"$v = \dfrac{18 m}{3 s} = 6 m/s$", x=-5.6, y=-1, g=50); q = pz("gelesen:  6 Meter pro Sekunde", x=.6, y=-1, g=34)
        self.sag("Die Geschwindigkeit ist Strecke geteilt durch Zeit.", [f[0], e[0], e[1], e[2]])
        self.sag("Das Dreieck ist ein Delta. Es steht für einen Unterschied, hier zwischen Anfang und Ende.")
        self.sag("Für den Wagen: achtzehn Meter durch drei Sekunden. Das sind sechs Meter pro Sekunde.", [r1[0], q[0]], unter="Für den Wagen: 18 Meter durch 3 Sekunden. Das sind 6 Meter pro Sekunde.")
        self.teil("Einheiten umrechnen")
        A = pz("In einer Sekunde:  $1 m$", "In einer Stunde:  $3600 m = 3,6 km$", "$1 m/s = 3,6 km/h$", x=-5.6, y=2, d=1, g=42); B = pz("$20 m/s$:  $20 · 3,6 = 72$,  also $72 km/h$", "$54 km/h$:  $54 : 3,6 = 15$,  also $15 m/s$", x=-5.6, y=-1.2, d=1.1, g=42)
        self.sag("Im Verkehr rechnet man in Kilometern pro Stunde. Wie passt das zusammen?")
        self.sag("Wer in einer Sekunde ein Meter schafft, schafft in einer Stunde dreitausendsechshundert Meter. Das sind drei Komma sechs Kilometer.", A[0], A[1], unter="Wer in einer Sekunde 1 Meter schafft, schafft in einer Stunde 3600 Meter. Das sind 3,6 Kilometer.")
        self.sag("Also ist ein Meter pro Sekunde dasselbe wie drei Komma sechs Kilometer pro Stunde.", A[2], unter="Also ist 1 m/s dasselbe wie 3,6 km/h.")
        self.sag("Von Metern pro Sekunde zu Kilometern pro Stunde rechnest du mal drei Komma sechs.", B[0], unter="Von Metern pro Sekunde zu Kilometern pro Stunde rechnest du mal 3,6.")
        self.sag("Und zurück geteilt durch drei Komma sechs.", B[1], unter="Und zurück geteilt durch 3,6.")
        self.teil("Strecke oder Zeit gesucht")
        A = pz("$Δs = v · Δt$", "Ein Zug fährt $2 h$ lang mit $110 km/h$.", "$Δs = 110 · 2 = 220$,  also $220 km$", x=-5.6, y=2, d=.95, g=42); B = pz("$Δt = Δs : v$", "Ein Hase rennt $120 m$ mit $15 m/s$.", "$Δt = 120 : 15 = 8$,  also $8 s$", x=-5.6, y=-.9, d=.95, g=42)
        self.sag("Suchst du die Strecke, rechnest du Geschwindigkeit mal Zeit.", A[0])
        self.sag("Der Zug kommt in zwei Stunden zweihundertzwanzig Kilometer weit.", A[1], A[2], unter="Der Zug kommt in 2 Stunden 220 Kilometer weit.")
        self.sag("Suchst du die Zeit, teilst du die Strecke durch die Geschwindigkeit.", B[0])
        self.sag("Der Hase braucht acht Sekunden.", B[1], B[2], unter="Der Hase braucht 8 Sekunden.")
        self.teil("Durchschnitt und Tacho")
        A = pz("Ein Bus braucht für $24 km$ genau $40 min$.", r"$40 min = \dfrac{40}{60}\,'h' = \dfrac{2}{3}\,'h'$", r"$v = 24 : \dfrac{2}{3} = 24 · \dfrac{3}{2} = 36$,  also $36 km/h$", x=-5.6, y=1.9, d=1.5, g=42); B = pz("Tacho:  Geschwindigkeit in diesem Augenblick", x=-5.6, y=-2.6, g=38)
        self.sag("Ein Bus hält oft an. Trotzdem kannst du seine Durchschnittsgeschwindigkeit berechnen.", A[0])
        self.sag("Erst die Zeit in Stunden: vierzig Minuten sind zwei Drittel einer Stunde.", A[1], unter="Erst die Zeit in Stunden: 40 Minuten sind zwei Drittel einer Stunde.")
        self.sag("Im Durchschnitt fährt er sechsunddreißig Kilometer pro Stunde.", A[2], unter="Im Durchschnitt fährt er 36 Kilometer pro Stunde.")
        self.sag("Der Tacho zeigt etwas anderes: die Geschwindigkeit in genau diesem Augenblick.", B[0])
        self.heft("Auf der Radtour", "(1)  Mila fährt $200 m$ in $40 s$.", "Berechne ihre Geschwindigkeit in m/s und in km/h.", "(2)  Berechne, wie weit sie so in $2 h$ kommt.")
        self.sag("Jetzt du: Halte das Video an und rechne in deinem Heft.")
        self.denkpause()
        L = pz(r"$v = \dfrac{200 m}{40 s} = 5 m/s$,   $5 · 3,6 = 18$,  also $18 km/h$", x=-5.6, y=-1.15, g=40) + pz("$Δs = 18 · 2 = 36$,  also $36 km$", x=-5.6, y=-2.35, g=40)
        self.sag("Zweihundert durch vierzig ist fünf, also fünf Meter pro Sekunde. Mal drei Komma sechs sind das achtzehn Kilometer pro Stunde.", L[0], unter="200 durch 40 ist 5, also 5 Meter pro Sekunde. Mal 3,6 sind das 18 Kilometer pro Stunde.")
        self.sag("In zwei Stunden kommt sie sechsunddreißig Kilometer weit.", L[1], unter="In 2 Stunden kommt sie 36 Kilometer weit.")
        k, m = self.kasten("Geschwindigkeit", "$v = Δs : Δt$,  Strecke durch Zeit", "m/s in km/h:  mal $3,6$", "km/h in m/s:  geteilt durch $3,6$")
        self.sag("Merke: Geschwindigkeit ist Strecke durch Zeit.", k, m[0])
        self.sag("Zum Umrechnen brauchst du nur die Zahl drei Komma sechs.", m[1], m[2], pause=.8, unter="Zum Umrechnen brauchst du nur die Zahl 3,6.")
