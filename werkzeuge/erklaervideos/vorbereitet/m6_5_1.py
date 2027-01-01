"""M6-5.1 Brüche multiplizieren und dividieren"""
from bausteine import *


class M6_5_1(Video):
    nummer, titel = "M6-5.1", "Brüche multiplizieren und dividieren"
    kurz, code = "Anteil vom Anteil und der Kehrbruch", "EJ3XM"

    def inhalt(self):
        self.teil("Ein Anteil vom Anteil")
        A = gitter((-6, -1.1), 5, 4, .75, lambda i, j: BLAUFELD if i < 2 else WHITE); B = gitter((-6, -1.1), 5, 4, .75, lambda i, j: (LILAHELL if j < 3 else BLAUFELD) if i < 2 else WHITE); e = [satz("$\\dfrac{2}{5}$ sind blau", -1.4, 1.3, g=42), satz("$\\dfrac{3}{4}$ davon sind lila", -1.4, -.2, g=42), satz("$\\dfrac{3}{4} · \\dfrac{2}{5} = \\dfrac{6}{20} = \\dfrac{3}{10}$", -1.4, -1.9, g=46)]; faerbe(VGroup(*e[0][:3]), X_); faerbe(VGroup(*e[1][:3]), Y_)
        self.sag("Zwei Fünftel von diesem Rechteck sind blau.", A, e[0])
        self.sag("Davon nehmen wir drei Viertel. Die lila Felder sind ein Anteil vom Anteil.", B, e[1])
        self.sag("Es sind sechs von zwanzig Feldern. Drei mal zwei steht oben, vier mal fünf unten. Gekürzt sind das drei Zehntel.", e[2], unter="Es sind 6 von 20 Feldern. 3 · 2 steht oben, 4 · 5 unten. Gekürzt sind das drei Zehntel.")
        self.teil("Zähler mal Zähler, Nenner mal Nenner")
        z = [satz("$\\dfrac{5}{9} · \\dfrac{3}{10} = \\dfrac{5 · 3}{9 · 10}$", -5.6, 1.4, g=50), satz("$= \\dfrac{1 · 1}{3 · 2} = \\dfrac{1}{6}$", -5.6, -.8, g=50)]; male(z[0], ("5", X_, 1), ("10", X_, 1), ("3", C_, 1), ("9", C_, 1)); n = zl(("5 und 10:  kürzen mit 5", ("5", X_), ("10", X_)), ("3 und 9:  kürzen mit 3", ("3", C_), ("9", C_)), x=1.1, y=1.7, d=.9, g=36)
        self.sag("Schreibe beide Brüche auf einen Bruchstrich, aber rechne noch nicht aus.", z[0])
        self.sag("Kürze zuerst. Fünf und zehn haben den Teiler fünf, und drei und neun den Teiler drei.", n[0], n[1], unter="Kürze zuerst. 5 und 10 haben den Teiler 5, und 3 und 9 den Teiler 3.")
        self.sag("So bleiben die Zahlen klein. Das Ergebnis ist ein Sechstel.", z[1])
        self.teil("Wie oft passt es hinein?")
        P = [kreisteile(4, 4, (-5.2 + i * 2.6, 1), 1.1) for i in range(3)]; r = [satz("$3 : \\dfrac{1}{4} = 12$", -5.6, -1, g=46), satz("$3 : \\dfrac{1}{4} = 3 · \\dfrac{4}{1} = 12$", -5.6, -1, g=46)]; male(r[1], ("1/4", C_), ("4/1", C_)); n = zl("Kehrbruch:  Zähler und Nenner tauschen", y=-2.4, g=36)
        self.sag("Drei geteilt durch ein Viertel: Wie viele Viertel stecken in drei Pizzen? Du zählst zwölf.", P, r[0], unter="3 geteilt durch ein Viertel: Wie viele Viertel stecken in 3 Pizzen? Du zählst 12.")
        self.sag("Das ist dasselbe wie drei mal vier. Aus ein Viertel wird der Kehrbruch vier Eintel, also vier.", FadeOut(r[0]), r[1], n, unter="Das ist dasselbe wie 3 · 4. Aus 1/4 wird der Kehrbruch 4 Eintel, also 4.")
        self.teil("Dividieren mit dem Kehrbruch")
        z = [satz("$\\dfrac{3}{4} : \\dfrac{5}{8} = \\dfrac{3}{4} · \\dfrac{8}{5} = \\dfrac{3 · 8}{4 · 5} = \\dfrac{6}{5}$", -5.6, 1.4, g=48), satz("$\\dfrac{4}{7} : 3 = \\dfrac{4}{7} · \\dfrac{1}{3} = \\dfrac{4}{21}$", -5.6, -.9, g=48)]; male(z[0], ("5/8", C_), ("8/5", C_)); male(z[1], ("3", C_), ("1/3", C_)); n = zl("Nur der zweite Bruch wird umgedreht.", y=-2.4, g=36, farbe=ROT)
        self.sag("Dividieren heißt: mit dem Kehrbruch multiplizieren. Aus fünf Achteln werden acht Fünftel.", z[0])
        self.sag("Achtung: Nur der zweite Bruch wird umgedreht, der erste bleibt stehen.", n)
        self.sag("Eine ganze Zahl schreibst du als Bruch. Der Kehrbruch von drei ist ein Drittel.", z[1], unter="Eine ganze Zahl schreibst du als Bruch. Der Kehrbruch von 3 ist ein Drittel.")
        self.heft("Berechne und kürze.", "(1)  $\\frac{7}{12} · \\frac{4}{21}$     (2)  $\\frac{5}{6} : \\frac{10}{9}$     (3)  $6 : \\frac{2}{3}$")
        self.sag("Jetzt du: Berechne alle drei Aufgaben. Halte das Video dafür an.")
        self.denkpause()
        L = gut("$\\frac{1 · 1}{3 · 3} = \\frac{1}{9}$", "$\\frac{5}{6} · \\frac{9}{10} = \\frac{3}{4}$", "$6 · \\frac{3}{2} = 9$", y=.4, d=1.1)
        self.sag("Sieben und einundzwanzig kürzt du mit sieben, vier und zwölf mit vier. Es bleibt ein Neuntel.", L[0], unter="7 und 21 kürzt du mit 7, 4 und 12 mit 4. Es bleibt ein Neuntel.")
        self.sag("Die zweite ergibt drei Viertel. Die dritte ergibt neun: So oft passen zwei Drittel in die sechs.", L[1], L[2], unter="Die zweite ergibt drei Viertel. Die dritte ergibt 9: So oft passen zwei Drittel in die 6.")
        k, m = self.kasten("Brüche multiplizieren und dividieren", "Mal: Zähler mal Zähler, Nenner mal Nenner", "Geteilt: mit dem Kehrbruch multiplizieren", "Vor dem Ausrechnen kürzen")
        self.sag("Merke: Zähler mal Zähler, Nenner mal Nenner. Geteilt wird mit dem Kehrbruch.", k, m[0], m[1])
        self.sag("Und kürze, bevor du ausrechnest.", m[2], pause=.8)
