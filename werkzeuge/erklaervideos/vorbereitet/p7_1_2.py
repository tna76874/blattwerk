"""P7-1.2 Schwingungen: laut, leise, hoch, tief"""
from physik import *


class P7_1_2(Physik):
    nummer, titel = "P7-1.2", "Schwingungen: laut, leise, hoch, tief"
    kurz, code = "So sieht ein Ton aus", "XH7HD"

    def inhalt(self):
        groessen(f=ROT, t=LAENGE)
        self.teil("Ein Ton als Bild")
        D = Diagramm((0, 10, 1), (-4, 4, 1), ("Zeit in ms", "Auslenkung in mm"), (-5.9, -2.1), 6, 4.1); ku = D.kurve(lambda t: 3 * np.sin(TAU * t / 4), 0, 10, X_, n=200); am = pfeil(D.p(1, 0), D.p(1, 3), Y_, 7); sd = VGroup(*[strecke(D.p(x, 3), D.p(x, 3.7), LAENGE, 4) for x in (1, 5)], DoubleArrow(D.p(1, 3.5), D.p(5, 3.5), buff=0, color=LAENGE, stroke_width=5, tip_length=.18, max_stroke_width_to_length_ratio=99))
        w = pz("Ruhelage: null", "Pfeil:  Amplitude $3 mm$", "größter Ausschlag", "oben:  eine Schwingung", "dauert $4$ Millisekunden", x=1.3, y=1.5, d=.9, g=36)
        self.sag("Ein Mikrofon kann einen Ton als Bild zeigen. Nach rechts läuft die Zeit, nach oben der Ausschlag.", D, [Create(ku), FadeIn(w[0])])
        self.sag("Der größte Ausschlag aus der Ruhelage heißt Amplitude. Hier sind es drei Millimeter.", [GrowArrow(am), FadeIn(w[1])], w[2], unter="Der größte Ausschlag aus der Ruhelage heißt Amplitude. Hier sind es 3 mm.")
        self.sag("Von Berg zu Berg ist es eine ganze Schwingung. Sie dauert hier vier Tausendstelsekunden, also vier Millisekunden.", [sd, w[3], w[4]], unter="Von Berg zu Berg ist es eine ganze Schwingung. Sie dauert hier 4 Tausendstelsekunden, also 4 Millisekunden.")
        self.teil("Die Frequenz")
        w = pz("Frequenz $f$:  Schwingungen in einer Sekunde", "Einheit Hertz:  $1 Hz$ ist eine Schwingung je Sekunde", "Saite:  $600$ Schwingungen in $3 s$", "$600 : 3 = 200$,  also  $f = 200 Hz$", x=-5.6, y=1.8, d=1.15, g=40)
        self.sag("Wie oft etwas in einer Sekunde schwingt, sagt die Frequenz. Ihre Einheit ist Hertz.", w[0], w[1])
        self.sag("Ein Beispiel: Eine Saite schwingt in drei Sekunden sechshundert Mal.", w[2], unter="Ein Beispiel: Eine Saite schwingt in 3 Sekunden 600 Mal.")
        self.sag("Teile durch die Zeit. Das sind zweihundert Schwingungen in einer Sekunde, also zweihundert Hertz.", w[3], unter="Teile durch die Zeit. Das sind 200 Schwingungen in einer Sekunde, also 200 Hz.")
        self.sag("Menschen hören ungefähr von sechzehn Hertz bis zwanzigtausend Hertz.", unter="Menschen hören ungefähr von 16 Hz bis 20 000 Hz.")
        self.teil("Laut oder leise, hoch oder tief")
        fe = lambda x, y: VGroup(Rectangle(width=4.6, height=1.9, color=DUNKEL, stroke_width=3, fill_color=WHITE, fill_opacity=1).move_to(pt(x, y)), Line(pt(x - 2.3, y), pt(x + 2.3, y), color=NETZ, stroke_width=3))
        O = [(-3.4, 1.35, .75, 3, "laut, tief"), (3, 1.35, .25, 3, "leise, tief"), (-3.4, -1.45, .75, 9, "laut, hoch"), (3, -1.45, .25, 9, "leise, hoch")]; B = [(fe(x, y), welle(x - 2.2, x + 2.2, y, A, n, 0, X_, 5, 300), ph(t, 32).move_to(pt(x, y - 1.25))) for x, y, A, n, t in O]
        self.sag("Vergleiche diese Bilder. Oben ist die Schwingung gleich schnell, aber rechts ist der Ausschlag kleiner.", [*B[0], *B[1][:2]], B[1][2])
        self.sag("Große Amplitude heißt laut, kleine Amplitude heißt leise.")
        self.sag("Unten folgen die Schwingungen viel schneller aufeinander. Die Frequenz ist größer, der Ton ist höher.", [*B[2]], [*B[3]])
        self.sag("Lautstärke und Tonhöhe haben also nichts miteinander zu tun. Eine Tuba kann laut und tief zugleich spielen.")
        self.heft("Ein Ton auf dem Prüfstand", "(1)  Eine Stimmgabel schwingt in $2 s$  $880$ Mal. Berechne $f$.", "(2)  Du schlägst sie stärker an. Gib an,", "was sich ändert und was gleich bleibt.")
        self.sag("Jetzt du: Halte das Video an und schreibe in dein Heft.")
        self.denkpause()
        L = pz("$880 : 2 = 440$,  also  $f = 440 Hz$", x=-5.6, y=-1) + pgut("Amplitude größer: lauter", "Frequenz gleich: Tonhöhe bleibt", y=-1.9, d=.85)
        self.sag("Es sind vierhundertvierzig Hertz. Das ist der Ton, nach dem Orchester stimmen.", L[0], unter="Es sind 440 Hz. Das ist der Ton, nach dem Orchester stimmen.")
        self.sag("Stärkeres Anschlagen macht den Ton lauter. Die Tonhöhe bleibt gleich.", L[1], L[2])
        k, m = self.kasten("Schwingungen", "große Amplitude:  lauter Ton", "große Frequenz:  hoher Ton", "Frequenz:  Schwingungen in einer Sekunde, in Hertz")
        self.sag("Merke: Die Amplitude bestimmt, wie laut ein Ton ist.", k, m[0])
        self.sag("Die Frequenz bestimmt, wie hoch er ist.", m[1], m[2], pause=.8)
