"""PJ2-1.4 Elektromagnetische Wellen"""
from physik import *


class PJ2_1_4(Physik):
    nummer, titel = "PJ2-1.4", "Elektromagnetische Wellen"
    kurz, code = "Von der Radiowelle bis zum Röntgenbild", "NPW7R"

    def inhalt(self):
        groessen(λ=LAENGE, c=STROM, f=ZWEI, E=Y_, B=FELD)
        self.teil("Vom Schwingkreis zur Antenne")
        def kreis(x, off): return VGroup(kondensator((x - .8, .6), .7, .24), leitung((x - .8, .72), (x - .8, 1.6), (x + .8, 1.6), (x + .8, 1.28)), leitung((x - .8, .48), (x - .8, -.4), (x + .8, -.4), (x + .8, -.08)), spulenzeichen((x + .8, .6)))
        g1 = kreis(-5.3, 0); g2 = [Line(pt(-2.6, -.7), pt(-2.6, 1.9), color=DUNKEL, stroke_width=9)]; pf = pfeil((-4.1, .6), (-3.2, .6), GRAU, 6); ab = [Arc(r, -50 * DEGREES, 100 * DEGREES, arc_center=pt(-2.6, .6), color=Y_, stroke_width=5) for r in (.6, 1, 1.4)]; an = text("Antenne", 28).move_to(pt(-2.6, -1.1))
        w = pz("Ladung schwingt auf und ab.", "Die Felder lösen sich ab", "und laufen als Welle davon.", x=-.5, y=1.6, d=.95, g=38)
        self.sag("Im Schwingkreis pendeln Ladungen hin und her. Biegt man ihn auf, bleibt ein gerader Stab übrig: eine Antenne.", g1, [pf, *g2, an])
        self.sag("In ihr schwingen die Elektronen auf und ab. Die Felder lösen sich ab und laufen als Welle davon.", w[0], [*[Create(q) for q in ab], FadeIn(w[1]), FadeIn(w[2])])
        self.teil("Was schwingt da?")
        ac = pfeil((-6.3, .5), (-.9, .5), DUNKEL, 5); ew = welle(-6, -1.4, .5, 1, 2, 0, Y_); ep = [pfeil((x, .5), (x, .5 + np.sin(TAU * 2 * (x + 6) / 4.6)), Y_, 4, .14) for x in np.linspace(-6, -1.4, 17) if abs(np.sin(TAU * 2 * (x + 6) / 4.6)) > .3]; bw = VMobject(color=FELD, stroke_width=5).set_points_smoothly([pt(-6 + 4.6 * t + .45 * np.sin(TAU * 2 * t), .5 - .35 * np.sin(TAU * 2 * t)) for t in np.linspace(0, 1, 120)]); bn = [ph("$E$", 32).move_to(pt(-5.0, 1.75)), ph("$B$", 32).move_to(pt(-5.5, -.15))]
        w = pz("$E$ und $B$ schwingen,", "senkrecht zueinander", "und quer zur Ausbreitung:  transversal", "kein Medium nötig", "Vakuum:  $c ≈ 3 · 10^{8} m/s$", x=-.5, y=1.8, d=.92, g=36)
        self.sag("In der Welle schwingen ein elektrisches und ein magnetisches Feld. Beide stehen senkrecht aufeinander.", [ac, ew, *ep, bn[0], w[0]], [bw, bn[1], w[1]])
        self.sag("Und beide stehen quer zur Ausbreitung. Es ist also eine Transversalwelle. Man kann sie polarisieren.", w[2])
        self.sag("Ein Medium braucht sie nicht. Im Vakuum laufen alle diese Wellen gleich schnell, mit Lichtgeschwindigkeit: rund dreihunderttausend Kilometer in der Sekunde.", w[3], w[4], unter="Ein Medium braucht sie nicht. Im Vakuum laufen alle diese Wellen gleich schnell, mit Lichtgeschwindigkeit: rund 300 000 Kilometer in der Sekunde.")
        self.teil("Das Spektrum")
        na = (("Radio", "Rundfunk"), ("Mikro", "WLAN"), ("Infrarot", "Wärmebild"), ("Licht", "Sehen"), ("UV", "Entkeimen"), ("Röntgen", "Knochen"), ("Gamma", "Medizin")); F = [VGroup(Rectangle(width=1.72, height=1, color=DUNKEL, stroke_width=3, fill_color=GELB if i == 3 else WHITE, fill_opacity=1).move_to(pt(-5.3 + 1.77 * i, .9)), text(a, 28, DUNKEL, True).move_to(pt(-5.3 + 1.77 * i, .9))) for i, (a, _) in enumerate(na)]; G_ = [text(b, 24).move_to(pt(-5.3 + 1.77 * i, .05)) for i, (_, b) in enumerate(na)]
        p1 = [pfeil((4.8, 2.1), (-4.8, 2.1), LAENGE, 6), schild(text("Wellenlänge wächst", 28, LAENGE), GRUND).move_to(pt(0, 2.1)).set_z_index(5)]; p2 = [pfeil((-4.8, -.8), (4.8, -.8), ZWEI, 6), schild(text("Frequenz und Energie wachsen", 28, ZWEI), GRUND).move_to(pt(0, -.8)).set_z_index(5)]; w = pz("sichtbares Licht:  etwa $380 nm$ bis $780 nm$", x=-5.6, y=-1.8, g=36)
        self.sag("Alle diese Wellen sind von derselben Art. Sie unterscheiden sich nur in Wellenlänge und Frequenz.", [*F], [*G_])
        self.sag("Nach links werden die Wellen länger, nach rechts steigen Frequenz und Energie.", p1, p2)
        self.sag("Nur ein winziger Ausschnitt ist für uns sichtbar: etwa dreihundertachtzig bis siebenhundertachtzig Nanometer.", w[0], unter="Nur ein winziger Ausschnitt ist für uns sichtbar: etwa 380 bis 780 nm.")
        self.teil("Rechnen mit der Lichtgeschwindigkeit")
        w = pz("$c = λ · f$,   also   $λ = \\dfrac{c}{f}$   und   $f = \\dfrac{c}{λ}$", "Radio, $100 MHz$:   $λ = \\dfrac{3 · 10^{8} m/s}{<f|10^{8} \\,'Hz'>} = 3 m$", "Licht, $600 nm$:   $f = \\dfrac{3 · 10^{8} m/s}{6 · 10^{-7} m} = <f|5 · 10^{14} Hz>$", x=-5.6, y=1.7, d=1.5, g=40)
        self.sag("Es gilt dieselbe Gleichung wie bei jeder Welle. Umgestellt liefert sie Wellenlänge oder Frequenz.", w[0])
        self.sag("Ein Radiosender mit einhundert Megahertz: Die Wellen sind drei Meter lang.", w[1], unter="Ein Radiosender mit 100 MHz: Die Wellen sind 3 m lang.")
        self.sag("Oranges Licht mit sechshundert Nanometer: Die Frequenz ist riesig, fünfhundert Billionen Hertz. Achten Sie auf die Zehnerpotenzen.", w[2], unter="Oranges Licht mit 600 nm: Die Frequenz ist riesig, 500 Billionen Hertz. Achten Sie auf die Zehnerpotenzen.")
        self.heft("Ein Handy funkt mit  $1,5 GHz$.", "(1)  Berechnen Sie die Wellenlänge.", "(2)  Nennen Sie zwei Unterschiede zu einer Schallwelle.")
        self.sag("Jetzt Sie: Schreiben Sie Gigahertz zuerst als Zehnerpotenz. Halten Sie das Video dafür an.")
        self.denkpause()
        L = pz("$λ = \\dfrac{3 · 10^{8} m/s}{1,5 · 10^{9} Hz} = 0,2 m$", x=-5.6, y=-.4, g=40) + pgut("transversal statt longitudinal", "braucht kein Medium", y=-1.6, d=.9)
        self.sag("Drei mal zehn hoch acht durch eins Komma fünf mal zehn hoch neun ergibt null Komma zwei Meter, also zwanzig Zentimeter.", L[0], unter="3 mal zehn hoch acht durch 1,5 mal zehn hoch neun ergibt 0,2 m, also 20 cm.")
        self.sag("Die Funkwelle ist transversal, der Schall in Luft longitudinal. Und nur der Schall braucht ein Medium.", L[1], L[2])
        k, m = self.kasten("Elektromagnetische Wellen", "schwingende Felder, transversal, ohne Medium", "$c = λ · f ≈ 3 · 10^{8} m/s$", "kurze Wellenlänge:  hohe Frequenz, viel Energie")
        self.sag("Merke: Licht, Funk und Röntgenstrahlung sind dieselbe Art von Welle.", k, m[0], m[1])
        self.sag("Je kürzer die Wellenlänge, desto größer sind Frequenz und Energie.", m[2], pause=.8)
