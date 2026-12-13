"""Map Mysteries #25: What Happens If You Drop Everest Into the Ocean's Deepest Point. Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
DEEP = '#061827'
ACCENT = '#5CC8FF'
SNOW = '#FFFFFF'
ROCK = '#6B5842'
GOLD = '#FFD54A'


def S(v):
    return max(.001, v)


def mountain(g, x, y, w, h, col=ROCK, snow=SNOW, a=1.0):
    g.poly([(x - w / 2, y), (x, y - h), (x + w / 2, y)]); g.fill(col, a)
    g.poly([(x - w * .12, y - h * .8), (x, y - h), (x + w * .12, y - h * .8), (x, y - h * .62)])
    g.fill(snow, a)


def trench(g, x, y, w, h, a=1.0):
    g.poly([(x - w / 2, y), (x - w * .08, y + h), (x + w * .08, y + h), (x + w / 2, y)])
    g.fill(DEEP, a)


def ocean_bg(g, a=.18):
    g.rrect(60, 560, 860, 620, 0); g.fill(ACCENT, a)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # poster: Everest is Earth's tallest
    ocean_bg(g, .12)
    p = ease_out(prog(u, .1, .6))
    mountain(g, CX - 220, 1000, 300, lerp(180, 320, p))
    p2 = ease_out(prog(u, .5, .5))
    trench(g, CX + 220, 760, 220, 260, a=clamp(p2 * 2) * .8 + .2)
    mascots.draw(g, 'atlas', CX, 1180, 150, I.t, 'wow')


def s1(g, u, I):   # meet Challenger Deep
    p = ease_out(I.at('meters', .9))
    mountain(g, CX - 220, 1000, 300, lerp(100, 320, p))
    g.pill(CX - 220, 650, 220, 50, OCEAN, '8,849 M', PARCH, 20, a=clamp(p * 2))


def s2(g, u, I):   # Challenger Deep, the deepest point
    p = ease_out(prog(u, .1, 1.0))
    trench(g, CX, 760, lerp(100, 480, p), lerp(80, 380, p), a=.85)
    g.pill(CX, 650, 320, 56, OCEAN, 'CHALLENGER DEEP', PARCH, 20, a=clamp(p * 2))


def s3(g, u, I):   # 10,935 meters down
    trench(g, CX, 740, 480, 400, a=.85)
    p = ease_out(prog(u, .1, 1.3))
    with g.at(CX, 650, 1):
        g.counter(0, 0, 0, 10935, p, '{:.0f} M', 44, PARCH)


def s4(g, u, I):   # drop Everest into it
    trench(g, CX, 700, 460, 420, a=.85)
    p = ease_out(I.at('it?', .9))
    mountain(g, CX, lerp(650, 980, p), 260, 260, a=1.0)


def s5(g, u, I):   # still 2 KM underwater
    trench(g, CX, 640, 460, 480, a=.85)
    mountain(g, CX, 1000, 240, 240)
    p = ease_out(I.at('underwater.', .8))
    g.ctx.move_to(CX + 180, 780); g.ctx.line_to(CX + 180, lerp(780, 650, p))
    g.stroke(PARCH, 3, .6, dash=[8, 6])
    g.pill(CX + 230, 700, 180, 50, OCEAN, '2 KM', PARCH, 22, a=clamp(p * 2))


def s6(g, u, I):   # a mile of ocean above
    trench(g, CX, 640, 460, 480, a=.85)
    mountain(g, CX, 1000, 240, 240, a=.6)
    p = ease_out(prog(u, .1, 1.0))
    g.rrect(200, 650, 580, int(150 * p), 0); g.fill(ACCENT, .3)
    g.pill(CX, 620, 220, 50, OCEAN, 'A MILE', PARCH, 22, a=clamp(p * 2))


def s7(g, u, I):   # deeper than Everest is tall
    p = ease_out(prog(u, .1, 1.0))
    mountain(g, CX - 180, 1100, 220, lerp(100, 280, p))
    trench(g, CX + 180, 760, 220, lerp(100, 380, p))


def s8(g, u, I):   # thousands have climbed it
    mountain(g, CX, 1050, 320, 300)
    p = ease_out(prog(u, .1, 1.1))
    with g.at(CX, 700, lerp(.8, 1, out_back(p))):
        g.counter(0, 0, 0, 7000, p, '{:.0f}+', 46, PARCH)


def s9(g, u, I):   # few have ever reached bottom
    trench(g, CX, 640, 460, 480, a=.9)
    p = ease_out(I.at('trench.', .8))
    for i, dx in enumerate([-40, 0, 40]):
        a = clamp(p * 4 - i, 0, 1)
        g.circle(CX + dx, 1070, 8); g.fill(GOLD, a)


def s10(g, u, I):  # first measured in 1875
    ocean_bg(g, .2)
    p = ease_out(I.at('weight.', .8))
    g.ctx.move_to(CX, 650); g.ctx.line_to(CX, lerp(650, 1050, p))
    g.stroke(PARCH, 3, .7)
    g.rrect(CX - 18, lerp(650, 1050, p), 36, 36, 6); g.fill(ROCK)
    g.pill(CX, 600, 180, 50, OCEAN, '1875', PARCH, 22)


def s11(g, u, I):  # sonar maps it now
    ocean_bg(g, .2)
    p = ease_out(prog(u, .1, 1.0))
    for i in range(4):
        a = clamp(p * 5 - i, 0, 1)
        r = 40 + i * 70
        g.circle(CX, 900, r); g.stroke(ACCENT, 3, .5 * a)


def s12(g, u, I):  # cta
    mascots.draw(g, 'atlas', CX, 900, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12])}
