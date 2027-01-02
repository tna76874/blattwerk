"""P9-3.3 Gefahren und Schutz"""
from physik import *


class P9_3_3(Physik):
    nummer, titel = "P9-3.3", "Gefahren und Schutz"
    kurz, code = "Strom und der menschliche Körper", "4TWP7"

    def inhalt(self):
        groessen(I=STROM, U=SPANNUNG, P=GRUEN)
        self.teil("Was Strom im Körper macht")
        r = [["durch den Körper", "Wirkung"], ["ab etwa $0,5 mA$", "Kribbeln"], ["ab etwa $10 mA$", "Muskeln verkrampfen"], ["ab etwa $30 mA$", "Lebensgefahr für das Herz"]]; G, Z = tabelle([["x"] * 2 for _ in r], (0, .8), (5.1, 6.4), .9, 38); Z = [[ph(a, 38, fett=i == 0).move_to(p) for a, p in zip(a_, b_)] for i, (a_, b_) in enumerate(zip(r, Z))]; w = pz("Versuche nur mit Batterien oder Netzgerät, unter $25 V$", x=-5.6, y=-1.9, g=40, bis=5.2)
        self.sag("Dein Körper leitet Strom. Schon winzige Ströme spürst du.", [G, *Z[0]], Z[1])
        self.sag("Ab etwa zehn Milliampere verkrampfen die Muskeln. Du kannst dann nicht mehr loslassen.", Z[2], unter="Ab etwa 10 Milliampere verkrampfen die Muskeln. Du kannst dann nicht mehr loslassen.")
        self.sag("Ab etwa dreißig Milliampere kann das Herz aus dem Takt geraten. Das ist tödlich.", Z[3], unter="Ab etwa 30 Milliampere kann das Herz aus dem Takt geraten. Das ist tödlich.")
        self.sag("Deshalb: Versuche nie mit der Steckdose, sondern nur mit Spannungen unter fünfundzwanzig Volt.", w[0], unter="Deshalb: Versuche nie mit der Steckdose, sondern nur mit Spannungen unter 25 Volt.")
        self.teil("Die Sicherung")
        w = pz("Stromkreis in der Küche:  $230 V$,  Sicherung $16 A$", "$P = 230 · 16 = 3680$,  also höchstens $3680 W$", "Backofen $2500 W$ und Wasserkocher $2200 W$:", "zusammen $4700 W$", "$I = 4700 : 230 ≈ 20$,  also etwa $20 A$", "Die Sicherung schaltet ab.", x=-5.6, y=1.9, d=.86, g=40, bis=5.4)
        self.sag("Fließt zu viel Strom, werden Leitungen in der Wand heiß. Davor schützt die Sicherung. Hier hält sie sechzehn Ampere aus.", w[0], unter="Fließt zu viel Strom, werden Leitungen in der Wand heiß. Davor schützt die Sicherung. Hier hält sie 16 Ampere aus.")
        self.sag("Mehr als dreitausendsechshundertachtzig Watt dürfen gleichzeitig nicht laufen.", w[1], unter="Mehr als 3680 Watt dürfen gleichzeitig nicht laufen.")
        self.sag("Backofen und Wasserkocher brauchen zusammen viertausendsiebenhundert Watt.", w[2], w[3], unter="Backofen und Wasserkocher brauchen zusammen 4700 Watt.")
        self.sag("Das wären etwa zwanzig Ampere. Die Sicherung schaltet ab.", w[4], w[5], unter="Das wären etwa 20 Ampere. Die Sicherung schaltet ab.")
        self.teil("Der FI-Schalter")
        fi = Rectangle(width=1.5, height=3, color=DUNKEL, stroke_width=5, fill_color=BLAUHELL, fill_opacity=1).move_to(pt(-4.9, .3)); ge = Rectangle(width=1.6, height=3, color=DUNKEL, stroke_width=5, fill_color=WHITE, fill_opacity=1).move_to(pt(-.6, .3)); nn = [text("FI", 40, DUNKEL, True).move_to(pt(-4.9, .3)), ph("Gerät", 34).move_to(pt(-.6, .3))]; hi = pfeil((-4.1, 1.2), (-1.45, 1.2), STROM, 12, .34); zu = pfeil((-1.45, -.6), (-4.1, -.6), STROM, 9, .3); ab = pfeil((-.6, -1.25), (-.6, -2.4), STROM, 6, .26); zz = [ph("$500 mA$", 34).move_to(pt(-2.8, 1.6)), ph("$460 mA$", 34).move_to(pt(-2.8, -.2)), links(ph("$40 mA$ zur Erde", 34), -.3, -2)]; w = pz("vergleicht hin", "und zurück", "ungleich:  schaltet ab", "in Sekundenbruchteilen", x=1.3, y=1.5, d=.9, g=36)
        self.sag("Die Sicherung schützt die Leitung, aber nicht dich. Dafür gibt es den FI-Schalter.", [fi, ge, *nn])
        self.sag("Er vergleicht, ob genauso viel Strom zurückkommt, wie hineinfließt.", [hi, zu, zz[0], w[0], w[1]])
        self.sag("Hier fehlen vierzig Milliampere. Sie fließen woanders zur Erde, vielleicht durch einen Menschen.", [zz[1], ab, zz[2]], unter="Hier fehlen 40 Milliampere. Sie fließen woanders zur Erde, vielleicht durch einen Menschen.")
        self.sag("Dann schaltet er sofort ab.", [w[2], w[3]])
        self.teil("Noch mehr Schutz")
        r = [["Schutz", "schützt vor"], ["Isolierung", "Berühren der Leitung"], ["Schutzleiter, grün-gelb", "Gehäuse unter Spannung"], ["Kindersicherung", "Dingen in der Steckdose"]]; G, Z = tabelle(r, (0, .9), (5.6, 6.3), .9, 38); w = pz("Nasse Haut leitet viel besser als trockene!", x=-5.6, y=-1.7, g=42, fett=True)
        self.sag("Kabel sind isoliert. Der grün-gelbe Schutzleiter leitet Strom ab, wenn ein Gehäuse unter Spannung steht.", [G, *Z[0]], [*Z[1]], [*Z[2]])
        self.sag("Die Kindersicherung verschließt die Steckdose.", [*Z[3]])
        self.sag("Und Vorsicht mit Wasser: Nasse Haut leitet viel besser. Ein Föhn gehört nie an die Badewanne.", w[0])
        self.teil("Hilfe bei einem Stromunfall")
        w = pz("1.  Abstand halten, nicht anfassen", "2.  Strom abschalten:  Sicherung oder Stecker", "3.  Notruf 112", "4.  Atmung prüfen, wenn nötig wiederbeleben", x=-5.6, y=1.6, d=1.05, g=42)
        self.sag("Was tust du, wenn jemand einen Stromschlag bekommt? Fass die Person nicht an, sonst trifft es auch dich.", w[0])
        self.sag("Schalte zuerst den Strom ab, an der Sicherung oder am Stecker.", w[1])
        self.sag("Rufe dann die einhundertzwölf und prüfe die Atmung.", w[2], w[3], unter="Rufe dann die 112 und prüfe die Atmung.")
        self.heft("Sicher im Alltag", "(1)  An einer Sicherung ($230 V$, $10 A$) laufen $1500 W$", "und $1000 W$. Entscheide mit Rechnung, ob sie abschaltet.", "(2)  Erkläre, warum man bei Gewitter nicht badet.")
        self.sag("Jetzt du: Halte das Video an und schreibe in dein Heft.")
        self.denkpause()
        L = pz("$P = 230 · 10 = 2300$,  $2500 W$ sind zu viel:  Sie schaltet ab.", x=-5.6, y=-1.4, g=38, bis=6.6) + pz("Wasser leitet den Strom des Blitzes.", x=-5.6, y=-2.4, g=38)
        self.sag("Erlaubt sind zweitausenddreihundert Watt. Zweitausendfünfhundert Watt sind zu viel, also schaltet sie ab.", L[0], unter="Erlaubt sind 2300 Watt. 2500 Watt sind zu viel, also schaltet sie ab.")
        self.sag("Schlägt ein Blitz in der Nähe ein, leitet das Wasser den Strom zu dir.", L[1])
        k, m = self.kasten("Schutz vor Strom", "Ab etwa $30 mA$ droht Lebensgefahr.", "Sicherung schützt Leitungen, FI schützt Menschen.", "Unfall:  erst Strom aus, dann 112")
        self.sag("Merke: Schon kleine Ströme durch den Körper sind gefährlich.", k, m[0], m[1])
        self.sag("Bei einem Unfall gilt: erst den Strom abschalten, dann die einhundertzwölf rufen.", m[2], pause=.8, unter="Bei einem Unfall gilt: erst den Strom abschalten, dann die 112 rufen.")
