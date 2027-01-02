"""P7-4.1 Energie geht auf Reisen"""
from physik import *


class P7_4_1(Physik):
    nummer, titel = "P7-4.1", "Energie geht auf Reisen"
    kurz, code = "Woher sie kommt, wohin sie geht", "H44XK"

    def inhalt(self):
        def kette(y, K_, P_, g=32, b=2.9):
            n = len(K_); d = 4.7 if n == 3 else 5.5; x0 = -d * (n - 1) / 2; X = [x0 + d * i for i in range(n)]
            ks = [VGroup(RoundedRectangle(width=b, height=.95, corner_radius=.14, color=DUNKEL, stroke_width=4, fill_color=WHITE, fill_opacity=1).move_to(pt(x, y)), text(t, g, DUNKEL, True).move_to(pt(x, y))) for x, t in zip(X, K_)]
            return ks, [VGroup(pfeil((a + b / 2 + .08, y), (c - b / 2 - .08, y), ROT, 9, .28), text(t, 28, ROT).move_to(pt((a + c) / 2, y + .76))) for a, c, t in zip(X, X[1:], P_)]

        groessen(E=ROT, t=LAENGE)
        self.teil("Wozu brauchst du Energie?")
        w = pz("bewegen:  Auto, Fahrrad, du selbst", "erwärmen:  Herd, Heizung", "beleuchten:  Lampe, Handy", "Einheit:  Joule,  $1000 J = 1 kJ$", x=-5.6, y=1.7, d=1.1, g=42)
        self.sag("Du brauchst Energie, um etwas zu bewegen, zu erwärmen oder zu beleuchten.", w[0], w[1], w[2])
        self.sag("Man misst sie in Joule. Eintausend Joule sind ein Kilojoule.", w[3], unter="Man misst sie in Joule. 1000 J sind ein Kilojoule.")
        self.teil("Die Energiekette")
        ks, pf = kette(1.3, ("Batterie", "Lampe", "Umgebung"), ("elektrisch", "Licht, Wärme")); k2, p2 = kette(-1, ("Nahrung", "Mensch", "Fahrrad"), ("chemisch", "Bewegung"))
        self.sag("In einer Taschenlampe geht die Energie auf Reisen. Aus der Batterie kommt sie elektrisch in die Lampe.", ks[0], [pf[0], ks[1]])
        self.sag("Von dort geht sie als Licht und Wärme in die Umgebung.", [pf[1], ks[2]])
        self.sag("So ein Bild heißt Energieübertragungskette. Kästen sind die Körper, Pfeile zeigen die Energie.")
        self.sag("Beim Radfahren kommt die Energie aus deiner Nahrung.", k2[0], [p2[0], k2[1]], [p2[1], k2[2]])
        self.teil("Geht Energie verloren?")
        bo = Line(pt(-6, -1.2), pt(.4, -1.2), color=DUNKEL, stroke_width=7); H = (3, 2.1, 1.45, .95); x0 = -5.6; bg = []; x = x0
        for i, h in enumerate(H):
            b_ = .55 * np.sqrt(h); bg.append(FunctionGraph(lambda u, h=h, c=x + (0 if i == 0 else b_), b_=b_: -1 + h * (1 - ((u - c) / b_) ** 2), x_range=[x, x + b_ * (1 if i == 0 else 2)], color=X_, stroke_width=5)); x += b_ * (1 if i == 0 else 2)
        ba = Dot(pt(x0, 2), .2, color=ROT)
        w = pz("Der Ball springt", "immer niedriger.", "Ball, Boden und Luft", "werden etwas wärmer.", "Energie bleibt erhalten.", x=1.1, y=1.7, d=.9, g=36)
        self.sag("Lässt du einen Ball fallen, springt er immer niedriger. Ist die Energie weg?", [bo, ba], [*[Create(b_) for b_ in bg], FadeIn(w[0]), FadeIn(w[1])])
        self.sag("Nein. Ball, Boden und Luft sind ein kleines bisschen wärmer geworden.", [w[2], w[3]])
        self.sag("Energie entsteht nicht aus dem Nichts und verschwindet nicht. Sie bleibt erhalten.", w[4])
        self.teil("Energie aus dem Essen")
        w = pz("Banane:  etwa $400 kJ$", "$10 min$ Radfahren:  etwa $160 kJ$", "$400 : 160 = 2,5$", "$2,5 · 10 min = 25 min$", x=-5.6, y=1.7, d=1.1, g=42)
        self.sag("Eine Banane liefert dir etwa vierhundert Kilojoule. Zehn Minuten Radfahren brauchen etwa einhundertsechzig Kilojoule.", w[0], w[1], unter="Eine Banane liefert dir etwa 400 kJ. Zehn Minuten Radfahren brauchen etwa 160 kJ.")
        self.sag("Teile: vierhundert durch einhundertsechzig sind zwei Komma fünf.", w[2], unter="Teile: 400 durch 160 sind 2,5.")
        self.sag("Die Banane reicht also für ungefähr fünfundzwanzig Minuten auf dem Rad.", w[3], unter="Die Banane reicht also für ungefähr 25 min auf dem Rad.")
        self.heft("Der Föhn", "(1)  Zeichne die Energiekette:  Steckdose, Föhn, Haare.", "Beschrifte auch die Pfeile.", "(2)  Beurteile: „Ist der Akku leer,", "dann ist die Energie verschwunden.“")
        self.sag("Jetzt du: Halte das Video an und schreibe in dein Heft.")
        self.denkpause()
        ks, pf = kette(-1.75, ("Steckdose", "Föhn", "Haare"), ("elektrisch", "Wärme"), 30, 2.5); [v.shift(LEFT * .9) for v in (*ks, *pf)]; L = pz("falsch:  Sie steckt jetzt in der Umgebung.", x=-5.6, y=-2.85, g=36, fett=True)
        self.sag("Aus der Steckdose kommt die Energie elektrisch in den Föhn. Als Wärme geht sie in deine Haare.", ks[0], [pf[0], ks[1]], [pf[1], ks[2]])
        self.sag("Die Aussage ist falsch. Die Energie ist noch da, vor allem als Wärme in der Umgebung.", L[0])
        k, m = self.kasten("Energie", "Energie wird von Körper zu Körper übertragen.", "Sie geht nicht verloren und entsteht nicht neu.", "Oft wird am Ende die Umgebung wärmer.")
        self.sag("Merke: Energie wird übertragen, aber sie geht nie verloren.", k, m[0], m[1])
        self.sag("Am Ende steckt sie meistens als Wärme in der Umgebung.", m[2], pause=.8)
