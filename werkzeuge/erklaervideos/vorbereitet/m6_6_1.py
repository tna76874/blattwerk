"""M6-6.1 Parallelogramm und Dreieck"""
from bausteine import *


class M6_6_1(Video):
    nummer, titel = "M6-6.1", "Parallelogramm und Dreieck"
    kurz, code = "Aus einem Rechteck werden neue Formeln", "NTA7C"

    def inhalt(self):
        rolle(g=X_, h=C_, A=Y_)
        self.teil("Schneiden und umlegen")
        e = .62; o = (-5.9, -1.3); P = lambda x, y: (o[0] + x * e, o[1] + y * e); V = vieleck(P(2, 0), P(6, 0), P(8, 4), P(2, 4)); D = vieleck(P(0, 0), P(2, 0), P(2, 4)); V2 = vieleck(P(0, 0), P(6, 0), P(8, 4), P(2, 4)); h = DashedLine(pt(*P(2, 0)), pt(*P(2, 4)), color=C_, stroke_width=6); n = [text("$g = 6$ cm", 34).move_to(pt(*P(3.2, -.6))), text("$h = 4$ cm", 34).next_to(pt(*P(2, 2.1)), RIGHT, buff=.15)]; r = zl(("Rechteck:  $6 · 4 = 24$", ("6", X_), ("4", C_, 0)), "$A = g · h$", x=.2, y=1.3, d=1.1, g=42)
        self.sag("Dieses Parallelogramm hat die Grundseite g mit sechs Zentimeter und die Höhe h mit vier Zentimeter.", V2, [Create(h), FadeIn(n[1]), FadeIn(n[0])], unter="Dieses Parallelogramm hat die Grundseite g mit 6 cm und die Höhe h mit 4 cm.")
        self.remove(V2); self.add(V, D, h, *n)
        self.sag("Schneide links ein Dreieck ab und schiebe es nach rechts.", D.animate.shift(RIGHT * 6 * e), n[0].animate.shift(RIGHT * 1.8 * e))
        self.sag("Es entsteht ein Rechteck mit denselben Seiten g und h. Also ist der Flächeninhalt g mal h.", r[0], r[1])
        self.sag("Die Höhe steht immer senkrecht auf der Grundseite. Die schräge Seite brauchst du nicht.", hebe(h, 1.1))
        self.teil("Das Dreieck ist die Hälfte")
        o = (-5.9, -1.1); D1 = vieleck(P(0, 0), P(7, 0), P(2, 4)); D2 = vieleck(P(7, 0), P(9, 4), P(2, 4), farbe=OCKERHELL); h = DashedLine(pt(*P(2, 0)), pt(*P(2, 4)), color=C_, stroke_width=6); n = [text("$g$", 38).move_to(pt(*P(3.5, -.5))), text("$h$", 38).next_to(pt(*P(2, 1.8)), RIGHT, buff=.15)]; r = [satz("$A = \\dfrac{1}{2} · g · h$", .8, 1.2, g=46), satz("$= g · h : 2$", 1.25, -.4, g=46)]
        self.sag("Und ein Dreieck? Nimm es zweimal, und drehe das zweite.", [D1, h, *n], D2)
        self.sag("Zusammen ergeben sie ein Parallelogramm. Ein Dreieck ist genau die Hälfte davon.", r[0])
        self.sag("Du rechnest also g mal h und teilst durch zwei.", r[1], unter="Du rechnest also g mal h und teilst durch 2.")
        self.teil("Wenn die Höhe außen liegt")
        o = (-5.9, -1.1); D1 = vieleck(P(0, 0), P(5, 0), P(7.5, 4)); h = DashedLine(pt(*P(7.5, 0)), pt(*P(7.5, 4)), color=C_, stroke_width=6); v = DashedLine(pt(*P(5, 0)), pt(*P(7.5, 0)), color=GRAU, stroke_width=4); g_ = Line(pt(*P(0, 0)), pt(*P(5, 0)), color=X_, stroke_width=8); n = [text("$g = 5$ cm", 34).move_to(pt(*P(2.5, -.6))), text("$h = 4$ cm", 34).next_to(pt(*P(7.5, 2)), RIGHT, buff=.15)]; r = zl("$A = g · h : 2$", ("$= 5 · 4 : 2 = 10$   (cm²)", ("5", X_), ("4", C_)), x=1.4, y=1.3, d=1, g=42)
        self.sag("Bei einem stumpfen Dreieck liegt die Höhe außen. Verlängere dazu die Grundseite.", [D1, g_, n[0]], [v, h, n[1]])
        self.sag("Die Formel bleibt gleich: fünf mal vier geteilt durch zwei, das sind zehn Quadratzentimeter.", r[0], r[1], unter="Die Formel bleibt gleich: 5 · 4 : 2, das sind 10 cm².")
        self.teil("Rückwärts rechnen")
        z = zl("Parallelogramm:  $A = 24$ cm²,  $g = 8$ cm", ("$h = 24 : 8 = 3$   (cm)", ("24", Y_), ("8", X_), ("3", C_)), "Dreieck:  $A = 20$ cm²,  $g = 8$ cm", ("$h = 2 · 20 : 8 = 5$   (cm)", ("20", Y_), ("8", X_), ("5", C_)), y=1.8, d=1, g=42)
        self.sag("Kennst du Fläche und Grundseite, findest du die Höhe durch Teilen.", z[0], z[1])
        self.sag("Beim Dreieck verdoppelst du zuerst die Fläche. Dann teilst du.", z[2], z[3])
        self.heft("Berechne die fehlende Größe.", "(1)  Parallelogramm:  $g = 9$ cm,  $h = 4$ cm", "(2)  Dreieck:  $g = 12$ cm,  $h = 7$ cm", "(3)  Dreieck:  $A = 27$ cm²,  $g = 9$ cm")
        self.sag("Jetzt du: Berechne jeweils, was fehlt. Halte das Video dafür an.")
        self.denkpause()
        L = gut("$9 · 4 = 36$   (cm²)", "$12 · 7 : 2 = 42$   (cm²)", "$2 · 27 : 9 = 6$   (cm)", y=-.7, d=.9)
        self.sag("Das Parallelogramm hat sechsunddreißig Quadratzentimeter, das Dreieck zweiundvierzig Quadratzentimeter.", L[0], L[1], unter="Das Parallelogramm hat 36 cm², das Dreieck 42 cm².")
        self.sag("Im dritten ist die Höhe sechs Zentimeter.", L[2], unter="Im dritten ist die Höhe 6 cm.")
        k, m = self.kasten("Parallelogramm und Dreieck", "Parallelogramm: $A = g · h$", "Dreieck: $A = g · h : 2$", "Die Höhe steht senkrecht auf der Grundseite")
        self.sag("Merke: Parallelogramm ist Grundseite mal Höhe. Beim Dreieck teilst du noch durch zwei.", k, m[0], m[1], unter="Merke: Parallelogramm ist Grundseite mal Höhe. Beim Dreieck teilst du noch durch 2.")
        self.sag("Die Höhe steht dabei senkrecht auf der Grundseite.", m[2], pause=.8)
