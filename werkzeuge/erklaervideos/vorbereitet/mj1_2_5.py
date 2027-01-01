"""MJ1-2.5 Mittelwert und Rotationskörper"""
from bausteine import *


class MJ1_2_5(Video):
    nummer, titel = "MJ1-2.5", "Mittelwert und Rotationskörper"
    kurz, code = "Integrale im Einsatz", "M9JXX"

    def inhalt(self):
        self.teil("Der Mittelwert")
        N = Netz((-1, 4), (0, 10), .8, .4, ort=(-4.3, -.2), schritt=(1, 2)); g = lambda x: x * x; K1 = N.kurve(g, -1, 3.16, Y_); F = flaeche(N, g, 0, 3, BLAUFELD); R_ = Polygon(N.p(0, 0), N.p(3, 0), N.p(3, 3), N.p(0, 3), color=C_, stroke_width=6, fill_color=OCKERHELL, fill_opacity=.5); r = [satz("$m = \\dfrac{1}{b - a} \\int^{b}_{a} f(x)\\,dx$", -1.3, 1.7, g=44), *zl("$f(x) = x^{2}$  auf $[0; 3]$", "$m = \\frac{1}{3} · 9 = 3$", "gleich große Flächen", x=-1.3, y=.3, d=.95, g=40)]
        self.sag("Wie groß ist x Quadrat im Durchschnitt zwischen null und drei?", [N, K1], r[1], unter="Wie groß ist x² im Durchschnitt zwischen 0 und 3?")
        self.sag("Teilen Sie das Integral durch die Länge des Intervalls. Der Mittelwert ist drei.", F, r[0], r[2], unter="Teilen Sie das Integral durch die Länge des Intervalls. Der Mittelwert ist 3.")
        self.sag("Anschaulich: Das Rechteck mit der Höhe drei ist genauso groß wie die Fläche unter dem Graphen.", R_, r[3], unter="Anschaulich: Das Rechteck mit der Höhe 3 ist genauso groß wie die Fläche unter dem Graphen.")
        self.teil("Ein Graph dreht sich")
        N = Netz((0, 5), (-3, 3), .85, .62, ort=(-4, -.1)); g = np.sqrt; K1 = N.kurve(g, 0, 4, Y_, n=200); K2 = N.kurve(lambda x: -np.sqrt(x), 0, 4, Y_, breite=4, n=200); F = flaeche(N, g, 0, 4, BLAUFELD, n=200); Fu = flaeche(N, lambda x: -np.sqrt(x), 0, 4, BLAUFELD, n=200, deckung=.4); el = lambda x, c=DUNKEL, **k: Ellipse(width=.5 * np.sqrt(x) / 2, height=2 * np.sqrt(x) * .62, color=c, stroke_width=5, **k).move_to(N.p(x, 0)); sch = el(2, M_, fill_color=ROTHELL, fill_opacity=.9); E1 = el(4); r = [satz("$V = π · \\int^{b}_{a} (f(x))^{2}\\,dx$", -.7, 1.8, g=44), *zl("Scheibe:  Radius $f(x)$", "Kreisfläche:  $π · (f(x))^{2}$", "$V = π · \\int^{4}_{0} x\\,dx = 8π \\approx 25,1$", x=-.7, y=.6, d=.95, g=38)]
        self.sag("Die Fläche unter der Wurzelfunktion dreht sich um die x-Achse. Es entsteht ein Körper.", [N, K1, F], [Create(K2), FadeIn(Fu), FadeIn(E1)])
        self.sag("Schneiden Sie ihn in dünne Scheiben. Jede ist ein Kreis mit dem Radius f von x.", sch, r[1], r[2])
        self.sag("Das Integral zählt alle Scheiben zusammen.", r[0])
        self.sag("Die Wurzel quadriert ist x. Das Volumen ist acht Pi, ungefähr fünfundzwanzig Komma eins.", r[3], unter="Die Wurzel quadriert ist x. Das Volumen ist 8 Pi, ungefähr 25,1.")
        self.teil("Die Probe mit dem Kegel")
        z = fz("$f(x) = 0,5x$  auf $[0; 6]$:   Kegel", "$V = π · \\int^{6}_{0} 0,25x^{2}\\,dx = 18π$", "Kegel:  $r = 3$,  $h = 6$", "$V = \\frac{1}{3} · π · 3^{2} · 6 = 18π$  ✓", y=1.8, d=1.05, g=44); [faerbe([z[3][-1]], GRUEN)]
        self.sag("Stimmt die Formel? Dreht sich eine Gerade durch den Ursprung, entsteht ein Kegel.", z[0])
        self.sag("Mit dem Integral kommen achtzehn Pi heraus. Vergessen Sie nicht, auch die null Komma fünf zu quadrieren.", z[1], unter="Mit dem Integral kommen 18 Pi heraus. Vergessen Sie nicht, auch die 0,5 zu quadrieren.")
        self.sag("Die bekannte Kegelformel liefert dasselbe.", z[2], z[3])
        self.teil("Flächen ohne Ende")
        N = Netz((0, 7), (0, 3), .7, .9, ort=(-3.8, -.1)); g = lambda x: 1 / x ** 2; K1 = N.kurve(g, .578, 7, Y_); F = flaeche(N, g, 1, 7, BLAUFELD); r = fz("$\\int^{z}_{1} \\frac{1}{x^{2}}\\,dx = 1 - \\frac{1}{z}$", "$z → ∞$:   Inhalt $1$", "$\\int^{z}_{1} \\frac{1}{x}\\,dx = \\ln(z)$", "$z → ∞$:   kein Grenzwert", x=-.5, y=1.8, d=1.05, g=42); faerbe(r[1], GRUEN); faerbe(r[3], ROT)
        self.sag("Diese Fläche reicht unendlich weit nach rechts. Hat sie trotzdem einen endlichen Inhalt?", [N, K1, F])
        self.sag("Integrieren Sie bis z und lassen Sie z wachsen. Der Inhalt nähert sich der eins.", r[0], r[1], unter="Integrieren Sie bis z und lassen Sie z wachsen. Der Inhalt nähert sich der 1.")
        self.sag("Bei eins durch x klappt es nicht. Der Logarithmus wächst über jede Grenze.", r[2], r[3], unter="Bei 1 durch x klappt es nicht. Der Logarithmus wächst über jede Grenze.")
        self.heft("(1)  Mittelwert von $f(x) = e^{x}$ auf $[0; 2]$", "(2)  $f(x) = 2$ dreht sich über $[0; 5]$ um die $x$-Achse. Volumen?", "(3)  Inhalt unter $f(x) = e^{-x}$ ab $x = 0$, ohne Ende")
        self.sag("Jetzt Sie: Berechnen Sie Mittelwert, Volumen und Flächeninhalt. Halten Sie das Video dafür an.")
        self.denkpause()
        L = gut("$\\frac{1}{2} · (e^{2} - 1) \\approx 3,19$", "$π · \\int^{5}_{0} 4\\,dx = 20π \\approx 62,8$", "$1 - e^{-z} → 1$", y=0, d=1.05)
        self.sag("Beim Mittelwert teilen Sie durch zwei. Der Körper ist ein Zylinder mit dem Volumen zwanzig Pi.", L[0], L[1], unter="Beim Mittelwert teilen Sie durch 2. Der Körper ist ein Zylinder mit dem Volumen 20 Pi.")
        self.sag("Die unendlich lange Fläche hat den Inhalt eins.", L[2], unter="Die unendlich lange Fläche hat den Inhalt 1.")
        k, m = self.kasten("Integrale anwenden", "Mittelwert: Integral durch Intervalllänge", "Rotation:  $V = π · \\int^{b}_{a} (f(x))^{2}\\,dx$", "ohne Ende: Grenzwert für $z → ∞$")
        self.sag("Merke: Der Mittelwert ist das Integral geteilt durch die Länge des Intervalls.", k, m[0])
        self.sag("Beim Rotationskörper quadrieren Sie zuerst die Funktion und integrieren dann.", m[1], m[2], pause=.8)
