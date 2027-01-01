"""M7-2.1 Gleichungen lösen mit der Waage"""
from rahmen import *


class M7_2_1(Erklaervideo):
    nummer, titel = "M7-2.1", "Gleichungen lösen mit der Waage"
    kurz, code = "Auf beiden Seiten dasselbe tun, dann die Probe", "K4W7E"

    def inhalt(self):
        w = Waage((3, 2), (1, 10)); z = untereinander("3x + 2 = x + 10", "3x = x + 8", "2x = 8", "x = 4", mitte=-.4, g=56, abstand=.86); glieder(*z)
        self.sag("Auf dieser Waage liegen Schachteln und Kugeln.", FadeIn(w, shift=UP * .4))
        self.sag("In jeder Schachtel stecken gleich viele Kugeln. Wie viele das sind, wissen wir noch nicht. Diese Anzahl nennen wir x.", [hebe(s) for S in w.seiten for s in S["s"]], Wait())
        self.sag("Die Waage ist im Gleichgewicht. Links liegen drei Schachteln und zwei Kugeln, rechts eine Schachtel und zehn Kugeln.", Wait(), *[schick(q, VGroup(*z[0][i:j])) for q, i, j in ((w.seiten[0]["s"], 0, 2), (w.seiten[0]["k"], 2, 4), (w.seiten[1]["s"], 5, 6), (w.seiten[1]["k"], 6, 9))])
        self.sag("Als Gleichung heißt das: drei x plus zwei gleich x plus zehn.", Write(z[0][4]), hebe(z[0], scale_factor=1.06), unter="Als Gleichung heißt das: 3x + 2 = x + 10.")
        self.sag("Was passiert, wenn wir nur links zwei Kugeln wegnehmen?")
        a, weg = w.nimm(0, k=2); self.play(*a, run_time=.7); self.play(*w.kippe(.16), run_time=.7)
        f = text("links $≠$ rechts", 38, ROT, True).move_to([0, .6, 0]); self.sag("Die Waage kippt. Die beiden Seiten sind nicht mehr gleich.", FadeIn(f))
        u1 = umformung("− 2", z[0]); self.sag("Also nehmen wir auch rechts zwei Kugeln weg. Jetzt stimmt es wieder.", w.nimm(1, k=2)[0], [*w.kippe(0), FadeOut(f)])
        self.sag("Deshalb gilt: Auf beiden Seiten immer dasselbe tun. Wir schreiben einen Strich und minus zwei hinter die Zeile.", w.ruecke(), FadeIn(u1, shift=LEFT * .4))
        self.sag("Übrig bleibt: drei x gleich x plus acht.", wird(z[0], z[1]), unter="Übrig bleibt: 3x = x + 8.")
        u2 = umformung("− x", z[1]); self.sag("Links und rechts liegt noch eine Schachtel zu viel. Wir nehmen auf beiden Seiten eine weg, also minus x.", Wait(), [*w.nimm(0, s=1)[0], *w.nimm(1, s=1)[0], FadeIn(u2, shift=LEFT * .4)], unter="Wir nehmen auf beiden Seiten eine Schachtel weg, also − x.")
        self.sag("Zwei x gleich acht.", [*wird(z[1], z[2]), *w.ruecke()], unter="2x = 8.")
        u3 = umformung(": 2", z[2]); S = w.seiten; self.sag("Zwei Schachteln wiegen so viel wie acht Kugeln. Wir teilen beide Seiten durch zwei: Zu jeder Schachtel gehört die Hälfte.", FadeIn(u3, shift=LEFT * .4), [*[m.animate.shift(LEFT * .45) for m in S[0]["s"][:1] + [k for i, k in enumerate(S[1]["k"]) if i % 4 < 2]], *[m.animate.shift(RIGHT * .45) for m in S[0]["s"][1:] + [k for i, k in enumerate(S[1]["k"]) if i % 4 > 1]]])
        r = SurroundingRectangle(z[3], color=GRUEN, buff=.18, corner_radius=.12, stroke_width=5)
        self.sag("Also ist x gleich vier. In jeder Schachtel stecken vier Kugeln.", wird(z[2], z[3]), Create(r), unter="Also x = 4. In jeder Schachtel stecken vier Kugeln.")
        self.play(FadeOut(w), run_time=.5)
        p = text("Probe mit $x = 4$", 36, DUNKEL, True); l = text("links:   $3 · 4 + 2 = 14$", 36); q = text("rechts:   $4 + 10 = 14$", 36); [male(v, ("4", X_), (n, C_)) for v, n in ((l, "+2"), (q, "+10"))]; g = VGroup(p, l, q).arrange(DOWN, buff=.35, aligned_edge=LEFT).move_to([-.4, -1.9, 0]); h = text("✓", 60, GRUEN, True).next_to(g, RIGHT, buff=.7)
        self.sag("Zum Schluss kommt die Probe. Wir setzen vier in die erste Gleichung ein.", FadeIn(p), [hebe(z[0]), hebe(VGroup(z[3][2]))])
        self.sag("Links: drei mal vier plus zwei ist vierzehn. Rechts: vier plus zehn ist auch vierzehn. Die Lösung stimmt.", *[[FadeIn(ohne(v, teil(v, "4")[0])), flug(z[3][2], teil(v, "4")[0])] for v in (l, q)], FadeIn(h, scale=1.6), unter="Links: 3 · 4 + 2 = 14. Rechts: 4 + 10 = 14. Die Lösung stimmt.")
        self.leere(); k, m = self.merke("Äquivalenzumformungen", "Auf beiden Seiten dasselbe addieren oder subtrahieren.", "Beide Seiten mit derselben Zahl multiplizieren oder dividieren.", "Nur nicht mit null: Das ist verboten.")
        self.sag("Solche Schritte heißen Äquivalenzumformungen. Die Lösung bleibt dabei gleich.", FadeIn(k)); self.sag("Du darfst auf beiden Seiten dasselbe addieren oder subtrahieren.", FadeIn(m[0]))
        self.sag("Und du darfst beide Seiten mit derselben Zahl multiplizieren oder dividieren. Nur die Null ist dabei nicht erlaubt.", FadeIn(m[1]), FadeIn(m[2])); self.leere()
        y = untereinander("4x + 3 = 2x + 13", "2x + 3 = 13", "2x = 10", "x = 5", oben=1.9, mitte=-.4, g=60, abstand=.98); glieder(*y); t = text("Löse im Heft:", 36, GRAU).move_to([-.4, 3, 0])
        self.sag("Probier es selbst. Löse die Gleichung vier x plus drei gleich zwei x plus dreizehn in deinem Heft. Halte das Video dafür an.", FadeIn(t), FadeIn(y[0]), unter="Probier es selbst. Löse 4x + 3 = 2x + 13 in deinem Heft. Halte das Video dafür an."); self.denkpause()
        v = [umformung(a, b) for a, b in zip(("− 2x", "− 3", ": 2"), y)]
        self.sag("Zuerst nehmen wir auf beiden Seiten zwei x weg, dann drei. Zuletzt teilen wir durch zwei.", [FadeIn(v[0]), *wird(y[0], y[1])], [FadeIn(v[1]), *wird(y[1], y[2])], [FadeIn(v[2]), *wird(y[2], y[3])], unter="Zuerst nehmen wir auf beiden Seiten 2x weg, dann 3. Zuletzt teilen wir durch 2.")
        self.sag("Also ist x gleich fünf. Hattest du das auch? Dann mach noch die Probe.", Create(SurroundingRectangle(y[3], color=GRUEN, buff=.18, corner_radius=.12, stroke_width=5)), unter="Also x = 5. Hattest du das auch? Dann mach noch die Probe.", pause=.8)
