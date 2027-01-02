"""P9-4.2 Wärmetransport in der Technik"""
from physik import *


class P9_4_2(Physik):
    nummer, titel = "P9-4.2", "Wärmetransport in der Technik"
    kurz, code = "Leitung, Konvektion, Strahlung", "AC9R7"

    def inhalt(self):
        self.teil("Drei Wege")
        to = VGroup(Rectangle(width=1.5, height=1.1, color=DUNKEL, stroke_width=5, fill_color=ROT, fill_opacity=1).move_to(pt(-5.6, 1.7)), Rectangle(width=2.6, height=.35, color=DUNKEL, stroke_width=4, fill_color=GRAU, fill_opacity=1).move_to(pt(-3.55, 1.7))); p1 = pfeil((-4.6, 1.2), (-2.5, 1.2), ROT, 7, .26); hz = Rectangle(width=1.9, height=.5, color=DUNKEL, stroke_width=5, fill_color=ROT, fill_opacity=1).move_to(pt(-4.5, -.9)); p2 = [CurvedArrow(pt(x, -.55), pt(x + d, .55), angle=-d, color=ROT, stroke_width=6, tip_length=.22) for x, d in ((-5, -.5), (-4.5, .001), (-4, .5))]; so = Circle(.42, color=DUNKEL, stroke_width=4, fill_color=GELB, fill_opacity=1).move_to(pt(-5.6, -2.4)); p3 = [pfeil((-4.9, -2.4 + d), (-2.9, -2.4 + d), ROT, 5, .22) for d in (-.25, .25)]; w = pz("Leitung:  von Teilchen zu Teilchen", "Konvektion:  warme Luft oder", "warmes Wasser strömt mit", "Strahlung:  auch durch leeren Raum", x=-1.7, y=1.7, d=1, g=38, bis=5.2); w[1].shift(DOWN * .7); w[2].shift(DOWN * .4); w[3].shift(DOWN * 1.1)
        self.sag("Thermische Energie geht von selbst immer von warm nach kalt. Dafür gibt es drei Wege.")
        self.sag("Erstens die Leitung: Der Pfannenstiel wird heiß, weil die Teilchen ihre Bewegung weitergeben. Sie selbst bleiben am Ort.", [to, p1, w[0]])
        self.sag("Zweitens die Konvektion: Warme Luft steigt auf und nimmt die Energie mit.", [hz, *p2, w[1], w[2]])
        self.sag("Drittens die Strahlung. Sie kommt sogar durch den leeren Weltraum, zum Beispiel von der Sonne.", [so, *p3, w[3]])
        self.teil("Gute und schlechte Leiter")
        r = [["gut", "schlecht"], ["Silber, Kupfer", "Holz, Kork"], ["Aluminium", "Kunststoff"], ["Eisen", "ruhende Luft"]]; G, Z = tabelle(r, (0, .9), (4.6, 4.6), .85, 38); w = pz("Topf:  Boden aus Metall, Griff aus Kunststoff", "Pullover:  hält Luft fest", x=-5.6, y=-1.4, d=.95, g=42)
        self.sag("Metalle leiten Wärme gut. Holz, Kunststoff und vor allem ruhende Luft leiten schlecht.", [G, *Z[0]], [Z[1][0], Z[2][0], Z[3][0]], [Z[1][1], Z[2][1], Z[3][1]])
        self.sag("Ein Topf nutzt beides: unten Metall, am Griff Kunststoff.", w[0])
        self.sag("Ein Pullover heizt nicht. Er hält nur die Luft um dich herum fest.", w[1])
        self.teil("Die Thermoskanne")
        ka = VGroup(RoundedRectangle(width=2.8, height=4, corner_radius=.3, color=DUNKEL, stroke_width=7, fill_color=WHITE, fill_opacity=1).move_to(pt(-4.6, -.2)), RoundedRectangle(width=2, height=3.3, corner_radius=.25, color=GRAU, stroke_width=9, fill_color="#c98a55", fill_opacity=1).move_to(pt(-4.6, -.1)), Rectangle(width=1.5, height=.75, color=DUNKEL, stroke_width=5, fill_color=GELB, fill_opacity=1).move_to(pt(-4.6, 1.75))); li = [Line(pt(*a), pt(*b), color=DUNKEL, stroke_width=3) for a, b in (((-3.85, 1.75), (-1.9, 1.75)), ((-3.4, .5), (-1.9, .5)), ((-3.6, -.9), (-1.9, -.9)))]; w = [*pz("Stopfen:  gegen Konvektion", x=-1.7, y=1.75, g=38), *pz("Vakuum:  gegen Leitung", "und Konvektion", x=-1.7, y=.5, d=.65, g=38), *pz("Spiegel:  gegen Strahlung", x=-1.7, y=-.9, g=38)]
        self.sag("Eine Thermoskanne sperrt alle drei Wege.", ka)
        self.sag("Der Stopfen hält die warme Luft drin.", [li[0], w[0]])
        self.sag("Zwischen den zwei Wänden ist fast nichts, ein Vakuum. Ohne Teilchen gibt es keine Leitung und keine Konvektion.", [li[1], w[1], w[2]])
        self.sag("Die verspiegelte Wand wirft die Strahlung zurück.", [li[2], w[3]])
        self.teil("Ein Haus spart Energie")
        r = [["Bauteil", "Was hilft?", "Weg"], ["Wand", "Dämmung mit viel Luft", "Leitung"], ["Fenster", "drei Scheiben mit Gas", "Leitung"], ["Tür", "Dichtung", "Konvektion"], ["Dach", "Kollektor heizt Wasser", "Strahlung"]]; G, Z = tabelle(r, (0, .4), (2.4, 6, 2.9), .85, 36)
        self.sag("Genauso hält ein Haus die Wärme. Die Dämmung besteht fast nur aus eingeschlossener Luft.", [G, *Z[0]], [*Z[1]])
        self.sag("Gute Fenster haben drei Scheiben mit Gas dazwischen.", [*Z[2]])
        self.sag("Dichtungen verhindern, dass warme Luft entweicht.", [*Z[3]])
        self.sag("Und auf dem Dach fängt ein Kollektor die Strahlung der Sonne ein.", [*Z[4]])
        self.heft("Wärme im Alltag", "(1)  Gib den Weg an: Löffel in heißer Suppe,", "Händewärmen am Feuer, Föhn trocknet Haare.", "(2)  Erkläre, warum Vögel im Winter ihr Gefieder aufplustern.")
        self.sag("Jetzt du: Halte das Video an und schreibe in dein Heft.")
        self.denkpause()
        L = pz("Leitung,  Strahlung,  Konvektion", x=-5.6, y=-1.2, g=38) + pz("Zwischen den Federn ist viel ruhende Luft.", "Sie leitet schlecht.", x=-5.6, y=-2, d=.7, g=38)
        self.sag("Im Löffel ist es Leitung, am Feuer Strahlung, beim Föhn Konvektion.", L[0])
        self.sag("Zwischen den Federn sitzt dann mehr Luft, und die leitet Wärme schlecht.", L[1], L[2])
        k, m = self.kasten("Wärmetransport", "Leitung:  von Teilchen zu Teilchen", "Konvektion:  Stoff strömt mit", "Strahlung:  auch durch leeren Raum")
        self.sag("Merke: Energie geht von warm nach kalt, durch Leitung, Konvektion oder Strahlung.", k, m[0], m[1], m[2])
        self.sag("Wer Wärme halten will, muss alle drei Wege bremsen.", pause=.8)
