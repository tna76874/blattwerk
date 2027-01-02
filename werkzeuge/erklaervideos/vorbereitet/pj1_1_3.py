"""PJ1-1.3 Geladene Teilchen im elektrischen Feld"""
from physik import *


class PJ1_1_3(Physik):
    nummer, titel = "PJ1-1.3", "Geladene Teilchen im elektrischen Feld"
    kurz, code = "Elektronen auf Tempo bringen", "M3EXK"

    def inhalt(self):
        groessen(q=STROM, e=STROM, U=SPANNUNG, Ekin=KRAFT, W=KRAFT, v=LAENGE)
        self.teil("Beschleunigen mit Spannung")
        def platte(x, z, h=3.4): return VGroup(Rectangle(width=.46, height=h, color=DUNKEL, stroke_width=4, fill_color=GELB if z == "+" else WHITE, fill_opacity=1).move_to(pt(x, 0)), *[text("$+$" if z == "+" else "$-$", 24, DUNKEL, True).move_to(pt(x, h / 2 - .4 - i * (h - .8) / 4)) for i in range(5)])
        fe = [pfeil((-2.2, y), (-5.8, y), FELD, 4, .2) for y in (-1.4, -.75, .75, 1.4)]; el = ladung((-5.6, 0), "−", .24); fp = vektor((-5.35, 0), (1.2, 0), "F", DUNKEL, UP, grund=GRUND); un = ph("Spannung $U$", 34).move_to(pt(-4, 2.15))
        w = pz("Kraft zur positiven Platte", "gleich groß auf dem ganzen Weg:", "gleichmäßig beschleunigt", "Feldenergie wird zu", "Bewegungsenergie $E_{kin}$.", x=-.9, y=1.6, d=.88, g=36)
        self.sag("Ein Elektron startet an der negativen Platte. Zwischen den Platten liegt eine Spannung.", [platte(-6, "−"), platte(-2, "+"), un], [*fe, el])
        self.sag("Das Elektron ist negativ. Die Kraft zeigt deshalb gegen die Feldlinien, zur positiven Platte.", [fp, w[0]])
        self.sag("Das Feld ist überall gleich stark, also bleibt auch die Kraft gleich. Das Elektron wird gleichmäßig schneller.", [FadeOut(fp), w[1], w[2]], [el.animate.move_to(pt(-2.45, 0))])
        self.sag("Energie aus dem Feld wird dabei zu Bewegungsenergie.", [w[3], w[4]])
        self.teil("Die Energie berechnen")
        w = pz("$E_{kin} = q · U$", "Elektron,  $U = 200 V$:", "$E_{kin} = e · 200 V = 200 eV$", "$1 eV = 1,6 · 10^{-19} J$", "$E_{kin} = 200 · 1,6 · 10^{-19} J = 3,2 · 10^{-17} J$", x=-5.6, y=1.9, d=1, g=42)
        self.sag("Die Energie ist ganz einfach: Ladung mal Spannung.", w[0])
        self.sag("Ein Elektron, das zweihundert Volt durchläuft, hat danach zweihundert Elektronenvolt.", w[1], w[2], unter="Ein Elektron, das 200 V durchläuft, hat danach 200 eV.")
        self.sag("Ein Elektronenvolt ist eine sehr kleine Energie. Zum Weiterrechnen wandeln Sie in Joule um.", w[3], w[4])
        self.sag("Der Abstand der Platten kommt nicht vor. Nur die Spannung zählt.")
        self.teil("Von der Energie zur Geschwindigkeit")
        w = pz("$\\dfrac{1}{2} · m · v^{2} = e · U$", "$v = \\sqrt{\\dfrac{2 · e · U}{m}}$", "$v = \\sqrt{\\dfrac{2 · 3,2 · 10^{-17} J}{9,11 · 10^{-31} \\,'kg'}} = <v|8,4 · 10^{6} \\;'m/s'>$", "vierfache Spannung:  doppelte Geschwindigkeit", x=-5.6, y=2, d=1.55, g=36)
        self.sag("Die Bewegungsenergie ist ein halb m v Quadrat. Setzen Sie beides gleich.", w[0], unter="Die Bewegungsenergie ist ½ · m · v². Setzen Sie beides gleich.")
        self.sag("Aufgelöst nach v steht die Spannung unter der Wurzel.", w[1])
        self.sag("Nach zweihundert Volt ist das Elektron schon über acht Millionen Meter pro Sekunde schnell.", w[2], unter="Nach 200 V ist das Elektron schon über acht Millionen Meter pro Sekunde schnell.")
        self.sag("Wegen der Wurzel braucht man für die doppelte Geschwindigkeit die vierfache Spannung.", w[3])
        self.teil("Quer zum Feld")
        q = lambda y, z: VGroup(Rectangle(width=4, height=.3, color=DUNKEL, stroke_width=4, fill_color=GELB if z == "+" else WHITE, fill_opacity=1).move_to(pt(-3.6, y)), *[text("$+$" if z == "+" else "$-$", 30, DUNKEL, True).move_to(pt(-5.2 + .8 * i, y)) for i in range(5)])
        fe = [pfeil((-5.3 + i * .68, 1.35), (-5.3 + i * .68, -1.35), FELD, 4, .2) for i in range(6)]; el = ladung((-6.3, -.7), "−", .2); vp = vektor((-6.05, -.7), (.9, 0), "v", LAENGE, DOWN, grund=GRUND); y = lambda x: -.7 + (.1 * (x + 5.6) ** 2 if x > -5.6 else 0)
        ba = VMobject(color=DUNKEL, stroke_width=6).set_points_smoothly([pt(x, y(x)) for x in np.linspace(-6.1, -1.6, 40)]); fp = vektor((-3.6, y(-3.6)), (0, .95), "F", DUNKEL, LEFT, grund=GRUND)
        w = pz("waagrecht: keine Kraft,", "$v$ bleibt hier gleich", "senkrecht: gleiche Kraft,", "gleichmäßig beschleunigt", "Bahn:  Parabel zur $+$ Platte", x=-.9, y=1.6, d=.88, g=36)
        self.sag("Nun fliegt das Elektron quer in das Feld hinein.", [q(1.55, "+"), q(-1.55, "−"), *fe], [el, vp])
        self.sag("In Flugrichtung wirkt keine Kraft. Dort bleibt die Geschwindigkeit gleich.", [w[0], w[1]])
        self.sag("Senkrecht dazu zieht die Kraft nach oben zur positiven Platte, immer gleich stark.", [fp, w[2], w[3]])
        self.sag("Das kennen Sie vom waagrechten Wurf. Die Bahn ist eine Parabel.", [Create(ba), FadeIn(w[4])])
        self.heft("Ein Elektron durchläuft $800 V$ aus der Ruhe.", "(1)  Geben Sie seine Energie in eV an.", "(2)  Nach $200 V$ sind es $8,4 · 10^{6} \\;'m/s'$.", "Bestimmen Sie $v$ nach $800 V$.", "(3)  Ein Proton fliegt quer ins Feld. Beschreiben Sie die Bahn.")
        self.sag("Jetzt Sie: Die zweite Aufgabe geht ohne Taschenrechner. Halten Sie das Video dafür an.")
        self.denkpause()
        L = pgut("$E_{kin} = 800 eV$", y=-1.5) + pz("$4$-fache Spannung, doppeltes $v$:  $<v|16,8 · 10^{6} \\;'m/s'>$", x=-5.6, y=-2.3) + pgut("Parabel, gebogen zur negativen Platte", y=-3.1)
        self.sag("Das Elektron hat achthundert Elektronenvolt.", L[0], unter="Das Elektron hat 800 eV.")
        self.sag("Die Spannung ist viermal so groß, die Geschwindigkeit also doppelt so groß.", L[1])
        self.sag("Das Proton ist positiv. Seine Parabel biegt sich zur negativen Platte.", L[2])
        k, m = self.kasten("Teilchen im elektrischen Feld", "Energie aus dem Feld:  $E_{kin} = q · U$", "$1 eV$: ein Elektron durchläuft $1 V$", "quer zum Feld:  Parabelbahn")
        self.sag("Merke: Die aufgenommene Energie ist Ladung mal Spannung.", k, m[0], m[1])
        self.sag("Quer zum homogenen Feld fliegt ein geladenes Teilchen auf einer Parabel.", m[2], pause=.8)
