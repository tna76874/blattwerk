"""M6-1.1 Rechengesetze mit ganzen Zahlen"""
from bausteine import *


class M6_1_1(Video):
    nummer, titel = "M6-1.1", "Rechengesetze mit ganzen Zahlen"
    kurz, code = "Vorzeichen mitnehmen und geschickt rechnen", "MEP4E"

    def inhalt(self):
        self.teil("Zwei Regeln, die man leicht verwechselt")
        z = zl("$-6 - 5 = -11$", "zweimal nach links", x=-6, y=1.7, d=.9, g=46, bis=-.3) + zl("$-6 · (-5) = 30$", "gleiche Vorzeichen: plus", x=.3, y=1.7, d=.9, g=46)
        self.sag("Diese beiden Aufgaben sehen ähnlich aus, aber die Regeln sind verschieden.", z[0], z[2])
        self.sag("Links gehst du auf der Zahlengeraden zweimal nach links. Das ergibt minus elf.", z[1], unter="Links gehst du auf der Zahlengeraden zweimal nach links. Das ergibt −11.")
        self.sag("Rechts wird multipliziert. Gleiche Vorzeichen ergeben plus, also dreißig.", z[3], unter="Rechts wird multipliziert. Gleiche Vorzeichen ergeben plus, also 30.")
        m = zl("$7 - (-4) = 7 + 4 = 11$", y=-1.2, g=46)
        self.sag("Und minus minus wird zu plus: sieben minus minus vier ist elf.", m[0], unter="Und minus minus wird zu plus: 7 − (−4) = 11.")
        self.teil("Das Minus und das Quadrat")
        z = [satz("$(-3)^{2} = (-3) · (-3) = 9$", -5.6, 1.6, g=46), satz("$-3^{2} = -(3 · 3) = -9$", -5.6, .2, g=46)]; farbig(z[0], M_, 1, 2, 7, 8, 12, 13); farbig(z[1], M_, 1); n = zl("Die Klammer entscheidet, ob das Minus mitkommt.", y=-1.3, g=36)
        self.sag("Steht das Minus mit in der Klammer, wird es auch quadriert. Minus mal minus ist plus, also neun.", z[0], unter="Steht das Minus mit in der Klammer, wird es auch quadriert. Minus mal minus ist plus, also 9.")
        self.sag("Ohne Klammer gehört das Quadrat nur zur drei. Das Minus bleibt davor stehen: minus neun.", z[1], unter="Ohne Klammer gehört das Quadrat nur zur 3. Das Minus bleibt davor stehen: −9.")
        self.sag("Merk dir die Reihenfolge: Klammer vor Potenz vor Punkt vor Strich.", n)
        self.teil("Jede Zahl nimmt ihr Vorzeichen mit")
        z = zl(("$-48 + 75 - 52$", ("−48", M_), ("−52", M_)), ("$= -48 - 52 + 75$", ("−48", M_), ("−52", M_)), ("$= -100 + 75 = -25$", ("−100", M_)), y=1.8, d=1.1, g=48)
        self.sag("Hier passen minus achtundvierzig und minus zweiundfünfzig gut zusammen, aber dazwischen steht die fünfundsiebzig.", z[0], unter="Hier passen −48 und −52 gut zusammen, aber dazwischen steht die 75.")
        self.sag("Du darfst umstellen, wenn jede Zahl ihr Vorzeichen mitnimmt.", z[1], hebe(VGroup(*z[1][1:7]), 1.1))
        self.sag("Aus beiden wird minus einhundert. Plus fünfundsiebzig ergibt minus fünfundzwanzig.", z[2], unter="Aus beiden wird −100. Plus 75 ergibt −25.")
        self.teil("Geschickt malnehmen")
        z = zl(("$25 · (-17) · (-4)$", ("25", M_), ("(−4)", M_)), ("$= 25 · 4 · 17$", ("25", M_), ("4", M_)), ("$= 100 · 17 = 1700$", ("100", M_)), x=-6.1, y=1.8, d=1.05, g=42, bis=0) + zl(("$-7 · 64 - 7 · 36$", ("−7", ZWEI), ("−7", ZWEI, 1)), ("$= -7 · (64 + 36)$", ("−7", ZWEI)), ("$= -7 · 100 = -700$", ("−7", ZWEI)), x=.5, y=1.8, d=1.05, g=42)
        self.sag("Beim Malnehmen zählst du zuerst die Minuszeichen. Zwei Stück ergeben plus.", z[0])
        self.sag("Dann suchst du gute Partner. Fünfundzwanzig mal vier ist einhundert, also eintausendsiebenhundert.", z[1], z[2], unter="Dann suchst du gute Partner. 25 · 4 = 100, also 1700.")
        self.sag("Hier steckt in beiden Produkten der Faktor minus sieben. Den klammerst du aus.", z[3], z[4], unter="Hier steckt in beiden Produkten der Faktor −7. Den klammerst du aus.")
        self.sag("In der Klammer entsteht einhundert. Das Ergebnis ist minus siebenhundert.", z[5], unter="In der Klammer entsteht 100. Das Ergebnis ist −700.")
        self.heft("Berechne geschickt.", "(1)  $-64 + 30 - 36$     (2)  $-5 · 13 · (-20)$", "(3)  $(-4)^{2} - 4^{2}$")
        self.sag("Jetzt du: Berechne alle drei Aufgaben. Halte das Video dafür an.")
        self.denkpause()
        L = gut("$-100 + 30 = -70$", "$100 · 13 = 1300$", "$16 - 16 = 0$", y=0, d=1)
        self.sag("Minus vierundsechzig und minus sechsunddreißig sind minus einhundert, plus dreißig ergibt minus siebzig.", L[0], unter="−64 und −36 sind −100, plus 30 ergibt −70.")
        self.sag("Zwei Minuszeichen heben sich auf: eintausenddreihundert. Und bei der dritten kommt null heraus.", L[1], L[2], unter="Zwei Minuszeichen heben sich auf: 1300. Und bei der dritten kommt 0 heraus.")
        k, m = self.kasten("Rechnen mit ganzen Zahlen", "Klammer vor Potenz vor Punkt vor Strich", "Umstellen: jede Zahl nimmt ihr Vorzeichen mit", "Malnehmen: erst die Minuszeichen zählen")
        self.sag("Merke: Beim Umstellen nimmt jede Zahl ihr Vorzeichen mit.", k, m[0], m[1])
        self.sag("Beim Malnehmen zählst du die Minuszeichen und suchst dann gute Partner.", m[2], pause=.8)
