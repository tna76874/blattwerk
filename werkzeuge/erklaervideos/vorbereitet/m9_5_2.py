"""M9-5.2 Kreisteile und Bogenmaß"""
from bausteine import *


class M9_5_2(Video):
    nummer, titel = "M9-5.2", "Kreisteile und Bogenmaß"
    kurz, code = "Pizzastücke genau berechnen", "DT3PT"

    def inhalt(self):
        rolle(r=M_, b=X_, A=ZWEI, α=GRUEN)
        self.teil("Ein Stück vom Kreis")
        M = pt(-4.5, .3); R = 1.7
        def stk(M, R, g, n=None): a = M + RIGHT * R; e = polar(M, R, g); return VGroup(Circle(R, color=GRAU, stroke_width=3).move_to(M), Sector(radius=R, start_angle=0, angle=g * DEGREES, arc_center=M, fill_color=PETROLHELL, fill_opacity=1, stroke_width=0), Line(M, a, color=M_, stroke_width=6), Line(M, e, color=M_, stroke_width=6), Arc(R, 0, g * DEGREES, arc_center=M, color=X_, stroke_width=9), Winkel(M, a, e, GRUEN, n, r=.9, g=28))
        V = stk(M, R, 60, "60°"); n = [text("$b$", 38).move_to(polar(M, R + .3, 30)), text("$r = 6$", 32).move_to(M + pt(.9, -.3))]; r = zl("Anteil:  $\\frac{60}{360} = \\frac{1}{6}$", "$b = \\frac{1}{6} · 2 · π · 6 = 2π \\approx 6,28$", "$A = \\frac{1}{6} · π · 6^{2} = 6π \\approx 18,85$", x=-1.7, y=1.5, d=1.15, g=40)
        self.sag("Ein Kreisausschnitt mit sechzig Grad und Radius sechs Zentimeter. Wie viel vom ganzen Kreis ist das?", V, n, unter="Ein Kreisausschnitt mit 60° und Radius 6 cm. Wie viel vom ganzen Kreis ist das?")
        self.sag("Der ganze Kreis hat dreihundertsechzig Grad. Sechzig Grad davon sind ein Sechstel.", r[0], unter="Der ganze Kreis hat 360°. 60° davon sind ein Sechstel.")
        self.sag("Also ist der Bogen ein Sechstel vom Umfang und die Fläche ein Sechstel der Kreisfläche.", r[1], r[2])
        self.teil("Die Formeln")
        z = [satz("$b = \\dfrac{α}{360°} · 2 · π · r$", -5.6, 1.6, g=46), satz("$A = \\dfrac{α}{360°} · π · r^{2}$", -5.6, 0, g=46)]; w = zl("$α = 140°$,  $r = 5$:", "$b \\approx 12,22$", "$A \\approx 30,54$", x=.9, y=1.6, d=.95, g=42)
        self.sag("Das geht mit jedem Winkel. Der Anteil ist Alpha durch dreihundertsechzig Grad.", z[0], z[1], unter="Das geht mit jedem Winkel. Der Anteil ist Alpha durch 360°.")
        self.sag("Für einhundertvierzig Grad und den Radius fünf bekommst du einen Bogen von zwölf Komma zwei zwei und eine Fläche von dreißig Komma fünf vier.", w[0], w[1], w[2], unter="Für 140° und den Radius 5 bekommst du einen Bogen von 12,22 und eine Fläche von 30,54.")
        self.teil("Winkel als Bogenlänge")
        M = pt(-4.6, .1); V = stk(M, 1.6, 57.3, None); n = [text("$r = 1$", 32).move_to(M + pt(.85, -.3)), text("1", 34, X_).move_to(polar(M, 1.9, 28))]; G, Z = tabelle([["Grad", "360°", "180°", "90°", "60°"], ["Bogen", "$2π$", "$π$", "$\\frac{π}{2}$", "$\\frac{π}{3}$"]], (2.1, .9), (1.5, 1.6), .9, 34); r = zl("$40°$:   $40 · \\frac{π}{180} = \\frac{2}{9}π$", "$\\frac{π}{5}$:   $180° : 5 = 36°$", x=-1.9, y=-.9, d=1, g=38)
        self.sag("Nimm einen Kreis mit Radius eins. Dann kannst du einen Winkel auch durch seine Bogenlänge angeben.", V, n, unter="Nimm einen Kreis mit Radius 1. Dann kannst du einen Winkel auch durch seine Bogenlänge angeben.")
        self.sag("Der volle Kreis hat den Umfang zwei Pi. Also gehören dreihundertsechzig Grad und zwei Pi zusammen, und einhundertachtzig Grad und Pi.", G, [*Z[0], *Z[1]], unter="Der volle Kreis hat den Umfang 2 Pi. Also gehören 360° und 2 Pi zusammen, und 180° und Pi.")
        self.sag("Von Grad ins Bogenmaß multiplizierst du mit Pi durch einhundertachtzig.", r[0], unter="Von Grad ins Bogenmaß multiplizierst du mit Pi durch 180.")
        self.sag("Zurück geht es am schnellsten, wenn du für Pi einfach einhundertachtzig Grad einsetzt.", r[1], unter="Zurück geht es am schnellsten, wenn du für Pi einfach 180° einsetzt.")
        self.teil("Den Winkel finden")
        M = pt(-4.9, .1); V = stk(M, 1.6, 71.6, "$α$"); n = [text("$b = 10$", 32).move_to(M + pt(1.95, 1.15)), text("$r = 8$", 32).move_to(M + pt(.85, -.3))]; z = [satz("$10 = \\dfrac{α}{360°} · 2 · π · 8$", -1.2, 1.4, g=42), satz("$α = \\dfrac{10 · 360°}{2 · π · 8}$", -1.2, 0, g=42), satz("$α \\approx 71,6°$", -1.2, -1.2, g=42)]
        self.sag("Bogen und Radius sind bekannt, der Winkel nicht. Setze in die Formel ein.", [V, *n], z[0])
        self.sag("Löse nach Alpha auf: mal dreihundertsechzig Grad und geteilt durch den Umfang. Das sind etwa einundsiebzig Komma sechs Grad.", z[1], z[2], unter="Löse nach Alpha auf: mal 360° und geteilt durch den Umfang. Das sind etwa 71,6°.")
        self.heft("(1)  $α = 45°$, $r = 10$ cm: Berechne $b$ und $A$.", "(2)  Gib 120° im Bogenmaß an.", "(3)  Gib $\\frac{π}{4}$ in Grad an.")
        self.sag("Jetzt du: Berechne Bogen und Fläche und wandle die Winkel um. Halte das Video dafür an.")
        self.denkpause()
        L = gut("$b \\approx 7,85$ cm,   $A \\approx 39,27$ cm²", "$120 · \\frac{π}{180} = \\frac{2}{3}π$", "$180° : 4 = 45°$", y=-.1, d=1.05)
        self.sag("Fünfundvierzig Grad sind ein Achtel vom Kreis.", L[0], unter="45° sind ein Achtel vom Kreis.")
        self.sag("Einhundertzwanzig Grad sind zwei Drittel von Pi. Und Pi Viertel sind fünfundvierzig Grad.", L[1], L[2], unter="120° sind zwei Drittel von Pi. Und Pi Viertel sind 45°.")
        k, m = self.kasten("Kreisteile und Bogenmaß", "Anteil am Kreis:  $\\frac{α}{360°}$", "Bogen: Anteil mal $2 · π · r$", "Ausschnitt: Anteil mal $π · r^{2}$", "$180°$ entspricht $π$")
        self.sag("Merke: Berechne immer zuerst den Anteil am ganzen Kreis.", k, m[0], m[1], m[2])
        self.sag("Im Bogenmaß entsprechen einhundertachtzig Grad genau Pi.", m[3], pause=.8, unter="Im Bogenmaß entsprechen 180° genau Pi.")
