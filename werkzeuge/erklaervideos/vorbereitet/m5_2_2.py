"""M5-2.2 Zeit und Geld"""
from bausteine import *


class M5_2_2(Video):
    nummer, titel = "M5-2.2", "Zeit und Geld"
    kurz, code = "Warum die Uhr nicht mit 100 rechnet", "TW9FE"

    def inhalt(self):
        self.teil("60, nicht 100!")
        z = zl(("1 h = 60 min", ("60", M_)), ("1 min = 60 s", ("60", M_)), "1 Tag = 24 h", ("1 € = 100 ct", ("100", M_)), x=-5.8, y=1.9, d=.9, g=42) + zl(("3 h 20 min", ("3", X_), ("20", C_)), ("= 3 · 60 min + 20 min", ("3", X_), ("60", M_), ("20", C_)), ("= 200 min", ("200", Y_)), x=-.4, y=1.9, d=.95, g=40)
        self.sag("Bei Zeiten ist die Umwandlungszahl sechzig. Das ist anders als bei Metern oder Euro.", z[0], z[1], z[2], z[3], unter="Bei Zeiten ist die Umwandlungszahl 60. Das ist anders als bei Metern oder Euro.")
        self.sag("Drei Stunden und zwanzig Minuten sind also drei mal sechzig Minuten plus zwanzig Minuten.", z[4], z[5], unter="3 Stunden und 20 Minuten sind also 3 · 60 Minuten plus 20 Minuten.")
        self.sag("Das sind zweihundert Minuten, nicht dreihundertzwanzig.", z[6], unter="Das sind 200 Minuten, nicht 320.")
        self.teil("Zeitspannen in Schritten")
        U = uhr(7, 45, (-5.1, 1.5), 1.25); V = uhr(10, 10, (4.9, 1.5), 1.25); S = [Dot(pt(x, -1), .1, color=DUNKEL) for x in (-5.1, -2.9, 2.5, 4.9)]; li = Line(pt(-5.1, -1), pt(4.9, -1), color=DUNKEL, stroke_width=4).set_z_index(-1); n = [text(t, 32, X_).move_to(pt(x, -1.5)) for t, x in (("7:45", -5.1), ("8:00", -2.9), ("10:00", 2.4), ("10:10", 4.5))]; b = [VGroup(CurvedArrow(pt(u, -.85), pt(v, -.85), angle=-1.2, color=M_, stroke_width=5, tip_length=.18), text(t, 32, M_).move_to(pt((u + v) / 2, h))) for u, v, t, h in ((-5.1, -2.9, "15 min", -.1), (-2.9, 2.5, "2 h", .95), (2.5, 4.9, "10 min", -.15))]; r = satz("15 min + 2 h + 10 min = 2 h 25 min", -5.3, -2.5, ("2h25min", Y_), g=38)
        self.sag("Ein Ausflug beginnt um sieben Uhr fünfundvierzig und endet um zehn Uhr zehn. Wie lange dauert er?", [U, li, S[0], n[0]], [V, S[3], n[3]], unter="Ein Ausflug beginnt um 7:45 Uhr und endet um 10:10 Uhr. Wie lange dauert er?")
        self.sag("Gehe in bequemen Schritten: erst bis zur vollen Stunde, das sind fünfzehn Minuten.", [b[0], S[1], n[1]], unter="Gehe in bequemen Schritten: erst bis zur vollen Stunde, das sind 15 Minuten.")
        self.sag("Dann zwei ganze Stunden bis zehn Uhr, und noch zehn Minuten.", [b[1], S[2], n[2]], b[2], unter="Dann 2 ganze Stunden bis 10 Uhr, und noch 10 Minuten.")
        self.sag("Zusammen sind das zwei Stunden und fünfundzwanzig Minuten.", r, unter="Zusammen sind das 2 Stunden und 25 Minuten.")
        self.teil("Rückwärts rechnen")
        z = zl("Ein Film endet um 18:10 Uhr und dauert 95 min.", "95 min = 1 h 35 min", "18:10 Uhr − 1 h = 17:10 Uhr", "17:10 Uhr − 10 min = 17:00 Uhr", ("17:00 Uhr − 25 min = 16:35 Uhr", ("16:35", Y_)), y=2, d=.95, g=38)
        self.sag("Ein Film endet um achtzehn Uhr zehn und dauert fünfundneunzig Minuten. Wann hat er angefangen?", z[0], unter="Ein Film endet um 18:10 Uhr und dauert 95 Minuten. Wann hat er angefangen?")
        self.sag("Fünfundneunzig Minuten sind ein Stunde und fünfunddreißig Minuten. Zuerst gehst du die Stunde zurück.", z[1], z[2], unter="95 Minuten sind 1 Stunde und 35 Minuten. Zuerst gehst du die Stunde zurück.")
        self.sag("Die fünfunddreißig Minuten teilst du auf: zehn bis zur vollen Stunde, dann noch fünfundzwanzig.", z[3], z[4], unter="Die 35 Minuten teilst du auf: 10 bis zur vollen Stunde, dann noch 25.")
        self.sag("Der Film hat um sechzehn Uhr fünfunddreißig angefangen.", hebe(z[4], 1.05), unter="Der Film hat um 16:35 Uhr angefangen.")
        self.teil("Geld: Komma unter Komma")
        Z, S = schriftlich(["6,40", "+2,85", "11  ", "9,25"], (-3, 1.9), strich=(2,), klein=(2,), e=.7, h=.9, g=52); r = zl("6,40 € = 640 ct", "2,85 € = 285 ct", ("640 ct + 285 ct = 925 ct", ("925", Y_)), ("= 9,25 €", ("9,25", Y_)), x=-.6, y=1.8, d=.9, g=38)
        self.sag("Geld schreibst du mit Komma. Beim Rechnen steht Komma unter Komma.", [Z[0], Z[1], S[0]])
        self.sag("Warum geht das? Du kannst alles in Cent umwandeln: sechshundertvierzig Cent plus zweihundertfünfundachtzig Cent sind neunhundertfünfundzwanzig Cent.", r[0], r[1], r[2], unter="Warum geht das? Du kannst alles in Cent umwandeln: 640 Cent plus 285 Cent sind 925 Cent.")
        self.sag("Das sind wieder neun Euro fünfundzwanzig.", r[3], [Z[2], Z[3]], unter="Das sind wieder 9,25 €.")
        self.heft("Berechne.", "(1)  Wie lange ist es von 9:35 Uhr bis 13:05 Uhr?", "(2)  $4 · 2{,}15\\,$€")
        self.sag("Jetzt du: Berechne die Zeitspanne und den Preis. Halte das Video dafür an.")
        self.denkpause()
        L = gut("25 min + 3 h + 5 min = 3 h 30 min", "$4 · 215\\,$ct = 860 ct = 8,60 €", y=-.1, d=1.15)
        self.sag("Fünfundzwanzig Minuten bis zehn Uhr, drei Stunden bis dreizehn Uhr, dazu fünf Minuten: drei Stunden und dreißig Minuten.", L[0], unter="25 Minuten bis 10 Uhr, 3 Stunden bis 13 Uhr, dazu 5 Minuten: 3 Stunden und 30 Minuten.")
        self.sag("Vier mal zweihundertfünfzehn Cent sind achthundertsechzig Cent, also acht Euro sechzig.", L[1], unter="4 · 215 Cent sind 860 Cent, also 8,60 €.")
        k, m = self.kasten("Zeit und Geld", "Zeit: 60 s = 1 min, 60 min = 1 h, 24 h = 1 Tag", "Zeitspanne: in Schritten über volle Stunden", "Geld: Komma unter Komma oder in Cent rechnen")
        self.sag("Merke: Bei der Zeit wandelst du mit sechzig um, beim Geld mit einhundert.", k, m[0], unter="Merke: Bei der Zeit wandelst du mit 60 um, beim Geld mit 100.")
        self.sag("Zeitspannen findest du am besten in Schritten über die vollen Stunden.", m[1], m[2], pause=.8)
