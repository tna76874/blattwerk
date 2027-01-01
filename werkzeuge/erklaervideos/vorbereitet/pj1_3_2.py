"""PJ1-3.2 Magnetfeld einer schlanken Spule"""
from physik import *


class PJ1_3_2(Physik):
    nummer, titel = "PJ1-3.2", "Magnetfeld einer schlanken Spule"
    kurz, code = "Was das Feld stark macht", "P9KJN"

    def inhalt(self):
        groessen(B=FELD, I=STROM, l=LAENGE, n=ZWEI)
        self.teil("Wovon hängt das Feld ab?")
        sp = spule((-3.7, .4), 4.6, 1.5, 9); inn = VGroup(*[pfeil((-5.8, y), (-1.6, y), FELD, 5, .2) for y in (0, .4, .8)]); ml = masse((-6, -.6), (-1.4, -.6), "$l$", DOWN, LAENGE, 34, .1)
        w = pz("schlank:  $l$ viel größer als der Durchmesser", "mehr Strom $I$:  stärkeres Feld", "mehr Windungen $n$:  stärkeres Feld", "länger bei gleichem $n$:  schwächer", x=-.6, y=1.7, d=1, g=36)
        self.sag("In einer langen, schlanken Spule ist das Feld innen homogen. Wie stark ist es?", [sp, inn], [ml, w[0]])
        self.sag("Doppelter Strom erzeugt das doppelte Feld. Auch doppelt so viele Windungen verdoppeln es, wenn die Länge gleich bleibt.", w[1], w[2])
        self.sag("Zieht man die Spule auseinander, liegen die Windungen weiter auseinander. Das Feld wird schwächer.", w[3])
        self.teil("Die Formel")
        w = pz("$B = μ_0 · μ_r · \\dfrac{n}{l} · I$", "$\\dfrac{n}{l}$:  wie dicht die Windungen liegen", "$μ_0 = 1,257 · 10^{-6} Vs/Am$:  Feldkonstante", "$μ_r$:  Material im Inneren,  Luft:  $μ_r = 1$", "Der Durchmesser kommt nicht vor.", x=-5.6, y=2.2, d=1.2, g=40)
        self.sag("Alles zusammen ergibt diese Formel. B ist My null mal My r mal n durch l mal I.", w[0], unter="Alles zusammen ergibt diese Formel: B = μ₀ · μᵣ · n/l · I.")
        self.sag("Entscheidend ist n durch l, also wie dicht die Windungen liegen.", [*schick([teil(w[0], "n/l")], w[1])])
        self.sag("My null ist die magnetische Feldkonstante. My r beschreibt das Material im Inneren. Bei Luft ist es eins.", w[2], w[3], unter="μ₀ ist die magnetische Feldkonstante. μᵣ beschreibt das Material im Inneren. Bei Luft ist es 1.")
        self.sag("Der Durchmesser steht nicht in der Formel. Er spielt keine Rolle, solange die Spule schlank ist.", w[4])
        self.teil("Ein Beispiel")
        w = pz("$<n|n = 500>$,   $l = 25 cm = 0,25 m$,   $I = 2 A$", "$B = 1,257 · 10^{-6} Vs/Am · \\dfrac{<n|500>}{0,25 m} · 2 A$", "$B ≈ 0,005 T = 5 mT$", "Erdfeld:  etwa $0,05 mT$", x=-5.6, y=1.9, d=1.25, g=40)
        self.sag("Eine Spule mit Luft hat fünfhundert Windungen auf fünfundzwanzig Zentimeter Länge. Es fließen zwei Ampere.", w[0], unter="Eine Spule mit Luft hat 500 Windungen auf 25 cm Länge. Es fließen 2 A.")
        self.sag("Setzen Sie die Länge in Metern ein. Es ergeben sich etwa fünf Millitesla.", w[1], w[2], unter="Setzen Sie die Länge in Metern ein. Es ergeben sich etwa 5 mT.")
        self.sag("Das ist rund hundertmal so viel wie das Erdfeld.", w[3])
        self.teil("Mit Eisenkern")
        sp = spule((-3.7, .4), 4.6, 1.5, 9); ei = Rectangle(width=5.2, height=.9, color=DUNKEL, stroke_width=4, fill_color="#b8c4cf", fill_opacity=1).move_to(pt(-3.7, .4)); et = text("Eisen", 32).move_to(pt(-3.7, .4))
        w = pz("Eisen:  $μ_r$ etwa 200 und mehr", "$B = 200 · 5 mT = 1 T$", "Der Strom ordnet die winzigen", "Magnete im Eisen.", "Grenze: irgendwann sind alle geordnet.", x=-.5, y=1.8, d=.88, g=36)
        self.sag("Schiebt man einen Eisenkern hinein, wird das Feld viel stärker.", sp, [FadeIn(ei, shift=RIGHT * 1.2), FadeIn(et, shift=RIGHT * 1.2), FadeIn(w[0])])
        self.sag("Mit My r gleich zweihundert werden aus fünf Millitesla ganze ein Tesla.", w[1], unter="Mit My r gleich 200 werden aus 5 mT ganze 1 T.")
        self.sag("Eisen besteht aus winzigen Magneten. Das Feld der Spule richtet sie aus, und sie verstärken es.", w[2], w[3])
        self.sag("Sind alle ausgerichtet, hilft mehr Strom kaum noch. Das Eisen ist gesättigt.", w[4])
        self.heft("Luftspule:  $<n|n = 300>$,  $l = 15 cm$,  $I = 0,5 A$.", "(1)  Berechnen Sie die Flussdichte im Inneren.", "(2)  Die Spule wird auf die doppelte Länge gezogen.", "Geben Sie $B$ an.", "(3)  Geben Sie $B$ bei doppeltem Durchmesser an.")
        self.sag("Jetzt Sie: Überlegen Sie bei zwei und drei ohne neue Rechnung. Halten Sie das Video dafür an.")
        self.denkpause()
        L = pgut("$B = 1,257 · 10^{-6} · 2000 · 0,5 \\;'T' ≈ 1,26 mT$", "halb so groß:  $0,63 mT$", "unverändert  $1,26 mT$", y=-1.5, d=.85, g=36)
        self.sag("Auf einen Meter kämen zweitausend Windungen. Das ergibt etwa ein Komma zwei sechs Millitesla.", L[0], unter="Auf einen Meter kämen 2000 Windungen. Das ergibt etwa 1,26 mT.")
        self.sag("Bei doppelter Länge halbiert sich das Feld. Der Durchmesser ändert nichts.", L[1], L[2])
        k, m = self.kasten("Schlanke Spule", "$B = μ_0 · μ_r · \\dfrac{n}{l} · I$", "dicht gewickelt und viel Strom:  starkes Feld", "Eisenkern verstärkt, der Durchmesser ist egal")
        self.sag("Merke: Das Feld im Inneren hängt von Strom, Windungsdichte und Material ab.", k, m[0], m[1])
        self.sag("Ein Eisenkern verstärkt es um ein Vielfaches.", m[2], pause=.8)
