"""Map Mysteries #33: One Lake Holds a Fifth of Earth's Fresh Water (Lake Baikal). Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
ACCENT = '#5CC8FF'
DEEP = '#092C49'
WHITE = '#FFFFFF'


def S(v):
    return max(.001, v)


def water_blob(g, x, y, scale=1.0, col=ACCENT, a=.6):
    pts = [(-220, -140), (-80, -190), (110, -160), (210, -40),
           (180, 110), (40, 170), (-150, 140), (-230, 10)]
    pts = [(x + px * scale, y + py * scale) for px, py in pts]
    g.smooth(pts, close=True)
    g.fill(col, a)


def depth_shaft(g, x, y0, h, w=80, a=1.0):
    g.rrect(x - w / 2, y0, w, h, 10); g.fill(DEEP, a)
    g.rrect(x - w / 2, y0, w, h, 10); g.stroke(ACCENT, 2, a * .6)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # a fifth of fresh water
    water_blob(g, CX, 800, 1.1)
    g.pill(CX, 650, 260, 52, OCEAN, '1/5 OF FRESH WATER', PARCH, 16, a=.9)
    mascots.draw(g, 'atlas', CX + 240, 1120, 120, I.t, 'wow')


def s1(g, u, I):   # meet lake baikal
    p = ease_out(prog(u, .1, 1.0))
    water_blob(g, CX, 800, lerp(.4, 1.1, p))
    g.pill(CX, 650, 240, 50, OCEAN, 'LAKE BAIKAL', PARCH, 18, a=clamp(p * 2))


def s2(g, u, I):   # deepest lake on the planet
    water_blob(g, CX, 780, 1.0, a=.4)
    p = ease_out(prog(u, .1, 1.0))
    depth_shaft(g, CX, 850, lerp(60, 300, p))


def s3(g, u, I):   # over a mile deep
    water_blob(g, CX, 720, .9, a=.3)
    p = ease_out(prog(u, .1, 1.2))
    depth_shaft(g, CX, 780, 340)
    with g.at(CX, 1080, 1):
        g.counter(0, 0, 0, 1.6, p, '{:.1f} MI', 44, PARCH)


def s4(g, u, I):   # 25 million years old
    water_blob(g, CX, 800, 1.1, a=.5)
    p = ease_out(prog(u, .1, 1.2))
    with g.at(CX, 700, 1):
        g.counter(0, 0, 0, 25, p, '{:.0f}M YRS', 46, PARCH)


def s5(g, u, I):   # most lakes fill in first
    p = ease_out(prog(u, .1, 1.0))
    for i in range(4):
        a = clamp(1 - p * 2 - i * .1, 0, .5)
        water_blob(g, CX - 220 + i * 150, 950, .35, a=a)
    g.qmark(CX, 750, 90, PARCH, a=.4)


def s6(g, u, I):   # baikal just keeps growing
    p = ease_out(I.at('instead.', .8))
    water_blob(g, CX, 800, lerp(.9, 1.3, p))


def s7(g, u, I):   # more than 5 great lakes
    water_blob(g, CX - 200, 950, .55, a=.8)
    p = ease_out(prog(u, .1, 1.0))
    for i in range(5):
        a = clamp(p * 6 - i, 0, 1)
        water_blob(g, CX + 40 + i * 70, 1000, .22, a=a * .7)


def s8(g, u, I):   # roughly a fifth of earth's
    water_blob(g, CX, 800, 1.1, a=.6)
    p = ease_out(prog(u, .1, 1.2))
    with g.at(CX, 700, 1):
        g.counter(0, 0, 0, 20, p, '{:.0f}%', 50, PARCH)


def s9(g, u, I):   # found nowhere else on earth
    water_blob(g, CX, 850, 1.1, a=.5)
    p = ease_out(prog(u, .1, 1.0))
    for i in range(6):
        a = clamp(p * 8 - i, 0, 1)
        ang = i * math.tau / 6
        g.circle(CX + math.cos(ang) * 200, 850 + math.sin(ang) * 140, 10)
        g.fill(PARCH, a)


def s10(g, u, I):  # freshwater seals, found only here
    water_blob(g, CX, 850, 1.1, a=.5)
    p = ease_out(out_back(prog(u, .1, 1.0)))
    with g.at(CX, 850, S(p)):
        g.ellipse(0, 0, 70, 40); g.fill(PARCH)
        g.circle(60, -6, 16); g.fill(PARCH)


def s11(g, u, I):  # one lake, a huge slice
    water_blob(g, CX, 850, 1.1)
    p = ease_out(prog(u, .1, 1.0))
    g.pill(CX, 650, 280, 50, OCEAN, 'ONE LAKE, HUGE SHARE', PARCH, 16, a=clamp(p * 2))


def s12(g, u, I):  # cta
    water_blob(g, CX, 950, .9, a=.3)
    mascots.draw(g, 'atlas', CX, 1000, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12])}
