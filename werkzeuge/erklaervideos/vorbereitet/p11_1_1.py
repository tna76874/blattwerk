"""P11-1.1 Beschleunigte Bewegungen"""
from physik import *


class P11_1_1(Physik):
    nummer, titel = "P11-1.1", "Beschleunigte Bewegungen"
    kurz, code = "Schneller und langsamer werden", "KA4EW"

    def inhalt(self):
        groessen(a=ROT, v=GRUEN, s=LAENGE, t=BLAU)
        self.teil("Wie schnell wird etwas schneller?")
        f = pz(r"$a = \dfrac{Δv}{Δt}$", x=-5.6, y=1.4, g=54); w = pz("Ein Motorrad wird in $4 s$", "von $0$ auf $18 m/s$ schneller.", "$a = 18 : 4 = 4,5$", "also $4,5 m/s²$", "jede Sekunde $4,5 m/s$ mehr", x=-1.6, y=1.8, d=.9, g=40)
        self.sag("Ein Motorrad fährt los. In vier Sekunden kommt es von null auf achtzehn Meter pro Sekunde.", w[0], w[1], unter="Ein Motorrad fährt los. In 4 Sekunden kommt es von 0 auf 18 Meter pro Sekunde.")
        self.sag("Die Beschleunigung sagt, wie schnell sich die Geschwindigkeit ändert.", f[0])
        self.sag("Achtzehn durch vier sind vier Komma fünf Meter pro Sekunde zum Quadrat.", w[2], w[3], unter="18 durch 4 sind 4,5 Meter pro Sekunde zum Quadrat.")
        self.sag("Das heißt: In jeder Sekunde kommen vier Komma fünf Meter pro Sekunde Geschwindigkeit dazu.", w[4], unter="Das heißt: In jeder Sekunde kommen 4,5 Meter pro Sekunde Geschwindigkeit dazu.")
        self.teil("Aus der Ruhe")
        w = pz("$v = a · t$", r"$s = \dfrac{1}{2} · a · t²$", x=-5.6, y=1.6, d=1.3, g=46); r = [["$t$ in s", "0", "2", "4", "6"], ["$v$ in m/s", "0", "6", "12", "18"], ["$s$ in m", "0", "6", "24", "54"]]; G, Z = tabelle([["x"] * 5 for _ in r], (1.8, .9), (2.7, 1.2, 1.2, 1.2, 1.2), .85, 36); Z = [[ph(a, 36).move_to(p) for a, p in zip(a_, b_)] for a_, b_ in zip(r, Z)]; o = pz("$a = 3 m/s²$", x=3.4, y=-.8, g=38); u = pz("doppelte Zeit:  doppeltes $v$, vierfaches $s$", x=-5.6, y=-1.9, g=42, bis=5.2)
        self.sag("Startet etwas aus der Ruhe mit konstanter Beschleunigung, gelten zwei Formeln.", w[0], w[1])
        self.sag("Hier ist die Beschleunigung drei Meter pro Sekunde zum Quadrat.", [G, *Z[0], o[0]], [*Z[1]], [*Z[2]], unter="Hier ist die Beschleunigung 3 Meter pro Sekunde zum Quadrat.")
        self.sag("Vergleiche zwei und vier Sekunden: Die Geschwindigkeit verdoppelt sich, der Weg wird viermal so lang.", u[0], unter="Vergleiche 2 und 4 Sekunden: Die Geschwindigkeit verdoppelt sich, der Weg wird viermal so lang.")
        self.teil("Bremsen")
        w = pz("Ein Fahrrad fährt $8 m/s$ und steht nach $2 s$.", "$a = -8 : 2 = -4$,  also $-4 m/s²$", "Minus:  Die Geschwindigkeit nimmt ab.", "Bremsweg mit dem Betrag $4 m/s²$:", r"$s = \dfrac{1}{2} · 4 · 2² = 8$,  also $8 m$", x=-5.6, y=1.8, d=.95, g=42, bis=6)
        self.sag("Auch beim Bremsen ändert sich die Geschwindigkeit. Dieses Fahrrad steht nach zwei Sekunden.", w[0], unter="Auch beim Bremsen ändert sich die Geschwindigkeit. Dieses Fahrrad steht nach 2 Sekunden.")
        self.sag("Die Beschleunigung ist minus vier. Das Minus zeigt, dass es langsamer wird.", w[1], w[2], unter="Die Beschleunigung ist minus 4. Das Minus zeigt, dass es langsamer wird.")
        self.sag("Für den Bremsweg rechnest du wie beim Anfahren, nur rückwärts: acht Meter.", w[3], w[4], unter="Für den Bremsweg rechnest du wie beim Anfahren, nur rückwärts: 8 Meter.")
        self.teil("Einheiten nicht verwechseln")
        w = pz("$1 m/s = 3,6 km/h$", "$90 km/h$:  $90 : 3,6 = 25$,  also $25 m/s$", "$12 m/s$:  $12 · 3,6 = 43,2$,  also $43,2 km/h$", "Vor dem Rechnen immer in m/s umwandeln!", x=-5.6, y=1.6, d=1.05, g=42, bis=6)
        self.sag("Geschwindigkeiten stehen oft in Kilometern pro Stunde. Teile durch drei Komma sechs, dann hast du Meter pro Sekunde.", w[0], w[1], unter="Geschwindigkeiten stehen oft in Kilometern pro Stunde. Teile durch 3,6, dann hast du Meter pro Sekunde.")
        self.sag("In die andere Richtung multiplizierst du.", w[2])
        self.sag("Wandle immer zuerst um, sonst passen die Formeln nicht.", w[3])
        self.heft("Ein Zug fährt an", "Ein Zug beschleunigt aus der Ruhe mit $0,8 m/s²$.", "(1)  Berechne $v$ nach $20 s$ in m/s und km/h.", "(2)  Berechne den Weg bis dahin.")
        self.sag("Jetzt du: Halte das Video an und rechne in deinem Heft.")
        self.denkpause()
        L = pz("$v = 0,8 · 20 = 16$,  also $16 m/s = 57,6 km/h$", r"$s = \frac{1}{2} · 0,8 · 20² = 160$,  also $160 m$", x=-5.6, y=-1.1, d=1, g=38, bis=5.2)
        self.sag("Null Komma acht mal zwanzig sind sechzehn Meter pro Sekunde, das sind siebenundfünfzig Komma sechs Kilometer pro Stunde.", L[0], unter="0,8 mal 20 sind 16 Meter pro Sekunde, das sind 57,6 Kilometer pro Stunde.")
        self.sag("Bis dahin ist der Zug einhundertsechzig Meter weit gefahren.", L[1], unter="Bis dahin ist der Zug 160 Meter weit gefahren.")
        k, m = self.kasten("Konstante Beschleunigung", "$a = Δv : Δt$", "aus der Ruhe:  $v = a · t$", r"$s = \frac{1}{2} · a · t²$")
        self.sag("Merke: Beschleunigung ist Geschwindigkeitsänderung durch Zeit.", k, m[0])
        self.sag("Aus der Ruhe wächst die Geschwindigkeit mit der Zeit und der Weg mit dem Quadrat der Zeit.", m[1], m[2], pause=.8)
