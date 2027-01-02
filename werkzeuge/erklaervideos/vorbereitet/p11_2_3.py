"""P11-2.3 Fallen und Werfen mit Kräften"""
from physik import *


class P11_2_3(Physik):
    nummer, titel = "P11-2.3", "Fallen und Werfen mit Kräften"
    kurz, code = "Wenn die Luft bremst", "R99RA"

    def inhalt(self):
        groessen(F=KRAFT, m=ROT, a=GRUEN, v=BLAU, g=ROT, t=LAENGE)
        self.teil("Zwei Kräfte beim Fallen")
        def ball(x, o): return VGroup(Circle(.4, color=DUNKEL, stroke_width=4, fill_color=HELL, fill_opacity=1).move_to(pt(x, .2)), pfeil((x, -.2), (x, -1.9), KRAFT, 10, .34), *([pfeil((x, .6), (x, .6 + o), KRAFT, 10, min(.34, o * .6))] if o else []))
        B = [ball(-5.3, 0), ball(-3.3, .85), ball(-1.3, 1.7)]; nn = [ph(t, 32).move_to(pt(x, -2.35)) for t, x in (("Start", -5.3), ("schneller", -3.3), ("am Ende", -1.3))]; w = pz("nach unten:  Gewichtskraft", "nach oben:  Luftwiderstand", "wächst mit dem Tempo", "und mit der Fläche", "gleich groß:  $v$ konstant", x=.1, y=1.7, d=.9, g=38)
        self.sag("Beim Loslassen wirkt nur die Gewichtskraft. Der Körper wird schneller.", [B[0], nn[0], w[0]])
        self.sag("Mit dem Tempo wächst der Luftwiderstand. Auch eine große Fläche bremst.", [B[1], nn[1], w[1]], w[2], w[3])
        self.sag("Irgendwann sind beide Kräfte gleich groß. Der Körper fällt dann mit konstanter Geschwindigkeit weiter.", [B[2], nn[2], w[4]])
        self.teil("Der Sprung aus dem Flugzeug")
        D = Diagramm((0, 20, 5), (0, 60, 20), ("$t$ in s", "$v$ in m/s"), (-5.8, -2.2), 6, 4.1); ku = D.kurve(lambda t: 50 * np.tanh(9.81 * t / 50), 0, 20, BLAU); fr = D.kurve(lambda t: 9.81 * t, 0, 6, GRAU, strich=True); bu = [text(t, 36, DUNKEL, True).move_to(D.p(x, y)) for t, x, y in (("A", 2.1, 8), ("B", 6.5, 36), ("C", 15, 44))]; w = pz("gestrichelt:  ohne Luft", "A:  fast freier Fall", "B:  $a$ wird kleiner", "C:  $a = 0$", "$50 m/s = 180 km/h$", x=1.4, y=1.8, d=.9, g=38)
        self.sag("So wird eine Fallschirmspringerin schneller, bevor sie den Schirm öffnet. Gestrichelt siehst du den Fall ohne Luft.", [D, ku, fr, w[0]])
        self.sag("Am Anfang ist beides fast gleich. Dann bremst die Luft immer mehr.", [bu[0], w[1]], [bu[1], w[2]])
        self.sag("Am Ende sind es konstant fünfzig Meter pro Sekunde, also einhundertachtzig Kilometer pro Stunde.", [bu[2], w[3]], w[4], unter="Am Ende sind es konstant 50 Meter pro Sekunde, also 180 Kilometer pro Stunde.")
        self.teil("Die resultierende Kraft")
        w = pz("Masse $60 kg$,  Luftwiderstand gerade $300 N$", "$F_G = 60 · 9,81 ≈ 589$,  also $589 N$", "$F = 589 - 300 = 289$,  also $289 N$", "$a = 289 : 60 ≈ 4,8$,  also $4,8 m/s²$", "Endgeschwindigkeit:  Luftwiderstand $589 N$", x=-5.6, y=1.8, d=.95, g=42, bis=6)
        self.sag("Mitten im Fall bremst die Luft mit dreihundert Newton. Die Gewichtskraft ist fünfhundertneunundachtzig Newton.", w[0], w[1], unter="Mitten im Fall bremst die Luft mit 300 Newton. Die Gewichtskraft ist 589 Newton.")
        self.sag("Übrig bleiben zweihundertneunundachtzig Newton. Die Beschleunigung ist nur noch vier Komma acht.", w[2], w[3], unter="Übrig bleiben 289 Newton. Die Beschleunigung ist nur noch 4,8.")
        self.sag("Bei der Endgeschwindigkeit ist der Luftwiderstand so groß wie die Gewichtskraft.", w[4])
        self.teil("Kräfte beim Wurf")
        bp = [(-5.8 + 1.5 * i, 1.9 - .42 * i * i) for i in range(4)]; ba = VMobject(color=GRAU, stroke_width=4).set_points_smoothly([pt(-5.8 + 1.5 * i, 1.9 - .42 * i * i) for i in np.linspace(0, 3.1, 40)]); ku = [VGroup(pfeil((x, y), (x, y - 1.05), KRAFT, 8, .28), Circle(.19, color=DUNKEL, stroke_width=3, fill_color=HELL, fill_opacity=1).move_to(pt(x, y))) for x, y in bp[:3]]; w = pz("nur die Gewichtskraft,", "überall gleich groß", "zur Seite:  keine Kraft,", "$v$ bleibt gleich", "nach unten:  $a = g$", x=-.3, y=1.7, d=.9, g=40)
        self.sag("Ein Ball fliegt zur Seite. Welche Kräfte wirken auf ihn, wenn die Luft kaum bremst?", [ba, *ku])
        self.sag("Nur die Gewichtskraft! Eine Wurfkraft gibt es nach dem Loslassen nicht mehr.", w[0], w[1])
        self.sag("Zur Seite wirkt keine Kraft, also fliegt er dort gleichmäßig weiter. Nach unten wird er schneller.", w[2], w[3], w[4])
        self.heft("Regentropfen", "Ein Tropfen ($F_G = 0,5 mN$) fällt.", "(1)  Der Luftwiderstand ist $0,2 mN$. Berechne die", "resultierende Kraft und gib an, was mit $v$ geschieht.", "(2)  Gib den Luftwiderstand an, wenn $v$ konstant ist.")
        self.sag("Jetzt du: Halte das Video an und schreibe in dein Heft.")
        self.denkpause()
        L = pz("$0,5 - 0,2 = 0,3$,  also $0,3 mN$,   $v$ nimmt zu", "$0,5 mN$,  so groß wie die Gewichtskraft", x=-5.6, y=-1.5, d=.85, g=38, bis=5.2)
        self.sag("Es bleiben null Komma drei Millinewton. Der Tropfen wird noch schneller.", L[0], unter="Es bleiben 0,3 Millinewton. Der Tropfen wird noch schneller.")
        self.sag("Bei konstanter Geschwindigkeit sind es null Komma fünf Millinewton.", L[1], unter="Bei konstanter Geschwindigkeit sind es 0,5 Millinewton.")
        k, m = self.kasten("Fallen mit Luft", "Luftwiderstand wächst mit Tempo und Fläche.", "gleich große Kräfte:  Endgeschwindigkeit", "Wurf:  nur die Gewichtskraft wirkt")
        self.sag("Merke: Der Luftwiderstand wächst, bis er so groß ist wie die Gewichtskraft.", k, m[0], m[1])
        self.sag("Nach dem Abwurf wirkt nur noch die Gewichtskraft, wenn man die Luft vernachlässigt.", m[2], pause=.8)
