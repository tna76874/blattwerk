"""PJ1-5.3 Der elektromagnetische Schwingkreis"""
from physik import *


class PJ1_5_3(Physik):
    nummer, titel = "PJ1-5.3", "Der elektromagnetische Schwingkreis"
    kurz, code = "Ladung pendelt wie eine Masse an der Feder", "KFC4C"

    def inhalt(self):
        groessen(Q=FELD, I=STROM, U=FELD, s=FELD, v=STROM, E=DUNKEL, T=LAENGE, f=LAENGE)
        def kreis(x, y, oben=None, strom=0, b=1.8, h=1.9):
            """Kondensator links, Spule rechts. strom: 1 im Uhrzeigersinn, -1 dagegen"""
            G = VGroup(kondensator((x - b / 2, y), .7, .24, oben), leitung((x - b / 2, y + .12), (x - b / 2, y + h / 2), (x + b / 2, y + h / 2), (x + b / 2, y + .68)), leitung((x - b / 2, y - .12), (x - b / 2, y - h / 2), (x + b / 2, y - h / 2), (x + b / 2, y - .68)), spulenzeichen((x + b / 2, y)))
            if strom: G.add(pfeil((x - .35 * strom, y + h / 2), (x + .4 * strom, y + h / 2), STROM, 8), ph("$I$", 30).move_to(pt(x, y + h / 2 + .32)), *[pfeil((x + b / 2 + q, y - .55 * strom), (x + b / 2 + q, y + .55 * strom), FELD, 4, .15) for q in (-.18, .32)])
            return G
        self.teil("Zwei Bauteile, ein Kreis")
        g0 = kreis(-4, .3, "+", b=2.6, h=2.6); na = [text("Kondensator", 26).move_to(pt(-4.35, .3)).shift(RIGHT * .2), text("Spule", 26).move_to(pt(-2.05, .3))]; na[0].move_to(pt(-3.95, .3))
        w = pz("Kondensator:  Energie im elektrischen Feld", "Spule:  Energie im magnetischen Feld", "keine Batterie mehr im Kreis", x=-1.2, y=1.5, d=1, g=36)
        self.sag("Ein geladener Kondensator wird mit einer Spule verbunden. Eine Batterie gibt es nicht mehr.", [g0, *na], w[2])
        self.sag("Der Kondensator speichert Energie in seinem elektrischen Feld, die Spule in ihrem Magnetfeld.", w[0], w[1])
        self.teil("Eine Schwingung in vier Bildern")
        K4 = [kreis(-5.2, .6, "+"), kreis(-1.75, .6, None, 1), kreis(1.7, .6, "−"), kreis(5.15, .6, None, -1)]; tx = [VGroup(ph(a, 34), text(b, 26), text(c, 26)).arrange(DOWN, buff=.18).move_to(pt(x, -1.55)) for a, b, c, x in (("$t = 0$", "Kondensator voll", "kein Strom", -5.2), ("$t = \\tfrac{T}{4}$", "Kondensator leer", "Strom am größten", -1.75), ("$t = \\tfrac{T}{2}$", "umgekehrt geladen", "kein Strom", 1.7), ("$t = \\tfrac{3 \\,T}{4}$", "Kondensator leer", "Strom andersherum", 5.15))]; [q.shift(UP * .2) for q in tx]
        self.sag("Am Anfang ist der Kondensator voll. Die ganze Energie steckt im elektrischen Feld.", [K4[0], tx[0]])
        self.sag("Er entlädt sich über die Spule. Nach einer Viertelperiode ist er leer. Jetzt ist der Strom am größten und die Energie steckt im Magnetfeld.", [K4[1], tx[1]])
        self.sag("Der Strom fließt weiter und lädt den Kondensator umgekehrt auf.", [K4[2], tx[2]])
        self.sag("Dann läuft alles rückwärts. So schwingt die Ladung hin und her.", [K4[3], tx[3]])
        self.teil("Warum hört der Strom nicht auf?")
        w = pz("Kondensator leer:  Nichts treibt den Strom mehr an.", "Sinkt der Strom, wird das Magnetfeld schwächer.", "Änderung des Flusses:  Spannung wird induziert.", "Lenz:  Sie treibt den Strom in derselben Richtung weiter.", x=-5.6, y=1.7, d=1, g=40)
        self.sag("Ist der Kondensator leer, treibt nichts mehr den Strom an. Trotzdem fließt er weiter. Warum?", w[0])
        self.sag("Würde der Strom sinken, würde auch das Magnetfeld schwächer. Diese Änderung induziert eine Spannung.", w[1], w[2])
        self.sag("Nach Lenz wirkt sie der Änderung entgegen, sie hält den Strom also aufrecht. Die Spule wirkt wie die Trägheit einer Masse.", w[3])
        self.teil("Wie beim Federpendel")
        R = [["Federpendel", "Schwingkreis"], ["Auslenkung $s$", "Ladung $Q$"], ["Geschwindigkeit $v$", "Stromstärke $I$"], ["Spannenergie", "Energie im elektrischen Feld"], ["Bewegungsenergie", "Energie im Magnetfeld"], ["Trägheit der Masse", "Induktion in der Spule"], ["Reibung", "Widerstand der Leitungen"]]; G, Z = tabelle([[""] * 2] * 7, (-.4, .2), (5, 6), .72, 32); Z = [[ph(t, 32, fett=i == 0).move_to(G[i * 2 + j]) for j, t in enumerate(r)] for i, r in enumerate(R)]
        self.sag("Der Schwingkreis verhält sich genau wie ein Federpendel. Der Auslenkung entspricht die Ladung, der Geschwindigkeit die Stromstärke.", [G, *Z[0], *Z[1]], [*Z[2]])
        self.sag("Statt Spannenergie gibt es Energie im elektrischen Feld, statt Bewegungsenergie Energie im Magnetfeld.", [*Z[3]], [*Z[4]])
        self.sag("Und wie Reibung ein Pendel dämpft, dämpft der Widerstand den Schwingkreis.", [*Z[5]], [*Z[6]])
        self.teil("Ladung und Strom im Diagramm")
        D = Diagramm((0, 2, .25), (-1, 1, 1), ("$t$", "$Q$, $I$"), (-6, -1.9), 5.4, 3.7, gitter=False, zahlen=(False, False)); k1 = D.kurve(lambda t: .9 * np.cos(TAU * t), 0, 2, FELD); k2 = D.kurve(lambda t: .7 * np.sin(TAU * t), 0, 2, STROM, True); pe = masse(D.p(1, .95), D.p(2, .95), "$T$", UP, LAENGE, 32, .05)
        w = pz("durchgezogen:  Ladung $Q$", "gestrichelt:  Strom $I$", "$Q$ am größten:  $I = 0$", "$Q = 0$:  $I$ am größten", x=.3, y=1.6, d=.95, g=36)
        self.sag("Ladung und Strom ändern sich sinusförmig, aber um eine Viertelperiode versetzt.", [D, k1, pe, w[0]], [k2, w[1]])
        self.sag("Immer wenn der Kondensator voll ist, ist der Strom null, und umgekehrt.", w[2], w[3])
        self.heft("Bei einem Schwingkreis misst man  $T = 8 ms$.", "Bei  $t = 0$  ist der Kondensator voll geladen.", "(1)  Berechnen Sie die Frequenz.", "(2)  Geben Sie an, wo die Energie nach $2 ms$ steckt.", "(3)  Beschreiben Sie den Kondensator nach $4 ms$.")
        self.sag("Jetzt Sie: Vergleichen Sie mit den vier Bildern. Halten Sie das Video dafür an.")
        self.denkpause()
        L = pgut("$f = 1 : 0,008 s = 125 Hz$", "im Magnetfeld der Spule", "voll, aber umgekehrt geladen", y=-1.5, d=.82, g=36)
        self.sag("Die Frequenz ist eins durch null Komma null null acht Sekunden, also einhundertfünfundzwanzig Hertz.", L[0], unter="Die Frequenz ist eins durch 0,008 s, also 125 Hz.")
        self.sag("Nach zwei Millisekunden ist eine Viertelperiode vorbei, die Energie steckt im Magnetfeld.", L[1], unter="Nach 2 ms ist eine Viertelperiode vorbei, die Energie steckt im Magnetfeld.")
        self.sag("Nach einer halben Periode ist der Kondensator umgekehrt geladen.", L[2])
        k, m = self.kasten("Schwingkreis", "Energie pendelt zwischen elektrischem Feld und Magnetfeld.", "$Q$ entspricht $s$,  $I$ entspricht $v$", "Induktion hält den Strom in Gang, wie Trägheit.")
        self.sag("Merke: Im Schwingkreis pendelt Energie zwischen Kondensator und Spule.", k, m[0])
        self.sag("Er verhält sich wie ein Federpendel.", m[1], m[2], pause=.8)
