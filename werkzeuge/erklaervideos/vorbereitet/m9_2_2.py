"""M9-2.2 Die Lösungsformel"""
from bausteine import *


class M9_2_2(Video):
    nummer, titel = "M9-2.2", "Die Lösungsformel"
    kurz, code = "Jede quadratische Gleichung lösen", "HF4RW"

    def inhalt(self):
        self.teil("Eine Formel für alle Fälle")
        z = zl("$ax^{2} + bx + c = 0$", y=2, g=50); f = satz("$x_{1,2} = \\dfrac{-b \\pm \\sqrt{b^{2} - 4ac}}{2a}$", -5.6, .3, g=54); farbig(f, X_, 0); farbig(f, Y_, 6, 10); farbig(f, M_, 14, 18); farbig(f, C_, 15); w = zl("Auf einer Seite muss 0 stehen.", y=-1.7, g=38)
        self.sag("Jede quadratische Gleichung kannst du so schreiben: a mal x Quadrat, plus b mal x, plus c ist null.", z[0], unter="Jede quadratische Gleichung kannst du so schreiben: a mal x², plus b mal x, plus c ist 0.")
        self.sag("Dann gilt diese Formel. Du setzt nur noch a, b und c ein.", f)
        self.sag("Wichtig: Bringe die Gleichung vorher in die richtige Form. Rechts muss null stehen.", w, unter="Wichtig: Bringe die Gleichung vorher in die richtige Form. Rechts muss 0 stehen.")
        self.teil("Einsetzen und ausrechnen")
        z = [satz("$2x^{2} - 3x - 5 = 0$", -5.6, 2.1, g=42), satz("$a = 2$,   $b = -3$,   $c = -5$", -5.6, 1.2, g=42), satz("$x_{1,2} = \\dfrac{3 \\pm \\sqrt{(-3)^{2} - 4 · 2 · (-5)}}{2 · 2}$", -5.6, -.1, g=42), satz("$= \\dfrac{3 \\pm \\sqrt{49}}{4} = \\dfrac{3 \\pm 7}{4}$", -4.35, -1.65, g=42), satz("$x_{1} = -1$", 2.3, -1, g=42), satz("$x_{2} = 2,5$", 2.3, -1.9, g=42)]; farbig(z[0], M_, 0); farbig(z[0], Y_, 3, 4); farbig(z[0], C_, 6, 7); farbig(z[1], Y_, 4, 6, 7); farbig(z[1], C_, 9, 11, 12)
        self.sag("Lies a, b und c ab. Das Vorzeichen gehört immer dazu.", z[0], z[1])
        self.sag("Minus b ist hier plus drei. Unter der Wurzel steht neun plus vierzig.", z[2], unter="Minus b ist hier plus 3. Unter der Wurzel steht 9 + 40.")
        self.sag("Die Wurzel aus neunundvierzig ist sieben. Jetzt einmal minus und einmal plus rechnen: minus eins und zwei Komma fünf.", z[3], z[4], z[5], unter="Die Wurzel aus 49 ist 7. Jetzt einmal minus und einmal plus rechnen: −1 und 2,5.")
        self.teil("Was unter der Wurzel steht")
        r = [satz("$D = b^{2} - 4ac$", -5.6, 2.2, g=44)]; Q = [Netz((-2.4, 2.4), (-1.6, 3), .55, ort=(x, -.4), zahlen=False) for x in (-4.9, -.7, 3.5)]; C = [n.kurve(g, -b, b, f) for n, g, b, f in zip(Q, (lambda x: x * x - 1.2, lambda x: x * x, lambda x: x * x + .8), (2, 1.7, 1.45), (ROT, GRUEN, C_))]; t_ = [text(t, 34, f).move_to(pt(x, -2.1)) for t, x, f in (("$D > 0$: zwei", -4.9, ROT), ("$D = 0$: eine", -.7, GRUEN), ("$D < 0$: keine", 3.3, C_))]; [faerbe(q, f) for q, f in zip(t_, (ROT, GRUEN, C_))]
        self.sag("Der Term unter der Wurzel heißt Diskriminante. An ihr siehst du, wie viele Lösungen es gibt.", r[0])
        self.sag("Ist sie positiv, gibt es zwei. Ist sie null, gibt es nur eine.", [Q[0], C[0], t_[0]], [Q[1], C[1], t_[1]], unter="Ist sie positiv, gibt es zwei. Ist sie 0, gibt es nur eine.")
        self.sag("Ist sie negativ, kannst du keine Wurzel ziehen. Die Parabel trifft die x-Achse nicht.", [Q[2], C[2], t_[2]])
        self.teil("Ein Garten")
        G = Rectangle(width=4.4, height=2.1, color=DUNKEL, stroke_width=5, fill_color=PETROLHELL, fill_opacity=1).move_to(pt(-3.6, .9)); n = [text("$x$", 38).move_to(pt(-6.1, .9)), text("$x + 4$", 38).move_to(pt(-3.6, -.55)), text("60 m²", 36).move_to(G)]; r = zl("$x · (x + 4) = 60$", "$x^{2} + 4x - 60 = 0$", "$D = 16 + 240 = 256$", "$x_{1} = -10$,   $x_{2} = 6$", "6 m breit, 10 m lang", x=-.6, y=1.9, d=.95, g=40)
        self.sag("Ein Garten ist vier Meter länger als breit und sechzig Quadratmeter groß. Nenne die Breite x.", [G, *n], r[0], unter="Ein Garten ist 4 m länger als breit und 60 m² groß. Nenne die Breite x.")
        self.sag("Multipliziere aus und bringe die sechzig nach links. Die Wurzel aus zweihundertsechsundfünfzig ist sechzehn.", r[1], r[2], unter="Multipliziere aus und bringe die 60 nach links. Die Wurzel aus 256 ist 16.")
        self.sag("Die Formel liefert minus zehn und sechs. Eine negative Breite gibt es nicht. Also sechs Meter breit und zehn Meter lang.", r[3], r[4], unter="Die Formel liefert −10 und 6. Eine negative Breite gibt es nicht. Also 6 m breit und 10 m lang.")
        self.heft("Löse mit der Lösungsformel.", "(1)  $x^{2} - 2x - 15 = 0$     (2)  $3x^{2} + 5x = 2$", "(3)  Wie viele Lösungen hat  $x^{2} + 2x + 7 = 0$ ?")
        self.sag("Jetzt du: Löse die ersten beiden und prüfe die dritte mit der Diskriminante. Halte das Video dafür an.")
        self.denkpause()
        L = gut("$D = 64$:   $x_{1} = -3$,   $x_{2} = 5$", "$c = -2$,   $D = 49$:   $x_{1} = -2$,   $x_{2} = \\frac{1}{3}$", "$D = 4 - 28 = -24$:   keine Lösung", y=0, d=1)
        self.sag("Die erste hat die Lösungen minus drei und fünf.", L[0], unter="Die erste hat die Lösungen −3 und 5.")
        self.sag("Bei der zweiten bringst du die zwei zuerst nach links. Dann kommen minus zwei und ein Drittel heraus.", L[1], unter="Bei der zweiten bringst du die 2 zuerst nach links. Dann kommen −2 und 1/3 heraus.")
        self.sag("Die dritte hat eine negative Diskriminante, also keine Lösung.", L[2])
        k, m = self.kasten("Lösungsformel", "Erst ordnen: $ax^{2} + bx + c = 0$", "$D = b^{2} - 4ac$ gibt die Anzahl der Lösungen", "Dann:  $x_{1,2} = (-b \\pm \\sqrt{D}) : (2a)$")
        self.sag("Merke: Zuerst ordnen, dann a, b und c mit Vorzeichen ablesen.", k, m[0])
        self.sag("Die Diskriminante sagt dir, wie viele Lösungen es gibt. Dann setzt du in die Formel ein.", m[1], m[2], pause=.8)
