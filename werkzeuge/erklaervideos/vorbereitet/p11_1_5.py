"""P11-1.5 Die Kreisbewegung"""
from physik import *


class P11_1_5(Physik):
    nummer, titel = "P11-1.5", "Die Kreisbewegung"
    kurz, code = "Gleich schnell und doch beschleunigt", "C7RNP"

    def inhalt(self):
        groessen(v=GRUEN, r=LAENGE, T=BLAU, f=ROT)
        self.teil("Immer im Kreis")
        M = (-3.9, -.1); kr = Circle(1.9, color=DUNKEL, stroke_width=4).move_to(pt(*M)); mi = Dot(pt(*M), .08, color=DUNKEL); P = [(M[0] + 1.9 * np.cos(a), M[1] + 1.9 * np.sin(a), a) for a in (0, TAU / 3, 2 * TAU / 3)]; ku = [Circle(.17, color=DUNKEL, stroke_width=3, fill_color=GRAU, fill_opacity=1).move_to(pt(x, y)) for x, y, a in P]; vp = [pfeil((x, y), (x - 1.3 * np.sin(a), y + 1.3 * np.cos(a)), GRUEN, 8, .28) for x, y, a in P]; ra = Line(pt(*M), pt(P[0][0], P[0][1]), color=LAENGE, stroke_width=5); rn = ph("$r$", 38).move_to(pt(M[0] + .9, M[1] + .3)); w = pz("$T$:  Zeit für einen Umlauf", r"$f = \dfrac{1}{T}$:  Umläufe je Sekunde", r"$v = \dfrac{2 · π · r}{T}$:  Bahngeschwindigkeit", "Pfeil immer tangential", x=-.7, y=1.6, d=1.2, g=38)
        self.sag("Ein Körper bewegt sich gleichmäßig auf einem Kreis. Die Periodendauer ist die Zeit für einen Umlauf.", [kr, mi, ku[0], ra, rn], w[0])
        self.sag("Die Frequenz sagt, wie viele Umläufe er in einer Sekunde schafft.", w[1])
        self.sag("In einer Periode legt er den ganzen Umfang zurück. Daraus folgt die Bahngeschwindigkeit.", w[2])
        self.sag("Der Pfeil der Geschwindigkeit steht immer senkrecht zum Radius. Er ist gleich lang, aber seine Richtung ändert sich ständig.", [*ku[1:], *vp, w[3]])
        self.teil("Auf dem Riesenrad")
        w = pz("$r = 25 m$,  ein Umlauf dauert $200 s$", "$f = 1 : 200 = 0,005$,  also $0,005 Hz$", r"$v = \dfrac{2 · π · 25}{200} ≈ 0,79$", "also etwa $0,79 m/s$, gemütliches Gehen", x=-5.6, y=1.7, d=1.1, g=42, bis=6)
        self.sag("Ein Riesenrad mit fünfundzwanzig Metern Radius dreht sich in zweihundert Sekunden einmal.", w[0], unter="Ein Riesenrad mit 25 Metern Radius dreht sich in 200 Sekunden einmal.")
        self.sag("Die Frequenz ist sehr klein: null Komma null null fünf Hertz.", w[1], unter="Die Frequenz ist sehr klein: 0,005 Hertz.")
        self.sag("Die Gondel bewegt sich mit etwa null Komma acht Metern pro Sekunde.", w[2], w[3], unter="Die Gondel bewegt sich mit etwa 0,8 Metern pro Sekunde.")
        self.teil("Innen oder außen?")
        M = (-3.9, -.1); ks = [Circle(a, color=GRAU, stroke_width=4).move_to(pt(*M)) for a in (1, 2)]; st = Line(pt(*M), pt(M[0] + 2, M[1]), color=DUNKEL, stroke_width=5); pu = [Circle(.17, color=DUNKEL, stroke_width=3, fill_color=f_, fill_opacity=1).move_to(pt(M[0] + a, M[1])) for a, f_ in ((1, WHITE), (2, GRAU))]; vp = [pfeil((M[0] + a, M[1]), (M[0] + a, M[1] + .85 * a), GRUEN, 8, .28) for a in (1, 2)]; w = pz("gleiche Periodendauer", "außen:  doppelter Radius", "doppelter Weg", "doppelte Geschwindigkeit", x=-.7, y=1.6, d=1, g=42)
        self.sag("Zwei Kinder sitzen auf einer Drehscheibe, eines innen, eines außen.", [*ks, st, *pu])
        self.sag("Beide brauchen für einen Umlauf gleich lang.", w[0])
        self.sag("Außen ist der Kreis doppelt so groß, also ist auch die Geschwindigkeit doppelt so groß.", [*vp, w[1]], w[2], w[3])
        self.teil("Umdrehungen pro Minute")
        w = pz("Ein Ventilator macht $900$ Umdrehungen in der Minute.", "$f = 900 : 60 = 15$,  also $15 Hz$", "$T = 1 : 15 ≈ 0,067$,  also etwa $0,067 s$", "Lässt etwas los, fliegt es tangential geradeaus.", x=-5.6, y=1.7, d=1.05, g=42, bis=6)
        self.sag("Bei Maschinen steht oft die Drehzahl pro Minute. Teile durch sechzig, dann hast du Hertz.", w[0], w[1], unter="Bei Maschinen steht oft die Drehzahl pro Minute. Teile durch 60, dann hast du Hertz.")
        self.sag("Der Kehrwert ist die Periodendauer.", w[2])
        self.sag("Löst sich etwas vom Kreis, fliegt es geradeaus in Richtung des Pfeils weiter, nicht nach außen.", w[3])
        self.heft("Das Fahrrad", "Ein Rad ($r = 0,35 m$) dreht sich in $0,4 s$ einmal.", "(1)  Berechne $f$.", "(2)  Berechne $v$ in m/s und km/h.")
        self.sag("Jetzt du: Halte das Video an und rechne in deinem Heft.")
        self.denkpause()
        L = pz("$f = 1 : 0,4 = 2,5$,  also $2,5 Hz$", "$v = 2 · π · 0,35 : 0,4 ≈ 5,5$,  also $5,5 m/s ≈ 20 km/h$", x=-5.6, y=-1, d=.95, g=38, bis=5.2)
        self.sag("Die Frequenz ist zwei Komma fünf Hertz.", L[0], unter="Die Frequenz ist 2,5 Hertz.")
        self.sag("Die Geschwindigkeit ist fünf Komma fünf Meter pro Sekunde, also etwa zwanzig Kilometer pro Stunde.", L[1], unter="Die Geschwindigkeit ist 5,5 Meter pro Sekunde, also etwa 20 Kilometer pro Stunde.")
        k, m = self.kasten("Kreisbewegung", "$f = 1 : T$", "$v = 2 · π · r : T$", "Betrag von $v$ gleich, Richtung ändert sich")
        self.sag("Merke: Frequenz ist eins durch Periodendauer.", k, m[0], unter="Merke: Frequenz ist 1 durch Periodendauer.")
        self.sag("Die Bahngeschwindigkeit ist Umfang durch Periodendauer. Ihre Richtung ändert sich ständig.", m[1], m[2], pause=.8)
