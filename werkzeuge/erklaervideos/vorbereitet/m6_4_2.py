"""M6-4.2 Dreiecksarten und Kreisdiagramme"""
from bausteine import *


class M6_4_2(Video):
    nummer, titel = "M6-4.2", "Dreiecksarten und Kreisdiagramme"
    kurz, code = "Dreiecke benennen, Anteile als Winkel", "W3DWC"

    def inhalt(self):
        self.teil("Dreiecke nach Winkeln")
        D = [vieleck(*[(x + a, y) for a, y in q], farbe=f) for x, q, f in ((-6, ((0, 0), (3, 0), (1.7, 2.1)), BLAUFELD), (-1.9, ((0, 0), (3, 0), (0, 2.1)), OCKERHELL), (2, ((0, 0), (2.4, 0), (4, 1.7)), LILAHELL))]; n = [text(t, 34).move_to(pt(x, -.5)) for t, x in (("spitzwinklig", -4.5), ("rechtwinklig", -.5), ("stumpfwinklig", 3.7))]; n2 = [text(t, 30, GRAU).move_to(pt(x, -1.1)) for t, x in (("alle Winkel spitz", -4.5), ("ein rechter Winkel", -.5), ("ein stumpfer Winkel", 3.7))]; W = [Winkel(pt(-1.9, 0), pt(0, 0), pt(-1.9, 2), ROT, r=.5, recht=True), Winkel(pt(4.4, 0), pt(2, 0), pt(6, 1.7), ROT, r=.45)]
        self.sag("Dreiecke kannst du nach ihren Winkeln benennen. Sind alle drei Winkel spitz, heißt es spitzwinklig.", D[0], [n[0], n2[0]])
        self.sag("Mit einem rechten Winkel heißt es rechtwinklig, mit einem stumpfen stumpfwinklig.", [D[1], W[0], n[1], n2[1]], [D[2], W[1], n[2], n2[2]])
        self.sag("Der größte Winkel entscheidet also.", hebe(W[0], 1.3), hebe(W[1], 1.3))
        self.teil("Dreiecke nach Seiten")
        D = [vieleck((-5.8, 0), (-3.6, 0), (-4.7, 2.3), farbe=BLAUFELD), vieleck((-1.2, 0), (1.3, 0), (.05, 2.165), farbe=OCKERHELL), vieleck((3.2, 0), (5.2, 0), (3.2, 2), farbe=LILAHELL)]
        def str_(a, b): m = (pt(*a) + pt(*b)) / 2; u = einheit(pt(*b) - pt(*a)); o = np.array([-u[1], u[0], 0]) * .16; return Line(m - o, m + o, color=ROT, stroke_width=6)
        s = [VGroup(str_((-5.8, 0), (-4.7, 2.3)), str_((-3.6, 0), (-4.7, 2.3))), VGroup(str_((-1.2, 0), (1.3, 0)), str_((1.3, 0), (.05, 2.165)), str_((-1.2, 0), (.05, 2.165))), VGroup(str_((3.2, 0), (5.2, 0)), str_((3.2, 0), (3.2, 2)))]; n = [text(t, 34).move_to(pt(x, y)) for t, x, y in (("gleichschenklig", -4.7, -.5), ("gleichseitig", .05, -.5), ("rechtwinklig und", 4.5, -.5), ("gleichschenklig", 4.5, -1.05))]
        self.sag("Zwei gleich lange Seiten: Das Dreieck ist gleichschenklig.", D[0], [s[0], n[0]])
        self.sag("Alle drei Seiten gleich lang: Dann heißt es gleichseitig.", D[1], [s[1], n[1]])
        self.sag("Ein Dreieck kann auch zwei Namen haben. Dieses ist rechtwinklig und gleichschenklig.", D[2], [s[2], n[2], n[3]])
        self.teil("Den Kreis gerecht teilen")
        F = kreisteile(5, 1, (-3.9, .2), 1.9); t_ = text("72°", 34, X_).move_to(polar(pt(-3.9, .2), 1.15, 54)); r = zl("Der ganze Kreis hat 360°.", "5 gleiche Stücke:", ("$360° : 5 = 72°$", ("72°", X_)), x=-.9, y=1.4, d=.95, g=40)
        self.sag("Ein ganzer Kreis hat dreihundertsechzig Grad. Du teilst ihn in fünf gleiche Stücke.", r[0], [F, r[1]], unter="Ein ganzer Kreis hat 360°. Du teilst ihn in 5 gleiche Stücke.")
        self.sag("Jedes Stück hat dann einen Winkel von zweiundsiebzig Grad.", r[2], t_, unter="Jedes Stück hat dann einen Winkel von 72°.")
        self.teil("Ein Kreisdiagramm zeichnen")
        W = (("Hund", 12, 144, BLAUFELD), ("Katze", 10, 120, OCKERHELL), ("Hase", 5, 60, LILAHELL), ("Vogel", 3, 36, PETROLHELL)); M = pt(-4.3, -.3); a = 90; S = []
        for t, k_, g, f in W: S.append(VGroup(Sector(radius=1.95, start_angle=(a - g) * DEGREES, angle=g * DEGREES, arc_center=M, fill_color=f, fill_opacity=1, stroke_color=DUNKEL, stroke_width=4), text(t, 28).move_to(polar(M, 1.25 if g > 40 else 1.5, a - g / 2)))); a -= g
        G, Z = tabelle([["Tier", "Kinder", "Winkel"]] + [[t, str(k_), f"${k_} · 12° = {g}°$"] for t, k_, g, f in W], (2.2, .1), (1.5, 1.8, 3.2), .72, 30); r = zl("30 Kinder:   $360° : 30 = 12°$ für jedes Kind", x=-1.2, y=2.4, g=32)
        self.sag("Dreißig Kinder haben ihr Lieblingstier genannt. Daraus soll ein Kreisdiagramm werden.", [G, *Z[0]], [q for z in Z[1:] for q in z[:2]], unter="30 Kinder haben ihr Lieblingstier genannt. Daraus soll ein Kreisdiagramm werden.")
        self.sag("Teile dreihundertsechzig Grad durch dreißig. Für jedes Kind gibt es zwölf Grad.", r[0], unter="Teile 360° durch 30. Für jedes Kind gibt es 12°.")
        self.sag("Mit der Anzahl multiplizieren, und du hast jeden Winkel. Zusammen sind es wieder dreihundertsechzig Grad.", *[[Z[i + 1][2], S[i]] for i in range(4)], unter="Mit der Anzahl multiplizieren, und du hast jeden Winkel. Zusammen sind es wieder 360°.")
        self.heft("(1)  8 gleiche Tortenstücke: Welcher Winkel?", "(2)  20 Kinder, davon essen 7 am liebsten Pizza. Welcher Winkel?", "(3)  Ein Dreieck hat die Winkel 90°, 45° und 45°. Benenne es.")
        self.sag("Jetzt du: Löse die drei Aufgaben. Halte das Video dafür an.")
        self.denkpause()
        L = gut("$360° : 8 = 45°$", "$360° : 20 = 18°$,   $7 · 18° = 126°$", "rechtwinklig und gleichschenklig", y=0, d=1)
        self.sag("Ein Stück hat fünfundvierzig Grad. Bei zwanzig Kindern gibt es achtzehn Grad für jedes, also einhundertsechsundzwanzig Grad für Pizza.", L[0], L[1], unter="Ein Stück hat 45°. Bei 20 Kindern gibt es 18° für jedes, also 126° für Pizza.")
        self.sag("Das Dreieck ist rechtwinklig. Zwei gleiche Winkel bedeuten: Es ist auch gleichschenklig.", L[2])
        k, m = self.kasten("Dreiecke und Kreisdiagramme", "Nach Winkeln: spitz-, recht-, stumpfwinklig", "Nach Seiten: gleichschenklig, gleichseitig", "Kreisdiagramm: $360°$ durch die Gesamtzahl, mal die Anzahl")
        self.sag("Merke: Dreiecke benennst du nach dem größten Winkel und nach gleich langen Seiten.", k, m[0], m[1])
        self.sag("Im Kreisdiagramm teilst du dreihundertsechzig Grad durch die Gesamtzahl und nimmst mal die Anzahl.", m[2], pause=.8, unter="Im Kreisdiagramm teilst du 360° durch die Gesamtzahl und nimmst mal die Anzahl.")
