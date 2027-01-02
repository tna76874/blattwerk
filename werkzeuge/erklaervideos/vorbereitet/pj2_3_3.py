"""PJ2-3.3 Quantenobjekte am Doppelspalt"""
from physik import *


class PJ2_3_3(Physik):
    nummer, titel = "PJ2-3.3", "Quantenobjekte am Doppelspalt"
    kurz, code = "Einzelne Treffer, gemeinsames Muster", "DJR97"

    def inhalt(self):
        groessen(P=Y_)
        import random
        self.teil("Ein Elektron nach dem anderen")
        zu = random.Random(4); dicht = lambda x: np.cos(np.pi * x / 1.1) ** 2 * np.exp(-(x / 1.9) ** 2)
        def treffer(n):
            Q = []
            while len(Q) < n:
                x, y = zu.uniform(-2.4, 2.4), zu.uniform(-1.2, 1.2)
                if zu.random() < dicht(x): Q.append((x, y))
            return Q
        TT = treffer(620); sc = Rectangle(width=5.1, height=2.7, color=DUNKEL, stroke_width=4, fill_color=WHITE, fill_opacity=1).move_to(pt(-3.9, .5)); pu = [Dot(pt(-3.9 + x, .5 + y), .035, color=STROM).set_z_index(2) for x, y in TT]; G1, G2, G3 = VGroup(*pu[:12]), VGroup(*pu[12:120]), VGroup(*pu[120:])
        w = pz("12 Elektronen:  scheinbar Zufall", "120 Elektronen:  etwas ist zu ahnen", "über 600:  deutliche Streifen", "Es ist immer nur eines unterwegs.", x=-1, y=1.6, d=.95, g=36)
        self.sag("Elektronen fliegen einzeln durch einen Doppelspalt. Jedes trifft an genau einer Stelle auf.", sc, [FadeIn(G1), FadeIn(w[0])])
        self.sag("Nach vielen Treffern ahnt man etwas.", [FadeIn(G2), FadeIn(w[1])])
        self.sag("Nach Hunderten ist das Interferenzmuster deutlich zu sehen.", [FadeIn(G3), FadeIn(w[2])])
        self.sag("Dabei war immer nur ein einziges Elektron unterwegs. Sie beeinflussen sich also nicht gegenseitig.", w[3])
        self.teil("Weder Kugel noch Welle")
        R = [["", "Kugel", "Wasserwelle", "Elektron"], ["Nachweis", "an einem Ort", "verteilt", "an einem Ort"], ["Muster", "zwei Haufen", "Streifen", "Streifen"]]; G, Z = tabelle([[""] * 4] * 3, (-.4, 1), (2.4, 3, 3, 3), .9, 34); Z = [[ph(t, 34, fett=i == 0 or j == 0).move_to(G[i * 4 + j]) if t else VGroup() for j, t in enumerate(r)] for i, r in enumerate(R)]
        w = pz("Quantenobjekte:  Photonen, Elektronen, Atome", "Sie passen in keines der beiden alten Bilder.", x=-5.6, y=-1, d=.9, g=38)
        self.sag("Vergleichen Sie mit Bekanntem. Kugeln landen hinter den beiden Spalten, Wasserwellen bilden Streifen.", [G, *[q for q in Z[0] if len(q)], *[Z[i][0] for i in (1, 2)]], [*[Z[i][j] for i in (1, 2) for j in (1, 2)]])
        self.sag("Elektronen treffen einzeln auf wie Kugeln und bilden doch Streifen wie Wellen.", [Z[1][3], Z[2][3]])
        self.sag("Solche Objekte nennt man Quantenobjekte. Auch Licht verhält sich so.", w[0], w[1])
        self.teil("Was lässt sich vorhersagen?")
        D = Diagramm((-2.4, 2.4, 1.2), (0, 1, 1), ("Ort", "$P$"), (-6.1, -1.4), 4.8, 3, gitter=False, zahlen=(False, False)); D[-2].next_to(D.p(2.4, 0), DOWN, buff=.15); kv = D.kurve(dicht, farbe=Y_, n=240)
        w = pz("einzelner Treffer:  nicht vorhersagbar", "Wahrscheinlichkeit $P$:  genau bekannt", "Maximum:  viele Treffer", "Minimum:  fast keine", "viele Treffer zeigen die Kurve", x=-.6, y=1.9, d=.92, g=36)
        self.sag("Wo das nächste Elektron landet, kann niemand vorhersagen. Das liegt nicht an schlechten Geräten.", w[0])
        self.sag("Genau bekannt ist aber die Wahrscheinlichkeit für jeden Ort.", [D, kv, w[1]])
        self.sag("In den Maxima ist sie groß, in den Minima fast null. Viele Treffer machen die Kurve sichtbar.", [w[2], w[3]], w[4])
        self.teil("Welcher Weg?")
        w = pz("Detektor an den Spalten:", "Man weiß, durch welchen Spalt es flog.", "Dann verschwinden die Streifen!", "Komplementarität:  Weg bekannt oder Muster sichtbar,", "nie beides zugleich", x=-5.6, y=1.9, d=.95, g=40)
        self.sag("Kann man nicht einfach nachsehen, durch welchen Spalt das Elektron fliegt?", w[0], w[1])
        self.sag("Das geht. Aber sobald der Weg feststeht, verschwinden die Streifen.", w[2])
        self.sag("Das heißt Komplementarität: Entweder kennt man den Weg, oder man sieht das Muster. Beides zusammen gibt es nicht.", [w[3], w[4]])
        self.heft("In das mittlere Maximum trifft ein Elektron mit $<P|20 %>$.", "(1)  Berechnen Sie die erwarteten Treffer bei 5000 Elektronen.", "(2)  Beurteilen Sie:  „Das nächste Elektron trifft sicher dort.“", "(3)  Beschreiben Sie das Bild mit Detektoren am Spalt.")
        self.sag("Jetzt Sie: Unterscheiden Sie zwischen einem und vielen Elektronen. Halten Sie das Video dafür an.")
        self.denkpause()
        L = pgut("$0,2 · 5000 = 1000$,  ungefähr", "falsch:  nur wahrscheinlich, nicht sicher", "keine feinen Streifen mehr", y=-.95, d=.9, g=36)
        self.sag("Zu erwarten sind etwa eintausend Treffer. Kleine Abweichungen sind normal.", L[0], unter="Zu erwarten sind etwa 1000 Treffer. Kleine Abweichungen sind normal.")
        self.sag("Für ein einzelnes Elektron gibt es nur eine Wahrscheinlichkeit, keine Gewissheit.", L[1])
        self.sag("Mit Detektoren kennt man den Weg. Die Streifen verschwinden.", L[2])
        k, m = self.kasten("Quantenobjekte", "einzeln nachweisbar, gemeinsam ein Muster", "Vorhersage nur mit Wahrscheinlichkeiten", "Weg bekannt:  kein Interferenzmuster")
        self.sag("Merke: Quantenobjekte sind weder Kugeln noch Wellen.", k, m[0], m[1])
        self.sag("Kennt man den Weg, verschwindet die Interferenz.", m[2], pause=.8)
