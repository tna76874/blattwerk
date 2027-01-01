"""M9-1.2 Normalform und Scheitelform"""
from bausteine import *


class M9_1_2(Video):
    nummer, titel = "M9-1.2", "Normalform und Scheitelform"
    kurz, code = "Zwei Wege zum Scheitel", "3E4AA"

    def inhalt(self):
        rolle(d=X_, e=Y_)
        self.teil("Von der Scheitelform zur Normalform")
        z = zl("$y = (x - 3)^{2} - 4$", "$= x^{2} - 6x + 9 - 4$", "$= x^{2} - 6x + 5$", y=1.9, d=1, g=46); [q.shift(RIGHT * .55) for q in z[1:]]; r = zl("Scheitel  $S(3|-4)$", "Schnitt mit der $y$-Achse:  $(0|5)$", y=-1.2, d=.95, g=40)
        self.sag("Dieselbe Funktion kann man verschieden schreiben. Die Scheitelform zeigt den Scheitel.", z[0], r[0])
        self.sag("Löse die Klammer mit der binomischen Formel auf und fasse zusammen.", z[1], z[2])
        self.sag("Das ist die Normalform. Setzt du null ein, bleibt nur die fünf. Dort schneidet sie die y-Achse.", r[1], unter="Das ist die Normalform. Setzt du 0 ein, bleibt nur die 5. Dort schneidet sie die y-Achse.")
        self.teil("Weg 1: die Symmetrie nutzen")
        N = Netz((-1, 5), (-4, 5), .5, ort=(-4.6, -.3)); K1 = N.kurve(lambda x: x * x - 4 * x + 1, -.8, 4.8, ROT); K2 = N.kurve(lambda x: x * x - 4 * x, -.95, 4.95, GRAU, strich=True); p = [N.punkt(0, 0), N.punkt(4, 0)]; s_ = DashedLine(N.p(2, -4), N.p(2, 5), color=X_, stroke_width=4); sp_ = N.punkt(2, -3, ROT); r = zl("$y = x^{2} - 4x + 1$", "ohne die 1:  $x · (x - 4)$", "Nullstellen 0 und 4, Mitte:  $x = 2$", "$y = 2^{2} - 4 · 2 + 1 = -3$", "Scheitel  $S(2|-3)$", x=-1.9, y=2, d=.95, g=40)
        self.sag("Wie findest du den Scheitel in der Normalform? Lass zuerst die Zahl am Ende weg.", r[0], [N, K1])
        self.sag("Dann kannst du x ausklammern und siehst die Nullstellen null und vier.", [r[1], Create(K2)], [p[0], p[1]], unter="Dann kannst du x ausklammern und siehst die Nullstellen 0 und 4.")
        self.sag("Der Scheitel liegt genau in der Mitte, bei zwei. Die weggelassene eins ändert daran nichts.", [r[2], Create(s_)], unter="Der Scheitel liegt genau in der Mitte, bei 2. Die weggelassene 1 ändert daran nichts.")
        self.sag("Setze zwei in die ganze Gleichung ein: minus drei. Fertig ist der Scheitel.", r[3], [r[4], sp_], unter="Setze 2 in die ganze Gleichung ein: −3. Fertig ist der Scheitel.")
        self.teil("Weg 2: quadratisch ergänzen")
        e = .62; o = pt(-6.1, -1.6); R = lambda x, y, b, h, f: Rectangle(width=b * e, height=h * e, color=DUNKEL, stroke_width=4, fill_color=f, fill_opacity=1).move_to(o + np.array([(x + b / 2) * e, (y + h / 2) * e, 0])); A = [R(0, 1.3, 3, 3, BLAUFELD), R(3, 1.3, 1.3, 3, OCKERHELL), R(0, 0, 3, 1.3, OCKERHELL), R(3, 0, 1.3, 1.3, GELB)]; t_ = [text(a, 34).move_to(b) for a, b in zip(("$x^{2}$", "$4x$", "$4x$", "16"), A)]; r = zl("$x^{2} + 8x + 3$", "$= x^{2} + 8x + 16 - 16 + 3$", "$= (x + 4)^{2} - 13$", "Scheitel  $S(-4|-13)$", x=-2.6, y=1.8, d=1.05, g=42); farbig(r[1], ROT, *range(7, 12))
        self.sag("Der zweite Weg: x Quadrat und acht x kannst du als Fläche legen. Die acht x teilst du in zwei Streifen zu vier x.", r[0], [A[0], t_[0]], [A[1], t_[1], A[2], t_[2]], unter="Der zweite Weg: x² und 8x kannst du als Fläche legen. Die 8x teilst du in zwei Streifen zu 4x.")
        self.sag("Zum großen Quadrat fehlt die Ecke: vier mal vier ist sechzehn.", [A[3], t_[3]], unter="Zum großen Quadrat fehlt die Ecke: 4 · 4 = 16.")
        self.sag("Addiere sechzehn und ziehe es gleich wieder ab. So ändert sich nichts.", r[1], unter="Addiere 16 und ziehe es gleich wieder ab. So ändert sich nichts.")
        self.sag("Vorne steht jetzt ein Quadrat, hinten bleibt minus dreizehn.", r[2], r[3], unter="Vorne steht jetzt ein Quadrat, hinten bleibt −13.")
        self.teil("Wenn vorne ein Faktor steht")
        z = zl("$y = 2x^{2} - 12x + 10$", "$= 2 · (x^{2} - 6x) + 10$", "$= 2 · [(x - 3)^{2} - 9] + 10$", "$= 2 · (x - 3)^{2} - 18 + 10$", "$= 2 · (x - 3)^{2} - 8$", y=2, d=.95, g=42); [q.shift(RIGHT * .5) for q in z[1:]]
        self.sag("Steht ein Faktor vor x Quadrat, klammerst du ihn zuerst aus. Aber nur bei den Teilen mit x.", z[0], z[1], unter="Steht ein Faktor vor x², klammerst du ihn zuerst aus. Aber nur bei den Teilen mit x.")
        self.sag("In der Klammer ergänzt du wie vorher mit neun.", z[2], unter="In der Klammer ergänzt du wie vorher mit 9.")
        self.sag("Beim Auflösen wird auch die minus neun mit zwei multipliziert. Der Scheitel liegt bei drei und minus acht.", z[3], z[4], unter="Beim Auflösen wird auch die −9 mit 2 multipliziert. Der Scheitel liegt bei 3 und −8.")
        self.heft("Gib die Scheitelform an.", "(1)  $y = x^{2} - 10x + 20$     (2)  $y = 3x^{2} + 12x + 5$")
        self.sag("Jetzt du: Bringe beide Gleichungen in die Scheitelform. Halte das Video dafür an.")
        self.denkpause()
        L = gut("$y = (x - 5)^{2} - 25 + 20 = (x - 5)^{2} - 5$", "$y = 3 · [(x + 2)^{2} - 4] + 5 = 3 · (x + 2)^{2} - 7$", y=.4, d=1.15)
        self.sag("Bei der ersten ergänzt du fünfundzwanzig. Der Scheitel liegt bei fünf und minus fünf.", L[0], unter="Bei der ersten ergänzt du 25. Der Scheitel liegt bei 5 und −5.")
        self.sag("Bei der zweiten klammerst du drei aus und ergänzt vier. Der Scheitel liegt bei minus zwei und minus sieben.", L[1], unter="Bei der zweiten klammerst du 3 aus und ergänzt 4. Der Scheitel liegt bei −2 und −7.")
        k, m = self.kasten("Normalform und Scheitelform", "$y = ax^{2} + bx + c$:  schneidet die $y$-Achse bei $c$", "Scheitel: Mitte der Nullstellen ohne $c$", "oder quadratisch ergänzen")
        self.sag("Merke: In der Normalform liest du den Schnittpunkt mit der y-Achse ab.", k, m[0])
        self.sag("Den Scheitel findest du über die Symmetrie oder mit der quadratischen Ergänzung.", m[1], m[2], pause=.8)
