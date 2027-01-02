"""P10-2.2 Transformator und Stromnetz"""
from physik import *


class P10_2_2(Physik):
    nummer, titel = "P10-2.2", "Transformator und Stromnetz"
    kurz, code = "Warum Hochspannung?", "4AXN9"

    def inhalt(self):
        groessen(U=SPANNUNG, N=BLAU, I=STROM, P=GRUEN)
        def trafo(x, y, a, b):
            K_ = VGroup(Rectangle(width=3.6, height=2.9, color=DUNKEL, stroke_width=5, fill_color=GRAU, fill_opacity=.55).move_to(pt(x, y)), Rectangle(width=2.1, height=1.5, color=DUNKEL, stroke_width=5, fill_color=GRUND, fill_opacity=1).move_to(pt(x, y)))
            for s, n in ((-1, a), (1, b)):
                for i in range(n): K_.add(Line(pt(x + s * 1.43 - .5, y - .6 + 1.2 * i / (n - 1) - .06), pt(x + s * 1.43 + .5, y - .6 + 1.2 * i / (n - 1) + .06), color="#a05f00", stroke_width=7))
            return K_
        self.teil("Der Transformator")
        tr = trafo(-3.7, .1, 4, 8); nn = [ph(t, 34).move_to(pt(x, y)) for t, x, y in (("$N_1 = 300$", -5.3, 2.1), ("$N_2 = 600$", -2.1, 2.1), ("$U_1 = 10 V$", -5.3, -1.9), ("$U_2 = ?$", -2.1, -1.9))]; f = pz(r"$\dfrac{U_2}{U_1} = \dfrac{N_2}{N_1}$", x=.3, y=1.2, g=46); w = pz("doppelt so viele Windungen:", "doppelte Spannung", "$U_2 = 20 V$", x=.3, y=-.3, d=.8, g=38)
        self.sag("Ein Transformator hat zwei Spulen auf einem gemeinsamen Eisenkern. Sie berühren sich nicht.", [tr, *nn])
        self.sag("Die Spannungen verhalten sich wie die Windungszahlen.", f[0])
        self.sag("Rechts sind doppelt so viele Windungen. Also ist auch die Spannung doppelt so groß: zwanzig Volt.", w[0], w[1], w[2], unter="Rechts sind doppelt so viele Windungen. Also ist auch die Spannung doppelt so groß: 20 Volt.")
        self.teil("Wie geht das ohne Kontakt?")
        w = pz("1.  Wechselspannung an der ersten Spule", "2.  Der Strom wechselt ständig.", "3.  Das Magnetfeld im Eisenkern ändert sich.", "4.  In der zweiten Spule wird Spannung induziert.", "Mit einer Batterie geht es nicht.", x=-5.6, y=1.8, d=.9, g=42, bis=6)
        self.sag("An der ersten Spule liegt Wechselspannung, also wechselt der Strom ständig.", w[0], w[1])
        self.sag("Damit ändert sich das Magnetfeld im Eisenkern. Der leitet es zur zweiten Spule.", w[2])
        self.sag("Dort entsteht durch Induktion eine Spannung.", w[3])
        self.sag("Mit einer Batterie klappt das nicht. Ihr Strom bleibt gleich, und das Feld ändert sich nicht.", w[4])
        self.teil("Windungen berechnen")
        w = pz("Ein Ladegerät braucht $12 V$ aus $230 V$.", "Die erste Spule hat $920$ Windungen.", "$920 : 230 = 4$,  also $4$ Windungen je Volt", "$12 · 4 = 48$", "Die zweite Spule braucht $48$ Windungen.", x=-5.6, y=1.8, d=.9, g=42, bis=6)
        self.sag("Aus zweihundertdreißig Volt sollen zwölf Volt werden. Die erste Spule hat neunhundertzwanzig Windungen.", w[0], w[1], unter="Aus 230 Volt sollen 12 Volt werden. Die erste Spule hat 920 Windungen.")
        self.sag("Rechne zuerst aus, wie viele Windungen auf ein Volt kommen: vier.", w[2], unter="Rechne zuerst aus, wie viele Windungen auf 1 Volt kommen: 4.")
        self.sag("Für zwölf Volt sind es also achtundvierzig Windungen.", w[3], w[4], unter="Für 12 Volt sind es also 48 Windungen.")
        self.teil("Warum Hochspannung?")
        r = [["Spannung", "Stromstärke", "Leitung"], ["$10 kV$", "$1000 A$", "wird sehr heiß"], ["$100 kV$", "$100 A$", "bleibt fast kühl"]]; G, Z = tabelle([["x"] * 3 for _ in r], (0, .2), (3.4, 3.6, 4.4), .9, 38); Z = [[ph(a, 38, fett=i == 0).move_to(p) for a, p in zip(a_, b_)] for i, (a_, b_) in enumerate(zip(r, Z))]; o = pz("$P = U · I$,  gleiche Leistung:  $10$ Megawatt", x=-5.6, y=2.1, g=40); w = pz("hohe Spannung, kleiner Strom:  wenig Verlust", x=-5.6, y=-1.9, g=42, bis=5.2)
        self.sag("Ein Kraftwerk schickt zehn Megawatt auf die Reise. Leistung ist Spannung mal Stromstärke.", o[0], unter="Ein Kraftwerk schickt 10 Megawatt auf die Reise. Leistung ist Spannung mal Stromstärke.")
        self.sag("Bei zehn Kilovolt müssten eintausend Ampere fließen. Die Leitung würde sehr heiß.", [G, *Z[0]], [*Z[1]], unter="Bei 10 Kilovolt müssten 1000 Ampere fließen. Die Leitung würde sehr heiß.")
        self.sag("Bei zehnfacher Spannung reicht ein Zehntel des Stroms.", [*Z[2]])
        self.sag("So geht auf langen Strecken viel weniger Energie verloren.", w[0])
        self.teil("Vom Kraftwerk zu dir")
        st = [("Fernleitung", "$380 kV$"), ("Region", "$110 kV$"), ("Ort", "$20 kV$"), ("Steckdose", "$230 V$")]; ka = [VGroup(Rectangle(width=2.5, height=1.7, color=DUNKEL, stroke_width=4, fill_color=WHITE, fill_opacity=1).move_to(pt(-5.1 + 3.4 * i, .7)), ph(a, 34).move_to(pt(-5.1 + 3.4 * i, 1.1)), ph(b, 38).move_to(pt(-5.1 + 3.4 * i, .3))) for i, (a, b) in enumerate(st)]; pf = [pfeil((-3.8 + 3.4 * i, .7), (-3 + 3.4 * i, .7), DUNKEL, 7, .25) for i in range(3)]; w = pz("an jedem Pfeil:  ein Transformator", x=-5.6, y=-1.2, g=42)
        self.sag("Auf der Fernleitung sind es dreihundertachtzig Kilovolt.", ka[0], unter="Auf der Fernleitung sind es 380 Kilovolt.")
        self.sag("Transformatoren senken die Spannung Stufe für Stufe.", [pf[0], ka[1]], [pf[1], ka[2], w[0]])
        self.sag("An deiner Steckdose sind es noch zweihundertdreißig Volt.", [pf[2], ka[3]], unter="An deiner Steckdose sind es noch 230 Volt.")
        self.heft("Transformatoren", "(1)  $N_1 = 400$,  $N_2 = 100$,  $U_1 = 24 V$.  Berechne $U_2$.", "(2)  Erkläre, warum man Strom mit Hochspannung überträgt.")
        self.sag("Jetzt du: Halte das Video an und schreibe in dein Heft.")
        self.denkpause()
        L = pz("ein Viertel der Windungen:  $24 : 4 = 6$,  also $6 V$", x=-5.6, y=-.6, g=38) + pz("Bei gleicher Leistung ist der Strom kleiner,", "die Leitungen erwärmen sich weniger.", x=-5.6, y=-1.5, d=.75, g=38)
        self.sag("Ein Viertel der Windungen heißt ein Viertel der Spannung: sechs Volt.", L[0], unter="Ein Viertel der Windungen heißt ein Viertel der Spannung: 6 Volt.")
        self.sag("Mit Hochspannung ist der Strom kleiner, und die Leitungen werden weniger warm.", L[1], L[2])
        k, m = self.kasten("Transformator", r"$U_2 : U_1 = N_2 : N_1$", "nur mit Wechselspannung", "Hochspannung:  kleiner Strom, wenig Verlust")
        self.sag("Merke: Beim Transformator verhalten sich die Spannungen wie die Windungszahlen.", k, m[0], m[1])
        self.sag("Hochspannung spart Energie auf langen Leitungen.", m[2], pause=.8)
