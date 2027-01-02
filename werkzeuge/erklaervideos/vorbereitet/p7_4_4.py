"""P7-4.4 Energie sinnvoll nutzen"""
from physik import *


class P7_4_4(Physik):
    nummer, titel = "P7-4.4", "Energie sinnvoll nutzen"
    kurz, code = "Mit weniger dasselbe erreichen", "D4NXR"

    def inhalt(self):
        groessen(E=ROT, t=LAENGE, T=KRAFT)
        self.teil("Was heißt Energie sparen?")
        w = pz("mit weniger Energie dasselbe erreichen", "oder überlegen:  Brauche ich das wirklich?", "elektrische Energie:  in Kilowattstunden", "Auf der Stromrechnung steht kWh.", x=-5.6, y=1.7, d=1.1, g=42)
        self.sag("Energie verschwindet nicht. Trotzdem sollten wir sparsam mit ihr umgehen, denn wertvolle Energie wird oft zu nutzloser Wärme.", w[0])
        self.sag("Sparen heißt: mit weniger Energie dasselbe erreichen. Oder überlegen, was du wirklich brauchst.", w[1])
        self.sag("Elektrische Energie misst man zu Hause in Kilowattstunden.", w[2], w[3])
        self.teil("Kochen mit Deckel")
        def topf(x, d): return VGroup(Rectangle(width=2.2, height=1.1, stroke_width=0, fill_color=BLAU, fill_opacity=.3).move_to(pt(x, -.75)), VMobject(color=DUNKEL, stroke_width=7).set_points_as_corners([pt(x - 1.1, .35), pt(x - 1.1, -1.3), pt(x + 1.1, -1.3), pt(x + 1.1, .35)]), Line(pt(x - 1.35, -1.5), pt(x + 1.35, -1.5), color=ROT, stroke_width=12), *([VMobject(color=DUNKEL, stroke_width=7).set_points_smoothly([pt(x - 1.2, .42), pt(x, .72), pt(x + 1.2, .42)]), Dot(pt(x, .86), .11, color=DUNKEL)] if d else [VMobject(color=GRAU, stroke_width=5).set_points_smoothly([pt(x + a, .1), pt(x + a + .14, .55), pt(x + a - .08, 1), pt(x + a + .1, 1.5)]) for a in (-.6, 0, .6)]))
        a, b = topf(-4.6, False), topf(-1.4, True); n = [ph(t, 30).move_to(pt(x, -1.95)) for x, t in ((-4.6, "$10 min$"), (-1.4, "$7 min$"))]
        w = pz("je Minute $0,03 kWh$", "ohne:  $10 · 0,03 = 0,3$", "mit:  $7 · 0,03 = 0,21$", "gespart:  $0,09 kWh$", x=.7, y=1.5, d=1, g=38)
        self.sag("Nudelwasser kocht ohne Deckel nach zehn Minuten, mit Deckel schon nach sieben Minuten.", [a, n[0]], [b, n[1]], unter="Nudelwasser kocht ohne Deckel nach 10 min, mit Deckel schon nach 7 min.")
        self.sag("Die Herdplatte braucht in jeder Minute null Komma null drei Kilowattstunden.", w[0], unter="Die Herdplatte braucht in jeder Minute 0,03 kWh.")
        self.sag("Ohne Deckel sind das null Komma drei Kilowattstunden, mit Deckel nur null Komma zwei eins Kilowattstunden.", w[1], w[2], unter="Ohne Deckel sind das 0,3 kWh, mit Deckel nur 0,21 kWh.")
        self.sag("Du sparst null Komma null neun Kilowattstunden. Der Deckel hält heiße Luft und Dampf im Topf.", w[3], unter="Du sparst 0,09 kWh. Der Deckel hält heiße Luft und Dampf im Topf.")
        self.teil("Richtig lüften")
        D = Diagramm((0, 60, 10), (12, 24, 2), ("Zeit in min", "Temperatur in °C"), (-5.7, -2.2), 5.6, 4.2); k1 = D.kurve(lambda x: 15 + 7 * np.exp(-x / 25), 0, 60, DUNKEL); k2 = VMobject(color=ROT, stroke_width=6).set_points_as_corners([D.p(x, 22 - 1.3 * x if x < 5 else 21.6 - 6.1 * np.exp(-(x - 5) / 7)) for x in np.linspace(0, 60, 181)]); n = [ph("gekippt", 30).move_to(D.p(47, 15.0)), text("stoßlüften", 30, ROT).move_to(D.p(38, 22.4))]
        w = pz("gekippt:  Wände kühlen aus", "stoßlüften:  nur die Luft", "wird getauscht", "$5 min$ weit öffnen,", "Heizung solange zu", x=.8, y=1.6, d=.9, g=34)
        self.sag("Im Winter steht ein Fenster eine Stunde lang gekippt. Der Raum wird immer kälter, auch die Wände kühlen aus.", D, [Create(k1), FadeIn(n[0]), FadeIn(w[0])])
        self.sag("Beim Stoßlüften ist das Fenster nur fünf Minuten weit offen. Es wird kurz kalt, aber schnell wieder warm.", [Create(k2), FadeIn(n[1])], unter="Beim Stoßlüften ist das Fenster nur 5 min weit offen. Es wird kurz kalt, aber schnell wieder warm.")
        self.sag("Getauscht wird nämlich nur die Luft. Wände und Möbel bleiben warm.", [w[1], w[2]])
        self.sag("Drehe dabei die Heizung ab.", [w[3], w[4]])
        self.teil("Der Schulweg")
        w = pz("Auto:  $0,6 kWh$ für $1$ Kilometer", "E-Bike:  $0,01 kWh$ für $1$ Kilometer", "$0,6 : 0,01 = 60$", "Das Auto braucht $60$-mal so viel.", x=-5.6, y=1.7, d=1.1, g=42)
        self.sag("Ein Auto braucht für einen Kilometer etwa null Komma sechs Kilowattstunden, ein E-Bike nur etwa null Komma null eins Kilowattstunden.", w[0], w[1], unter="Ein Auto braucht für einen Kilometer etwa 0,6 kWh, ein E-Bike nur etwa 0,01 kWh.")
        self.sag("Das Auto braucht also rund sechzig Mal so viel. Es bewegt ja auch viel mehr Masse als nur dich.", w[2], w[3], unter="Das Auto braucht also rund 60 Mal so viel. Es bewegt ja auch viel mehr Masse als nur dich.")
        self.heft("Teewasser", "Ein Kocher braucht für $1$ Liter Wasser $0,12 kWh$.", "(1)  Du brauchst nur einen Viertelliter. Berechne die Energie.", "(2)  Nenne zwei Spartipps für dein Zimmer.")
        self.sag("Jetzt du: Halte das Video an und schreibe in dein Heft.")
        self.denkpause()
        L = pz("$0,12 kWh : 4 = 0,03 kWh$", x=-5.6, y=-1.1) + pgut("Licht aus,  stoßlüften,  Geräte ganz aus", y=-2.05, g=38)
        self.sag("Ein Viertel des Wassers braucht ungefähr ein Viertel der Energie, also null Komma null drei Kilowattstunden.", L[0], unter="Ein Viertel des Wassers braucht ungefähr ein Viertel der Energie, also 0,03 kWh.")
        self.sag("Schalte zum Beispiel das Licht aus und lüfte kurz und kräftig.", L[1])
        k, m = self.kasten("Energie sinnvoll nutzen", "mit weniger Energie dasselbe erreichen", "Deckel drauf, kurz stoßlüften, Geräte ganz aus", "kleine Wege ohne Auto")
        self.sag("Merke: Sparen heißt, mit weniger Energie dasselbe zu erreichen.", k, m[0])
        self.sag("Schon kleine Gewohnheiten helfen.", m[1], m[2], pause=.8)
