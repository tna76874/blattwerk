"""P7-3.2 Licht trifft auf Dinge"""
from physik import *


class P7_3_2(Physik):
    nummer, titel = "P7-3.2", "Licht trifft auf Dinge"
    kurz, code = "Streuen, schlucken, durchlassen", "AT3J3"

    def inhalt(self):
        def lampe(x, y, r=.24): return VGroup(Circle(r, color=DUNKEL, stroke_width=4, fill_color=GELB, fill_opacity=1).move_to(pt(x, y)), *[Line(polar(pt(x, y), r + .08, w), polar(pt(x, y), r + .24, w), color=DUNKEL, stroke_width=4) for w in range(0, 360, 45)]).set_z_index(4)
        def auge(x, y): return VGroup(VMobject(color=DUNKEL, stroke_width=5, fill_color=WHITE, fill_opacity=1).set_points_smoothly([pt(x - .5, y), pt(x, y + .28), pt(x + .5, y)]), VMobject(color=DUNKEL, stroke_width=5, fill_color=WHITE, fill_opacity=1).set_points_smoothly([pt(x - .5, y), pt(x, y - .28), pt(x + .5, y)]), Dot(pt(x, y), .15, color=DUNKEL)).set_z_index(4)

        self.teil("Was passiert mit dem Licht?")
        O = [(-4.4, "Streuung", "weißes Papier", WHITE), (0, "Absorption", "schwarzer Stoff", DUNKEL), (4.4, "Transmission", "Glas", "#dbe9fb")]; ks = []; 
        for x, a, b, c in O: ks.append([VGroup(Rectangle(width=2.8, height=.34, color=DUNKEL, stroke_width=4, fill_color=c, fill_opacity=1).move_to(pt(x, 0)), text(a, 34, DUNKEL, True).move_to(pt(x, 2.35)), ph(b, 30).move_to(pt(x - .0, -1.75))), pfeil((x - 1.1, 1.8), (x, .2), ROT, 7)])
        st = [pfeil((-4.4, .2), polar(pt(-4.4, .2), 1.15, w_), ROT, 4, .18) for w_ in (20, 50, 80, 110, 160)]; tr = pfeil((4.4, -.2), (5.25, -1.44), ROT, 7)
        self.sag("Licht fällt auf weißes Papier. Es wird in alle Richtungen zurückgeworfen. Das heißt Streuung.", ks[0], [*st])
        self.sag("Schwarzer Stoff schluckt fast alles Licht. Das nennt man Absorption.", ks[1])
        self.sag("Durch Glas geht das Licht hindurch. Das ist Transmission.", ks[2], tr)
        self.sag("Meistens geschieht alles zugleich, nur verschieden stark.")
        self.teil("Durchsichtig oder durchscheinend?")
        r = [["durchsichtig", "durchscheinend", "undurchsichtig"], ["Fensterglas", "Milchglas", "Holzbrett"], ["klares Wasser", "Butterbrotpapier", "Alufolie"]]; G, Z = tabelle(r, (0, 1), (3.8, 4, 3.8), .85, 34)
        w = pz("durchscheinend:  Licht kommt durch, aber du erkennst nichts.", x=-5.6, y=-1.2, g=36)
        self.sag("Durch Fensterglas erkennst du alles dahinter. Es ist durchsichtig.", [G, Z[0][0], Z[0][1], Z[0][2]], [Z[1][0], Z[2][0]])
        self.sag("Milchglas lässt Licht durch, streut es aber. Du siehst nur Helligkeit, keine Formen. Es ist durchscheinend.", [Z[1][1], Z[2][1], w[0]])
        self.sag("Holz ist undurchsichtig, da kommt kein Licht durch.", [Z[1][2], Z[2][2]])
        self.teil("Der Lichtweg im Staub")
        ta = VGroup(Rectangle(width=1.1, height=.5, color=DUNKEL, stroke_width=4, fill_color=GRAU, fill_opacity=.5).move_to(pt(-5.2, .9)), Polygon(pt(-4.65, 1.15), pt(-4.65, .65), pt(-4.3, .5), pt(-4.3, 1.3), color=DUNKEL, stroke_width=4, fill_color=GRAU, fill_opacity=.5)); bu = Polygon(pt(-4.25, 1.15), pt(-4.25, .65), pt(4.6, .25), pt(4.6, 1.55), stroke_width=0, fill_color=GELB, fill_opacity=.35).set_z_index(-1); rng = np.random.default_rng(2); du = VGroup(*[Dot(pt(x, .9 + y * (.25 + .4 * (x + 4.2) / 8.8)), .045, color=DUNKEL) for x, y in zip(rng.uniform(-4, 4.4, 75), rng.uniform(-.9, .9, 75))]); au_ = auge(.4, -1.9); pf = [pfeil((x, .8), (x + (.4 - x) * .78, .8 - 2.55 * .78 + .1), ROT, 5, .2) for x in (-1.6, .3, 2.2)]
        w = pz("Staub streut Licht", "ins Auge.", x=2.2, y=-1.6, d=.75, g=34)
        self.sag("Leuchte mit einer Taschenlampe quer durch ein dunkles Zimmer. Von der Seite siehst du den Lichtweg nicht.", [ta, au_])
        self.sag("Klopfst du Kreidestaub in den Weg, wird er plötzlich sichtbar.", [bu, du])
        self.sag("Die Staubteilchen streuen das Licht in alle Richtungen. Ein Teil davon trifft dein Auge.", [*pf, w[0], w[1]])
        self.teil("Wie viel kommt zurück?")
        bb = lambda y, p, t: VGroup(ph(t, 32).move_to(pt(-4.5, y)), Rectangle(width=8, height=.62, color=DUNKEL, stroke_width=4, fill_color=GRAU, fill_opacity=.3).move_to(pt(1.2, y)), Rectangle(width=.08 * p, height=.62, color=DUNKEL, stroke_width=4, fill_color=WHITE, fill_opacity=1).move_to(pt(-2.8 + .04 * p, y)), text(f"{p} %", 28).move_to(pt(-2.8 + .04 * p, y)) if p > 15 else text(f"{p} %", 28).move_to(pt(-3.25, y)), text(f"{100 - p} %", 28).move_to(pt(-2.8 + .08 * p + .04 * (100 - p), y)))
        b = [bb(1.5, 80, "weiß"), bb(.5, 40, "grau"), bb(-.5, 5, "schwarz")]; w = pz("weißer Teil:  gestreut,   grauer Teil:  absorbiert", "gestreut und absorbiert zusammen:  $100$ Prozent", x=-5.6, y=-1.5, d=.85, g=36)
        self.sag("Weißes Papier streut hier achtzig Prozent des Lichts. Die übrigen zwanzig Prozent werden absorbiert.", b[0], w[0], unter="Weißes Papier streut hier 80 Prozent des Lichts. Die übrigen 20 Prozent werden absorbiert.")
        self.sag("Graues Papier schluckt schon mehr als die Hälfte, schwarzes fast alles.", b[1], b[2])
        self.sag("Geht nichts hindurch, ergeben beide Teile zusammen immer einhundert Prozent.", w[1], unter="Geht nichts hindurch, ergeben beide Teile zusammen immer 100 Prozent.")
        self.heft("Hell und dunkel", "(1)  Blaues Papier streut $35$ Prozent. Berechne,", "wie viel Prozent absorbiert werden.", "(2)  Begründe, warum du nachts helle Kleidung tragen sollst.")
        self.sag("Jetzt du: Halte das Video an und schreibe in dein Heft.")
        self.denkpause()
        L = pz("$100 - 35 = 65$,  also $65$ Prozent", x=-5.6, y=-1.1) + pgut("Helle Stoffe streuen viel Licht zurück ins Auge.", y=-2.05, g=36)
        self.sag("Einhundert minus fünfunddreißig sind fünfundsechzig. Es werden fünfundsechzig Prozent absorbiert.", L[0], unter="100 minus 35 sind 65. Es werden 65 Prozent absorbiert.")
        self.sag("Helle Kleidung streut viel Scheinwerferlicht zurück. So sehen dich andere früher.", L[1])
        k, m = self.kasten("Licht trifft auf Dinge", "Streuung:  in alle Richtungen zurück", "Absorption:  geschluckt", "Transmission:  hindurch")
        self.sag("Merke: Licht wird gestreut, absorbiert oder durchgelassen.", k, m[0], m[1], m[2])
        self.sag("Helle Dinge streuen viel, dunkle absorbieren viel.", pause=.8)
