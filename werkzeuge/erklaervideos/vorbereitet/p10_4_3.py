"""P10-4.3 Halbwertszeit und Aktivität"""
from physik import *


class P10_4_3(Physik):
    nummer, titel = "P10-4.3", "Halbwertszeit und Aktivität"
    kurz, code = "Zufall mit Regel", "F43NR"

    def inhalt(self):
        groessen(T=BLAU, N=GRUEN, t=BLAU, A=ROT, m=GRUEN)
        self.teil("Immer die Hälfte")
        W_ = [VGroup(*[Square(.24, color=DUNKEL, stroke_width=2, fill_color=GRUEN if (i * 29) % 64 < n else WHITE, fill_opacity=1).move_to(pt(x + .3 * (i % 8 - 3.5), .9 + .3 * (3.5 - i // 8))) for i in range(64)]) for x, n in ((-4.9, 64), (-1.9, 32), (1.1, 16), (4.1, 8))]; nn = [VGroup(ph(a, 36).move_to(pt(x, -.75)), ph(b, 36).move_to(pt(x, -1.4))) for x, a, b in ((-4.9, "$64$", "Start"), (-1.9, "$32$", "$5$ Tage"), (1.1, "$16$", "$10$ Tage"), (4.1, "$8$", "$15$ Tage"))]; w = pz("Halbwertszeit:  $5$ Tage", x=-5.6, y=-2.3, g=42, fett=True)
        self.sag("Stell dir vierundsechzig instabile Kerne vor.", [W_[0], nn[0]], unter="Stell dir 64 instabile Kerne vor.")
        self.sag("Nach fünf Tagen ist im Mittel die Hälfte zerfallen. Diese Zeit heißt Halbwertszeit.", [W_[1], nn[1], w[0]], unter="Nach 5 Tagen ist im Mittel die Hälfte zerfallen. Diese Zeit heißt Halbwertszeit.")
        self.sag("Nach weiteren fünf Tagen zerfällt nicht der Rest, sondern wieder die Hälfte vom Rest.", [W_[2], nn[2]], unter="Nach weiteren 5 Tagen zerfällt nicht der Rest, sondern wieder die Hälfte vom Rest.")
        self.sag("Und so geht es weiter.", [W_[3], nn[3]])
        self.teil("Die Zerfallskurve")
        D = Diagramm((0, 24, 6), (0, 100, 25), ("$t$ in h", "Kerne in %"), (-5.8, -2.2), 6, 4.1); ku = D.kurve(lambda t: 100 * .5 ** (t / 6), 0, 21, GRUEN); hi = [VGroup(DashedLine(D.p(0, y), D.p(x, y), color=ROT, stroke_width=4), DashedLine(D.p(x, y), D.p(x, 0), color=ROT, stroke_width=4)) for x, y in ((6, 50), (12, 25))]; w = pz("bei $50$ % hinüber,", "dann nach unten:", "Halbwertszeit $6 h$", "nach $12 h$:  $25$ %", "nach $18 h$:  $12,5$ %", x=1.4, y=1.9, d=.9, g=38)
        self.sag("So sieht das im Diagramm aus. Die Kurve fällt erst steil, dann immer flacher.", [D, ku])
        self.sag("Die Halbwertszeit liest du bei fünfzig Prozent ab. Hier sind es sechs Stunden.", [hi[0], w[0], w[1]], w[2], unter="Die Halbwertszeit liest du bei 50 Prozent ab. Hier sind es 6 Stunden.")
        self.sag("Nach zwölf Stunden sind noch fünfundzwanzig Prozent da, nach achtzehn Stunden zwölf Komma fünf.", [hi[1], w[3]], w[4], unter="Nach 12 Stunden sind noch 25 Prozent da, nach 18 Stunden 12,5.")
        self.teil("Die Aktivität")
        w = pz("Aktivität:  Zerfälle je Sekunde", "Einheit Becquerel (Bq)", "In $20 s$ zerfallen $9000$ Kerne:", "$9000 : 20 = 450$,  also $450$ Bq", "Zählrohr:  erfasst nur einen Teil", x=-5.6, y=1.8, d=.95, g=42)
        self.sag("Die Aktivität sagt, wie viele Kerne in jeder Sekunde zerfallen. Die Einheit heißt Becquerel.", w[0], w[1])
        self.sag("Zerfallen in zwanzig Sekunden neuntausend Kerne, sind das vierhundertfünfzig Becquerel.", w[2], w[3], unter="Zerfallen in 20 Sekunden 9000 Kerne, sind das 450 Becquerel.")
        self.sag("Ein Zählrohr misst weniger, denn die Strahlung geht in alle Richtungen.", w[4])
        self.sag("Sind nur noch halb so viele Kerne da, ist auch die Aktivität nur halb so groß.")
        self.teil("Von Stunden bis Milliarden Jahre")
        r = [["Stoff", "Halbwertszeit", "Verwendung"], ["Technetium-99m", "$6$ Stunden", "Krankenhaus"], ["C-14", "$5730$ Jahre", "Alter von Holz"], ["Uran-238", "$4,5$ Milliarden Jahre", "Alter von Gestein"]]; G, Z = tabelle([["x"] * 3 for _ in r], (0, .7), (4.1, 4.9, 4.2), .9, 36); Z = [[ph(a, 36, fett=i == 0).move_to(p) for a, p in zip(a_, b_)] for i, (a_, b_) in enumerate(zip(r, Z))]; w = pz("Die Halbwertszeit muss zur Aufgabe passen.", x=-5.6, y=-1.9, g=42, bis=5.2)
        self.sag("Im Krankenhaus nimmt man Technetium. Es zerfällt schnell, und der Körper wird wenig belastet.", [G, *Z[0]], [*Z[1]])
        self.sag("Mit C-vierzehn bestimmt man das Alter von Holz, mit Uran das von Gestein.", [*Z[2]], [*Z[3]], unter="Mit C-14 bestimmt man das Alter von Holz, mit Uran das von Gestein.")
        self.sag("Die Halbwertszeit muss also zur Aufgabe passen.", w[0])
        self.heft("Halbieren", "Von einem Stoff sind $80 mg$ da. Halbwertszeit:  $3$ Tage.", "(1)  Bestimme, wie viel nach $9$ Tagen übrig ist.", "(2)  Beurteile: Nach zwei Halbwertszeiten ist alles weg.")
        self.sag("Jetzt du: Halte das Video an und rechne in deinem Heft.")
        self.denkpause()
        L = pz("$9$ Tage:  $3$ Halbwertszeiten", "$80$,  $40$,  $20$,  $10$:  noch $10 mg$", "falsch:  ein Viertel ist noch da", x=-5.6, y=-1, d=.8, g=38)
        self.sag("Neun Tage sind drei Halbwertszeiten. Halbiere dreimal: zehn Milligramm.", L[0], L[1], unter="9 Tage sind 3 Halbwertszeiten. Halbiere dreimal: 10 Milligramm.")
        self.sag("Die Aussage ist falsch. Ein Viertel ist noch da.", L[2])
        k, m = self.kasten("Halbwertszeit", "Nach jeder Halbwertszeit bleibt die Hälfte.", "$100$ %,  $50$ %,  $25$ %,  $12,5$ %", "Aktivität:  Zerfälle je Sekunde, in Bq")
        self.sag("Merke: Nach jeder Halbwertszeit ist im Mittel noch die Hälfte da.", k, m[0], m[1])
        self.sag("Die Aktivität zählt die Zerfälle je Sekunde.", m[2], pause=.8)
