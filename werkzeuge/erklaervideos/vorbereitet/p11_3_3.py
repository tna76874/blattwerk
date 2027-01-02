"""P11-3.3 Impuls und Rückstoß"""
from physik import *


class P11_3_3(Physik):
    nummer, titel = "P11-3.3", "Impuls und Rückstoß"
    kurz, code = "Schwung, der erhalten bleibt", "AA3WM"

    def inhalt(self):
        groessen(p=KRAFT, m=ROT, v=GRUEN, F=BLAU, t=LAENGE)
        self.teil("Was ist Impuls?")
        f = pz("$p = m · v$", x=-5.6, y=1.8, g=56); w = pz("Lkw:  $10000 kg$ mit $2 m/s$", "$p = 10000 · 2 = 20000$", "Auto:  $1000 kg$ mit $20 m/s$", "$p = 1000 · 20 = 20000$", "Einheit:  kg mal m/s", x=-5.6, y=.7, d=.78, g=40)
        self.sag("Der Impuls ist Masse mal Geschwindigkeit. Man kann auch Schwung sagen.", f[0])
        self.sag("Ein langsamer Lastwagen kann so viel Impuls haben wie ein schnelles Auto.", w[0], w[1])
        self.sag("Beide haben zwanzigtausend Kilogramm mal Meter pro Sekunde.", w[2], w[3], w[4], unter="Beide haben 20000 Kilogramm mal Meter pro Sekunde.")
        self.sag("Der Impuls hat eine Richtung. Nach rechts zählst du ihn positiv, nach links negativ.")
        self.teil("Der Impuls bleibt erhalten")
        def wag(x, y, b, t): return VGroup(Rectangle(width=b, height=.7, color=DUNKEL, stroke_width=4, fill_color=HELL, fill_opacity=1).move_to(pt(x, y)), *[Circle(.15, color=DUNKEL, stroke_width=4, fill_color=WHITE, fill_opacity=1).move_to(pt(x + d * b * .3, y - .48)) for d in (-1, 1)], ph(t, 32).move_to(pt(x, y)))
        A = VGroup(wag(-4.6, 1.4, 1.3, "$1 kg$"), feder((-3.95, 1.4), (-3.35, 1.4), 7, .2), wag(-2.4, 1.4, 1.9, "$2 kg$")); B = VGroup(wag(-5, -.9, 1.3, "$1 kg$"), wag(-2, -.9, 1.9, "$2 kg$")); q = [pfeil((-4.9, -.3), (-6.3, -.3), GRUEN, 8, .28), pfeil((-2, -.3), (-1.3, -.3), GRUEN, 8, .26)]; nn = [ph("$-0,6 m/s$", 32).move_to(pt(-5.5, .15)), ph("$0,3 m/s$", 32).move_to(pt(-1.7, .15))]; w = pz("vorher:  beide ruhen,  $p = 0$", "nachher:", "$1 · (-0,6) = -0,6$", "$2 · 0,3 = 0,6$", "Summe:  wieder $0$", x=-.5, y=1.7, d=.9, g=38)
        self.sag("Zwischen zwei Wagen klemmt eine Feder. Beide ruhen, der Impuls ist null.", [A, w[0]])
        self.sag("Lässt man los, fahren sie auseinander. Der leichte ist doppelt so schnell.", [B, *q, *nn])
        self.sag("Rechne nach: Die Impulse sind gleich groß und entgegengesetzt. Zusammen ist es wieder null.", w[1], [w[2], w[3]], w[4])
        self.teil("Der Sprung vom Boot")
        w = pz("Kind $40 kg$ springt mit $3 m/s$ vom Boot ($60 kg$).", "vorher:  $p = 0$", "nachher:  $40 · 3 + 60 · v = 0$", "$v = -120 : 60 = -2$", "Das Boot fährt mit $2 m/s$ zurück.", x=-5.6, y=1.8, d=.95, g=42, bis=6)
        self.sag("Ein Kind springt mit drei Metern pro Sekunde von einem ruhenden Boot.", w[0], w[1], unter="Ein Kind springt mit 3 Metern pro Sekunde von einem ruhenden Boot.")
        self.sag("Die Summe der Impulse bleibt null.", w[2])
        self.sag("Also fährt das Boot mit zwei Metern pro Sekunde in die andere Richtung. Das ist der Rückstoß.", w[3], w[4], unter="Also fährt das Boot mit 2 Metern pro Sekunde in die andere Richtung. Das ist der Rückstoß.")
        self.teil("Warum fliegt eine Rakete?")
        ra = VGroup(Polygon(pt(-3.2, .9), pt(-3.2, -.1), pt(-2.2, .4), color=DUNKEL, stroke_width=4, fill_color=HELL, fill_opacity=1), Rectangle(width=2, height=1, color=DUNKEL, stroke_width=4, fill_color=WHITE, fill_opacity=1).move_to(pt(-4.2, .4))); ga = [Circle(.12, color=DUNKEL, stroke_width=2, fill_color=GELB, fill_opacity=1).move_to(pt(-5.5 - .3 * i, .4 + d)) for i, d in enumerate((-.2, .25, -.05))]; q = [pfeil((-5.3, -.6), (-6.3, -.6), GRUEN, 8, .28), pfeil((-4.1, 1.35), (-2.6, 1.35), GRUEN, 8, .28)]; nn = [ph("Gas", 34).move_to(pt(-5.8, -1.05)), ph("Rakete", 34).move_to(pt(-3.4, 1.8))]; w = pz("Gas nach hinten,", "Rakete nach vorn", "Impulse gleich groß", "geht auch ohne Luft", x=-1.4, y=1.4, d=.95, g=42)
        self.sag("Eine Rakete stößt Gas nach hinten aus.", [ra, *ga, q[0], nn[0], w[0]])
        self.sag("Das Gas bekommt einen Impuls nach hinten, die Rakete einen gleich großen nach vorn.", [q[1], nn[1], w[1]], w[2])
        self.sag("Luft zum Abstoßen braucht sie nicht. Im Weltall funktioniert das sogar besser.", w[3])
        self.teil("Kraft mal Zeit")
        w = pz("$Δp = F · Δt$", "gleiches $Δp$, längere Zeit:  kleinere Kraft", "Ball fangen:  $p = 6$", "in $0,02 s$:  $6 : 0,02 = 300$,  also $300 N$", "in $0,2 s$:  $6 : 0,2 = 30$,  also $30 N$", x=-5.6, y=1.8, d=.95, g=42, bis=6)
        self.sag("Eine Kraft ändert den Impuls. Je länger sie wirkt, desto kleiner darf sie sein.", w[0], w[1])
        self.sag("Fängst du einen Ball mit starren Armen, spürst du dreihundert Newton.", w[2], w[3], unter="Fängst du einen Ball mit starren Armen, spürst du 300 Newton.")
        self.sag("Gibst du mit den Händen nach, sind es nur dreißig. So wirken auch Airbag und Helm.", w[4], unter="Gibst du mit den Händen nach, sind es nur 30. So wirken auch Airbag und Helm.")
        self.heft("Skateboard", "Mia ($45 kg$) steht still auf dem Skateboard und wirft", "einen Ball ($3 kg$) mit $6 m/s$ nach vorn.", "(1)  Berechne Mias Geschwindigkeit danach.", "(2)  Gib an, in welche Richtung sie rollt.")
        self.sag("Jetzt du: Halte das Video an und rechne in deinem Heft.")
        self.denkpause()
        L = pz("$3 · 6 + 45 · v = 0$,  $v = -18 : 45 = -0,4$", "mit $0,4 m/s$ nach hinten", x=-5.6, y=-1.5, d=.85, g=38, bis=5.2)
        self.sag("Der Ball hat den Impuls achtzehn. Also ist Mias Geschwindigkeit minus null Komma vier.", L[0], unter="Der Ball hat den Impuls 18. Also ist Mias Geschwindigkeit minus 0,4.")
        self.sag("Sie rollt langsam nach hinten.", L[1])
        k, m = self.kasten("Impuls", "$p = m · v$,  mit Richtung", "Summe aller Impulse bleibt gleich", "Rückstoß:  gleich groß, entgegengesetzt")
        self.sag("Merke: Impuls ist Masse mal Geschwindigkeit.", k, m[0])
        self.sag("Wirken nur Kräfte zwischen den Körpern, bleibt die Summe der Impulse gleich.", m[1], m[2], pause=.8)
