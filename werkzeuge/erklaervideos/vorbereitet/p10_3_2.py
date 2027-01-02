"""P10-3.2 Der Treibhauseffekt"""
from physik import *


class P10_3_2(Physik):
    nummer, titel = "P10-3.2", "Der Treibhauseffekt"
    kurz, code = "Warum die Erde warm ist", "7W9JF"

    def inhalt(self):
        self.teil("Ohne Treibhausgase wäre es eisig")
        w = pz("mit Treibhauseffekt:  im Mittel etwa $+15$ °C", "ohne:  etwa $-18$ °C", x=-5.6, y=1.5, d=1.1, g=44); u = pz("Der natürliche Treibhauseffekt macht Leben möglich.", x=-5.6, y=-.9, g=42, bis=5.2)
        self.sag("Auf der Erde sind es im Mittel etwa fünfzehn Grad. Ohne Treibhausgase wären es minus achtzehn!", w[0], w[1], unter="Auf der Erde sind es im Mittel etwa 15 Grad. Ohne Treibhausgase wären es minus 18!")
        self.sag("Der natürliche Treibhauseffekt ist also etwas Gutes. Wie funktioniert er?", u[0])
        self.teil("Der Weg der Strahlung")
        bo = Rectangle(width=8.4, height=.5, color=DUNKEL, stroke_width=3, fill_color=GRUEN, fill_opacity=1).move_to(pt(-1.9, -2.2)); at = Rectangle(width=8.4, height=.9, stroke_width=0, fill_color=BLAUHELL, fill_opacity=1).move_to(pt(-1.9, .3)); nt = [ph(t, 30).move_to(pt(x, y)) for t, x, y in (("Lufthülle", 1.3, .3), ("Boden", -1.9, -2.2))]; nt[1].set_color(WHITE); so = pfeil((-5.4, 2.3), (-3.9, -1.9), KRAFT, 14, .4); ho = DashedLine(pt(-2.6, -1.9), pt(-2.6, .2), color=ROT, stroke_width=12, dash_length=.22); al = pfeil((-2.6, .3), (-2.6, 2.3), ROT, 6, .28); zu = pfeil((-1.9, .1), (-.5, -1.9), ROT, 10, .34); nn = [text(t, 34, DUNKEL, True).move_to(pt(x, y)) for t, x, y in (("1", -4.95, 2.1), ("2", -2.95, -1), ("3", -2.2, 1.6), ("4", -.55, -.9))]
        w = pz("1  Sonnenlicht", "2  Infrarot", "3  ins Weltall", "4  zurück", x=2.8, y=1.8, d=.95, g=38)
        self.sag("Sichtbares Sonnenlicht kommt fast ungehindert durch die Luft und erwärmt den Boden.", [bo, at, *nt, so, nn[0], w[0]])
        self.sag("Der warme Boden strahlt auch. Aber er leuchtet nicht, er sendet unsichtbare Infrarotstrahlung.", [ho, nn[1], w[1]])
        self.sag("Treibhausgase nehmen diese Strahlung auf. Ein Teil geht ins Weltall, ein Teil zurück zum Boden.", [al, nn[2], w[2]], [zu, nn[3], w[3]])
        self.sag("So bekommt der Boden zusätzlich Energie und bleibt wärmer.")
        self.teil("Zwei Arten von Strahlung")
        W = [welle(-5.8, -.6, 1.3, .4, 9, farbe=KRAFT), welle(-5.8, -.6, -.5, .4, 3, farbe=ROT)]; w = pz("Licht:  kurze Wellen,", "von der heißen Sonne", x=-.1, y=1.6, d=.7, g=38) + pz("Infrarot:  lange Wellen,", "vom warmen Boden", x=-.1, y=-.2, d=.7, g=38); u = pz("Kohlenstoffdioxid:  lässt Licht durch, hält Infrarot auf", x=-5.6, y=-2, g=40, bis=5.2)
        self.sag("Licht und Infrarot sind beides elektromagnetische Wellen. Die Sonne ist sehr heiß und sendet kurze Wellen.", [W[0], w[0], w[1]])
        self.sag("Der Boden ist viel kühler und sendet lange Wellen.", [W[1], w[2], w[3]])
        self.sag("Kohlenstoffdioxid lässt Licht durch, nimmt aber Infrarot auf. Genau das macht es zum Treibhausgas.", u[0])
        self.teil("Der verstärkte Effekt")
        r = [["Treibhausgas", "zusätzlich durch uns"], ["Kohlenstoffdioxid", "Kohle, Öl, Gas, Rodung"], ["Methan", "Rinder, Reisfelder, Müll"], ["Wasserdampf", "mehr, weil Luft wärmer ist"]]; G, Z = tabelle(r, (0, .8), (4.8, 6.6), .9, 38); w = pz("mehr Treibhausgas, mehr Rückstrahlung, wärmer", x=-5.6, y=-1.9, g=40, bis=5.2)
        self.sag("Seit etwa zweihundert Jahren verbrennen wir Kohle, Öl und Gas. Dabei entsteht zusätzliches Kohlenstoffdioxid.", [G, *Z[0]], [*Z[1]], unter="Seit etwa 200 Jahren verbrennen wir Kohle, Öl und Gas. Dabei entsteht zusätzliches Kohlenstoffdioxid.")
        self.sag("Methan kommt aus der Rinderhaltung und von Reisfeldern. Wärmere Luft enthält auch mehr Wasserdampf.", [*Z[2]], [*Z[3]])
        self.sag("Mehr Treibhausgas heißt mehr Rückstrahlung. Es wird wärmer.", w[0])
        self.teil("Helle und dunkle Flächen")
        q = [VGroup(Rectangle(width=4.4, height=.7, color=DUNKEL, stroke_width=4, fill_color=f, fill_opacity=1).move_to(pt(x, -.5)), pfeil((x - 1.6, 1.9), (x - .3, -.1), KRAFT, 14, .4), pfeil((x + .3, -.1), (x + 1.5, 1.7), KRAFT, b, s_), ph(t, 36).move_to(pt(x, -1.3))) for x, f, b, s_, t in ((-3.8, WHITE, 12, .38, "Eis:  wirft $80 %$ zurück"), (2, "#0b4f7a", 3, .2, "Meer:  wirft $5 %$ zurück"))]; w = pz("weniger Eis, mehr Wärme, noch weniger Eis", x=-5.6, y=-2.2, g=38, bis=5.2)
        self.sag("Helles Eis wirft das meiste Licht zurück.", q[0])
        self.sag("Dunkles Meer nimmt fast alles auf.", q[1])
        self.sag("Schmilzt das Eis, wird es also noch wärmer, und noch mehr Eis schmilzt. Das ist eine Rückkopplung.", w[0])
        self.heft("Stimmt das?", "Beurteile und begründe kurz.", "(1)  Der Treibhauseffekt ist nur schädlich.", "(2)  Das Ozonloch macht die Erde wärmer.")
        self.sag("Jetzt du: Halte das Video an und schreibe in dein Heft.")
        self.denkpause()
        L = pz("falsch:  ohne ihn wären es etwa $-18$ °C", "falsch:  Es lässt mehr UV durch.", "Wärmer wird es durch Treibhausgase.", x=-5.6, y=-.9, d=.78, g=38)
        self.sag("Falsch. Ohne den natürlichen Effekt wäre die Erde eine Eiswüste.", L[0])
        self.sag("Auch falsch. Durch das Ozonloch kommt mehr UV-Strahlung. Die Erwärmung kommt von den Treibhausgasen.", L[1], L[2])
        k, m = self.kasten("Treibhauseffekt", "Licht kommt durch und erwärmt den Boden.", "Boden sendet Infrarot,  Gase schicken einen Teil zurück.", "mehr Treibhausgas:  wärmer")
        self.sag("Merke: Licht kommt herein, Infrarot wird teilweise zurückgeschickt.", k, m[0], m[1])
        self.sag("Wir verstärken diesen Effekt mit zusätzlichen Treibhausgasen.", m[2], pause=.8)
