"""Map Mysteries #21: The World's Most Dangerous Border Is Also a Wildlife Paradise (Korean DMZ). Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
ACCENT = '#5CC8FF'
RED = '#D81E3A'
GREEN = '#5A8C5A'
GOLD = '#FFD54A'


def S(v):
    return max(.001, v)


def fence(g, y, a=.9):
    g.ctx.move_to(70, y); g.ctx.line_to(910, y)
    g.stroke(PARCH, 4, a)
    for x in range(100, 900, 60):
        g.ctx.move_to(x - 10, y - 14); g.ctx.line_to(x + 10, y + 14)
        g.ctx.move_to(x + 10, y - 14); g.ctx.line_to(x - 10, y + 14)
        g.stroke(PARCH, 2, a * .8)


def crane(g, x, y, s=1.0, a=1.0):
    with g.at(x, y, S(s), 0, a):
        g.ellipse(0, 0, 24, 40)
        g.fill('#F2E9DD')
        g.ctx.move_to(0, -38); g.ctx.line_to(-6, -70)
        g.stroke('#F2E9DD', 6, 1)
        g.circle(-6, -72, 7); g.fill(RED)


def bear(g, x, y, s=1.0, a=1.0):
    with g.at(x, y, S(s), 0, a):
        g.ellipse(0, 0, 40, 32)
        g.fill('#3A2E24')
        g.circle(-28, -24, 12); g.fill('#3A2E24')
        g.circle(28, -24, 12); g.fill('#3A2E24')


def grass(g, x, y, a=.8):
    for dx in (-14, 0, 14):
        g.ctx.move_to(x + dx, y); g.ctx.line_to(x + dx * .6, y - 30)
        g.stroke(GREEN, 4, a)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # most dangerous place on Earth (hook)
    fence(g, 850)
    grass(g, 260, 1050); grass(g, 720, 1050)
    crane(g, 700, 720, .9, .9)
    mascots.draw(g, 'atlas', 280, 1030, 120, I.t, 'look')


def s1(g, u, I):   # also a wildlife refuge
    fence(g, 850, .4)
    p = ease_out(I.at('refuges.', .8))
    crane(g, CX - 100, 750, S(.9 * p))
    bear(g, CX + 120, 980, S(.8 * p))


def s2(g, u, I):   # Korean DMZ, North and South
    g.rrect(70, 740, 400, 260, 0); g.fill(RED, .35)
    g.rrect(490, 740, 400, 260, 0); g.fill(ACCENT, .35)
    fence(g, 870)
    g.text(260, 1040, 'NORTH', 20, PARCH)
    g.text(720, 1040, 'SOUTH', 20, PARCH)


def s3(g, u, I):   # 2.5 miles wide
    fence(g, 870)
    p = ease_out(prog(u, .2, 1.2))
    g.ctx.move_to(CX - 120, 950); g.ctx.line_to(lerp(CX - 120, CX + 120, p), 950)
    g.stroke(ACCENT, 4, .8)
    g.pill(CX, 1030, 220, 50, OCEAN, '2.5 MILES', PARCH, 20, a=p)


def s4(g, u, I):   # lined with landmines
    fence(g, 850)
    p = ease_out(prog(u, .1, 1.3))
    xs = [220, 340, 460, 580, 700]
    for i, x in enumerate(xs):
        a = clamp(p * 6 - i, 0, 1)
        g.poly([(x - 10, 920), (x, 900), (x + 10, 920)])
        g.fill(RED, .8 * a)


def s5(g, u, I):   # no humans since 1953
    fence(g, 870, .5)
    p = ease_out(I.at('it.', .8))
    with g.at(CX, 1000, S(out_back(p))):
        g.pill(0, 0, 220, 56, OCEAN, '1953', PARCH, 24)


def s6(g, u, I):   # 70 years untouched
    grass(g, 300, 1020); grass(g, 490, 1020); grass(g, 680, 1020)
    p = ease_out(prog(u, .2, 1.4))
    with g.at(CX, 830, 1):
        g.counter(0, 20, 0, 70, p, '{:.0f} YEARS', 34, PARCH)


def s7(g, u, I):   # 6000+ species found inside
    grass(g, 260, 1020); grass(g, 490, 1020); grass(g, 720, 1020)
    p = ease_out(I.at('zone.', 1.0))
    with g.at(CX, 830, 1):
        g.counter(0, 20, 0, 6000, p, '{:.0f}+ SPECIES', 30, PARCH)


def s8(g, u, I):   # 100+ endangered
    for i, x in enumerate([220, 340, 460, 580, 700, 820]):
        col = RED if i < 2 else PARCH
        g.circle(x, 900, 16); g.fill(col, .85)
    g.pill(CX, 1020, 260, 54, OCEAN, '100+ ENDANGERED', PARCH, 18)


def s9(g, u, I):   # red-crowned cranes winter there
    p = ease_out(I.at('thousands.', .9))
    crane(g, CX - 80, 870, S(.4 + .7 * p))
    crane(g, CX + 100, 920, S(.3 + .6 * p))


def s10(g, u, I):  # bear cub on camera
    bear(g, CX, 870, 1.1)
    p = (math.sin(I.t * 4) + 1) / 2
    g.rrect(CX + 110, 790, 50, 36, 6); g.fill('#2A2C34', .9)
    g.circle(CX + 135, 808, 8); g.fill(ACCENT, .5 + .4 * p)


def s11(g, u, I):  # first in 20 years
    bear(g, CX, 900, .9, .8)
    p = ease_out(I.at('years.', 1.0))
    with g.at(CX, 1040, S(out_back(p))):
        g.pill(0, 0, 220, 54, OCEAN, '20 YEARS', PARCH, 22)


def s12(g, u, I):  # accidental time capsule
    g.circle(CX, 870, S(90 + 8 * math.sin(I.t * 2)))
    g.stroke(PARCH, 5, .8)
    grass(g, CX - 40, 940); grass(g, CX + 40, 940)


def s13(g, u, I):  # guarded and wild, at once
    fence(g, 850, .6)
    p = ease_out(I.at('wildest.', .9))
    crane(g, CX - 100, 760, S(.6 + .4 * p))
    bear(g, CX + 120, 980, S(.6 + .4 * p))


def s14(g, u, I):  # cta
    mascots.draw(g, 'atlas', CX, 900, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14])}
