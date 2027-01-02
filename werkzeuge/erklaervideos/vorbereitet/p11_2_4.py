"""P11-2.4 Die Zentripetalkraft"""
from physik import *


class P11_2_4(Physik):
    nummer, titel = "P11-2.4", "Die Zentripetalkraft"
    kurz, code = "Was hält auf der Kreisbahn?", "J449C"

    def inhalt(self):
        groessen(F=KRAFT, m=ROT, v=GRUEN, r=LAENGE)
        self.teil("Immer zur Mitte")
        M = (-3.9, -.1); R_ = 1.7; kr = Circle(R_, color=GRAU, stroke_width=4).move_to(pt(*M)); mi = Dot(pt(*M), .09, color=DUNKEL); P = [(M[0] + R_ * np.cos(a), M[1] + R_ * np.sin(a), a) for a in (.3, .3 + TAU / 3, .3 + 2 * TAU / 3)]; ku = [Circle(.19, color=DUNKEL, stroke_width=3, fill_color=HELL, fill_opacity=1).move_to(pt(x, y)) for x, y, a in P]; vp = [pfeil((x, y), (x - 1.15 * np.sin(a), y + 1.15 * np.cos(a)), GRUEN, 7, .26) for x, y, a in P]; fp = [pfeil((x, y), (x - 1.1 * np.cos(a), y - 1.1 * np.sin(a)), KRAFT, 10, .32) for x, y, a in P]; w = pz("zum Rand:  Geschwindigkeit $v$", "zur Mitte:  Kraft $F$", "$F$ senkrecht zu $v$:", "ändert nur die Richtung", x=-.9, y=1.6, d=1, g=40); w[0].become(links(ph("entlang der Bahn:  $v$", 40), -.9, 1.6))
        self.sag("Ein Ball kreist an einer Schnur. Seine Geschwindigkeit zeigt entlang der Bahn.", [kr, mi, *ku, *vp, w[0]])
        self.sag("Ohne Kraft würde er geradeaus fliegen. Die Schnur zieht ihn ständig zur Mitte. Das ist die Zentripetalkraft.", [*fp, w[1]])
        self.sag("Sie steht senkrecht zur Bewegung. Deshalb ändert sie nur die Richtung, nicht das Tempo.", w[2], w[3])
        self.teil("Die Formel")
        f = pz(r"$F = \dfrac{m · v²}{r}$", x=-5.6, y=1.4, g=54); w = pz("Ball:  $0,5 kg$,  $4 m/s$,  $r = 0,8 m$", r"$F = \dfrac{0,5 · 4²}{0,8} = 10$,  also $10 N$", x=-1.3, y=1.7, d=1.2, g=40); u = pz("doppeltes Tempo:  vierfache Kraft", "doppelter Radius:  halbe Kraft", "doppelte Masse:  doppelte Kraft", x=-5.6, y=-.6, d=.8, g=42)
        self.sag("Die Kraft hängt von Masse, Geschwindigkeit und Radius ab.", f[0])
        self.sag("Ein Ball mit einem halben Kilogramm und vier Metern pro Sekunde braucht hier zehn Newton.", w[0], w[1], unter="Ein Ball mit einem halben Kilogramm und 4 Metern pro Sekunde braucht hier 10 Newton.")
        self.sag("Das Tempo steht im Quadrat. Doppelt so schnell heißt vierfache Kraft!", u[0])
        self.sag("Bei doppeltem Radius reicht die halbe Kraft.", u[1], u[2])
        self.teil("Wer übernimmt die Rolle?")
        r = [["Bewegung", "Zentripetalkraft ist"], ["Ball an der Schnur", "Zugkraft der Schnur"], ["Auto in der Kurve", "Haftkraft der Reifen"], ["Mond um die Erde", "Gravitation"], ["Wäsche in der Trommel", "Kraft der Wand"]]; G, Z = tabelle(r, (0, .5), (5.6, 5.6), .85, 38); w = pz("keine neue Kraftart, sondern eine Rolle", x=-5.6, y=-2.1, g=42, bis=5.2)
        self.sag("Die Zentripetalkraft ist keine eigene Kraftart. Irgendeine Kraft übernimmt diese Rolle.", [G, *Z[0], w[0]])
        self.sag("Beim Ball ist es die Schnur, beim Auto die Haftung der Reifen.", [*Z[1]], [*Z[2]])
        self.sag("Beim Mond ist es die Gravitation, in der Waschmaschine die Wand der Trommel.", [*Z[3]], [*Z[4]])
        self.teil("In der Kurve")
        w = pz("$1000 kg$,  $72 km/h$,  $r = 80 m$", "$72 : 3,6 = 20$,  also $20 m/s$", "$F = 1000 · 20² : 80 = 5000$,  also $5000 N$", "trockene Straße:  hält bis etwa $8000 N$", "Glatteis:  nur etwa $1000 N$, das Auto rutscht", x=-5.6, y=1.9, d=.98, g=42, bis=6)
        self.sag("Ein Auto fährt mit zweiundsiebzig Kilometern pro Stunde durch eine Kurve. Das sind zwanzig Meter pro Sekunde.", w[0], w[1], unter="Ein Auto fährt mit 72 Kilometern pro Stunde durch eine Kurve. Das sind 20 Meter pro Sekunde.")
        self.sag("Es braucht fünftausend Newton zur Mitte der Kurve.", w[2], unter="Es braucht 5000 Newton zur Mitte der Kurve.")
        self.sag("Trockene Reifen schaffen das. Auf Glatteis reicht die Haftung nicht, und das Auto rutscht fast geradeaus weiter.", w[3], w[4])
        self.sag("Eine Kraft nach außen gibt es von der Straße aus gesehen nicht. Was du im Auto spürst, ist deine Trägheit.")
        self.heft("Im Karussell", "Ein Kind ($30 kg$) fährt mit $3 m/s$ auf einem Kreis", "mit $r = 4,5 m$.", "(1)  Berechne die Zentripetalkraft.", "(2)  Gib sie für $6 m/s$ an, ohne neu zu rechnen.")
        self.sag("Jetzt du: Halte das Video an und rechne in deinem Heft.")
        self.denkpause()
        L = pz("$F = 30 · 3² : 4,5 = 60$,  also $60 N$", "viermal so viel:  $240 N$", x=-5.6, y=-1.5, d=.85, g=38)
        self.sag("Dreißig mal neun durch vier Komma fünf sind sechzig Newton.", L[0], unter="30 mal 9 durch 4,5 sind 60 Newton.")
        self.sag("Doppeltes Tempo, vierfache Kraft: zweihundertvierzig Newton.", L[1], unter="Doppeltes Tempo, vierfache Kraft: 240 Newton.")
        k, m = self.kasten("Zentripetalkraft", "$F = m · v² : r$", "zeigt immer zur Kreismitte", "fällt sie weg:  tangential geradeaus")
        self.sag("Merke: Für eine Kreisbahn braucht man eine Kraft zur Mitte.", k, m[0], m[1])
        self.sag("Fällt sie weg, fliegt der Körper geradeaus weiter.", m[2], pause=.8)
