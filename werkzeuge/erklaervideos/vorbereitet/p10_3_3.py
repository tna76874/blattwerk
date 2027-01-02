"""P10-3.3 Klimawandel und Energieversorgung"""
from physik import *


class P10_3_3(Physik):
    nummer, titel = "P10-3.3", "Klimawandel und Energieversorgung"
    kurz, code = "Ursachen, Folgen, Lösungen", "W7DXJ"

    def inhalt(self):
        groessen(E=KRAFT)
        self.teil("Was sich schon geändert hat")
        w = pz("rund $1,2$ bis $1,5$ Grad wärmer als um $1850$", "Meeresspiegel:  etwa $4 mm$ im Jahr", "in $30$ Jahren:  $4 · 30 = 120$,  also $12 cm$", "mehr Hitze, Dürre und Starkregen", x=-5.6, y=1.7, d=1, g=42, bis=6)
        self.sag("Die Erde ist heute rund eins Komma zwei bis eins Komma fünf Grad wärmer als um achtzehnhundertfünfzig.", w[0], unter="Die Erde ist heute rund 1,2 bis 1,5 Grad wärmer als um achtzehnhundertfünfzig.")
        self.sag("Der Meeresspiegel steigt zurzeit um etwa vier Millimeter im Jahr. In dreißig Jahren wären das bei gleichem Tempo zwölf Zentimeter.", w[1], w[2], unter="Der Meeresspiegel steigt zurzeit um etwa 4 Millimeter im Jahr. In 30 Jahren wären das bei gleichem Tempo 12 Zentimeter.")
        self.sag("Hitze, Dürre und Starkregen kommen häufiger vor.", w[3])
        self.teil("Welches Eis hebt das Meer?")
        def meer(x, e): return VGroup(Rectangle(width=4.8, height=1.3, stroke_width=0, fill_color="#8fc1de", fill_opacity=1).move_to(pt(x, -.9)), e, Line(pt(x - 2.4, -.25), pt(x + 2.4, -.25), color=BLAU, stroke_width=5))
        A = meer(-3.7, Polygon(pt(-4.6, .15), pt(-2.8, .15), pt(-2.9, -1.1), pt(-4.4, -1.1), color=DUNKEL, stroke_width=4, fill_color=WHITE, fill_opacity=1)); B = meer(2, VGroup(Polygon(pt(2, -1.55), pt(4.4, -1.55), pt(4.4, .2), pt(2.6, .2), color=DUNKEL, stroke_width=4, fill_color=GRAU, fill_opacity=1), Polygon(pt(2.7, .2), pt(4.4, .2), pt(4.4, 1.2), pt(3.2, 1), color=DUNKEL, stroke_width=4, fill_color=WHITE, fill_opacity=1))); nn = [ph(t, 36).move_to(pt(x, 1.8)) for t, x in (("Meereis", -3.7), ("Landeis", 2))]; w = [ph("ändert fast nichts", 36).move_to(pt(-3.7, -2.1)), ph("Meer steigt", 36).move_to(pt(2, -2.1))]
        self.sag("Schwimmendes Eis verdrängt schon so viel Wasser, wie es beim Schmelzen liefert. Der Spiegel ändert sich fast nicht.", [A, nn[0]], w[0])
        self.sag("Eis auf dem Land kommt beim Schmelzen neu dazu. Deshalb steigt das Meer.", [B, nn[1]], w[1])
        self.sag("Außerdem dehnt sich das wärmere Wasser aus.")
        self.teil("Wie viel Kohlenstoffdioxid?")
        st = [("Braunkohle", 1000), ("Erdgas", 450), ("Solar", 45), ("Wind", 12), ("Kernenergie", 12)]; ba = [VGroup(Rectangle(width=max(.06, .0052 * v), height=.5, color=DUNKEL, stroke_width=3, fill_color=GRAU, fill_opacity=1).move_to(pt(-3.1 + .0026 * v, 1.7 - .75 * i)), ph(n, 36).next_to(pt(-3.25, 1.7 - .75 * i), LEFT, buff=.1), ph(f"${v}$", 34).next_to(pt(-3.1 + .0052 * v, 1.7 - .75 * i), RIGHT, buff=.15)) for i, (n, v) in enumerate(st)]; o = pz("Gramm je kWh Strom,", "ungefähre Werte", x=1.2, y=.5, d=.7, g=36); w = pz("$2000 kWh$ von Gas zu Wind:  $2000 · 438 g ≈ 880 kg$ weniger", x=-5.6, y=-2.2, g=36, bis=5.2)
        self.sag("So viel Kohlenstoffdioxid entsteht ungefähr für eine Kilowattstunde Strom.", [*ba, o[0], o[1]])
        self.sag("Auch Wind und Sonne haben keine Null. Denn die Anlagen müssen gebaut werden.")
        self.sag("Wer zweitausend Kilowattstunden von Erdgas auf Wind umstellt, spart im Jahr fast neunhundert Kilogramm.", w[0], unter="Wer 2000 Kilowattstunden von Erdgas auf Wind umstellt, spart im Jahr fast 900 Kilogramm.")
        self.teil("Wenn der Wind nicht weht")
        r = [["Speicher", "speichert für"], ["Batterie", "Sekunden bis Stunden"], ["Pumpspeicher", "Stunden bis Tage"], ["Wasserstoff", "Wochen bis Monate"]]; G, Z = tabelle(r, (0, .8), (4.6, 6), .9, 38); w = pz("Außerdem helfen Stromnetze und kluges Verbrauchen.", x=-5.6, y=-1.9, g=40, bis=5.2)
        self.sag("Wind und Sonne liefern nicht immer gleich viel. Deshalb braucht man Speicher.", [G, *Z[0]])
        self.sag("Batterien helfen für Stunden, Pumpspeicher für Tage, Wasserstoff sogar über Monate.", [*Z[1]], [*Z[2]], [*Z[3]])
        self.sag("Gute Stromnetze verteilen den Strom zwischen den Regionen.", w[0])
        self.teil("Schützen und anpassen")
        r = [["Klimaschutz", "Anpassung"], ["Ursachen verringern", "Folgen mildern"], ["Windräder, Bahn fahren", "Deiche, Schattenplätze"]]; G, Z = tabelle(r, (0, .9), (5.9, 5.9), .95, 38); w = pz("Wir brauchen beides.", x=-5.6, y=-1.4, g=44, fett=True)
        self.sag("Klimaschutz bekämpft die Ursachen: weniger Treibhausgase.", [G, *Z[0]], [Z[1][0], Z[2][0]])
        self.sag("Anpassung mildert die Folgen, zum Beispiel mit Deichen oder schattigen Plätzen.", [Z[1][1], Z[2][1]])
        self.sag("Welche Maßnahmen wir zuerst ergreifen, müssen wir als Gesellschaft gemeinsam entscheiden.", w[0])
        self.heft("Rechne und ordne", "(1)  Berechne, wie viel $'CO'_2$ eine Klasse spart, die $500 kWh$", "Solarstrom statt Strom aus Erdgas nutzt.", "(2)  Ordne zu: Dach begrünen, Rad fahren.")
        self.sag("Jetzt du: Halte das Video an und schreibe in dein Heft.")
        self.denkpause()
        L = pz("$500 · (450 - 45) = 202500$,  also rund $200 kg$", x=-5.6, y=-1.2, g=38, bis=5.2) + pz("Dach begrünen:  Anpassung", "Rad fahren:  Klimaschutz", x=-5.6, y=-2, d=.7, g=38)
        self.sag("Je Kilowattstunde sind es vierhundertfünf Gramm weniger. Zusammen rund zweihundert Kilogramm.", L[0], unter="Je Kilowattstunde sind es 405 Gramm weniger. Zusammen rund 200 Kilogramm.")
        self.sag("Ein grünes Dach kühlt, das ist Anpassung. Rad fahren spart Treibhausgas, das ist Klimaschutz.", L[1], L[2])
        k, m = self.kasten("Klima und Energie", "Landeis und Ausdehnung heben das Meer.", "Wind und Sonne:  wenig $'CO'_2$, Speicher nötig", "Klimaschutz und Anpassung")
        self.sag("Merke: Das Meer steigt durch schmelzendes Landeis und wärmeres Wasser.", k, m[0])
        self.sag("Wind und Sonne sparen viel Kohlenstoffdioxid. Wir brauchen Klimaschutz und Anpassung.", m[1], m[2], pause=.8)
