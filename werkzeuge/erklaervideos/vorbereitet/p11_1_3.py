"""P11-1.3 Der freie Fall"""
from physik import *


class P11_1_3(Physik):
    nummer, titel = "P11-1.3", "Der freie Fall"
    kurz, code = "Alles fällt gleich schnell", "9RF33"

    def inhalt(self):
        groessen(g=ROT, v=GRUEN, s=LAENGE, t=BLAU, h=LAENGE)
        self.teil("Feder gegen Kugel")
        def rohr(x, ys, t): return VGroup(RoundedRectangle(width=1.9, height=4, corner_radius=.3, color=DUNKEL, stroke_width=5, fill_color=WHITE, fill_opacity=1).move_to(pt(x, -.2)), Circle(.24, color=DUNKEL, stroke_width=3, fill_color=GRAU, fill_opacity=1).move_to(pt(x - .45, ys[0])), Ellipse(width=.25, height=.75, color=DUNKEL, stroke_width=3, fill_color=GELB, fill_opacity=1).move_to(pt(x + .45, ys[1])), Line(pt(x + .45, ys[1] - .55), pt(x + .45, ys[1] + .3), color=DUNKEL, stroke_width=3), ph(t, 36).move_to(pt(x, 2.15)))
        A = [rohr(-4.9, (-1.7, .8), "mit Luft"), rohr(-2.2, (-1.7, -1.55), "ohne Luft")]; w = pz("ohne Luft:", "gleich schnell", "Fallbeschleunigung", "$g ≈ 9,81 m/s²$", x=-.4, y=1.6, d=.95, g=42)
        self.sag("Eine Kugel und eine Feder fallen. In Luft ist die Kugel schneller, denn die Luft bremst die Feder.", A[0])
        self.sag("Pumpt man die Luft heraus, fallen beide gleich schnell!", A[1], w[0], w[1])
        self.sag("Alle Körper haben dann dieselbe Beschleunigung: etwa neun Komma acht eins Meter pro Sekunde zum Quadrat.", w[2], w[3], unter="Alle Körper haben dann dieselbe Beschleunigung: etwa 9,81 Meter pro Sekunde zum Quadrat.")
        self.teil("Die Formeln")
        w = pz("$v = g · t$", r"$s = \dfrac{1}{2} · g · t²$", r"$t = \sqrt{\dfrac{2 · s}{g}}$", x=-5.6, y=1.7, d=1.5, g=44); ba = [VGroup(Circle(.17, color=DUNKEL, stroke_width=3, fill_color=GRAU, fill_opacity=1).move_to(pt(0, 2 - 4.4 * (i / 4) ** 2)), links(ph(t, 30), .4 if i else -1, 2 - 4.4 * (i / 4) ** 2)) for i, t in enumerate(("$0 s$", "$0,1 s$", "$0,2 s$", "$0,3 s$", "$0,4 s$"))]; u = pz("gleiche Zeiten,", "immer längere Wege", x=2, y=.6, d=.7, g=38)
        self.sag("Der freie Fall ist eine beschleunigte Bewegung. Setze für die Beschleunigung einfach g ein.", w[0], w[1])
        self.sag("Kennst du die Höhe und suchst die Zeit, stellst du um.", w[2])
        self.sag("In gleichen Zeiten fällt ein Körper immer längere Strecken.", ba, [u[0], u[1]])
        self.teil("Vom Drei-Meter-Brett")
        w = pz(r"$t = \sqrt{\dfrac{2 · 3}{9,81}} ≈ 0,78$,  also etwa $0,78 s$", "$v = 9,81 · 0,78 ≈ 7,7$,  also etwa $7,7 m/s$", "$7,7 · 3,6 ≈ 28$,  also etwa $28 km/h$", "Die Masse kommt nicht vor.", x=-5.6, y=1.3, d=1.1, g=42, bis=6)
        self.sag("Du lässt dich vom drei-Meter-Brett fallen. Wie lange dauert das?", w[0], unter="Du lässt dich vom 3-Meter-Brett fallen. Wie lange dauert das?")
        self.sag("Ins Wasser kommst du mit etwa sieben Komma sieben Meter pro Sekunde. Das sind achtundzwanzig Kilometer pro Stunde.", w[1], w[2], unter="Ins Wasser kommst du mit etwa 7,7 Meter pro Sekunde. Das sind 28 Kilometer pro Stunde.")
        self.sag("Deine Masse spielt dabei keine Rolle. Sie kommt in keiner Formel vor.", w[3])
        self.teil("Die Fallbeschleunigung messen")
        D = Diagramm((0, .3, .05), (0, 1.5, .5), ("$t²$ in s²", "$s$ in m"), (-5.8, -2.2), 6, 4.1); X = [.0625, .122, .16, .21, .25]; kr = D.kreuze(X, [.31, .59, .79, 1.02, 1.23]); g_ = D.gerade(4.9, 0, GRUEN); w = pz("$s$ über $t²$:", "Ursprungsgerade", "Steigung:  $g : 2$", "$1,47 : 0,3 = 4,9$", "$g ≈ 9,8 m/s²$", x=1.4, y=1.8, d=.9, g=40)
        self.sag("So misst man g: Lass eine Kugel aus verschiedenen Höhen fallen. Trage den Weg über dem Quadrat der Zeit auf.", [D, kr], w[0])
        self.sag("Jetzt liegen die Kreuze auf einer Geraden. Lege eine Ausgleichsgerade hindurch.", [g_, w[1]])
        self.sag("Ihre Steigung ist die Hälfte von g. Aus vier Komma neun wird neun Komma acht Meter pro Sekunde zum Quadrat.", w[2], w[3], w[4], unter="Ihre Steigung ist die Hälfte von g. Aus 4,9 wird 9,8 Meter pro Sekunde zum Quadrat.")
        self.heft("Der Brunnen", "Ein Stein fällt in einen Brunnen. Nach $1,5 s$ hörst du ihn.", "(1)  Berechne die Tiefe. Der Schall ist sehr schnell.", "(2)  Gib an, wie tief der Brunnen bei doppelter Zeit wäre.")
        self.sag("Jetzt du: Halte das Video an und rechne in deinem Heft.")
        self.denkpause()
        L = pz(r"$s = \frac{1}{2} · 9,81 · 1,5² ≈ 11$,  also etwa $11 m$", "viermal so tief:  etwa $44 m$", x=-5.6, y=-1.1, d=1, g=38, bis=5.2)
        self.sag("Der Brunnen ist etwa elf Meter tief.", L[0], unter="Der Brunnen ist etwa 11 Meter tief.")
        self.sag("Bei doppelter Zeit ist es der vierfache Weg, also etwa vierundvierzig Meter.", L[1], unter="Bei doppelter Zeit ist es der vierfache Weg, also etwa 44 Meter.")
        k, m = self.kasten("Freier Fall", "ohne Luft fallen alle gleich,  $g ≈ 9,81 m/s²$", "$v = g · t$", r"$s = \frac{1}{2} · g · t²$")
        self.sag("Merke: Ohne Luftwiderstand fallen alle Körper gleich schnell.", k, m[0])
        self.sag("Die Geschwindigkeit wächst mit der Zeit, der Weg mit dem Quadrat der Zeit.", m[1], m[2], pause=.8)
