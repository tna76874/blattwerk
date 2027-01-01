"""M6-6.2 Trapez und zusammengesetzte Figuren"""
from bausteine import *


class M6_6_2(Video):
    nummer, titel = "M6-6.2", "Trapez und zusammengesetzte Figuren"
    kurz, code = "Verdoppeln, zerlegen, ergänzen", "999KR"

    def inhalt(self):
        rolle(a=X_, c=C_, h=M_, A=Y_)
        self.teil("Zwei Trapeze ergeben ein Parallelogramm")
        e = .52; o = (-6.3, -.9); P = lambda x, y: (o[0] + x * e, o[1] + y * e); D1 = vieleck(P(0, 0), P(7, 0), P(5, 4), P(2, 4)); D2 = vieleck(P(7, 0), P(10, 0), P(12, 4), P(5, 4), farbe=OCKERHELL); h = DashedLine(pt(*P(2.6, 0)), pt(*P(2.6, 4)), color=M_, stroke_width=6); s = [Line(pt(*P(*p)), pt(*P(*q)), color=f, stroke_width=8) for p, q, f in (((0, 0), (7, 0), X_), ((2, 4), (5, 4), C_), ((7, 0), (10, 0), C_), ((5, 4), (12, 4), X_))]; n = [text(t, 36).move_to(pt(*P(*p))) for t, p in (("$a$", (3.5, -.65)), ("$c$", (3.5, 4.6)), ("$c$", (8.5, -.65)), ("$a$", (8.5, 4.6)))] + [text("$h$", 36).next_to(pt(*P(2.6, 2)), RIGHT, buff=.15)]; r = [satz("$(a + c) · h$", 1.2, 1.3, g=44), satz("$A = \\dfrac{1}{2} · (a + c) · h$", 1.2, -.3, g=44)]
        self.sag("Ein Trapez hat zwei parallele Seiten, a und c. Ihr Abstand ist die Höhe h.", D1, [s[0], n[0]], [s[1], n[1], h, n[4]])
        self.sag("Lege ein zweites gleiches Trapez umgedreht daneben. Das gibt ein Parallelogramm.", D2, [s[2], s[3], n[2], n[3]])
        self.sag("Seine Grundseite ist a plus c. Seine Fläche ist also a plus c, mal h.", r[0])
        self.sag("Ein Trapez ist die Hälfte davon.", r[1])
        self.teil("Ein Beispiel")
        z = zl("$a = 7$ cm,   $c = 3$ cm,   $h = 4$ cm", ("$A = (7 + 3) · 4 : 2$", ("7", X_), ("3", C_), ("4", M_)), ("$= 10 · 4 : 2$", ("4", M_)), "$= 20$   (cm²)", y=1.8, d=1, g=44)
        self.sag("Mit Zahlen: a ist sieben Zentimeter, c ist drei Zentimeter, h ist vier Zentimeter.", z[0], unter="Mit Zahlen: a ist 7 cm, c ist 3 cm, h ist 4 cm.")
        self.sag("Zuerst die Klammer: zehn. Mal vier sind vierzig, durch zwei sind zwanzig Quadratzentimeter.", z[1], z[2], z[3], unter="Zuerst die Klammer: 10. Mal 4 sind 40, durch 2 sind 20 cm².")
        self.teil("Zerlegen oder ergänzen")
        e = .5; o = (-6.1, -1); Q = ((0, 0), (8, 0), (8, 3), (5, 3), (5, 5), (0, 5)); F = vieleck(*[P(*q) for q in Q]); T1 = vieleck(P(0, 0), P(8, 0), P(8, 3), P(0, 3), farbe=BLAUFELD, deckung=1); T2 = vieleck(P(0, 3), P(5, 3), P(5, 5), P(0, 5), farbe=OCKERHELL, deckung=1); L_ = vieleck(P(5, 3), P(8, 3), P(8, 5), P(5, 5), farbe=WHITE, deckung=1); n = [text(t, 32).move_to(pt(*P(*p))) for t, p in (("8", (4, -.6)), ("3", (8.6, 1.5)), ("5", (2.5, 5.6)), ("5", (-.6, 2.5)))]; r = zl(("zerlegen:  $8 · 3 + 5 · 2 = 34$", ("8·3", X_), ("5·2", C_)), ("ergänzen:  $8 · 5 - 3 · 2 = 34$", ("3·2", M_)), x=-.7, y=1.3, d=1.3, g=40)
        self.sag("Für diese Figur gibt es keine Formel. Aber du kannst sie zerlegen.", [F, *n])
        self.sag("Zum Beispiel in zwei Rechtecke. Vierundzwanzig plus zehn sind vierunddreißig Kästchen.", [T1, T2], r[0], unter="Zum Beispiel in zwei Rechtecke. 24 + 10 sind 34 Kästchen.")
        self.sag("Oder du ergänzt zum großen Rechteck und ziehst die Ecke wieder ab. Das gibt auch vierunddreißig.", [L_, r[1]], unter="Oder du ergänzt zum großen Rechteck und ziehst die Ecke wieder ab. Das gibt auch 34.")
        self.teil("Und der Umfang?")
        e = .62; o = (-6, -1); D1 = vieleck(P(0, 0), P(6, 0), P(4.5, 3), P(1.5, 3)); h = DashedLine(pt(*P(1.5, 0)), pt(*P(1.5, 3)), color=GRAU, stroke_width=4); n = [text(t, 32).move_to(pt(*P(*p))) for t, p in (("6 cm", (3, -.55)), ("3 cm", (3, 3.5)), ("3,4 cm", (-.45, 1.9)), ("3,4 cm", (6.5, 1.9)))]; r = zl("einmal außen herum:", "$6 + 3,4 + 3 + 3,4 = 15,8$", "Umfang:  15,8 cm", x=-.3, y=1.3, d=1, g=38)
        self.sag("Der Umfang ist etwas anderes: einmal außen herum. Alle Seiten zusammen, ohne die Höhe.", [D1, *n], r[0])
        self.sag("Hier sind das fünfzehn Komma acht Zentimeter.", h, r[1], r[2], unter="Hier sind das 15,8 cm.")
        self.heft("Berechne den Flächeninhalt.", "(1)  Trapez:  $a = 10$ cm,  $c = 6$ cm,  $h = 5$ cm", "(2)  Hauswand: Rechteck 9 m breit und 4 m hoch,", "darüber ein Dreieck, 9 m breit und 2 m hoch")
        self.sag("Jetzt du: Berechne das Trapez und die Hauswand mit Giebel. Halte das Video dafür an.")
        self.denkpause()
        L = gut("$(10 + 6) · 5 : 2 = 40$   (cm²)", "$9 · 4 + 9 · 2 : 2 = 36 + 9 = 45$   (m²)", y=-.8, d=1)
        self.sag("Das Trapez hat sechzehn mal fünf geteilt durch zwei, also vierzig Quadratzentimeter.", L[0], unter="Das Trapez hat 16 · 5 : 2, also 40 cm².")
        self.sag("Die Wand besteht aus sechsunddreißig und neun Quadratmeter, zusammen fünfundvierzig.", L[1], unter="Die Wand besteht aus 36 und 9 m², zusammen 45.")
        k, m = self.kasten("Trapez und Figuren", "Trapez: $A = (a + c) · h : 2$", "Andere Figuren: zerlegen oder ergänzen", "Umfang: alle Außenseiten addieren")
        self.sag("Merke: Beim Trapez addierst du die parallelen Seiten, nimmst mal die Höhe und teilst durch zwei.", k, m[0], unter="Merke: Beim Trapez addierst du die parallelen Seiten, nimmst mal die Höhe und teilst durch 2.")
        self.sag("Andere Figuren zerlegst du, oder du ergänzt sie zu einem Rechteck.", m[1], m[2], pause=.8)
