"""P7-1.4 Lärm und Gehör"""
from physik import *


class P7_1_4(Physik):
    nummer, titel = "P7-1.4", "Lärm und Gehör"
    kurz, code = "Wie laut ist zu laut?", "D4TJ9"

    def inhalt(self):
        groessen(s=LAENGE)
        self.teil("Lautstärke messen")
        x = lambda d: -6 + d * 12 / 140; li = Line(pt(x(0), 0), pt(x(140), 0), color=DUNKEL, stroke_width=5); st = VGroup(*[VGroup(Line(pt(x(d), -.12), pt(x(d), .12), color=DUNKEL, stroke_width=4), text(str(d), 24).move_to(pt(x(d), -.42))) for d in range(0, 141, 20)], text("Schallpegel in dB", 28).move_to(pt(0, -.95)))
        G_ = [(20, "Blätter", 1), (60, "Gespräch", 1), (70, "Staubsauger", 2), (105, "Konzert", 1), (130, "Düsenjet", 2)]; ge = [VGroup(Line(pt(x(d), .15), pt(x(d), .45 + (h - 1) * .75), color=DUNKEL, stroke_width=3), Dot(pt(x(d), 0), .1, color=X_), text(t, 28).move_to(pt(x(d), .72 + (h - 1) * .75))) for d, t, h in G_]; ro = VGroup(Rectangle(width=x(140) - x(85), height=.34, color=ROT, stroke_width=4, fill_color=ROT, fill_opacity=.25).move_to(pt((x(85) + x(140)) / 2, 0)).set_z_index(-1)); w = pz("ab $85$ dB:  auf Dauer schädlich für dein Gehör", x=-5.6, y=-2, g=38, fett=True)
        self.sag("Wie laut etwas ist, misst man als Schallpegel. Die Einheit heißt Dezibel.", [li, st])
        self.sag("Blätter rascheln mit etwa zwanzig Dezibel. Ein Gespräch hat sechzig Dezibel, ein Staubsauger etwa siebzig Dezibel.", ge[0], [ge[1], ge[2]], unter="Blätter rascheln mit etwa 20 dB. Ein Gespräch hat 60 dB, ein Staubsauger etwa 70 dB.")
        self.sag("Bei einem Konzert sind es oft über einhundert Dezibel. Ein Düsenjet in der Nähe tut sogar weh.", ge[3], ge[4], unter="Bei einem Konzert sind es oft über 100 dB. Ein Düsenjet in der Nähe tut sogar weh.")
        self.sag("Ab etwa fünfundachtzig Dezibel schadet Schall auf Dauer deinem Gehör. Je lauter es ist, desto kürzer darfst du zuhören.", [ro, w[0]], unter="Ab etwa 85 dB schadet Schall auf Dauer deinem Gehör. Je lauter es ist, desto kürzer darfst du zuhören.")
        self.teil("So hörst du")
        S_ = [("Ohrmuschel", "fängt auf"), ("Gehörgang", "leitet weiter"), ("Trommelfell", "schwingt mit"), ("Gehörknöchelchen", "geben weiter"), ("Hörsinneszellen", "reagieren"), ("Hörnerv", "meldet ans Gehirn")]; P = [(-4.4, 1.6), (0, 1.6), (4.4, 1.6), (4.4, -.5), (0, -.5), (-4.4, -.5)]; ks = [VGroup(RoundedRectangle(width=3.5, height=1.25, corner_radius=.14, color=DUNKEL, stroke_width=4, fill_color=GELB if i == 4 else WHITE, fill_opacity=1).move_to(pt(*p)), text(a, 25, DUNKEL, True).move_to(pt(p[0], p[1] + .25)), text(b, 26).move_to(pt(p[0], p[1] - .28))) for i, ((a, b), p) in enumerate(zip(S_, P))]; pf = [pfeil(a, b, DUNKEL, 5, .18) for a, b in (((-2.6, 1.6), (-1.8, 1.6)), ((1.8, 1.6), (2.6, 1.6)), ((4.4, .93), (4.4, .17)), ((2.6, -.5), (1.8, -.5)), ((-1.8, -.5), (-2.6, -.5)))]
        w = pz("Zerstörte Hörsinneszellen wachsen nicht nach.", x=-5.6, y=-2.1, g=38, fett=True)
        self.sag("Die Ohrmuschel fängt den Schall auf. Durch den Gehörgang kommt er zum Trommelfell, und das schwingt mit.", ks[0], [pf[0], ks[1]], [pf[1], ks[2]])
        self.sag("Drei winzige Gehörknöchelchen geben die Schwingung an das Innenohr weiter.", [pf[2], ks[3]])
        self.sag("Dort reagieren feine Hörsinneszellen. Der Hörnerv meldet den Ton an dein Gehirn.", [pf[3], ks[4]], [pf[4], ks[5]])
        self.sag("Zu lauter Schall zerstört die Hörsinneszellen. Sie wachsen nicht nach.", w[0])
        self.teil("Drei Wege gegen Lärm")
        ks = [VGroup(RoundedRectangle(width=3.9, height=2.6, corner_radius=.14, color=DUNKEL, stroke_width=4, fill_color=WHITE, fill_opacity=1).move_to(pt(x0, .7)), text(a, 32, DUNKEL, True).move_to(pt(x0, 1.6)), *[text(b, 28).move_to(pt(x0, .8 - i * .55)) for i, b in enumerate(z)]) for x0, a, z in ((-4.3, "an der Quelle", ("leiser stellen", "Tempo 30")), (0, "auf dem Weg", ("Schallschutzwand", "dichte Fenster")), (4.3, "am Ohr", ("Ohrstöpsel", "Gehörschutz")))]; pf = [pfeil((a, .7), (a + .38, .7), DUNKEL, 5, .16) for a in (-2.34, 1.96)]
        self.sag("Gegen Lärm gibt es drei Wege. Am besten ist es, wenn er gar nicht erst entsteht.", ks[0])
        self.sag("Man kann den Schall auf seinem Weg aufhalten, zum Beispiel mit einer Wand.", [pf[0], ks[1]])
        self.sag("Oder du schützt dein Ohr selbst.", [pf[1], ks[2]])
        self.teil("Abstand hilft")
        r = [["Abstand in m", "$1$", "$2$", "$4$", "$8$"], ["Pegel in dB", "$96$", "$90$", "$84$", "$78$"]]; G, Z = tabelle(r, (0, 1.2), (3.2, 1.6, 1.6, 1.6, 1.6), .85, 36, kopf=False); Z = [[ph(a, 36, LAENGE if i == 0 and j else DUNKEL).move_to(p) for j, (a, p) in enumerate(zip(a_, b_))] for i, (a_, b_) in enumerate(zip(r, Z))]
        w = pz("doppelter Abstand:  etwa $6$ dB weniger", "ab $4 m$ unter $85$ dB", x=-5.6, y=-.6, d=1, g=40)
        self.sag("Ein Lautsprecher hat in einem Meter Abstand sechsundneunzig Dezibel.", [G, *Z[0], Z[1][0], Z[1][1]], unter="Ein Lautsprecher hat in einem Meter Abstand 96 dB.")
        self.sag("Im Freien gilt: Bei doppeltem Abstand sinkt der Pegel um etwa sechs Dezibel.", [*Z[1][2:], w[0]], unter="Im Freien gilt: Bei doppeltem Abstand sinkt der Pegel um etwa 6 dB.")
        self.sag("Hier liegst du ab vier Meter unter fünfundachtzig Dezibel. Stell dich im Konzert also nicht direkt vor die Boxen.", w[1], unter="Hier liegst du ab 4 m unter 85 dB. Stell dich im Konzert also nicht direkt vor die Boxen.")
        self.heft("Box in $1 m$ Abstand: $100$ dB", "(1)  Bestimme den Pegel in $4 m$ Abstand.", "(2)  Gib an, ob du dort lange zuhören solltest.", "(3)  Nenne zwei Regeln für Musik mit Kopfhörern.")
        self.sag("Jetzt du: Halte das Video an und schreibe in dein Heft.")
        self.denkpause()
        L = pz("$1 m$: $100$ dB,   $2 m$: $94$ dB,   $4 m$: $88$ dB", x=-5.6, y=-1.1) + pz("besser nicht, $88$ dB sind mehr als $85$ dB", "zum Beispiel:  leiser stellen, Pausen machen", x=-5.6, y=-1.95, d=.85)
        self.sag("Zweimal verdoppelt heißt zweimal sechs Dezibel weniger. Es sind noch achtundachtzig Dezibel.", L[0], unter="Zweimal verdoppelt heißt zweimal 6 dB weniger. Es sind noch 88 dB.")
        self.sag("Das ist auf Dauer zu laut. Stelle die Musik leiser und gönne deinen Ohren Pausen.", L[1], L[2])
        k, m = self.kasten("Lärm und Gehör", "Schallpegel misst man in Dezibel.", "Ab etwa $85$ dB leidet das Gehör auf Dauer.", "leiser, kürzer, weiter weg")
        self.sag("Merke: Ab etwa fünfundachtzig Dezibel schadet Schall auf Dauer deinem Gehör.", k, m[0], m[1], unter="Merke: Ab etwa 85 dB schadet Schall auf Dauer deinem Gehör.")
        self.sag("Es hilft: leiser, kürzer und weiter weg.", m[2], pause=.8)
