"""P7-1.3 Forschen wie in der Physik"""
from physik import *


class P7_1_3(Physik):
    nummer, titel = "P7-1.3", "Forschen wie in der Physik"
    kurz, code = "Fragen, messen, vergleichen", "A3DRX"

    def inhalt(self):
        groessen(l=LAENGE, t=KRAFT)
        self.teil("Der Weg beim Forschen")
        S_ = ["Frage", "Vermutung", "Versuch planen", "messen", "vergleichen"]; ks = [VGroup(RoundedRectangle(width=3.1, height=.72, corner_radius=.12, color=DUNKEL, stroke_width=4, fill_color=WHITE, fill_opacity=1).move_to(pt(-4.6, 1.9 - i * 1.05)), text(t, 30).move_to(pt(-4.6, 1.9 - i * 1.05))) for i, t in enumerate(S_)]; pf = [pfeil((-4.6, 1.5 - i * 1.05), (-4.6, 1.24 - i * 1.05), DUNKEL, 5, .16) for i in range(4)]
        w = [links(ph(t, 32), -2.7, 1.9 - i * 1.05) for i, t in enumerate(("Schwingt ein langes Pendel langsamer?", "Ich glaube:  je länger, desto langsamer.", "Nur die Länge ändern, sonst nichts!", "Alle Werte in eine Tabelle", "Passt das Ergebnis zur Vermutung?"))]
        self.sag("In der Physik forscht man in festen Schritten. Am Anfang steht eine Frage.", [ks[0], w[0]])
        self.sag("Dann schreibst du auf, was du vermutest.", [pf[0], ks[1], w[1]])
        self.sag("Beim Planen gilt: Ändere immer nur eine Größe. Sonst weißt du nicht, was gewirkt hat.", [pf[1], ks[2], w[2]])
        self.sag("Nun wird gemessen. Alle Werte kommen in die Tabelle, auch die unerwarteten.", [pf[2], ks[3], w[3]])
        self.sag("Zum Schluss vergleichst du das Ergebnis mit deiner Vermutung.", [pf[3], ks[4], w[4]])
        self.teil("Geschickt messen")
        au = pt(-4.2, 2.1); W_ = 22; kg = polar(au, 3.1, -90 + W_); pe = VGroup(Line(au, kg, color=DUNKEL, stroke_width=4), Dot(kg, .24, color=ROT)).set_z_index(2); de = Line(pt(-5.4, 2.1), pt(-3, 2.1), color=DUNKEL, stroke_width=10); ru = DashedLine(au, pt(-4.2, -1.3), color=GRAU, stroke_width=3); bo = DashedVMobject(Arc(3.1, (-90 - W_) * DEGREES, 2 * W_ * DEGREES, arc_center=au, color=GRAU, stroke_width=3), num_dashes=16)
        w = pz("eine Schwingung:  hin und zurück", "$10$ Schwingungen dauern $14 s$.", "$14 s : 10 = 1,4 s$", "Der Fehler beim Drücken", "verteilt sich auf $10$ Schwingungen.", x=-1.4, y=1.6, d=.95, g=36)
        self.sag("Ein Pendel schwingt hin und zurück. Das ist eine Schwingung.", [de, ru, bo, pe, w[0]], [Rotate(pe, -2 * W_ * DEGREES, about_point=au)], [Rotate(pe, 2 * W_ * DEGREES, about_point=au)])
        self.sag("Eine einzelne Schwingung ist zu kurz zum Stoppen. Miss lieber zehn und teile durch zehn.", w[1], w[2], unter="Eine einzelne Schwingung ist zu kurz zum Stoppen. Miss lieber zehn und teile durch 10.")
        self.sag("Beim Drücken der Stoppuhr passiert immer ein kleiner Fehler. So verteilt er sich auf zehn Schwingungen.", [w[3], w[4]])
        self.teil("Werte ins Diagramm")
        D = Diagramm((0, 125, 25), (0, 2.5, .5), ("Länge in cm", "Zeit in s"), (-5.8, -2.2), 5.4, 4.3); xs = (25, 50, 75, 100); ys = (1.0, 1.4, 1.75, 2.0); kz = D.kreuze(xs, ys, KRAFT); ku = D.kurve(lambda x: .2006 * np.sqrt(x), 4, 120, X_); ab = VGroup(strecke(D.p(60, 0), D.p(60, 1.554), GRAU, 4, True), strecke(D.p(60, 1.554), D.p(0, 1.554), GRAU, 4, True))
        w = pz("Messwerte:  Kreuze", "glatte Kurve hindurch,", "kein Zickzack", "$60 cm$:  etwa $1,6 s$", x=1, y=1.5, d=.95, g=36)
        self.sag("Trage die Messwerte als Kreuze in ein Diagramm ein.", D, [kz, w[0]])
        self.sag("Zeichne eine glatte Kurve durch die Kreuze, kein Zickzack von Punkt zu Punkt.", [Create(ku), FadeIn(w[1]), FadeIn(w[2])])
        self.sag("Jetzt kannst du auch Werte ablesen, die du gar nicht gemessen hast. Bei sechzig Zentimeter sind es etwa eine Komma sechs Sekunden.", [ab, w[3]], unter="Jetzt kannst du auch Werte ablesen, die du gar nicht gemessen hast. Bei 60 cm sind es etwa 1,6 s.")
        self.sag("Die Vermutung stimmt: Je länger das Pendel, desto länger dauert eine Schwingung.")
        self.heft("Nele untersucht ein Pendel.", "(1)  $10$ Schwingungen dauern $12 s$.", "Berechne die Zeit für eine Schwingung.", "(2)  Dann nimmt sie einen längeren Faden und ein schwereres", "Gewicht. Beurteile, ob der Versuch so fair ist.")
        self.sag("Jetzt du: Halte das Video an und schreibe in dein Heft.")
        self.denkpause()
        L = pz("$12 s : 10 = 1,2 s$", x=-5.6, y=-1.65) + pz("nicht fair:  zwei Größen zugleich geändert", x=-5.6, y=-2.6, fett=True)
        self.sag("Eine Schwingung dauert eine Komma zwei Sekunden.", L[0], unter="Eine Schwingung dauert 1,2 s.")
        self.sag("Der Versuch ist nicht fair. Nele ändert zwei Dinge gleichzeitig und weiß danach nicht, welches gewirkt hat.", L[1])
        k, m = self.kasten("Forschen", "Frage, Vermutung, Versuch, Messung, Vergleich", "immer nur eine Größe ändern", "mehrere Schwingungen messen, dann teilen")
        self.sag("Merke: Ändere im Versuch immer nur eine Größe.", k, m[0], m[1])
        self.sag("Auch eine falsche Vermutung bringt dich weiter. Dann weißt du mehr als vorher.", m[2], pause=.8)
