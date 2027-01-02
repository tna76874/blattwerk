"""P10-4.4 Wirkung, Nutzen und Schutz"""
from physik import *


class P10_4_4(Physik):
    nummer, titel = "P10-4.4", "Wirkung, Nutzen und Schutz"
    kurz, code = "Strahlung und Gesundheit", "H9EWF"

    def inhalt(self):
        self.teil("Was Strahlung im Körper anrichtet")
        w = pz("Strahlung schlägt Elektronen aus Atomen:  Ionen", "kann Zellen und Erbgut schädigen", "viel auf einmal:  Strahlenkrankheit", "wenig:  Krebsrisiko steigt ein wenig, oft erst Jahre später", x=-5.6, y=1.7, d=1.05, g=42, bis=6)
        self.sag("Radioaktive Strahlung kann Elektronen aus Atomen herausschlagen. Man nennt sie deshalb ionisierend.", w[0])
        self.sag("Im Körper kann sie Zellen und Erbgut schädigen. Vieles repariert der Körper selbst.", w[1])
        self.sag("Sehr hohe Dosen machen sofort krank. Kleine Dosen erhöhen das Krebsrisiko ein wenig.", w[2], w[3])
        self.teil("Wie viel ist viel?")
        r = [["Quelle", "Dosis in mSv"], ["Zahnröntgen", "unter $0,01$"], ["Flug nach New York, zurück", "etwa $0,1$"], ["natürlich, in einem Jahr", "etwa $2$"], ["CT des Bauchs", "etwa $7$"]]; G, Z = tabelle([["x"] * 2 for _ in r], (0, .5), (7, 4.2), .82, 38); Z = [[ph(a, 38, fett=i == 0).move_to(p) for a, p in zip(a_, b_)] for i, (a_, b_) in enumerate(zip(r, Z))]; w = pz("$7 : 2 = 3,5$:  so viel wie in $3,5$ Jahren", x=-5.6, y=-2.1, g=40, bis=5.2)
        self.sag("Die Dosis misst man in Millisievert. Ein Röntgenbild beim Zahnarzt ist sehr wenig.", [G, *Z[0]], [*Z[1]])
        self.sag("Natürlich bekommst du in Deutschland etwa zwei Millisievert im Jahr.", [*Z[2]], [*Z[3]], unter="Natürlich bekommst du in Deutschland etwa 2 Millisievert im Jahr.")
        self.sag("Ein CT des Bauchs bringt so viel wie dreieinhalb Jahre natürliche Strahlung. Man macht es nur, wenn es wirklich nötig ist.", [*Z[4], w[0]])
        self.teil("Die fünf A")
        w = pz("Abstand:  groß", "Aufenthalt:  kurz", "Abschirmung:  Blei, Beton", "Aktivität:  klein", "Aufnahme in den Körper:  vermeiden", x=-5.6, y=1.9, d=.9, g=44)
        self.sag("Wie schützt man sich? Mit den fünf A. Erstens: großer Abstand.", w[0])
        self.sag("Zweitens: kurzer Aufenthalt. Drittens: gute Abschirmung.", w[1], w[2])
        self.sag("Viertens: eine kleine Aktivität. Und fünftens: nichts davon in den Körper bekommen. Im Labor wird nicht gegessen.", w[3], w[4])
        self.teil("Warum Abstand so gut hilft")
        q0 = Dot(pt(-5.6, .6), .16, color=ROT); st = [Line(pt(-5.6, .6), pt(.9, .6 + 6.5 * np.tan(a)), color=ROT, stroke_width=3) for a in (-.3, -.15, 0, .15, .3)]; fl = [Line(pt(x, .6 - (x + 5.6) * .32), pt(x, .6 + (x + 5.6) * .32), color=DUNKEL, stroke_width=8) for x in (-3.1, -.6)]; nn = [ph(t, 36).move_to(pt(x, y)) for t, x, y in (("$1 m$", -3.1, -.75), ("$2 m$", -.6, -1.5))]; w = pz("doppelter Abstand:", "vierfache Fläche,", "ein Viertel Strahlung", x=1.3, y=1.4, d=.9, g=40)
        self.sag("Eine kleine Quelle strahlt in alle Richtungen. In einem Meter Abstand trifft die Strahlung diese Fläche.", [q0, *st, fl[0], nn[0]])
        self.sag("Bei doppeltem Abstand verteilt sie sich auf die vierfache Fläche. Bei dir kommt nur noch ein Viertel an.", [fl[1], nn[1], w[0]], w[1], w[2])
        self.teil("Strahlung kann auch helfen")
        r = [["Medizin", "Technik"], ["Röntgenbild, CT", "Schweißnähte prüfen"], ["Tumor bestrahlen", "Füllstand messen"], ["Schilddrüse untersuchen", "Geräte keimfrei machen"]]; G, Z = tabelle(r, (0, .8), (6, 6.2), .9, 38); w = pz("Immer abwägen:  Nutzen gegen Risiko", x=-5.6, y=-1.9, g=42, fett=True)
        self.sag("In der Medizin zeigt Strahlung Knochenbrüche und zerstört Tumore.", [G, *Z[0]], [Z[1][0], Z[2][0], Z[3][0]])
        self.sag("In der Technik prüft sie Schweißnähte oder misst, wie voll ein Tank ist.", [Z[1][1], Z[2][1], Z[3][1]])
        self.sag("Es ist immer eine Abwägung zwischen Nutzen und Risiko.", w[0])
        self.heft("Schütze dich", "(1)  Ordne einem A zu:  Zange benutzen,  Handschuhe tragen.", "(2)  Begründe, warum Alphastrahler im Körper", "gefährlicher sind als außerhalb.")
        self.sag("Jetzt du: Halte das Video an und schreibe in dein Heft.")
        self.denkpause()
        L = pz("Zange:  Abstand,   Handschuhe:  Aufnahme vermeiden", x=-5.6, y=-1, g=38, bis=6) + pz("Außen hält die Haut sie ab,", "innen trifft sie direkt auf Zellen.", x=-5.6, y=-1.9, d=.7, g=38)
        self.sag("Die Zange schafft Abstand. Handschuhe verhindern, dass etwas in den Körper kommt.", L[0])
        self.sag("Von außen hält schon die Haut Alphastrahlung ab. Im Körper trifft sie direkt auf Zellen.", L[1], L[2])
        k, m = self.kasten("Wirkung und Schutz", "kann Zellen und Erbgut schädigen", "Dosis in mSv,  natürlich etwa $2$ im Jahr", "Abstand, Aufenthalt, Abschirmung, Aktivität, Aufnahme")
        self.sag("Merke: Ionisierende Strahlung kann Zellen schädigen.", k, m[0], m[1])
        self.sag("Die fünf A schützen dich.", m[2], pause=.8)
