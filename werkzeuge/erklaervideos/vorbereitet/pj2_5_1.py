"""PJ2-5.1 Mit Plan durch die Abituraufgabe"""
from physik import *


class PJ2_5_1(Physik):
    nummer, titel = "PJ2-5.1", "Mit Plan durch die Abituraufgabe"
    kurz, code = "Ein Geschwindigkeitsfilter, Schritt für Schritt", "3K9N7"

    def inhalt(self):
        groessen(E=Y_, B=FELD, v=STROM, F=KRAFT, Fel=Y_, FL=FELD, U=ZWEI, d=LAENGE, e=DUNKEL)
        self.teil("Erst lesen, dann rechnen")
        w = pz("1.  Material überfliegen, Skizze ansehen", "2.  Gegebenes und Gesuchtes notieren", "3.  Operator unterstreichen", "4.  Formel, Einsetzen, Einheit, Antwort", x=-5.6, y=1.7, d=1, g=42)
        self.sag("Eine Abituraufgabe wirkt zuerst lang. Mit einem festen Ablauf behalten Sie den Überblick.", w[0], w[1])
        self.sag("Der Operator sagt, was Sie tun sollen. Dann rechnen Sie immer in derselben Reihenfolge.", w[2], w[3])
        self.teil("Die Operatoren")
        R = [["Operator", "Das wird erwartet"], ["Berechnen", "Ansatz, Einsetzen, Ergebnis mit Einheit"], ["Erklären", "Ursache und Wirkung mit Fachbegriffen"], ["Begründen", "auf eine Regel oder Formel zurückführen"], ["Beurteilen", "Argumente abwägen, klares Urteil"]]; G, Z = tabelle(R, (-.2, .5), (2.9, 9), .85, 34)
        self.sag("Vier Operatoren kommen fast immer vor. Bei Berechnen zählt auch der Ansatz, nicht nur das Ergebnis.", [G, *Z[0]], [*Z[1]])
        self.sag("Erklären und Begründen verlangen ganze Sätze mit Fachbegriffen.", [*Z[2]], [*Z[3]])
        self.sag("Beim Beurteilen steht am Ende ein klares Urteil.", [*Z[4]])
        self.teil("Die Aufgabe: ein Filter")
        fe = feldraum(-5.4, -.9, -1.7, 1.5, 5, 3); pl = [Rectangle(width=3.7, height=.22, color=DUNKEL, stroke_width=3, fill_color=c, fill_opacity=1).move_to(pt(-3.55, y)) for y, c in ((1.65, GELB), (-1.05, WHITE))]; pz_ = [ph(t, 34).move_to(pt(-1.4, y)) for t, y in (("$+$", 1.65), ("$-$", -1.05))]; st = pfeil((-6.4, .3), (-.9, .3), STROM, 5); el = ladung((-4.4, .3), r=.18); f1 = vektor((-4.4, .5), (0, .8), "F_{el}", Y_, RIGHT, grund=BLAUHELL); f2 = vektor((-4.4, .1), (0, -.8), "F_L", FELD, RIGHT, grund=BLAUHELL)
        w = pz("Kondensator und Magnetfeld zugleich", "$U = 400 V$,  $d = 2 cm$,  $B = 2 mT$", "Welche Elektronen", "fliegen geradeaus?", x=-.6, y=1.7, d=.95, g=36)
        self.sag("Elektronen fliegen durch einen Kondensator, in dem zugleich ein Magnetfeld herrscht.", [fe, *pl, *pz_, w[0]], w[1])
        self.sag("Die elektrische Kraft zieht sie nach oben zur positiven Platte. Die Lorentzkraft wirkt hier nach unten.", [el, f1], [f2])
        self.sag("Gesucht ist die Geschwindigkeit, bei der sie geradeaus fliegen.", [st, w[2], w[3]])
        self.teil("Der Ansatz")
        w = pz("geradeaus:  Kräftegleichgewicht   $F_{el} = F_L$", "$e · E = e · v · B$,   also   $v = \\dfrac{E}{B}$", "$E = \\dfrac{U}{d} = \\dfrac{400 V}{0,02 m} = <E|20 000 \\;\\tfrac{'V'}{'m'}>$", "$v = \\dfrac{<E|20 000>}{<B|0,002>} \\;<v|\\tfrac{'m'}{'s'}> = 1 · 10^{7} m/s$", x=-5.6, y=1.9, d=1.25, g=40)
        self.sag("Geradeaus heißt: Die Kräfte heben sich auf. Diesen Satz sollten Sie hinschreiben, er gibt Punkte.", w[0])
        self.sag("Die Ladung kürzt sich weg. Die Geschwindigkeit ist Feldstärke durch Flussdichte.", w[1])
        self.sag("Die Feldstärke im Kondensator beträgt zwanzigtausend Volt pro Meter.", w[2], unter="Die Feldstärke im Kondensator beträgt 20000 Volt pro Meter.")
        self.sag("Geteilt durch zwei Millitesla ergibt das zehn Millionen Meter pro Sekunde.", w[3], unter="Geteilt durch 2 mT ergibt das zehn Millionen Meter pro Sekunde.")
        self.teil("Plausibel?")
        w = pz("kleiner als $3 · 10^{8} m/s$  ✓", "Einheit:  $\\dfrac{'V' : 'm'}{'T'} = \\dfrac{'m'}{'s'}$  ✓", "langsamere Elektronen:  $F_L$ kleiner", "Sie landen an der positiven Platte.", x=-5.6, y=1.7, d=1.1, g=40)
        self.sag("Prüfen Sie jedes Ergebnis. Die Geschwindigkeit liegt unter der Lichtgeschwindigkeit, und die Einheit stimmt.", w[0], w[1])
        self.sag("Oft folgt noch eine Beurteilung: Was geschieht mit langsameren Elektronen? Ihre Lorentzkraft ist kleiner, die elektrische gewinnt.", w[2], w[3])
        self.heft("Ein Geschwindigkeitsfilter", "$E = <E|15 000 \\;\\tfrac{'V'}{'m'}>$   und   $B = 3 mT$", "(1)  Berechnen Sie die Geschwindigkeit ohne Ablenkung.", "(2)  Erklären Sie, wohin schnellere Elektronen fliegen.", "(3)  Begründen Sie, dass Protonen gleich gefiltert werden.")
        self.sag("Jetzt Sie: Achten Sie auf die Operatoren. Halten Sie das Video dafür an.")
        self.denkpause()
        L = pgut("$v = 15 000 : 0,003 \\;\\tfrac{'m'}{'s'} = 5 · 10^{6} m/s$", "$F_L$ überwiegt:  in Richtung der Lorentzkraft", "Ladung und Masse kommen in $v = \\tfrac{E}{B}$ nicht vor.", y=-1.6, d=.72, g=34)
        self.sag("Die Geschwindigkeit beträgt fünf Millionen Meter pro Sekunde.", L[0])
        self.sag("Bei schnelleren Elektronen ist die Lorentzkraft größer. Sie werden in ihre Richtung abgelenkt.", L[1])
        self.sag("In der Gleichung stehen weder Ladung noch Masse. Der Filter wirkt auf alle geladenen Teilchen gleich.", L[2])
        k, m = self.kasten("Abituraufgaben", "lesen, notieren, Operator beachten", "Ansatz in Worten, dann Formel mit Einheiten", "jedes Ergebnis auf Plausibilität prüfen")
        self.sag("Merke: Ein klarer Ansatz bringt Punkte, auch wenn das Ergebnis nicht stimmt.", k, m[0], m[1])
        self.sag("Nehmen Sie sich am Ende Zeit für eine kurze Kontrolle.", m[2], pause=.8)
