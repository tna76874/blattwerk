"""P7-1.1 Schall entsteht und breitet sich aus"""
from physik import *


class P7_1_1(Physik):
    nummer, titel = "P7-1.1", "Schall entsteht und breitet sich aus"
    kurz, code = "Vom Zittern zum Hören", "X79XC"

    def inhalt(self):
        groessen(s=LAENGE, t=KRAFT)
        self.teil("Was macht einen Ton?")
        def gabel(x, y, a=0): return VGroup(VMobject(color=DUNKEL, stroke_width=11).set_points_smoothly([pt(x - .35 - a, y + 1.5), pt(x - .35 - a / 2, y + .7), pt(x - .32, y), pt(x, y - .35), pt(x + .32, y), pt(x + .35 + a / 2, y + .7), pt(x + .35 + a, y + 1.5)]), Line(pt(x, y - .35), pt(x, y - 1.5), color=DUNKEL, stroke_width=11))
        g = gabel(-4.2, .2); b = [Arc(r, (180 if s < 0 else 0) * DEGREES - .5, 1, arc_center=pt(-4.2 + s * .4, 1.3), color=ROT, stroke_width=5) for s in (1, -1) for r in (.3, .5)]
        w = pz("Die Zinken zittern schnell", "hin und her.", "So etwas heißt Schwingung.", "Schallquelle:  schwingt", x=-1.2, y=1.4, d=.95)
        self.sag("Schlägst du eine Stimmgabel an, hörst du einen Ton. Schau genau hin: Ihre Zinken zittern schnell hin und her.", g, [*b, w[0], w[1]])
        self.sag("Dieses Hin und Her nennt man Schwingung.", w[2])
        self.sag("Jeder Schall beginnt so. Bei der Gitarre schwingt die Saite, bei der Trommel das Fell, bei deiner Stimme die Stimmlippen.", w[3])
        self.teil("Wie kommt der Schall zum Ohr?")
        rng = np.random.default_rng(3); X0 = rng.uniform(-3.9, 3.9, 260); Y0 = rng.uniform(-.9, 1.1, 260); q = lambda x, p: x + .2 * np.sin(TAU * (x + 3.9) / 2.6 - p)
        lu = VGroup(*[Dot(pt(x, y), .05, color=X_) for x, y in zip(X0, Y0)]); g = gabel(-5, .1).scale(.8); oh = VGroup(VMobject(color=DUNKEL, stroke_width=8).set_points_smoothly([pt(5.0, -.8), pt(4.65, -.1), pt(4.55, .7), pt(5, 1.2), pt(5.5, .8), pt(5.35, .1), pt(5.1, -.35), pt(5.15, -.85), pt(4.95, -.85)]), VMobject(color=DUNKEL, stroke_width=6).set_points_smoothly([pt(4.9, .65), pt(5.15, .75), pt(5.1, .3), pt(4.9, .1)])); n = [ph(t, 34).move_to(pt(x, 2)) for x, t in ((-5, "Sender"), (0, "Luft"), (5, "Empfänger"))]
        w = pz("Die Luft wird abwechselnd dichter und dünner.", "Nur diese Änderung wandert, die Teilchen bleiben fast am Platz.", x=-5.6, y=-1.8, d=.85, g=36)
        self.sag("Zwischen der Stimmgabel und deinem Ohr ist Luft. Hier sind ihre Teilchen als Punkte gezeichnet.", [g, lu, oh, *n])
        self.sag("Die Zinken stoßen die Luft an. Sie wird abwechselnd dichter und dünner.", [*[d.animate.move_to(pt(q(x, 0), y)) for d, x, y in zip(lu, X0, Y0)], FadeIn(w[0])])
        self.sag("Diese Änderung wandert weiter bis zum Ohr. Die Teilchen selbst fliegen nicht mit, sie schwingen nur hin und her.", [*[d.animate.move_to(pt(q(x, 1.6), y)) for d, x, y in zip(lu, X0, Y0)], FadeIn(w[1])])
        self.sag("Die Schallquelle heißt Sender, dein Ohr ist der Empfänger.")
        self.teil("Ohne Stoff kein Schall")
        gl = VGroup(VMobject(color=DUNKEL, stroke_width=6).set_points_smoothly([pt(-5.7, -1.5), pt(-5.7, .6), pt(-5.2, 1.6), pt(-4.2, 1.95), pt(-3.2, 1.6), pt(-2.7, .6), pt(-2.7, -1.5)]), Line(pt(-6.1, -1.55), pt(-2.3, -1.55), color=DUNKEL, stroke_width=9)); ha = VGroup(RoundedRectangle(width=.8, height=1.4, corner_radius=.12, color=DUNKEL, stroke_width=5, fill_color=WHITE, fill_opacity=1).move_to(pt(-4.2, -.75)), text("Ton", 24, DUNKEL, True).move_to(pt(-4.2, -.75))); le = VGroup(*[Dot(pt(x, y), .05, color=X_) for x, y in zip(rng.uniform(-5.4, -3, 60), rng.uniform(-1.3, 1.3, 60)) if abs(x + 4.2) > .5 or y > .1])
        w = pz("Handy unter einer Glasglocke", "Luft heraus:  fast nichts zu hören", "Schall braucht einen Stoff:", "Luft, Wasser, Holz oder Metall", x=-1.6, y=1.4, d=.95, g=36)
        self.sag("Ein Handy klingelt unter einer Glasglocke. Du hörst es noch gut.", [gl, ha, le, w[0]])
        self.sag("Nun wird die Luft herausgepumpt. Der Ton wird immer leiser, obwohl das Handy weiter klingelt.", [FadeOut(le), FadeIn(w[1])])
        self.sag("Schall braucht also einen Stoff, der die Schwingung weitergibt. Das kann auch Wasser oder Holz sein.", w[2], w[3])
        self.sag("Im Weltall ist es deshalb still.")
        self.teil("Blitz und Donner")
        w = pz("Schall in Luft:  etwa $340 m$ in einer Sekunde", "für $1 km$:  etwa $3 s$", "Donner nach $9 s$:", "$9 : 3 = 3$,  also etwa $3 km$ entfernt", x=-5.6, y=1.7, d=1.1, g=42)
        self.sag("Den Blitz siehst du sofort. Der Donner kommt später, denn der Schall ist viel langsamer als das Licht.", w[0])
        self.sag("Für einen Kilometer braucht er etwa drei Sekunden.", w[1], unter="Für einen Kilometer braucht er etwa 3 Sekunden.")
        self.sag("Zähle die Sekunden zwischen Blitz und Donner. Bei neun Sekunden teilst du neun durch drei. Das Gewitter ist etwa drei Kilometer weg.", w[2], w[3], unter="Zähle die Sekunden zwischen Blitz und Donner. Bei 9 Sekunden teilst du 9 durch 3. Das Gewitter ist etwa 3 Kilometer weg.")
        self.heft("Denke an das Modell mit den Luftteilchen.", "(1)  Nenne, was bei einer Mücke schwingt.", "(2)  Der Donner kommt $15 s$ nach dem Blitz.", "Berechne die Entfernung.", "(3)  Erkläre, warum es auf dem Mond still ist.")
        self.sag("Jetzt du: Halte das Video an und schreibe in dein Heft.")
        self.denkpause()
        L = pgut("die Flügel", y=-1.5) + pz("$15 : 3 = 5$,  also etwa $5 km$", x=-5.6, y=-2.25) + pgut("Dort ist keine Luft, die den Schall weitergibt.", y=-3.05, g=34)
        self.sag("Bei der Mücke schwingen die Flügel. Das Gewitter ist etwa fünf Kilometer entfernt.", L[0], L[1], unter="Bei der Mücke schwingen die Flügel. Das Gewitter ist etwa 5 Kilometer entfernt.")
        self.sag("Auf dem Mond gibt es keine Luft. Kein Stoff gibt die Schwingung weiter.", L[2])
        k, m = self.kasten("Schall", "Schall entsteht, wenn etwas schnell schwingt.", "Er braucht einen Stoff und läuft vom Sender zum Empfänger.", "In Luft schafft er etwa $340 m$ in einer Sekunde.")
        self.sag("Merke: Schall entsteht durch Schwingungen.", k, m[0])
        self.sag("Er braucht einen Stoff, um vom Sender zum Empfänger zu kommen.", m[1], m[2], pause=.8)
