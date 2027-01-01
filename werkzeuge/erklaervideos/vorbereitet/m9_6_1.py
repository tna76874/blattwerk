"""M9-6.1 Vierfeldertafel und bedingte Wahrscheinlichkeit"""
from bausteine import *


class M9_6_1(Video):
    nummer, titel = "M9-6.1", "Vierfeldertafel und bedingte Wahrscheinlichkeit"
    kurz, code = "Wer gehört zur Gruppe?", "94M7P"

    def inhalt(self):
        self.teil("Zwei Merkmale, eine Tafel")
        t = [["", "Mensa", "nicht", "gesamt"], ["Ganztag", "90", "30", "120"], ["kein Ganztag", "20", "60", "80"], ["gesamt", "110", "90", "200"]]; G, Z = tabelle(t, (-2, .6), (3.2, 1.9), .85, 34)
        self.sag("Zweihundert Jugendliche wurden befragt: Bist du im Ganztag? Isst du in der Mensa?", G, [*Z[0], Z[1][0], Z[2][0], Z[3][0], Z[3][3]], unter="200 Jugendliche wurden befragt: Bist du im Ganztag? Isst du in der Mensa?")
        self.sag("Einhundertzwanzig sind im Ganztag, neunzig von ihnen essen in der Mensa. Von den anderen sind es zwanzig.", Z[1][3], Z[1][1], Z[2][1], unter="120 sind im Ganztag, 90 von ihnen essen in der Mensa. Von den anderen sind es 20.")
        self.sag("Den Rest ergänzt du: In jeder Zeile und jeder Spalte stimmt die Summe.", Z[1][2], Z[2][3], Z[2][2], [Z[3][1], Z[3][2]])
        self.teil("Nur noch eine Zeile zählt")
        G, Z = tabelle(t, (-3, .9), (2.5, 1.5), .75, 28); ra = SurroundingRectangle(VGroup(*G[4:8]), color=M_, buff=.02, stroke_width=8); hg = [G[i].animate.set_fill(ROTHELL) for i in range(5, 8)]; z = [satz("$P_{G}(M) = \\dfrac{90}{120} = 0,75$", 1.1, 1.3, g=40), satz("75 %", 1.1, .1, g=40)]; w = zl("$G$: Ganztag,  $M$: Mensa", "Unten steht die Bedingung. Sie bestimmt, wodurch du teilst.", y=-1.5, d=.75, g=34); male(z[0], ("90", X_), ("120", M_)); male(w[0], ("G", M_), ("M", X_)); faerbe([z[0][1]], M_); faerbe([z[0][3]], X_)
        self.sag("Jemand ist im Ganztag. Wie wahrscheinlich isst diese Person in der Mensa?", [G, *[q for r_ in Z for q in r_]])
        self.sag("Jetzt zählen nur noch die einhundertzwanzig aus dem Ganztag. Davon essen neunzig in der Mensa: fünfundsiebzig Prozent.", [Create(ra), *hg], z[0], z[1], unter="Jetzt zählen nur noch die 120 aus dem Ganztag. Davon essen 90 in der Mensa: 75 %.")
        self.sag("So eine Wahrscheinlichkeit heißt bedingt. Die Bedingung steht klein unten.", w[0], w[1])
        self.teil("Umgekehrt ist es etwas anderes")
        G, Z = tabelle(t, (-3, .9), (2.5, 1.5), .75, 28); ra = SurroundingRectangle(VGroup(*[G[i] for i in (1, 5, 9, 13)]), color=M_, buff=.02, stroke_width=8); hg = [G[i].animate.set_fill(ROTHELL) for i in (5, 9, 13)]; z = satz("$P_{M}(G) = \\dfrac{90}{110} \\approx 0,82$", 1.1, 1.3, g=40); male(z, ("90", X_), ("110", M_)); faerbe([z[1]], M_); faerbe([z[3]], X_); w = zl("$P_{G}(M) = 0,75$   aber   $P_{M}(G) \\approx 0,82$", "Die Reihenfolge ist wichtig!", y=-1.5, d=.75, g=36); [faerbe([w[0][i]], f) for i, f in ((1, M_), (3, X_), (15, M_), (17, X_))]
        self.sag("Nun andersherum: Jemand sitzt in der Mensa. Wie wahrscheinlich ist die Person im Ganztag?", [G, *[q for r_ in Z for q in r_]])
        self.sag("Jetzt zählt nur die Spalte Mensa mit einhundertzehn Personen. Das sind etwa zweiundachtzig Prozent.", [Create(ra), *hg], z, unter="Jetzt zählt nur die Spalte Mensa mit 110 Personen. Das sind etwa 82 %.")
        self.sag("Lies also genau: Was weißt du schon, und was ist gesucht?", w[0], w[1])
        self.teil("Ein Filter für Werbung")
        G, Z = tabelle([["", "Alarm", "kein Alarm", "gesamt"], ["Werbung", "190", "10", "200"], ["echte Mail", "40", "760", "800"], ["gesamt", "230", "770", "1000"]], (-1.7, .8), (2.5, 1.8, 2.6, 1.9), .75, 30); w = zl("Alarm:  $190 : 230 \\approx 0,83$  ist Werbung", "17 % davon sind echte Mails.", y=-1.5, d=.75, g=36)
        self.sag("Ein Filter erkennt einhundertneunzig von zweihundert Werbemails. Das klingt fast perfekt.", [G, *Z[0], *[Z[i][0] for i in (1, 2, 3)]], Z[1][1:], [*Z[2][1:], *Z[3][1:]], unter="Ein Filter erkennt 190 von 200 Werbemails. Das klingt fast perfekt.")
        self.sag("Aber er schlägt auch bei vierzig echten Mails an. Von zweihundertdreißig aussortierten sind nur einhundertneunzig Werbung.", hebe(Z[2][1], 1.3), w[0], unter="Aber er schlägt auch bei 40 echten Mails an. Von 230 aussortierten sind nur 190 Werbung.")
        self.sag("Rund siebzehn Prozent sind also echt. Ein Blick in den Ordner lohnt sich.", w[1], unter="Rund 17 % sind also echt. Ein Blick in den Ordner lohnt sich.")
        self.heft("Von 100 Personen mögen 40 Lakritz und 25 Rosinen.", "10 mögen beides.", "(1)  Fülle die Vierfeldertafel aus.", "(2)  Berechne $P_{L}(R)$ und $P_{R}(L)$.")
        self.sag("Jetzt du: Fülle die Tafel aus und berechne beide Wahrscheinlichkeiten. Halte das Video dafür an.")
        self.denkpause()
        L = gut("beides 10,  nur $L$: 30,  nur $R$: 15,  keins: 45", "$P_{L}(R) = 10 : 40 = 0,25$", "$P_{R}(L) = 10 : 25 = 0,4$", y=-.6, d=.9, g=38)
        self.sag("Im Inneren stehen zehn, dreißig, fünfzehn und fünfundvierzig. Zusammen sind das einhundert.", L[0], unter="Im Inneren stehen 10, 30, 15 und 45. Zusammen sind das 100.")
        self.sag("Unter den vierzig Lakritzfans mögen zehn auch Rosinen, unter den fünfundzwanzig Rosinenfans sind es ebenfalls zehn.", L[1], L[2], unter="Unter den 40 Lakritzfans mögen 10 auch Rosinen, unter den 25 Rosinenfans sind es ebenfalls 10.")
        k, m = self.kasten("Bedingte Wahrscheinlichkeit", "$P_{A}(B)$:  Wahrscheinlichkeit von $B$, wenn $A$ gilt", "beide zusammen, geteilt durch alle mit $A$", "$P_{A}(B)$ und $P_{B}(A)$ sind meist verschieden")
        self.sag("Merke: Die Bedingung macht die Gruppe kleiner. Teile durch die Anzahl in dieser Gruppe.", k, m[0], m[1])
        self.sag("Vertausche Bedingung und Ereignis nicht.", m[2], pause=.8)
