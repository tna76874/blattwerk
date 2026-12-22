"""Turtle-Grafik für das Notizbuch: zeichnet als SVG unter die Zelle (Teilmenge des Moduls turtle)."""
import math

_alle = []
_feld = [400, 300]


def _neu():
    global _std
    for t in _alle:
        t._linien = []
    _std = None


class _Schirm:
    def delay(self, *a): pass
    def tracer(self, *a): pass
    def update(self): pass


class Turtle:
    def __init__(self, *a, **k):
        self._x = self._y = self._r = 0.0
        self._an, self._farbe, self._dicke, self._linien, self.screen = True, 'black', 2, [], _Schirm()
        _alle.append(self)

    def _nach(self, x, y):
        if self._an:
            self._linien.append((self._x, self._y, x, y, self._farbe, self._dicke))
        self._x, self._y = float(x), float(y)

    def forward(self, s): self._nach(self._x + s * math.cos(math.radians(self._r)), self._y + s * math.sin(math.radians(self._r)))
    def backward(self, s): self.forward(-s)
    def left(self, w): self._r = (self._r + w) % 360
    def right(self, w): self._r = (self._r - w) % 360
    def goto(self, x, y=None): self._nach(*(x if y is None else (x, y)))
    def setheading(self, w): self._r = w % 360
    def home(self): self.goto(0, 0); self._r = 0.0
    def penup(self): self._an = False
    def pendown(self): self._an = True
    def pensize(self, d): self._dicke = d
    def pencolor(self, f, *a): self._farbe = str(f)
    def color(self, f, *a): self._farbe = str(f)
    def position(self): return round(self._x, 6), round(self._y, 6)
    def xcor(self): return round(self._x, 6)
    def ycor(self): return round(self._y, 6)
    def heading(self): return self._r
    def distance(self, x, y=None): x, y = x if y is None else (x, y); return math.hypot(self._x - x, self._y - y)
    def dot(self, d=5, *f): self._linien.append((self._x, self._y, self._x, self._y, str(f[0]) if f else self._farbe, d))

    def circle(self, r, winkel=360):
        n = max(4, int(abs(winkel) / 6))
        for _ in range(n):
            self.left(winkel / n / 2); self.forward(math.radians(winkel) * r / n); self.left(winkel / n / 2)

    def speed(self, *a): pass
    def shape(self, *a): pass
    def hideturtle(self): pass
    def showturtle(self): pass
    fd, bk, back, lt, rt, setpos, setposition, seth, up, pu, down, pd, width, pos = forward, backward, backward, left, right, goto, goto, setheading, penup, penup, pendown, pendown, pensize, position


def newturtle(width=400, height=300):
    _feld[:] = [width, height]
    return Turtle()


_std = None


def _t():
    global _std
    if _std is None:
        _std = Turtle()
    return _std


def _mach(n):
    return lambda *a, **k: getattr(_t(), n)(*a, **k)


for _n in 'forward backward left right goto setheading home penup pendown pensize pencolor color position xcor ycor heading distance dot circle speed shape hideturtle showturtle fd bk back lt rt setpos setposition seth up pu down pd width pos'.split():
    globals()[_n] = _mach(_n)


def done(): pass


mainloop = done


def _svg():
    l = [s for t in _alle for s in t._linien]
    if not l:
        return ''
    from html import escape
    b, h = _feld
    x0, x1 = min([-b / 2] + [min(s[0], s[2]) - 5 for s in l]), max([b / 2] + [max(s[0], s[2]) + 5 for s in l])
    y0, y1 = min([-h / 2] + [min(s[1], s[3]) - 5 for s in l]), max([h / 2] + [max(s[1], s[3]) + 5 for s in l])
    return f'<svg viewBox="{x0} {-y1} {x1 - x0} {y1 - y0}" xmlns="http://www.w3.org/2000/svg">' + ''.join(
        f'<line x1="{a:.2f}" y1="{-c:.2f}" x2="{d:.2f}" y2="{-e:.2f}" stroke="{escape(f)}" stroke-width="{float(w)}" stroke-linecap="round"/>' for a, c, d, e, f, w in l) + '</svg>'
