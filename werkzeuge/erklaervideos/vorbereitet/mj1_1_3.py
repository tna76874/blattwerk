"""MJ1-1.3 Logarithmus und e-Gleichungen"""
from bausteine import *


class MJ1_1_3(Video):
    nummer, titel = "MJ1-1.3", "Logarithmus und e-Gleichungen"
    kurz, code = "Die Hochzahl gesucht", "X7EWJ"

    def inhalt(self):
        self.teil("Der natürliche Logarithmus")
        N = Netz((-2, 4), (-2, 4), .68, ort=(-4.1, -.2)); K1 = N.kurve(np.exp, -2, 1.386, ROT); K2 = N.kurve(np.log, .136, 4, BLAU); g_ = N.gerade(1, 0, GRAU, strich=True); n = [N.schild(text("$e^{x}$", 34, ROT), .9, 3.5, LEFT), N.schild(text("$\\ln(x)$", 34, BLAU), 3.1, 1.1, DOWN)]; r = zl("$e^{x} = 5$", "$x = \\ln(5) \\approx 1,61$", "$\\ln(1) = 0$,   $\\ln(e) = 1$", "$\\ln(e^{3}) = 3$,   $e^{\\ln(7)} = 7$", x=.2, y=1.9, d=1, g=42)
        self.sag("Womit muss man e potenzieren, um fünf zu erhalten? Diese Zahl heißt natürlicher Logarithmus von fünf.", r[0], r[1], unter="Womit muss man e potenzieren, um 5 zu erhalten? Diese Zahl heißt natürlicher Logarithmus von 5.")
        self.sag("Er ist die Umkehrung der e-Funktion. Die Graphen sind an der Winkelhalbierenden gespiegelt.", [N, K1, n[0]], [g_, K2, n[1]])
        self.sag("Deshalb heben sich beide gegenseitig auf.", r[2], r[3])
        self.teil("Gleichungen mit e lösen")
        z = zl("$4e^{2x} = 20$", "$e^{2x} = 5$", "$2x = \\ln(5)$", "$x = \\frac{1}{2} · \\ln(5) \\approx 0,80$", y=1.9, d=1.05, g=46); w = [satz(t, -1.6, 1.9 - i * 1.05, g=34, farbe=GRAU) for i, t in enumerate(("$|\\,{:}\\,4$", "$|\\,\\ln$", "$|\\,{:}\\,2$"))]; v = zl("$e^{x - 3} = 10$", "$x - 3 = \\ln(10)$", "$x = 3 + \\ln(10) \\approx 5,30$", x=1, y=1.9, d=1.05, g=40)
        self.sag("Bringen Sie zuerst die e-Potenz allein auf eine Seite.", z[0], [w[0], z[1]])
        self.sag("Dann wenden Sie auf beiden Seiten den Logarithmus an. Die Hochzahl steht jetzt unten.", [w[1], z[2]], [w[2], z[3]])
        self.sag("Genauso geht es hier. Der Exponent ist x minus drei.", v[0], v[1], v[2], unter="Genauso geht es hier. Der Exponent ist x minus 3.")
        self.teil("Ein Produkt ist null")
        z = zl("$(x - 4) · e^{x} = 0$", "$e^{x}$ wird nie $0$,  also  $x - 4 = 0$,   $x = 4$", "$x · e^{x} - 2e^{x} = 0$", "$(x - 2) · e^{x} = 0$,   $x = 2$", "$e^{x} = -3$   hat keine Lösung", y=1.9, d=.95, g=42); faerbe(z[4], ROT)
        self.sag("Steht ein Produkt auf der einen und null auf der anderen Seite, reicht ein Faktor.", z[0], unter="Steht ein Produkt auf der einen und 0 auf der anderen Seite, reicht ein Faktor.")
        self.sag("Die e-Funktion ist nie null. Also muss die Klammer null sein.", z[1], unter="Die e-Funktion ist nie 0. Also muss die Klammer 0 sein.")
        self.sag("Manchmal müssen Sie erst ausklammern.", z[2], z[3])
        self.sag("Und eine e-Potenz wird auch nie negativ. Diese Gleichung ist unlösbar.", z[4])
        self.teil("Eine versteckte quadratische Gleichung")
        z = zl("$e^{2x} - 5e^{x} + 6 = 0$", "$u = e^{x}$:   $u^{2} - 5u + 6 = 0$", "$u_{1} = 2$,   $u_{2} = 3$", "$e^{x} = 2$:   $x_{1} = \\ln(2) \\approx 0,69$", "$e^{x} = 3$:   $x_{2} = \\ln(3) \\approx 1,10$", y=1.9, d=.95, g=42); [male(q, ("u", C_, None)) for q in z[1:3]]; farbig(z[1], C_, 2, 3)
        self.sag("Hier kommt e hoch zwei x und e hoch x vor. e hoch zwei x ist das Quadrat von e hoch x.", z[0], unter="Hier kommt e hoch 2x und e hoch x vor. e hoch 2x ist das Quadrat von e hoch x.")
        self.sag("Ersetzen Sie e hoch x durch u. Dann steht da eine quadratische Gleichung.", z[1], z[2])
        self.sag("Vergessen Sie den Rückweg nicht: Aus u wird wieder x.", z[3], z[4])
        self.heft("Lösen Sie.", "(1)  $3e^{x} = 21$     (2)  $e^{-2x} = 6$     (3)  $(x + 2) · e^{3x} = 0$")
        self.sag("Jetzt Sie: Lösen Sie die drei Gleichungen. Halten Sie das Video dafür an.")
        self.denkpause()
        L = gut("$x = \\ln(7) \\approx 1,95$", "$x = -\\frac{1}{2} · \\ln(6) \\approx -0,90$", "$x = -2$", y=.3, d=1.05)
        self.sag("Erst durch drei teilen, dann logarithmieren.", L[0], unter="Erst durch 3 teilen, dann logarithmieren.")
        self.sag("Bei der zweiten teilen Sie am Ende durch minus zwei. Bei der dritten zählt nur die Klammer.", L[1], L[2], unter="Bei der zweiten teilen Sie am Ende durch −2. Bei der dritten zählt nur die Klammer.")
        k, m = self.kasten("Logarithmus und Gleichungen", "$e^{x} = b$   bedeutet   $x = \\ln(b)$", "e-Potenz allein stellen, dann logarithmieren", "$e^{x}$ ist nie $0$ und nie negativ")
        self.sag("Merke: Der Logarithmus holt die Hochzahl herunter.", k, m[0], m[1])
        self.sag("Und bei Produkten hilft: Die e-Potenz wird nie null.", m[2], pause=.8, unter="Und bei Produkten hilft: Die e-Potenz wird nie 0.")
