"""Map Mysteries #45: The Tiny Island So Remote It Has No Airport (Tristan da Cunha). Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
ACCENT = '#5CC8FF'
ROCK = '#6B5848'
WHITE = '#FFFFFF'


def S(v):
    return max(.001, v)


def volcano(g, x, y, s=1.0, a=1.0, h=1.0, col=ROCK):
    with g.at(x, y, S(s), 0, a):
        g.poly([(-90, 40), (-20, -120 * h), (0, -150 * h), (20, -120 * h), (90, 40)])
        g.fill(col)
        g.ellipse(0, 46, 100, 20); g.fill(col)


def boat(g, x, y, s=1.0, a=1.0, col=PARCH):
    with g.at(x, y, S(s), 0, a):
        g.poly([(-40, 10), (40, 10), (28, 28), (-28, 28)])
        g.fill(col)
        g.poly([(0, 10), (0, -46), (32, 6)])
        g.fill(col)


def house(g, x, y, s=1.0, a=1.0, col=PARCH):
    with g.at(x, y, S(s), 0, a):
        g.rrect(-18, -10, 36, 26, 4); g.fill(col)
        g.poly([(-22, -10), (0, -32), (22, -10)])
        g.fill(col)


def plane(g, x, y, s=1.0, a=1.0, col=PARCH):
    with g.at(x, y, S(s), 0, a):
        g.poly([(-50, 0), (30, -10), (50, 0), (30, 10)])
        g.fill(col)
        g.poly([(-10, 0), (-30, -24), (-10, -6)])
        g.fill(col)
        g.poly([(-10, 0), (-30, 24), (-10, 6)])
        g.fill(col)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # most remote island on Earth
    volcano(g, CX, 950, .75, a=.9)
    g.qmark(CX + 150, 760, 80, PARCH, a=.4 + .25 * math.sin(I.t * 3))
    mascots.draw(g, 'atlas', CX - 220, 1020, 110, I.t, 'wow')


def s1(g, u, I):   # Tristan da Cunha, alone
    p = ease_out(prog(u, .1, 1.0))
    volcano(g, CX, 950, lerp(.4, .8, p), a=.95)
    g.pill(CX, 700, 280, 48, OCEAN, 'TRISTAN DA CUNHA', PARCH, 15, a=clamp(p * 2))


def s2(g, u, I):   # 1,500 miles to neighbors
    volcano(g, CX - 150, 950, .5, a=.85)
    p = ease_out(prog(u, .1, 1.0))
    with g.clip_rect(CX - 60, 944, S(260 * p), 4):
        g.rrect(CX - 60, 944, 260, 4, 2); g.fill(PARCH, .8)
    g.circle(CX + 200, 950, 10); g.fill(PARCH, clamp(p * 3))
    with g.at(CX, 760, 1):
        g.counter(0, 0, 0, 1500, p, '{:.0f} MI', 40, PARCH)


def s3(g, u, I):   # no airport at all
    plane(g, CX, 850, 1.1, a=.9)
    p = ease_out(prog(u, .1, 1.0))
    a1 = clamp(p * 3)
    if a1 > .02:
        g.cross(CX + 90, 790, .9 * a1, '#D81E3A')


def s4(g, u, I):   # only by boat, for days
    volcano(g, CX + 120, 980, .55, a=.8)
    p = ease_out(prog(u, .1, 1.0))
    boat(g, lerp(CX - 220, CX - 20, p), 1000, .9)


def s5(g, u, I):   # a few times a year
    volcano(g, CX, 980, .55, a=.6)
    p = ease_out(prog(u, .1, 1.0))
    for i in range(3):
        a = clamp(p * 4 - i, 0, 1)
        boat(g, CX - 160 + i * 160, 820, .4, a=a)


def s6(g, u, I):   # 250 people total
    volcano(g, CX, 980, .6, a=.5)
    p = ease_out(prog(u, .1, 1.3))
    with g.at(CX, 760, 1):
        g.counter(0, 0, 0, 250, p, '{:.0f} PEOPLE', 34, PARCH)


def s7(g, u, I):   # one tiny town
    volcano(g, CX, 1000, .7, a=.4)
    p = ease_out(prog(u, .1, 1.0))
    for i, dx in enumerate([-70, -20, 30, 80]):
        a = clamp(p * 5 - i, 0, 1)
        house(g, CX + dx, 900, .8, a=a)


def s8(g, u, I):   # Edinburgh of the Seven Seas
    for i, dx in enumerate([-70, -20, 30, 80]):
        house(g, CX + dx, 900, .8, a=.7)
    p = ease_out(prog(u, .1, 1.0))
    g.pill(CX, 720, 320, 50, OCEAN, 'EDINBURGH OF THE 7 SEAS', PARCH, 13, a=clamp(p * 2))


def s9(g, u, I):   # born from one volcano
    p = ease_out(prog(u, .1, 1.0))
    volcano(g, CX, 950, .85, a=.95, h=lerp(.3, 1.0, p))
    g.circle(CX, 950 - 150 * lerp(.3, 1.0, p), 10); g.fill('#D8632C', clamp(p * 2))


def s10(g, u, I):  # few family surnames shared
    p = ease_out(prog(u, .1, 1.0))
    for i in range(6):
        a = clamp(p * 7 - i, 0, 1)
        col = PARCH if i % 2 == 0 else ACCENT
        g.circle(CX - 150 + (i % 3) * 150, 850 + (i // 3) * 110, 26)
        g.fill(col, a * .85)


def s11(g, u, I):  # zero ways to fly in
    plane(g, CX, 850, 1.3, a=.9)
    p = ease_out(prog(u, .1, 1.0))
    a1 = clamp(p * 3)
    if a1 > .02:
        g.cross(CX + 110, 780, 1.1 * a1, '#D81E3A')
    volcano(g, CX, 1070, .5, a=.6)


def s12(g, u, I):  # cta
    volcano(g, CX, 1050, .4, a=.3)
    mascots.draw(g, 'atlas', CX, 1000, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12])}
