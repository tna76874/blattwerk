"""PJ1-1.1 Ladung und elektrisches Feld"""
from physik import *


class PJ1_1_1(Physik):
    nummer, titel = "PJ1-1.1", "Ladung und elektrisches Feld"
    kurz, code = "Kraft ohne Berührung", "N9DWK"

    def inhalt(self):
        groessen(F=KRAFT, q=STROM, Q=STROM, e=STROM, N=LAENGE)
        self.teil("Zwei Sorten Ladung")
        def paar(y, a, b, zu):
            l = [ladung((-5.1, y), a, .32), ladung((-3.1, y), b, .32)]; s = 1 if zu else -1; x = (.34, .34 + .62) if zu else (-.34, -.34 - .62)
            return l, [pfeil((-5.1 + x[0], y), (-5.1 + x[1], y)), pfeil((-3.1 - x[0], y), (-3.1 - x[1], y))]
        p = [paar(1.6, "+", "+", False), paar(.1, "−", "−", False), paar(-1.4, "+", "−", True)]
        w = pz("gleichnamig:  Abstoßung", "ungleichnamig:  Anziehung", "Beide Kräfte sind gleich groß.", x=-.6, y=1, d=1.2)
        self.sag("Es gibt positive und negative Ladungen. Gleichnamige stoßen sich ab.", [*p[0][0], *p[1][0]], [*p[0][1], *p[1][1], w[0]])
        self.sag("Ungleichnamige ziehen sich an. Die beiden Kräfte sind immer gleich groß.", [*p[2][0], *p[2][1], w[1]], w[2])
        self.sag("Die Kugeln berühren sich dabei nicht. Wie kommt die Kraft also hinüber?")
        self.teil("Das elektrische Feld")
        P = [(-5.3, 0, 1), (-2.3, 0, -1)]; fl = feldlinien(P, (20, 50, 80, 115, 150, 180, 210, 245, 280, 310, 340, 0), (-7, -2.6, -.5, 2.6), r0=.3); fl.add(*feldlinien(P, (0, 45, -45), (-7, -2.6, -.5, 2.6), r0=.3, von=1)); l = [ladung(P[0], "+", .3), ladung(P[1], "−", .3)]
        w = pz("Jede Ladung hat ein Feld um sich.", "Linien: von $+$ nach $-$", "dicht:  starkes Feld", "Sie kreuzen sich nie.", x=.3, y=1.5, d=1)
        self.sag("Jede Ladung ist von einem elektrischen Feld umgeben. Dieses Feld vermittelt die Kraft.", l, w[0])
        self.sag("Man zeichnet es mit Feldlinien. Sie beginnen an positiven und enden an negativen Ladungen.", fl, w[1])
        self.sag("Wo die Linien dicht liegen, ist das Feld stark. Kreuzen können sie sich nicht, denn an jedem Ort gibt es nur eine Kraftrichtung.", w[2], w[3])
        self.sag("Die Linien sind ein Modell. Auch zwischen ihnen ist das Feld da.")
        self.teil("In welche Richtung wirkt die Kraft?")
        pl = lambda x, z, n: VGroup(Rectangle(width=4.6, height=.3, color=DUNKEL, stroke_width=4, fill_color=GELB if z == "+" else WHITE, fill_opacity=1).move_to(pt(-4, x)), *[text("$+$" if z == "+" else "$-$", 30, DUNKEL, True).move_to(pt(-5.9 + .76 * i, x)) for i in range(n)])
        fe = [pfeil((-6.1 + i * .7, 1.6), (-6.1 + i * .7, -1.6), FELD, 4, .2) for i in range(7)]; a, b = ladung((-5.05, .35), "+", .24), ladung((-2.95, -.35), "−", .24); fa, fb = vektor((-5.05, .1), (0, -1), "F", KRAFT, LEFT, grund=GRUND), vektor((-2.95, -.1), (0, 1), "F", KRAFT, RIGHT, grund=GRUND)
        w = pz("Platten: Feld überall gleich stark", "positive Ladung:", "Kraft in Pfeilrichtung", "negative Ladung:", "Kraft gegen die Pfeilrichtung", x=-.5, y=1.7, d=.88, g=36)
        self.sag("Zwischen zwei geladenen Platten verlaufen die Feldlinien parallel. Das Feld ist hier überall gleich stark, man nennt es homogen.", [pl(1.8, "+", 6), pl(-1.8, "−", 6)], [*fe, w[0]])
        self.sag("Die Pfeile zeigen, wohin eine positive Ladung gezogen wird.", [a, w[1]], [fa, w[2]])
        self.sag("Bei einer negativen Ladung ist es genau umgekehrt.", [b, w[3]], [fb, w[4]])
        self.teil("Ladung kommt in Portionen")
        w = pz("kleinste Portion:   $e = 1,6 · 10^{-19} C$", "$Q = N · e$", "Kugel mit  $Q = -8 nC$", "$N = \\dfrac{8 · 10^{-9} C}{1,6 · 10^{-19} C} = <N|5 · 10^{10}>$", x=-5.6, y=1.9, d=1.15, g=42)
        self.sag("Ladung gibt es nur in ganzen Portionen. Die kleinste ist die Elementarladung. Ein Elektron trägt genau eine davon, und zwar negativ.", w[0])
        self.sag("Die Ladung ist also Anzahl mal Elementarladung.", w[1])
        self.sag("Ein Beispiel: Eine Kugel trägt minus acht Nanocoulomb. Teilen Sie durch die Elementarladung.", w[2])
        self.sag("Die Kugel hat fünfzig Milliarden Elektronen zu viel.", w[3])
        self.heft("Einer Folie fehlen $20$ Milliarden Elektronen.", "(1)  Geben Sie das Vorzeichen ihrer Ladung an.", "(2)  Berechnen Sie ihre Ladung.", "(3)  Ein Elektron ist im Feld der Folie.", "Geben Sie die Richtung der Kraft an.")
        self.sag("Jetzt Sie: Eine Milliarde ist zehn hoch neun. Halten Sie das Video dafür an.")
        self.denkpause()
        L = pgut("positiv, denn Elektronen sind negativ", y=-1.4) + pz("$Q = 2 · 10^{10} · 1,6 · 10^{-19} C = 3,2 nC$", x=-5.6, y=-2.2) + pgut("zur Folie hin", y=-3)
        self.sag("Fehlen negative Elektronen, ist die Folie positiv geladen. Es sind drei Komma zwei Nanocoulomb.", L[0], L[1])
        self.sag("Das Elektron ist negativ. Es wird von der positiven Folie angezogen.", L[2])
        k, m = self.kasten("Elektrisches Feld", "Das Feld vermittelt die Kraft zwischen Ladungen.", "Feldlinien laufen von $+$ nach $-$, dicht heißt stark.", "Sie zeigen die Kraft auf eine positive Ladung.")
        self.sag("Merke: Das elektrische Feld vermittelt die Kraft zwischen Ladungen.", k, m[0])
        self.sag("Feldlinien laufen von Plus nach Minus und zeigen die Kraft auf eine positive Ladung.", m[1], m[2], pause=.8)
