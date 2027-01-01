"""PJ2-1.2 Beugung, Brechung, Interferenz"""
from physik import *


class PJ2_1_2(Physik):
    nummer, titel = "PJ2-1.2", "Beugung, Brechung, Interferenz"
    kurz, code = "Was nur Wellen können", "EFK3T"

    def inhalt(self):
        groessen(λ=LAENGE, c=STROM, f=ZWEI, Δs=Y_, s=FELD, x=DUNKEL)
        def front(x, y0=-1.5, y1=2.1, w=5): return Line(pt(x, y0), pt(x, y1), color=FELD, stroke_width=w)
        def bogen(P, r, a=-80, b=80, w=5, f=FELD): return Arc(r, a * DEGREES, (b - a) * DEGREES, arc_center=pt(*P), color=f, stroke_width=w)
        self.teil("Jeder Punkt wird zum Sender")
        f0 = front(-5.3); pu = [Dot(pt(-5.3, y), .09, color=DUNKEL).set_z_index(3) for y in np.linspace(-1.2, 1.8, 6)]; el = [bogen((-5.3, y), .9, -90, 90, 3, GRAU) for y in np.linspace(-1.2, 1.8, 6)]; f1 = front(-4.4)
        w = pz("Prinzip von Huygens:", "Jeder Punkt einer Front sendet", "eine kreisförmige Elementarwelle.", "Ihre gemeinsame Hülle", "ist die nächste Front.", x=-2.6, y=1.9, d=.85, g=38)
        self.sag("Eine Wellenfront verbindet alle Punkte, die gerade gleich schwingen, zum Beispiel einen Wellenberg.", f0)
        self.sag("Huygens hatte eine einfache Idee: Jeder Punkt der Front sendet eine kleine Kreiswelle aus.", [*pu, w[0]], [*[Create(e) for e in el], FadeIn(w[1]), FadeIn(w[2])])
        self.sag("Die gemeinsame Hülle aller Kreise ist die nächste Front. Damit lassen sich alle Wellenphänomene erklären.", [Create(f1), FadeIn(w[3]), FadeIn(w[4])])
        self.teil("Beugung")
        def wand(x, o, u_): return [Rectangle(width=.22, height=h, color=DUNKEL, stroke_width=0, fill_color=DUNKEL, fill_opacity=1).move_to(pt(x, y)) for h, y in ((2.1 - o, (2.1 + o) / 2), (u_ + 1.7, (u_ - 1.7) / 2))]
        b1 = [front(x, -1.5, 2) for x in (-6.2, -5.7, -5.2)]; W = wand(-4.8, .4, 0); b2 = [bogen((-4.8, .2), r) for r in (.5, 1, 1.5, 2)]
        w = pz("Wellen laufen in den Schattenraum.", "schmaler Spalt:  fast nur ein Punkt sendet,", "dahinter entsteht eine Kreiswelle", "breiter Spalt:  kaum Beugung", x=-2.1, y=1.7, d=.95, g=36)
        self.sag("Gerade Wellen treffen auf einen schmalen Spalt. Was passiert dahinter?", [*b1, *W])
        self.sag("Im Spalt sendet fast nur noch ein Punkt. Von ihm läuft eine Kreiswelle in den ganzen Raum, auch hinter die Wand.", [Create(q) for q in b2], [w[1], w[2]])
        self.sag("Das heißt Beugung. Sie ist stark, wenn der Spalt höchstens so breit ist wie die Wellenlänge.", w[0], w[3])
        self.teil("Brechung")
        gz = [Rectangle(width=4.8, height=1.9, stroke_width=0, fill_color=BLAUFELD, fill_opacity=.7).move_to(pt(-4, -.75)).set_z_index(-2), Line(pt(-6.4, .2), pt(-1.6, .2), color=DUNKEL, stroke_width=4)]; al, be = 45, np.degrees(np.arcsin(np.sin(45 * DEGREES) * 2 / 3)); X = [-5.9 + .78 * i for i in range(5)]
        ob = []; un = []
        for x in X:
            l1 = min(1.9 / np.sin(al * DEGREES), 2.5, (-1.7 - x) / np.cos(al * DEGREES)); ob.append(Line(pt(x, .2), polar(pt(x, .2), l1, al), color=FELD, stroke_width=5)); l2 = min(1.85 / np.sin(be * DEGREES), 2.6, (x + 6.3) / np.cos(be * DEGREES)); un.append(Line(pt(x, .2), polar(pt(x, .2), l2, 180 + be), color=FELD, stroke_width=5))
        tg = [text("schnell", 26).move_to(pt(-6, 1.7)), text("langsam", 26).move_to(pt(-2.2, -1.4))]
        w = pz("Die Frequenz bleibt gleich.", "langsamer heißt:  kürzere Wellenlänge", "$<c|c_1 = 30 \\;\\tfrac{'cm'}{'s'}>$,  $<λ|λ_1 = 3 cm>$:  $f = 10 Hz$", "$<c|c_2 = 20 \\;\\tfrac{'cm'}{'s'}>$:  $<λ|λ_2> = \\dfrac{<c|c_2>}{f} = <λ|2 cm>$", "Die Fronten drehen sich.", x=-.9, y=1.9, d=.95, g=36)
        self.sag("Läuft eine Welle schräg in einen Bereich, in dem sie langsamer ist, ändert sie ihre Richtung.", [*gz, *tg, *ob], [Create(q) for q in un])
        self.sag("Die Frequenz bleibt gleich, denn der Sender bestimmt sie. Also muss die Wellenlänge kürzer werden.", w[0], w[1])
        self.sag("Ein Beispiel: Aus drei Zentimeter werden zwei Zentimeter, wenn die Geschwindigkeit auf zwei Drittel sinkt.", w[2], w[3], unter="Ein Beispiel: Aus 3 cm werden 2 cm, wenn die Geschwindigkeit auf zwei Drittel sinkt.")
        self.sag("Das eine Ende der Front wird zuerst langsamer. Deshalb dreht sie sich.", w[4])
        self.teil("Interferenz")
        A, B = (-4.9, 1.1), (-4.9, -.7); kr = [Circle(r, color=FELD, stroke_width=3).move_to(pt(*Q)) for Q in (A, B) for r in (.5, 1, 1.5)]; qu = [Dot(pt(*Q), .11, color=DUNKEL).set_z_index(3) for Q in (A, B)]
        w = pz("Wellen überlagern sich ungestört.", "Berg auf Berg:  Verstärkung", "Berg auf Tal:  Auslöschung", "Gangunterschied $Δs$:", "Unterschied der beiden Wege", x=-2.6, y=1.8, d=.92, g=38)
        self.sag("Zwei Sender schwingen im Gleichtakt. Ihre Wellen überlagern sich, die Auslenkungen addieren sich.", [*qu, *[Create(q) for q in kr]], w[0])
        self.sag("Trifft Berg auf Berg, verstärken sie sich. Trifft Berg auf Tal, löschen sie sich aus.", w[1], w[2])
        self.sag("Was an einem Ort geschieht, entscheidet der Gangunterschied. So heißt der Unterschied der beiden Wege.", w[3], w[4])
        self.teil("Die zwei Bedingungen")
        def paar(y, phi, x0=-6.2, x1=-2.2): return [welle(x0, x1, y, .35, 2), welle(x0, x1, y - .9, .35, 2, phi, M_), welle(x0, x1, y - 2, .7 if not phi else .02, 2, 0, Y_, 7)]
        p1 = paar(1.9, 0); 
        for q in p1: q.scale(.95)
        w = pz("$Δs = 0, \\;λ, \\;2λ$  und so weiter", "konstruktiv:  doppelte Amplitude", "$Δs = \\dfrac{λ}{2}, \\;\\dfrac{3λ}{2}$  und so weiter", "destruktiv:  Auslöschung", x=-.9, y=1.8, d=1.15, g=38)
        p2 = paar(1.9, PI)
        self.sag("Ist der Gangunterschied ein Vielfaches der Wellenlänge, kommen die Wellen im Gleichtakt an. Unten sehen Sie ihre Summe.", [*p1, w[0]], w[1])
        self.sag("Fehlt eine halbe Wellenlänge, trifft Berg auf Tal. Die Summe ist null.", [*weg(*p1), *[FadeIn(q) for q in p2], FadeIn(w[2])], w[3])
        self.heft("Zwei Lautsprecher im Gleichtakt,  $λ = 40 cm$", "Hier stehen Sie:", "(1)  $2,1 m$  und  $2,5 m$  entfernt", "(2)  $2,1 m$  und  $2,3 m$  entfernt", "Begründen Sie jeweils, ob es laut oder leise ist.")
        self.sag("Jetzt Sie: Berechnen Sie zuerst den Gangunterschied. Halten Sie das Video dafür an.")
        self.denkpause()
        L = pgut("$Δs = 40 cm = λ$:  laut", "$Δs = 20 cm = \\tfrac{λ}{2}$:  leise", y=-1.6, d=.95)
        self.sag("Der Unterschied ist vierzig Zentimeter, genau eine Wellenlänge. Dort ist es laut.", L[0], unter="Der Unterschied ist 40 cm, genau eine Wellenlänge. Dort ist es laut.")
        self.sag("Bei zwanzig Zentimeter ist es eine halbe Wellenlänge. Dort ist es leise.", L[1], unter="Bei 20 cm ist es eine halbe Wellenlänge. Dort ist es leise.")
        k, m = self.kasten("Wellenphänomene", "Beugung:  in den Schattenraum", "Brechung:  neue Geschwindigkeit, gleiche Frequenz", "Interferenz:  Der Gangunterschied entscheidet.")
        self.sag("Merke: Beugung, Brechung und Interferenz lassen sich mit Elementarwellen erklären.", k, m[0], m[1])
        self.sag("Bei Interferenz zählt der Gangunterschied.", m[2], pause=.8)
