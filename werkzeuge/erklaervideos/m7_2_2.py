"""M7-2.2 Vom Text zur Gleichung"""
from rahmen import *


class M7_2_2(Erklaervideo):
    nummer, titel = "M7-2.2", "Vom Text zur Gleichung"
    kurz, code = "Vier Schritte für jede Textaufgabe", "RF7PN"

    def streifen(self, teile, y, breite=9.6, x0=-4.8):
        """[(Länge, Beschriftung, Farbe)] als Balken"""
        s, x, r = sum(t[0] for t in teile), x0, VGroup()
        for l, t, f in teile:
            b = breite * l / s; k = Rectangle(width=b, height=.8, fill_color=f, fill_opacity=1, stroke_color=DUNKEL, stroke_width=4).move_to([x + b / 2, y, 0]); r.add(VGroup(k, gl(t, 40).move_to(k))); x += b
        return r

    def inhalt(self):
        a = VGroup(text("Im Kletterpark kostet die Ausrüstung 6 €,", 38), text("dazu kommen 4 € für jede Stunde.", 38), text("Mia bezahlt 18 €. Wie lange war sie dort?", 38)).arrange(DOWN, buff=.28, aligned_edge=LEFT).move_to([0, 2.5, 0])
        self.sag("Im Kletterpark kostet die Ausrüstung sechs Euro. Dazu kommen vier Euro für jede Stunde.", FadeIn(a[0]), FadeIn(a[1]), unter="Im Kletterpark kostet die Ausrüstung 6 €. Dazu kommen 4 € für jede Stunde.")
        self.sag("Mia bezahlt achtzehn Euro. Wie lange war sie dort?", FadeIn(a[2]), unter="Mia bezahlt 18 €. Wie lange war sie dort?")
        s = [VGroup(Circle(.3, color=BLAU, fill_color=BLAU, fill_opacity=1), text(str(i + 1), 30, WHITE, True), text(t, 32)) for i, t in enumerate(("Wofür steht $x$?", "Gleichung aufstellen", "Gleichung lösen", "Am Text prüfen, antworten"))]
        for i, q in enumerate(s): q[1].move_to(q[0]); q[2].next_to(q[0], RIGHT, buff=.25); q.shift(np.array([-6.3, .55 - i * .95, 0]) - q[0].get_center())
        self.sag("Für solche Aufgaben gibt es vier Schritte.", LaggedStart(*[FadeIn(q, shift=RIGHT * .3) for q in s], lag_ratio=.25))
        m = lambda i: [q.animate.set_opacity(1 if j == i else .5) for j, q in enumerate(s)]; X = .2
        x = text("$x$: Anzahl der Stunden", 36, DUNKEL, True).move_to([X, .55, 0], aligned_edge=LEFT)
        self.sag("Erstens: Schreibe auf, wofür x steht. Gesucht ist die Zeit, also ist x die Anzahl der Stunden.", m(0), FadeIn(x))
        self.sag("Zweitens: Stelle die Gleichung auf. Lies dazu den Text noch einmal Stück für Stück.", m(1))
        t = VGroup(gl("6"), gl("+"), gl("4x"), gl("="), gl("18")).arrange(RIGHT, buff=.28).move_to([X, -.4, 0], aligned_edge=LEFT)
        self.sag("Sechs Euro zahlt Mia auf jeden Fall.", [Indicate(a[0], color=BLAU, scale_factor=1.04), FadeIn(t[0], shift=DOWN * .4)])
        self.sag("Jede Stunde kostet vier Euro. Bei x Stunden sind das vier mal x.", [Indicate(a[1], color=BLAU, scale_factor=1.04), FadeIn(t[1:3], shift=DOWN * .4)], unter="Jede Stunde kostet 4 €. Bei x Stunden sind das 4 · x.")
        self.sag("Zusammen sind es achtzehn Euro.", [Indicate(a[2], color=BLAU, scale_factor=1.04), FadeIn(t[3:], shift=DOWN * .4)], unter="Zusammen sind es 18 €.")
        b = self.streifen([(6, "6", "#ffe9ad")] + [(4, "4", WHITE)] * 3, -3.3, 7.6, -6.3); b.add(text("$= 18$", 40, GRUEN, True).next_to(b, RIGHT, buff=.3))
        z1, z2 = gl("4x = 12").move_to([X, -1.3, 0], aligned_edge=LEFT), gl("x = 3").move_to([X, -2.2, 0], aligned_edge=LEFT)
        for z in (z1, z2): z.shift([t[3].get_center()[0] - z[-3 if z is z1 else -2].get_center()[0], 0, 0])
        u1, u2 = umformung("− 6", t, 4.6), umformung(": 4", z1, 4.6)
        self.sag("Drittens: Löse die Gleichung. Zuerst minus sechs, dann geteilt durch vier. Also ist x gleich drei.", m(2), [FadeIn(u1), FadeIn(z1)], [FadeIn(u2), FadeIn(z2)], unter="Drittens: Löse die Gleichung. Zuerst − 6, dann : 4. Also x = 3.")
        self.sag("Viertens: Prüfe am Text. Sechs Euro für die Ausrüstung und dreimal vier Euro, das sind achtzehn Euro. Passt!", m(3), LaggedStart(*[FadeIn(q) for q in b], lag_ratio=.3), Indicate(b, color=GRUEN, scale_factor=1.04), unter="Viertens: Prüfe am Text. 6 € für die Ausrüstung und dreimal 4 €, das sind 18 €. Passt!")
        ant = text("Mia war 3 Stunden im Kletterpark.", 36, GRUEN, True).move_to(b).align_to(b, LEFT)
        self.sag("Und ganz wichtig: Antworte im Satz. Mia war drei Stunden im Kletterpark.", FadeOut(b), FadeIn(ant), unter="Und ganz wichtig: Antworte im Satz. Mia war 3 Stunden im Kletterpark."); self.leere()
        # zweites Beispiel: Rechteck
        k = VGroup(text("Ein Rechteck ist 3 cm länger als breit.", 38), text("Sein Umfang beträgt 26 cm. Wie lang sind die Seiten?", 38)).arrange(DOWN, buff=.28, aligned_edge=LEFT).move_to([0, 2.9, 0])
        self.sag("Noch ein Beispiel. Ein Rechteck ist drei Zentimeter länger als breit. Sein Umfang beträgt sechsundzwanzig Zentimeter.", FadeIn(k[0]), FadeIn(k[1]), unter="Noch ein Beispiel. Ein Rechteck ist 3 cm länger als breit. Sein Umfang beträgt 26 cm.")
        r = Rectangle(width=4, height=2.5, color=DUNKEL, stroke_width=6, fill_color=WHITE, fill_opacity=1).move_to([-3.9, -.6, 0]); sb = [gl("x").next_to(r, d, buff=.2) for d in (LEFT, RIGHT)]; sl = [gl("x + 3", 40).next_to(r, d, buff=.2) for d in (UP, DOWN)]
        self.sag("Eine Skizze hilft. Die Breite nennen wir x. Dann ist die Länge x plus drei.", Create(r), FadeIn(VGroup(*sb)), FadeIn(VGroup(*sl)), unter="Eine Skizze hilft. Die Breite nennen wir x. Dann ist die Länge x + 3.")
        z = untereinander("x + x + 3 + x + x + 3 = 26", "4x + 6 = 26", "4x = 20", "x = 5", oben=.9, mitte=5.2, abstand=.85)
        for q in z: q.scale(.82, about_point=[5.2, q.get_center()[1], 0])
        self.sag("Der Umfang ist einmal außen herum: vier Seiten zusammen.", [Create(Rectangle(width=4, height=2.5, color=GELB, stroke_width=10).move_to(r)), Write(z[0])])
        self.sag("Zusammengefasst: vier x plus sechs gleich sechsundzwanzig. Also vier x gleich zwanzig, und x gleich fünf.", FadeIn(z[1]), FadeIn(z[2]), FadeIn(z[3]), unter="Zusammengefasst: 4x + 6 = 26. Also 4x = 20, und x = 5.")
        an = text("Das Rechteck ist 5 cm breit und 8 cm lang.", 38, GRUEN, True).move_to([-6.3, -3.3, 0], aligned_edge=LEFT); pr = text("Probe: $5 + 8 + 5 + 8 = 26$  ✓", 32, GRUEN, True).move_to([-.3, -2.55, 0], aligned_edge=LEFT)
        self.sag("Fertig? Noch nicht! x ist nur die Breite. Gefragt sind beide Seiten: fünf Zentimeter breit und acht Zentimeter lang.", Circumscribe(z[3], color=ROT), FadeIn(an), unter="Fertig? Noch nicht! x ist nur die Breite. Gefragt sind beide Seiten: 5 cm breit und 8 cm lang.")
        self.sag("Die Probe am Text: fünf plus acht plus fünf plus acht ist sechsundzwanzig. Und acht ist drei mehr als fünf. Passt.", FadeIn(pr), unter="Die Probe am Text: 5 + 8 + 5 + 8 = 26. Und 8 ist 3 mehr als 5. Passt.")
        self.leere(); kk, mm = self.merke("So gehst du vor", "1.  Aufschreiben, wofür $x$ steht.", "2.  Gleichung aufstellen.", "3.  Gleichung lösen.", "4.  Am Text prüfen und im Satz antworten.")
        self.sag("Merke dir die vier Schritte.", FadeIn(kk)); self.sag("Aufschreiben, wofür x steht. Gleichung aufstellen. Lösen. Am Text prüfen und im Satz antworten.", *[FadeIn(q) for q in mm], pause=.8)
