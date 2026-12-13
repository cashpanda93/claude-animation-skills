"""Map Mysteries #43: Map Quiz: Which City Sits on Two Continents? (Istanbul). Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
ACCENT = '#5CC8FF'
EUR = '#5C8AC8'
ASIA = '#C98B52'
WHITE = '#FFFFFF'


def S(v):
    return max(.001, v)


def land_side(g, x, y, s=1.0, a=1.0, col=EUR, flip=1):
    with g.at(x, y, S(s), 0, a, sx=flip):
        g.poly([(-20, -140), (140, -110), (170, 20), (110, 130),
                (-30, 120), (-60, -40)])
        g.fill(col)


def strait(g, x, y, w, h, a=1.0, col=ACCENT):
    g.rrect(x - w / 2, y - h / 2, w, h, h / 2); g.fill(col, a)


def building(g, x, y, w, h, col, a=1.0):
    g.rrect(x - w / 2, y - h, w, h, 4); g.fill(col, a)


def bridge(g, x0, x1, y, p=1.0, col=PARCH):
    with g.clip_rect(x0, y - 10, S((x1 - x0) * p), 24):
        g.rrect(x0, y - 6, x1 - x0, 12, 6); g.fill(col)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # two continents quiz
    land_side(g, CX - 130, 850, 1.0, a=.8, col=EUR, flip=1)
    land_side(g, CX + 130, 850, 1.0, a=.8, col=ASIA, flip=-1)
    strait(g, CX, 850, 90, 320, a=.9)
    g.qmark(CX, 680, 90, PARCH, a=.5 + .25 * math.sin(I.t * 3))
    mascots.draw(g, 'atlas', CX + 220, 1050, 110, I.t, 'wow')


def s1(g, u, I):   # which city, two continents
    land_side(g, CX - 130, 900, 1.0, a=.7, col=EUR)
    land_side(g, CX + 130, 900, 1.0, a=.7, col=ASIA, flip=-1)
    strait(g, CX, 900, 70, 300, a=.9)
    p = ease_out(prog(u, .1, 1.0))
    for i in range(3):
        bh = [70, 110, 85][i]
        building(g, CX - 150 + i * 40, 1020, 26, bh * clamp(p * 3 - i), PARCH)


def s2(g, u, I):   # straddles Europe and Asia
    p = ease_out(prog(u, .1, 1.0))
    land_side(g, CX - 130, 900, lerp(.6, 1.0, p), a=.85, col=EUR)
    land_side(g, CX + 130, 900, lerp(.6, 1.0, p), a=.85, col=ASIA, flip=-1)
    strait(g, CX, 900, 70, 300, a=.9)


def s3(g, u, I):   # Istanbul splits the difference
    land_side(g, CX - 130, 900, 1.0, a=.7, col=EUR)
    land_side(g, CX + 130, 900, 1.0, a=.7, col=ASIA, flip=-1)
    strait(g, CX, 900, 70, 300, a=.9)
    p = ease_out(prog(u, .1, 1.0))
    g.pill(CX, 680, 220, 50, OCEAN, 'ISTANBUL', PARCH, 18, a=clamp(p * 2))


def s4(g, u, I):   # 31 km of water
    land_side(g, CX - 130, 900, 1.0, a=.3, col=EUR)
    land_side(g, CX + 130, 900, 1.0, a=.3, col=ASIA, flip=-1)
    strait(g, CX, 900, 70, 300, a=.95)
    p = ease_out(prog(u, .1, 1.2))
    with g.at(CX, 680, 1):
        g.counter(0, 0, 0, 31, p, '{:.0f} KM', 44, PARCH)


def s5(g, u, I):   # Europe on one side
    p = ease_out(prog(u, .1, 1.0))
    land_side(g, CX - 130, 900, 1.0, a=lerp(.4, 1.0, p), col=EUR)
    land_side(g, CX + 130, 900, 1.0, a=.3, col=ASIA, flip=-1)
    strait(g, CX, 900, 70, 300, a=.8)
    g.pill(CX - 130, 700, 180, 44, OCEAN, 'EUROPE', PARCH, 16, a=clamp(p * 2))


def s6(g, u, I):   # bridges link the sides
    land_side(g, CX - 130, 900, 1.0, a=.7, col=EUR)
    land_side(g, CX + 130, 900, 1.0, a=.7, col=ASIA, flip=-1)
    strait(g, CX, 900, 70, 300, a=.9)
    p = ease_out(prog(u, .1, 1.0))
    bridge(g, CX - 150, CX + 150, 860, p)


def s7(g, u, I):   # commuting across continents
    land_side(g, CX - 130, 900, 1.0, a=.6, col=EUR)
    land_side(g, CX + 130, 900, 1.0, a=.6, col=ASIA, flip=-1)
    strait(g, CX, 900, 70, 300, a=.8)
    bridge(g, CX - 150, CX + 150, 860, 1.0)
    p = ease_out(prog(u, .1, 1.0))
    for i in range(3):
        dx = lerp(-150, 150, clamp(p * 2 - i * .3))
        g.circle(CX + dx, 850, 10); g.fill(PARCH, clamp(p * 4 - i))


def s8(g, u, I):   # 2000 years of history
    land_side(g, CX - 100, 900, 1.1, a=.8, col=EUR)
    p = ease_out(prog(u, .1, 1.3))
    with g.at(CX, 700, 1):
        g.counter(0, 0, 0, 2000, p, '{:.0f} YRS', 38, PARCH)


def s9(g, u, I):   # business stays in Europe
    p = ease_out(prog(u, .1, 1.0))
    land_side(g, CX - 100, 900, 1.1, a=.85, col=EUR)
    for i in range(4):
        bh = [60, 100, 80, 120][i]
        building(g, CX - 220 + i * 60, 1000, 24, bh * clamp(p * 5 - i), PARCH)


def s10(g, u, I):  # no other city like it
    with g.at(CX, 850, 1):
        g.circle(0, 0, 160); g.fill(OCEAN, .7)
    p = ease_out(out_back(prog(u, .1, 1.0)))
    with g.at(CX + 40, 820, S(p)):
        g.star(0, 0, 26, PARCH)


def s11(g, u, I):  # one city, two continents
    land_side(g, CX - 130, 900, 1.0, a=.85, col=EUR)
    land_side(g, CX + 130, 900, 1.0, a=.85, col=ASIA, flip=-1)
    strait(g, CX, 900, 70, 300, a=.9)
    bridge(g, CX - 150, CX + 150, 860, 1.0)
    p = ease_out(prog(u, .1, 1.0))
    g.pill(CX, 670, 320, 48, OCEAN, 'ONE CITY, TWO CONTINENTS', PARCH, 14, a=clamp(p * 2))


def s12(g, u, I):  # cta
    land_side(g, CX - 100, 980, .6, a=.3, col=EUR)
    land_side(g, CX + 100, 980, .6, a=.3, col=ASIA, flip=-1)
    mascots.draw(g, 'atlas', CX, 1000, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12])}
