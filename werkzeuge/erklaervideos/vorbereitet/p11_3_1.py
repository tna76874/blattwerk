"""P11-3.1 Mechanische Energieformen"""
from physik import *


class P11_3_1(Physik):
    nummer, titel = "P11-3.1", "Mechanische Energieformen"
    kurz, code = "Bewegung, Lage, Spannung", "P4X34"

    def inhalt(self):
        groessen(E=KRAFT, m=ROT, v=GRUEN, h=LAENGE, g=ROT, D=BLAU, F=BLAU, s=LAENGE)
        self.teil("Drei Formen")
        w = pz(r"Bewegungsenergie:  $E = \dfrac{1}{2} · m · v²$", "Lageenergie:  $E = m · g · h$", r"Spannenergie:  $E = \dfrac{1}{2} · D · s²$", "Einheit:  $1 J = 1 N · 1 m$", x=-5.6, y=1.6, d=1.15, g=44, bis=6)
        self.sag("In der Mechanik gibt es drei wichtige Energieformen. Was sich bewegt, hat Bewegungsenergie.", w[0])
        self.sag("Was oben ist, hat Lageenergie. Dafür wählst du zuerst eine Höhe null.", w[1])
        self.sag("Eine gespannte Feder hat Spannenergie. D ist die Federkonstante.", w[2])
        self.sag("Alle misst man in Joule.", w[3])
        self.teil("Eine Radfahrerin")
        w = pz("$60 kg$ mit Rad,  $5 m/s$", r"$E = \dfrac{1}{2} · 60 · 5² = 750$,  also $750 J$", "$4 m$ höher:  $E = 60 · 9,81 · 4 ≈ 2354$", "also etwa $2350 J$", x=-5.6, y=1.6, d=1.15, g=42, bis=6)
        self.sag("Eine Radfahrerin hat mit Rad sechzig Kilogramm und fährt fünf Meter pro Sekunde. Das sind siebenhundertfünfzig Joule.", w[0], w[1], unter="Eine Radfahrerin hat mit Rad 60 Kilogramm und fährt 5 Meter pro Sekunde. Das sind 750 Joule.")
        self.sag("Steht sie auf einem vier Meter hohen Hügel, kommen etwa zweitausenddreihundertfünfzig Joule Lageenergie dazu.", w[2], w[3], unter="Steht sie auf einem 4 Meter hohen Hügel, kommen etwa 2350 Joule Lageenergie dazu.")
        self.teil("Die Feder")
        def fed(x, l, t): return VGroup(Rectangle(width=.25, height=1.1, stroke_width=0, fill_color=GRAU, fill_opacity=1).move_to(pt(-5.9, x)), feder((-5.78, x), (-5.78 + l, x), 9, .25), Rectangle(width=.6, height=.6, color=DUNKEL, stroke_width=4, fill_color=GELB, fill_opacity=1).move_to(pt(-5.48 + l, x)), ph(t, 32).move_to(pt(-5.48 + l + 1.1, x)))
        A = [fed(1.4, 1.5, "$0$"), fed(0, 2.2, "$0,1 m$"), fed(-1.4, 2.9, "$0,2 m$")]; w = pz("$D = 300 N/m$", "$0,5 · 300 · 0,1² = 1,5$,  also $1,5 J$", "$0,5 · 300 · 0,2² = 6$,  also $6 J$", "doppelt gedehnt:  vierfach", x=-.5, y=1.5, d=1.15, g=38)
        self.sag("Diese Feder hat eine Federkonstante von dreihundert Newton pro Meter.", [A[0], w[0]], unter="Diese Feder hat eine Federkonstante von 300 Newton pro Meter.")
        self.sag("Zehn Zentimeter gedehnt speichert sie eins Komma fünf Joule. Rechne dabei in Metern!", [A[1], w[1]], unter="10 Zentimeter gedehnt speichert sie 1,5 Joule. Rechne dabei in Metern!")
        self.sag("Doppelt so weit gedehnt sind es schon sechs Joule, also viermal so viel.", [A[2], w[2]], w[3], unter="Doppelt so weit gedehnt sind es schon 6 Joule, also viermal so viel.")
        self.teil("Warum Tempo so gefährlich ist")
        ba = [VGroup(Rectangle(width=1.3, height=h_, color=DUNKEL, stroke_width=3, fill_color=KRAFT, fill_opacity=1).move_to(pt(x, -1.9 + h_ / 2)), ph(a, 34).move_to(pt(x, -2.25)), ph(b, 34).move_to(pt(x, -1.9 + h_ + .25))) for x, h_, a, b in ((-5, .4, "$30 km/h$", "$1$"), (-3, 1.6, "$60 km/h$", "$4$"), (-1, 3.6, "$90 km/h$", "$9$"))]; w = pz("doppeltes Tempo:", "vierfache Energie", "dreifaches Tempo:", "neunfache Energie", x=.9, y=1.5, d=.9, g=40)
        self.sag("Die Geschwindigkeit steht im Quadrat. Vergleiche ein Auto mit dreißig und mit sechzig Kilometern pro Stunde.", ba[0], [ba[1], w[0], w[1]], unter="Die Geschwindigkeit steht im Quadrat. Vergleiche ein Auto mit 30 und mit 60 Kilometern pro Stunde.")
        self.sag("Mit neunzig hat es neunmal so viel Energie. All das müssen die Bremsen in Wärme umwandeln.", [ba[2], w[2], w[3]], unter="Mit 90 hat es neunmal so viel Energie. All das müssen die Bremsen in Wärme umwandeln.")
        self.teil("Energie übertragen")
        w = pz("$ΔE = F · Δs$", "Kraft in Richtung des Wegs", "$80 N$ über $5 m$:  $80 · 5 = 400$,  also $400 J$", "Halten ohne Weg überträgt keine Energie.", x=-5.6, y=1.7, d=1.05, g=42, bis=6)
        self.sag("Mit einer Kraft kannst du Energie übertragen. Multipliziere sie mit dem Weg.", w[0], w[1])
        self.sag("Achtzig Newton über fünf Meter sind vierhundert Joule.", w[2], unter="80 Newton über 5 Meter sind 400 Joule.")
        self.sag("Hältst du eine Kiste nur fest, überträgst du keine Energie auf sie, auch wenn deine Arme müde werden.", w[3])
        self.heft("Energie berechnen", "(1)  Ein Ball ($0,6 kg$) fliegt mit $10 m/s$. Berechne $E$.", "(2)  Berechne seine Lageenergie in $2 m$ Höhe.", "(3)  Gib an, was bei doppeltem Tempo mit $E$ passiert.")
        self.sag("Jetzt du: Halte das Video an und rechne in deinem Heft.")
        self.denkpause()
        L = pz(r"$\frac{1}{2} · 0,6 · 10² = 30$,  also $30 J$", "$0,6 · 9,81 · 2 ≈ 11,8$,  also $11,8 J$", "wird viermal so groß", x=-5.6, y=-.95, d=.8, g=38)
        self.sag("Die Bewegungsenergie ist dreißig Joule.", L[0], unter="Die Bewegungsenergie ist 30 Joule.")
        self.sag("Die Lageenergie ist etwa elf Komma acht Joule.", L[1], unter="Die Lageenergie ist etwa 11,8 Joule.")
        self.sag("Bei doppeltem Tempo ist die Bewegungsenergie viermal so groß.", L[2])
        k, m = self.kasten("Mechanische Energie", r"Bewegung:  $\frac{1}{2} · m · v²$", "Lage:  $m · g · h$", r"Spannung:  $\frac{1}{2} · D · s²$")
        self.sag("Merke: Bewegungsenergie wächst mit dem Quadrat der Geschwindigkeit.", k, m[0])
        self.sag("Lageenergie wächst mit der Höhe, Spannenergie mit dem Quadrat der Dehnung.", m[1], m[2], pause=.8)
