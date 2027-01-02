"""P11-2.2 Die Newtonschen Prinzipien"""
from physik import *


class P11_2_2(Physik):
    nummer, titel = "P11-2.2", "Die Newtonschen Prinzipien"
    kurz, code = "Drei Sätze für alle Bewegungen", "E93NC"

    def inhalt(self):
        groessen(F=KRAFT, m=ROT, a=GRUEN, v=BLAU, p=BLAU, t=LAENGE)
        self.teil("Das Trägheitsprinzip")
        w = pz("Ohne resultierende Kraft", "bleibt ein Körper in Ruhe", "oder bewegt sich gleichförmig geradeaus.", x=-5.6, y=1.8, d=.85, g=44); u = pz("Bremst der Bus, rutscht die Tasche weiter.", "Auf dem Eis gleitet der Puck fast ohne Ende.", x=-5.6, y=-1, d=.9, g=40)
        self.sag("Das erste Prinzip: Ohne resultierende Kraft ändert sich die Bewegung nicht.", w[0], w[1], w[2])
        self.sag("Bremst ein Bus, rutscht deine Tasche nach vorn. Niemand schiebt sie, sie bewegt sich einfach weiter.", u[0])
        self.sag("Für eine gleichmäßige Bewegung braucht man also keine Kraft, nur gegen die Reibung.", u[1])
        self.teil("Die Grundgleichung")
        f = pz("$F = m · a$", x=-5.6, y=1.8, g=56); w = pz("$1 N = 1 kg · 1 m/s²$", "Roller mit Kind:  $50 kg$, Schub $75 N$", "$a = 75 : 50 = 1,5$,  also $1,5 m/s²$", "doppelte Masse:  halbe Beschleunigung", x=-5.6, y=.6, d=.95, g=42, bis=6)
        self.sag("Das zweite Prinzip: Kraft ist Masse mal Beschleunigung.", f[0], w[0])
        self.sag("Ein Kind auf dem Roller, zusammen fünfzig Kilogramm, wird mit fünfundsiebzig Newton angeschoben. Die Beschleunigung ist eins Komma fünf.", w[1], w[2], unter="Ein Kind auf dem Roller, zusammen 50 Kilogramm, wird mit 75 Newton angeschoben. Die Beschleunigung ist 1,5.")
        self.sag("Bei doppelter Masse und gleicher Kraft ist sie nur halb so groß.", w[3])
        self.teil("Das Wechselwirkungsprinzip")
        def person(x, s): return VGroup(Circle(.3, color=DUNKEL, stroke_width=5, fill_color=WHITE, fill_opacity=1).move_to(pt(x, 1.5)), Line(pt(x, 1.2), pt(x, -.1), color=DUNKEL, stroke_width=7), Line(pt(x, .8), pt(x + .75 * s, .8), color=DUNKEL, stroke_width=6), Line(pt(x, -.1), pt(x - .3, -1), color=DUNKEL, stroke_width=6), Line(pt(x, -.1), pt(x + .3, -1), color=DUNKEL, stroke_width=6), Line(pt(x - .55, -1.05), pt(x + .55, -1.05), color=GRAU, stroke_width=8))
        A, B = person(-4.6, 1), person(-3, -1); q = [pfeil((-4.8, .35), (-6.3, .35), KRAFT, 9, .32), pfeil((-2.8, .35), (-1.3, .35), KRAFT, 9, .32)]; nn = [text(t, 34, DUNKEL, True).move_to(pt(x, 2.05)) for t, x in (("A", -4.6), ("B", -3))]; w = pz("A drückt B,", "B drückt A", "gleich stark", "in Gegenrichtung", "an verschiedenen Körpern", x=-.6, y=1.7, d=.9, g=40)
        self.sag("Das dritte Prinzip: Zwei stehen auf Skateboards. A drückt B weg.", [A, B, *nn])
        self.sag("Beide rollen los! Denn B drückt genauso stark zurück, in Gegenrichtung.", [*q, w[0], w[1]], w[2], w[3])
        self.sag("Kraft und Gegenkraft heben sich nicht auf, weil sie an verschiedenen Körpern angreifen.", w[4])
        self.teil("Ein Auto bremst")
        w = pz("$1200 kg$,  von $15 m/s$ auf $0$ in $3 s$", "$a = 15 : 3 = 5$,  also $5 m/s²$", "$F = 1200 · 5 = 6000$,  also $6000 N$", "Dich bremst der Gurt.", x=-5.6, y=1.7, d=1.05, g=42, bis=6)
        self.sag("Ein Auto bremst in drei Sekunden von fünfzehn Metern pro Sekunde bis zum Stillstand.", w[0], w[1], unter="Ein Auto bremst in 3 Sekunden von 15 Metern pro Sekunde bis zum Stillstand.")
        self.sag("Die Bremskraft ist sechstausend Newton.", w[2], unter="Die Bremskraft ist 6000 Newton.")
        self.sag("Sie bremst aber nur das Auto. Dein Körper würde weiterfliegen, wenn dich der Gurt nicht hielte.", w[3])
        self.teil("Der Impuls")
        w = pz("Impuls:  $p = m · v$", "$F = Δp : Δt$", "Ball:  $0,4 kg$ auf $20 m/s$,  $p = 0,4 · 20 = 8$", "Schuss dauert $0,01 s$:  $F = 8 : 0,01 = 800$", "also $800 N$", x=-5.6, y=1.8, d=.95, g=42, bis=6)
        self.sag("Masse mal Geschwindigkeit heißt Impuls. Eine Kraft ändert ihn.", w[0], w[1])
        self.sag("Ein ruhender Fußball bekommt den Impuls acht.", w[2], unter="Ein ruhender Fußball bekommt den Impuls 8.")
        self.sag("Der Fuß berührt ihn nur eine hundertstel Sekunde. Die Kraft ist im Mittel achthundert Newton.", w[3], w[4], unter="Der Fuß berührt ihn nur eine hundertstel Sekunde. Die Kraft ist im Mittel 800 Newton.")
        self.heft("Newton anwenden", "(1)  Ein Zug ($200000 kg$) beschleunigt mit $0,5 m/s²$.", "Berechne die Kraft.", "(2)  Nenne das Prinzip: Beim Rudern drückt das Paddel", "Wasser nach hinten.")
        self.sag("Jetzt du: Halte das Video an und schreibe in dein Heft.")
        self.denkpause()
        L = pz("$F = 200000 · 0,5 = 100000$,  also $100 kN$", "Wechselwirkung:  Das Wasser drückt das Boot nach vorn.", x=-5.6, y=-1.5, d=.85, g=38, bis=5.2)
        self.sag("Es sind einhunderttausend Newton, also einhundert Kilonewton.", L[0], unter="Es sind 100000 Newton, also 100 Kilonewton.")
        self.sag("Das ist die Wechselwirkung. Das Wasser drückt zurück und damit das Boot nach vorn.", L[1])
        k, m = self.kasten("Die drei Prinzipien", "Trägheit:  ohne Kraft keine Änderung", "$F = m · a$", "Kraft gleich Gegenkraft, an zwei Körpern")
        self.sag("Merke: Ohne Kraft ändert sich keine Bewegung. Kraft ist Masse mal Beschleunigung.", k, m[0], m[1])
        self.sag("Und zu jeder Kraft gibt es eine gleich große Gegenkraft.", m[2], pause=.8)
