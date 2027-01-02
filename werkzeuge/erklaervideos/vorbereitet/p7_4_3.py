"""P7-4.3 Strahlung aufnehmen, Wärme dämmen"""
from physik import *


class P7_4_3(Physik):
    nummer, titel = "P7-4.3", "Strahlung aufnehmen, Wärme dämmen"
    kurz, code = "Schwarz, weiß und viel Luft", "FFA4D"

    def inhalt(self):
        groessen(T=KRAFT, t=LAENGE)
        self.teil("Zwei Dosen in der Sonne")
        D = Diagramm((0, 20, 5), (15, 45, 5), ("Zeit in min", "Temperatur in °C"), (-5.7, -2.2), 5.6, 4.2); xs = (0, 5, 10, 15, 20); s_ = (20, 28, 34, 38, 41); h_ = (20, 23, 26, 28, 29); ks = D.kreuze(xs, s_, DUNKEL); kh = D.kreuze(xs, h_, X_); fs = D.kurve(lambda x: 20 + 27 * (1 - np.exp(-x / 13.8)), 0, 20, DUNKEL); fh = D.kurve(lambda x: 20 + 13 * (1 - np.exp(-x / 16.5)), 0, 20, X_); n = [ph("schwarz", 30).move_to(D.p(13, 41.5)), text("weiß", 30, X_).move_to(D.p(17, 24.8))]
        w = pz("gleich viel Wasser,", "gleiche Lampe", "schwarz:  nimmt viel auf", "weiß:  wirft viel zurück", x=.8, y=1.6, d=.95, g=36)
        self.sag("Eine schwarze und eine weiße Dose stehen vor einer Lampe. Beide enthalten gleich viel Wasser.", D, [w[0], w[1]])
        self.sag("Alle fünf Minuten wird die Temperatur gemessen. Die Kreuze sind die Messwerte.", ks, kh)
        self.sag("Glatte Trendlinien zeigen den Verlauf. Die schwarze Dose wird schneller warm.", [Create(fs), FadeIn(n[0])], [Create(fh), FadeIn(n[1])])
        self.sag("Dunkle, matte Flächen nehmen viel Strahlung auf. Helle und glänzende werfen viel zurück.", w[2], w[3])
        self.teil("Farbe klug wählen")
        r = [["Beispiel", "Grund"], ["schwarzer Sonnenkollektor", "nimmt viel Strahlung auf"], ["weißes Haus im Süden", "wirft Strahlung zurück"], ["silberne Rettungsdecke", "wirft Körperwärme zurück"]]; G, Z = tabelle(r, (0, .9), (5.9, 5.9), .8, 34)
        self.sag("Sonnenkollektoren sind schwarz, damit das Wasser heiß wird.", [G, *Z[0]], [*Z[1]])
        self.sag("In südlichen Ländern sind viele Häuser weiß. So bleiben sie kühler.", [*Z[2]])
        self.sag("Eine silberne Rettungsdecke wirft die Wärmestrahlung zum Körper zurück.", [*Z[3]])
        self.teil("Dämmen mit Luft")
        r = [["Hülle", "nach $20 min$", "Abkühlung"], ["ohne", "$50 °C$", "$20 °C$"], ["Zeitung", "$57 °C$", "$13 °C$"], ["Styropor", "$64 °C$", "$6 °C$"]]; G, Z = tabelle(r, (-2.3, .9), (2.1, 3, 2.9), .78, 34); Z = [[ph(a, 34, fett=i == 0).move_to(p) for a, p in zip(a_, b_)] for i, (a_, b_) in enumerate(zip(r, Z))]
        w = pz("Start:  $70 °C$", "Styropor dämmt", "am besten.", "Es enthält viel", "eingeschlossene Luft.", x=2.05, y=1.9, d=.85, g=34)
        self.sag("Drei Becher mit siebzig Grad Celsius heißem Wasser stehen zwanzig Minuten im Raum.", [G, *Z[0], w[0]], unter="Drei Becher mit 70 °C heißem Wasser stehen 20 Minuten im Raum.")
        self.sag("Ohne Hülle sinkt die Temperatur um zwanzig Grad Celsius, mit Styropor nur um sechs Grad Celsius.", [*Z[1]], [*Z[2]], [*Z[3], w[1], w[2]], unter="Ohne Hülle sinkt die Temperatur um 20 °C, mit Styropor nur um 6 °C.")
        self.sag("Styropor, Wolle und Federn enthalten viel eingeschlossene Luft. Luft leitet schlecht, und gefangen kann sie nicht strömen.", [w[3], w[4]])
        self.teil("Die Thermoskanne")
        ka = VGroup(RoundedRectangle(width=2.6, height=3.9, corner_radius=.3, color=DUNKEL, stroke_width=6, fill_color=WHITE, fill_opacity=1), RoundedRectangle(width=1.7, height=3.1, corner_radius=.24, color=GRAU, stroke_width=8, fill_color=WHITE, fill_opacity=1), RoundedRectangle(width=1.5, height=2.5, corner_radius=.2, stroke_width=0, fill_color=ROT, fill_opacity=.35).shift(DOWN * .2)).move_to(pt(-4.3, 0)); de = Rectangle(width=1.5, height=.55, color=DUNKEL, stroke_width=5, fill_color=BLAU, fill_opacity=.6).move_to(pt(-4.3, 2.05)); pl = [Line(pt(-1.5, y), pt(x, y2), color=DUNKEL, stroke_width=3) for y, x, y2 in ((1.5, -3.5, 2.05), (.2, -3.22, .2), (-1.1, -3.48, -1.1))]; w = pz("Deckel:  keine Konvektion nach oben", "leerer Raum:  keine Leitung", "Spiegel:  wirft Strahlung zurück", x=-1.3, y=1.5, d=1.3, g=36)
        self.sag("Eine Thermoskanne sperrt alle drei Wege. Der Deckel hält die warme Luft fest.", [ka, de], [pl[0], w[0]])
        self.sag("Zwischen den Wänden ist fast keine Luft. Dort wird kaum Wärme geleitet.", [pl[1], w[1]])
        self.sag("Die Innenwand ist verspiegelt und wirft die Strahlung zurück.", [pl[2], w[2]])
        self.heft("Gut gedämmt", "(1)  Tee kühlt ohne Hülle von $80 °C$ auf $55 °C$ ab,", "mit Wollschal auf $68 °C$. Berechne beide Abkühlungen.", "(2)  Begründe, warum eine dicke Daunenjacke warm hält.")
        self.sag("Jetzt du: Halte das Video an und schreibe in dein Heft.")
        self.denkpause()
        L = pz("ohne:  $80 - 55 = 25$,  mit Schal:  $80 - 68 = 12$", x=-5.6, y=-1.1, g=38) + pgut("Zwischen den Federn ist viel gefangene Luft.", y=-2.05, g=36)
        self.sag("Ohne Hülle sind es fünfundzwanzig Grad Celsius, mit Schal nur zwölf Grad Celsius.", L[0], unter="Ohne Hülle sind es 25 °C, mit Schal nur 12 °C.")
        self.sag("Zwischen den Daunen ist viel Luft gefangen. Sie leitet die Wärme schlecht weiter.", L[1])
        k, m = self.kasten("Aufnehmen und dämmen", "dunkel und matt:  nimmt viel Strahlung auf", "hell und glänzend:  wirft viel zurück", "Eingeschlossene Luft dämmt gut.")
        self.sag("Merke: Dunkle Flächen nehmen Strahlung gut auf, helle werfen sie zurück.", k, m[0], m[1])
        self.sag("Gute Dämmstoffe enthalten viel eingeschlossene Luft.", m[2], pause=.8)
