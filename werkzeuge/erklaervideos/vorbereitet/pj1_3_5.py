"""PJ1-3.5 Spulenfelder messen und auswerten"""
from physik import *


class PJ1_3_5(Physik):
    nummer, titel = "PJ1-3.5", "Spulenfelder messen und auswerten"
    kurz, code = "Abi-Training: Vom Messwert zur Feldkonstante", "4KN9N"

    def inhalt(self):
        groessen(B=FELD, I=STROM, l=LAENGE, n=ZWEI, k=Y_)
        self.teil("Die Messung")
        sp = spule((-3.6, .5), 4.2, 1.4, 8); so = VGroup(Line(pt(-6.7, .5), pt(-3.7, .5), color=DUNKEL, stroke_width=10), Dot(pt(-3.7, .5), .13, color=FELD)); ml = masse((-5.7, -.5), (-1.5, -.5), "$l$", DOWN, LAENGE, 34, .1); sn = text("Hallsonde", 28).move_to(pt(-5.6, 2)); sl = Line(pt(-5.9, 1.75), pt(-6.3, .65), color=GRAU, stroke_width=3)
        w = pz("Hallsonde misst $B$ in der Mitte.", "fest:  $<n|n = 400>$,  $I = 2 A$", "verändert:  Länge $l$", "Wie hängt $B$ von $l$ ab?", x=-.6, y=1.6, d=1)
        self.sag("Eine Hallsonde misst die Flussdichte in der Mitte einer Spule.", [sp, w[0]], [so, sn, sl])
        self.sag("Windungszahl und Strom bleiben fest. Nur die Länge wird verändert, die Spule also auseinandergezogen.", [ml, w[1]], w[2])
        self.sag("Ändern Sie immer nur eine Größe, sonst wissen Sie nicht, was gewirkt hat.", w[3])
        self.teil("Die Kurve hilft noch nicht")
        L_, B_ = (.2, .25, .4, .5), (4.9, 4.1, 2.5, 2.0); D = Diagramm((0, .6, .1), (0, 6, 1), ("$l$ in m", "$B$ in mT"), (-5.9, -2.2), 5, 4.2); kz = D.kreuze(L_, B_); tr = D.kurve(lambda x: 1.0 / x, .175, .6, ZWEI, True)
        w = pz("länger:  schwächer", "gekrümmt: Welche Kurve ist das?", "Vermutung:  $B ∼ \\dfrac{1}{l}$", "Produkt  $B · l$  fast konstant", x=.5, y=1.7, d=1.05, g=36)
        self.sag("Je länger die Spule, desto schwächer das Feld. Die Punkte liegen auf einer Kurve.", [D, kz], [Create(tr), FadeIn(w[0])])
        self.sag("An einer Kurve erkennt man schlecht, welcher Zusammenhang gilt. Nach der Formel müsste B proportional zu eins durch l sein.", w[1], w[2])
        self.sag("Dafür spricht: Das Produkt aus B und l ist fast immer gleich.", w[3])
        self.teil("Linearisieren")
        D = Diagramm((0, 6, 1), (0, 6, 1), ("$\\dfrac{1}{l}$ in $\\dfrac{1}{'m'}$", "$B$ in mT"), (-5.9, -2.2), 5, 4.2); D[-2].next_to(D.p(6, 0), RIGHT, buff=.45).shift(UP * .25); kz = D.kreuze([1 / x for x in L_], B_); ge = D.gerade(1, 0, ZWEI, 0, 5.7)
        w = pz("waagrecht $\\dfrac{1}{l}$ statt $l$", "Ursprungsgerade:  $B ∼ \\dfrac{1}{l}$ ✓", "$k = \\dfrac{ΔB}{Δ(1/<l|l>)} = <k|1 \\;'mT' · 'm'>$", x=.9, y=1.7, d=1.35, g=36)
        self.sag("Tragen Sie B über eins durch l auf. Jetzt liegen die Punkte auf einer Ursprungsgeraden.", [D, w[0]], kz, [Create(ge), FadeIn(w[1])])
        self.sag("Die Steigung beträgt ein Millitesla mal Meter.", w[2])
        self.teil("Die Steigung deuten")
        w = pz("$B = μ_0 · <n|n> · I · \\dfrac{1}{l}$,   also   $k = μ_0 · <n|n> · I$", "$μ_0 = \\dfrac{k}{<n|n> · I} = \\dfrac{<k|0,001 \\;'T' · 'm'>}{<n|400> · 2 A}$", "$μ_0 ≈ 1,25 · 10^{-6} Vs/Am$", "Literaturwert:  $1,257 · 10^{-6} Vs/Am$ ✓", x=-5.6, y=2, d=1.4, g=40)
        self.sag("Vergleichen Sie mit der Formel. Vor dem Bruch eins durch l steht My null mal n mal I. Das ist die Steigung.", w[0], unter="Vergleichen Sie mit der Formel. Vor dem Bruch 1/l steht μ₀ · n · I. Das ist die Steigung.")
        self.sag("Stellen Sie nach My null um und setzen Sie ein.", w[1], w[2], unter="Stellen Sie nach μ₀ um und setzen Sie ein.")
        self.sag("Das passt gut zum Literaturwert. So gewinnt man eine Naturkonstante aus einer einfachen Messung.", w[3])
        self.teil("Am Rand der Spule")
        sp = spule((-3.4, 1.3), 4, 1.1, 8); D = Diagramm((-10, 50, 10), (0, 4, 2), ("$x$ in cm", "$B$ in mT"), (-6.3, -2.5), 5.6, 2.2); D[-2].next_to(D.p(50, 0), RIGHT, buff=.45); f = lambda x: 1.9 * (x / np.hypot(x, 2) + (40 - x) / np.hypot(40 - x, 2)) / 1; kv = D.kurve(f, -10, 50, FELD); sp = spule((D.p(20, 0)[0], 1.4), 40 * D.ex, .9, 8); q = [strecke(D.p(a, 0), D.p(a, 1.9), GRAU, 4, True) for a in (0, 40)]
        w = pz("innen:  überall gleich, homogen", "am Ende:  etwa die Hälfte", "außen:  schnell fast null", x=.3, y=1.3, d=1, g=36)
        self.sag("Was misst die Sonde längs der Spule? Innen bleibt das Feld lange gleich groß.", [sp, D], [Create(kv), FadeIn(w[0])])
        self.sag("Genau am Ende ist es nur noch halb so groß, denn dort fehlt die Hälfte der Windungen. Draußen fällt es schnell ab.", [*q, w[1]], w[2])
        self.heft("Trägt man $B$ über der Windungszahl $<n|n>$ auf, entsteht", "eine Ursprungsgerade.  Steigung:  $<k|0,01 \\;'mT'>$ je Windung,  $I = 2 A$", "(1)  Berechnen Sie die Länge $l$ der Spule.", "(2)  In der Mitte sind es $4 mT$. Geben Sie $B$ am Ende an.")
        self.sag("Jetzt Sie: Vergleichen Sie die Steigung mit der Formel. Halten Sie das Video dafür an.")
        self.denkpause()
        L = pz("$k = \\dfrac{μ_0 · I}{l}$,   $l = \\dfrac{μ_0 · I}{k} = \\dfrac{1,257 · 10^{-6} · 2}{<k|1 · 10^{-5}>} \\;<l|'m'> ≈ 25 cm$", x=-5.6, y=-1.2, g=38) + pgut("am Ende etwa $2 mT$", y=-2.4)
        self.sag("Die Steigung ist My null mal I durch l. Umgestellt ergibt das eine Länge von etwa fünfundzwanzig Zentimeter.", L[0], unter="Die Steigung ist μ₀ · I/l. Umgestellt ergibt das eine Länge von etwa 25 cm.")
        self.sag("Am Ende der Spule ist das Feld etwa halb so groß, also zwei Millitesla.", L[1], unter="Am Ende der Spule ist das Feld etwa halb so groß, also 2 mT.")
        k, m = self.kasten("Auswerten wie im Abitur", "immer nur eine Größe ändern", "so auftragen, dass eine Gerade entsteht", "Steigung mit der Formel vergleichen")
        self.sag("Merke: Eine Gerade lässt sich auswerten, eine Kurve kaum.", k, m[0], m[1])
        self.sag("In der Steigung steckt die gesuchte Konstante.", m[2], pause=.8)
