"""Linke Hand als Umrisse, gemeinsame Quelle für Blätter (_hand.py) und Erklärvideos (physik.py).
Jede Form: (Art, Punkte). Art: f = Fläche mit Rand, o = Fläche mit offenem Rand, l = Linie, n = Nagel, s = Ärmel.
Immer die linke Hand: physikalische Stromrichtung, Elektronen von Minus nach Plus."""
import math
def glatt(P, zu=True, n=10):
    """Catmull-Rom durch die Punkte"""
    m = len(P); Q = []
    for i in range(m if zu else m - 1):
        a, b, c, d = [P[(i + k) % m] if zu else P[min(max(i + k, 0), m - 1)] for k in (-1, 0, 1, 2)]
        for j in range(n):
            t = j / n; Q.append(tuple(.5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t * t + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t ** 3) for k in (0, 1)))
    return Q + ([] if zu else [tuple(P[-1])])
def finger(A, B, r0, r1, knick=0., offen=False, n=14):
    """Finger von A nach B, runde Kuppe bei B, leicht gewölbte Glieder. offen: Rand an der Wurzel offen"""
    l = math.dist(A, B); u = ((B[0] - A[0]) / l, (B[1] - A[1]) / l); q = (-u[1], u[0]); w = lambda t: (r0 + (r1 - r0) * t) * (1 + .05 * math.cos(6 * math.pi * t)); mi = lambda t: knick * math.sin(math.pi * t); pt = lambda t, s: (A[0] + u[0] * l * t + q[0] * (mi(t) + s * w(t)), A[1] + u[1] * l * t + q[1] * (mi(t) + s * w(t)))
    a = math.atan2(u[1], u[0]); R = w(1); L = [pt(i / n, 1) for i in range(n + 1)]; U = [pt(i / n, -1) for i in range(n, -1, -1)]; K = [(B[0] + R * 1.12 * math.cos(x) * math.cos(a) - R * math.sin(x) * math.sin(a), B[1] + R * 1.12 * math.cos(x) * math.sin(a) + R * math.sin(x) * math.cos(a)) for x in [math.pi / 2 - math.pi * i / 16 for i in range(1, 16)]]
    W = [] if offen else [(A[0] - R0 * math.cos(x) * math.cos(a) + R0 * math.sin(x) * math.sin(a), A[1] - R0 * math.cos(x) * math.sin(a) - R0 * math.sin(x) * math.cos(a)) for R0 in [w(0)] for x in [math.pi / 2 - math.pi * i / 12 for i in range(1, 12)]]
    return L + K + U + W
def falte(A, B, t, r, b=.07, h=.72):
    """Beugefalte quer über den Finger"""
    l = math.dist(A, B); u = ((B[0] - A[0]) / l, (B[1] - A[1]) / l); M = (A[0] + u[0] * l * t, A[1] + u[1] * l * t); return glatt([(M[0] - u[1] * r * s + u[0] * b * (1 - s * s / h / h), M[1] + u[0] * r * s + u[1] * b * (1 - s * s / h / h)) for s in (-h, -h / 2, 0, h / 2, h)], False, 4)
def drei_finger():
    """Blick auf die Handfläche: Daumen nach oben, Zeigefinger nach rechts, Mittelfinger auf den Betrachter zu (schräg nach rechts unten gezeichnet)"""
    U = glatt([(-1.55, .44), (-1.2, .56), (-.93, .86), (-.76, 1.25), (-.72, 1.62), (-.74, 1.98), (-.68, 2.3), (-.5, 2.5), (-.29, 2.47), (-.14, 2.25), (-.12, 1.9), (-.17, 1.55), (-.1, 1.2), (.1, .93), (.45, .83), (.85, .88), (1.25, .84), (1.65, .85), (2.1, .81), (2.5, .79), (2.8, .72), (2.95, .52), (2.82, .32), (2.5, .25), (2.1, .25), (1.65, .22), (1.25, .2), (1.1, .05), (1.07, -.3), (.98, -.72), (.72, -.98), (.3, -1.06), (-.3, -1.03), (-.9, -.9), (-1.55, -.76)], False) + [(-2.5, -.78), (-2.5, .4)]
    A, B = (.66, -.06), (1.66, -1.12)
    return [("f", U), ("s", [(-3.0, -.95), (-2.3, -.92), (-2.3, .56), (-3.0, .6)]),
            ("l", glatt([(-1.02, -.55), (-.62, -.25), (-.38, .2), (-.3, .62), (-.02, .86)], False)), ("l", glatt([(-.45, .42), (0, .4), (.45, .2)], False)),
            ("l", falte((-.43, 1.0), (-.43, 2.5), .48, .3)), ("l", falte((-.5, .7), (-.43, 2.5), .32, .3)), ("l", falte((1, .55), (2.9, .52), .3, .3)), ("l", falte((1, .55), (2.9, .52), .36, .3)), ("l", falte((1, .55), (2.9, .52), .68, .28)),
            ("f", finger((.86, -.74), (.16, -.76), .19, .17)), ("n", glatt([(.02, -.7), (.16, -.66), (.28, -.7), (.28, -.82), (.16, -.86), (.02, -.82)])),
            ("f", finger((.9, -.38), (.08, -.4), .215, .19)), ("n", glatt([(-.07, -.34), (.09, -.29), (.22, -.33), (.22, -.47), (.09, -.51), (-.07, -.46)])),
            ("o", finger(A, B, .27, .3, .03, True)), ("l", falte(A, B, .36, .28, .1)), ("l", falte(A, B, .43, .28, .1)), ("l", falte(A, B, .76, .29, .1))]
def faust():
    """Faust um eine senkrechte Achse bei x = 0 (Draht oder Spule): Daumen nach oben, Finger laufen vorn nach links. Erst hinten(), dann die Achse, dann vorn()"""
    hinten = [("f", glatt([(1.3, 1.0), (.95, 1.3), (.76, 1.58), (.74, 1.95), (.76, 2.3), (.72, 2.62), (.52, 2.84), (.3, 2.78), (.2, 2.5), (.19, 2.1), (.14, 1.7), (.0, 1.3), (-.3, .9), (-.35, -.9), (.3, -1.1), (1.0, -1.05), (1.7, -.9), (2.3, -.72)], False) + [(3.0, -.68), (3.0, .62), (2.3, .66), (1.75, .78)]), ("s", [(2.75, -.86), (3.45, -.88), (3.45, .84), (2.75, .8)])]
    F = [(.62, .68, .3), (.66, .14, .3), (.6, -.38, .28), (.48, -.84, .25)]; vorn = []
    for x, y, r in reversed(F):
        e = -.62 + (.14 if r < .27 else 0); vorn += [("f", finger((x, y), (e, y - .05), r, r * .88)), ("l", falte((x, y), (e, y - .05), .36, r, .05, .6)), ("n", glatt([(e - .16, y + .05), (e, y + .1), (e + .16, y + .06), (e + .16, y - .15), (e, y - .2), (e - .16, y - .14)]))]
    hinten += [("l", falte((.45, 1.2), (.47, 2.8), .42, .28)), ("l", glatt([(.34, 2.72), (.33, 2.5), (.47, 2.38), (.62, 2.5), (.61, 2.7)], False))]
    return hinten, vorn
