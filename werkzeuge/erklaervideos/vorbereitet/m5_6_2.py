"""M5-6.2 Umfang und zusammengesetzte Flächen"""
from bausteine import *


class M5_6_2(Video):
    nummer, titel = "M5-6.2", "Umfang und zusammengesetzte Flächen"
    kurz, code = "Außen herum und innen drin", "4FNN4"

    def inhalt(self):
        rolle(a=X_, b=C_)
        self.teil("Rand oder Fläche?")
        o = pt(-6, -.9); R = vieleck((-6, -.9), (-2, -.9), (-2, 1.6), (-6, 1.6), farbe=LILAHELL); ra = [Line(pt(*a), pt(*b), color=f, stroke_width=10) for a, b, f in (((-6, -.9), (-2, -.9), X_), ((-2, -.9), (-2, 1.6), C_), ((-2, 1.6), (-6, 1.6), X_), ((-6, 1.6), (-6, -.9), C_))]; n = [text("8 m", 36, X_).move_to(pt(-4, -1.35)), text("5 m", 36, C_).move_to(pt(-1.35, .35))]; r = zl(("$u = 2 · 8\\,$m${}+ 2 · 5\\,$m = 26 m", ("8", X_), ("5", C_)), ("$A = 8\\,$m${}· 5\\,$m = 40 m²", ("8", X_), ("5", C_)), x=-.3, y=1.3, d=1.5, g=40); h = [satz("Umfang: einmal außen herum", -.3, 1.95, g=30), satz("Flächeninhalt: was innen liegt", -.3, .45, g=30)]
        self.sag("Ein Beet bekommt einen Zaun und neue Erde. Für den Zaun brauchst du den Rand, für die Erde die Fläche.", [R, *n])
        self.sag("Der Umfang ist einmal außen herum: zweimal acht und zweimal fünf, also sechsundzwanzig Meter.", *[Create(q) for q in ra], [h[0], r[0]], unter="Der Umfang ist einmal außen herum: zweimal 8 und zweimal 5, also 26 Meter.")
        self.sag("Der Flächeninhalt ist acht mal fünf, also vierzig Quadratmeter. Achte auf die Einheit.", [hebe(R, 1.03), h[1], r[1]], unter="Der Flächeninhalt ist 8 · 5, also 40 Quadratmeter. Achte auf die Einheit.")
        self.teil("Gleiche Fläche, anderer Umfang")
        A = gitter((-6, -.6), 4, 3, .7); B = gitter((-1.8, .1), 6, 2, .7, OCKERHELL); C = gitter((-6, -1.9), 12, 1, .7, LILAHELL); n = [text(t, 34).move_to(pt(x, y)) for t, x, y in (("$A = 12$,  $u = 14$", -4.6, 1.95), ("$A = 12$,  $u = 16$", .4, 1.95), ("$A = 12$,  $u = 26$", -1.8, -2.5))]
        self.sag("Diese Rechtecke haben alle zwölf Kästchen. Ist ihr Umfang dann auch gleich?", A, B, C, unter="Diese Rechtecke haben alle 12 Kästchen. Ist ihr Umfang dann auch gleich?")
        self.sag("Nein. Er ist vierzehn, sechzehn und sechsundzwanzig Kästchenlängen. Je langgezogener, desto länger der Rand.", *n, unter="Nein. Er ist 14, 16 und 26 Kästchenlängen. Je langgezogener, desto länger der Rand.")
        self.teil("Ein L-förmiges Zimmer")
        L0 = [(-6, -1.5), (-1.2, -1.5), (-1.2, -.1), (-3.6, -.1), (-3.6, 1.9), (-6, 1.9)]; F = vieleck(*L0, farbe=WHITE); n = [text(t, 34).move_to(pt(x, y)) for t, x, y in (("8", -3.6, -1.9), ("3", -.85, -.8), ("4", -2.4, .25), ("4", -4.8, 2.3), ("7", -6.4, .2))]; T1, T2 = vieleck((-6, -1.5), (-3.6, -1.5), (-3.6, 1.9), (-6, 1.9)), vieleck((-3.6, -1.5), (-1.2, -1.5), (-1.2, -.1), (-3.6, -.1), farbe=OCKERHELL); rn = [text("1", 44).move_to(pt(-4.8, .3)), text("2", 44).move_to(pt(-2.4, -.8))]; r = zl("$A_{1} = 4 · 7 = 28$", "$A_{2} = 4 · 3 = 12$", "$A = 28 + 12 = 40$", x=0, y=1.9, d=.9, g=40); faerbe(r[0][:2], X_); faerbe(r[1][:2], C_); p = zl("Probe, ergänzen:", "$8 · 7 - 4 · 4 = 40$ ✓", x=0, y=-.9, d=.75, g=36, bis=5.2)
        self.sag("Dieses Zimmer hat die Form eines L. Die Längen sind in Metern angegeben.", [F, *n])
        self.sag("Zerlege es in zwei Rechtecke. Das linke hat vier mal sieben, also achtundzwanzig Quadratmeter.", [T1, rn[0]], r[0], unter="Zerlege es in zwei Rechtecke. Das linke hat 4 · 7, also 28 Quadratmeter.")
        self.sag("Das rechte hat vier mal drei, also zwölf. Zusammen sind es vierzig Quadratmeter.", [T2, rn[1]], r[1], r[2], unter="Das rechte hat 4 · 3, also 12. Zusammen sind es 40 Quadratmeter.")
        self.sag("Zur Probe ergänzt du zu einem großen Rechteck und ziehst die fehlende Ecke ab. Das passt.", DashedLine(pt(-3.6, 1.9), pt(-1.2, 1.9), color=DUNKEL, stroke_width=3), p)
        self.teil("Umfang beim L")
        F2 = F.copy(); z = zl("$8 + 3 + 4 + 4 + 4 + 7 = 30$", "einmal herum, alle sechs Seiten", x=-.3, y=1.3, d=1, g=38); fe = text("4", 34, ROT).move_to(pt(-3.25, .95)); lr = Line(pt(-3.6, -.1), pt(-3.6, 1.9), color=ROT, stroke_width=9)
        self.sag("Für den Umfang fehlt noch eine Seite. Links sind es sieben Meter, rechts unten drei. Also bleiben vier.", [F2, *n], [lr, fe], unter="Für den Umfang fehlt noch eine Seite. Links sind es 7 Meter, rechts unten 3. Also bleiben 4.")
        self.sag("Jetzt gehst du einmal herum und addierst alle sechs Seiten: dreißig Meter.", z[0], z[1], unter="Jetzt gehst du einmal herum und addierst alle 6 Seiten: 30 Meter.")
        self.heft("Ein Garten ist 12 m lang und 9 m breit.", "In einer Ecke steht ein Haus, 5 m mal 4 m.", "Berechne die Gartenfläche ohne Haus und den Umfang", "des ganzen Grundstücks.")
        self.sag("Jetzt du: Berechne die Gartenfläche ohne Haus und den Umfang des ganzen Grundstücks. Halte das Video dafür an.")
        self.denkpause()
        L = gut("$A = 12 · 9 - 5 · 4 = 88$ (m²)", "$u = 2 · 12 + 2 · 9 = 42$ (m)", y=-.8, d=1)
        self.sag("Einhundertacht minus zwanzig ist achtundachtzig, also achtundachtzig Quadratmeter.", L[0], unter="108 − 20 = 88, also 88 Quadratmeter.")
        self.sag("Der Umfang ist vierundzwanzig plus achtzehn, also zweiundvierzig Meter.", L[1], unter="Der Umfang ist 24 + 18, also 42 Meter.")
        k, m = self.kasten("Umfang und Fläche", "Umfang: Länge des Randes,  $u = 2 · a + 2 · b$", "Zusammengesetzte Fläche: zerlegen oder ergänzen", "Umfang in m, Fläche in m²")
        self.sag("Merke: Der Umfang ist der Rand, der Flächeninhalt das Innere.", k, m[0])
        self.sag("Schwierige Flächen zerlegst du in Rechtecke, oder du ergänzt sie.", m[1], m[2], pause=.8)
