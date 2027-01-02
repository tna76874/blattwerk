"""P10-3.1 Thermische Energie berechnen"""
from physik import *


class P10_3_1(Physik):
    nummer, titel = "P10-3.1", "Thermische Energie berechnen"
    kurz, code = "Wie viel Energie steckt im Wasser?", "H4TD7"

    def inhalt(self):
        groessen(E=KRAFT, m=ROT, T=BLAU, c=GRUEN)
        self.teil("Die Formel")
        f = pz("$ΔE = c · m · ΔT$", x=-5.6, y=1.8, g=54); e = pz("$ΔE$:  Energie in Kilojoule", "$c$:  spezifische Wärmekapazität", "$m$:  Masse in Kilogramm", "$ΔT$:  Temperaturunterschied in Kelvin", x=-5.6, y=.7, d=.8, g=40)
        self.sag("Wie viel Energie brauchst du, um Wasser zu erwärmen? Das hängt von drei Dingen ab.", f[0], e[0])
        self.sag("Erstens vom Stoff. Die spezifische Wärmekapazität sagt, wie viele Kilojoule ein Kilogramm um ein Kelvin erwärmen.", e[1])
        self.sag("Zweitens von der Masse und drittens vom Temperaturunterschied.", e[2], e[3])
        self.teil("Nudelwasser")
        w = pz("$2 kg$ Wasser von $20$ °C auf $100$ °C", "Wasser:  $c = 4,2$ kJ je kg und K", "$ΔT = 100 - 20 = 80$,  also $80 K$", "$ΔE = 4,2 · 2 · 80 = 672$,  also $672 kJ$", "$672 : 3600 ≈ 0,19$,  also etwa $0,19 kWh$", x=-5.6, y=1.9, d=.9, g=42, bis=6)
        self.sag("Zwei Liter Nudelwasser sind zwei Kilogramm. Es soll von zwanzig auf einhundert Grad.", w[0], unter="2 Liter Nudelwasser sind 2 Kilogramm. Es soll von 20 auf 100 Grad.")
        self.sag("Wasser hat die Wärmekapazität vier Komma zwei.", w[1], unter="Wasser hat die Wärmekapazität 4,2.")
        self.sag("Der Unterschied ist achtzig Kelvin. Ein Schritt in Kelvin ist genauso groß wie ein Schritt in Grad Celsius.", w[2], unter="Der Unterschied ist 80 Kelvin. Ein Schritt in Kelvin ist genauso groß wie ein Schritt in Grad Celsius.")
        self.sag("Multipliziert ergibt das sechshundertzweiundsiebzig Kilojoule.", w[3], unter="Multipliziert ergibt das 672 Kilojoule.")
        self.sag("Eine Kilowattstunde sind dreitausendsechshundert Kilojoule. Also brauchst du etwa null Komma eins neun Kilowattstunden.", w[4], unter="Eine Kilowattstunde sind 3600 Kilojoule. Also brauchst du etwa 0,19 Kilowattstunden.")
        self.teil("Nicht jeder Stoff ist gleich")
        st = [("Wasser", 4.2, "4,2"), ("Öl", 2, "2,0"), ("Luft", 1, "1,0"), ("Beton", .9, "0,9"), ("Eisen", .45, "0,45")]; ba = [VGroup(Rectangle(width=1.5 * v, height=.5, color=DUNKEL, stroke_width=3, fill_color=GRUEN, fill_opacity=1).move_to(pt(-3.6 + .75 * v, 1.7 - .75 * i)), ph(n, 36).next_to(pt(-3.75, 1.7 - .75 * i), LEFT, buff=.1), ph(z, 34).next_to(pt(-3.6 + 1.5 * v, 1.7 - .75 * i), RIGHT, buff=.15)) for i, (n, v, z) in enumerate(st)]; o = pz("$c$ in kJ je kg und K", x=.6, y=.9, g=36); w = pz("großes $c$:  erwärmt sich langsam, speichert viel", x=-5.6, y=-2.2, g=40, bis=5.2)
        self.sag("Vergleiche die Stoffe. Wasser braucht mit Abstand am meisten Energie.", [*ba, o[0]])
        self.sag("Es erwärmt sich also langsam und speichert viel. Eisen ist schnell heiß.", w[0])
        self.sag("Darum bleibt das Meer abends warm, während der Sand schon kalt ist.")
        self.teil("Umstellen")
        w = pz(r"$m = \dfrac{ΔE}{c · ΔT}$", r"$ΔT = \dfrac{ΔE}{c · m}$", x=-5.6, y=1.2, d=1.6, g=44); e = pz("$5 kg$ Eisen bekommen $90 kJ$.", "$c · m = 0,45 · 5 = 2,25$", "$ΔT = 90 : 2,25 = 40$", "also $40 K$ wärmer", x=-1.2, y=1.6, d=.95, g=40)
        self.sag("Du kannst die Formel auch umstellen.", w[0], w[1])
        self.sag("Fünf Kilogramm Eisen bekommen neunzig Kilojoule. Wie viel wärmer wird es?", e[0], unter="5 Kilogramm Eisen bekommen 90 Kilojoule. Wie viel wärmer wird es?")
        self.sag("Es sind vierzig Kelvin. Die gleiche Menge Wasser würde nur etwa vier Kelvin wärmer.", e[1], e[2], e[3], unter="Es sind 40 Kelvin. Die gleiche Menge Wasser würde nur etwa 4 Kelvin wärmer.")
        self.teil("Heiß und kalt mischen")
        def becher(x, t, f, h=1.6): return VGroup(Rectangle(width=1.7, height=h, stroke_width=0, fill_color=f, fill_opacity=.55).move_to(pt(x, .1 - .9 + h / 2)), leitung((x - .85, 1.3), (x - .85, -.8), (x + .85, -.8), (x + .85, 1.3), w=6), ph(t, 36).move_to(pt(x, -.1)))
        B = [becher(-5, "$70$ °C", ROT, 1.1), becher(-2.6, "$30$ °C", BLAU, 1.1), becher(.9, "$50$ °C", KRAFT, 1.9)]; zz = [text("+", 44, DUNKEL, True).move_to(pt(-3.8, .2)), pfeil((-1.5, .2), (-.3, .2), DUNKEL, 8, .28)]; w = pz("je $1 kg$ Wasser:  Mittelwert $(70 + 30) : 2 = 50$", "warmes gibt ab, kaltes nimmt auf:  gleich viel Energie", x=-5.6, y=-1.5, d=.85, g=38, bis=5.2)
        self.sag("Du mischst ein Kilogramm Wasser mit siebzig Grad und eines mit dreißig Grad.", [B[0], zz[0], B[1]], unter="Du mischst ein Kilogramm Wasser mit 70 Grad und eines mit 30 Grad.")
        self.sag("Das warme gibt so viel Energie ab, wie das kalte aufnimmt. Bei gleichen Mengen landest du in der Mitte: fünfzig Grad.", [zz[1], B[2]], w[0], w[1], unter="Das warme gibt so viel Energie ab, wie das kalte aufnimmt. Bei gleichen Mengen landest du in der Mitte: 50 Grad.")
        self.heft("Ein Bad einlassen", "$100 kg$ Wasser werden von $15$ °C auf $40$ °C erwärmt.", "(1)  Berechne die Energie in kJ.", "(2)  Gib sie in kWh an und berechne die Kosten", "bei $0,30$ € je kWh.")
        self.sag("Jetzt du: Halte das Video an und rechne in deinem Heft.")
        self.denkpause()
        L = pz("$4,2 · 100 · 25 = 10500$,  also $10500 kJ$", "$10500 : 3600 ≈ 2,9$,  also etwa $2,9 kWh$", "$2,9 · 0,30$ € $≈ 0,87$ €", x=-5.6, y=-1.4, d=.68, g=36)
        self.sag("Der Unterschied ist fünfundzwanzig Kelvin. Das ergibt zehntausendfünfhundert Kilojoule.", L[0], unter="Der Unterschied ist 25 Kelvin. Das ergibt 10500 Kilojoule.")
        self.sag("Durch dreitausendsechshundert sind das etwa zwei Komma neun Kilowattstunden.", L[1], unter="Durch 3600 sind das etwa 2,9 Kilowattstunden.")
        self.sag("Das Bad kostet rund siebenundachtzig Cent.", L[2], unter="Das Bad kostet rund 87 Cent.")
        k, m = self.kasten("Thermische Energie", "$ΔE = c · m · ΔT$", "Wasser:  $4,2$ kJ je kg und K", "großes $c$:  guter Speicher")
        self.sag("Merke: Energie ist Wärmekapazität mal Masse mal Temperaturunterschied.", k, m[0], m[1])
        self.sag("Wasser ist ein besonders guter Speicher.", m[2], pause=.8)
