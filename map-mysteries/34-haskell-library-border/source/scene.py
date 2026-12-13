"""Map Mysteries #34: The Library With a Border Line on the Floor (Haskell Free Library). Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
ACCENT = '#5CC8FF'
CA_RED = '#D81E3A'
US_BLUE = '#2B6CF6'
WHITE = '#FFFFFF'


def S(v):
    return max(.001, v)


def building(g, x, y, w, h, a=1.0):
    g.rrect(x - w / 2, y - h, w, h, 12); g.fill(PARCH, a)
    g.poly([(x - w / 2 - 20, y - h), (x, y - h - 70), (x + w / 2 + 20, y - h)])
    g.fill('#C9B388', a)


def half_tint(g, x, y, w, h, left_col, right_col, a=.4):
    g.rrect(x - w / 2, y - h, w / 2, h, 0); g.fill(left_col, a)
    g.rrect(x, y - h, w / 2, h, 0); g.fill(right_col, a)


def border_line(g, x, y0, y1, p=1.0, col=WHITE):
    g.ctx.move_to(x, y0); g.ctx.line_to(x, lerp(y0, y1, p))
    g.stroke(col, 5, .9, dash=[14, 10])


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # two countries, one library
    building(g, CX, 1160, 520, 340)
    half_tint(g, CX, 1160, 500, 320, CA_RED, US_BLUE, .25)
    border_line(g, CX, 820, 1160)
    mascots.draw(g, 'atlas', CX, 680, 140, I.t, 'wow')


def s1(g, u, I):   # on the US-Canada border
    building(g, CX, 1160, 520, 340, a=.9)
    p = ease_out(prog(u, .1, 1.0))
    border_line(g, CX, 820, 1160, p)


def s2(g, u, I):   # a line on the floor
    building(g, CX, 1160, 520, 100, a=.9)
    p = ease_out(prog(u, .1, 1.0))
    g.ctx.move_to(CX - 240 * p, 1100); g.ctx.line_to(CX + 240 * p, 1100)
    g.stroke('#111111', 8, .8)


def s3(g, u, I):   # step over, switch countries
    building(g, CX, 1160, 520, 340, a=.5)
    border_line(g, CX, 820, 1160)
    p = ease_out(I.at('countries.', .8))
    with g.at(lerp(CX - 120, CX + 120, p), 1050, 1):
        g.circle(0, 0, 22); g.fill(PARCH)


def s4(g, u, I):   # books and stage in Canada
    building(g, CX, 1160, 520, 340, a=.4)
    half_tint(g, CX, 1160, 500, 320, CA_RED, US_BLUE, .15)
    border_line(g, CX, 820, 1160)
    p = ease_out(prog(u, .1, 1.0))
    g.pill(CX - 140, 950, 200, 46, OCEAN, 'BOOKS + STAGE', PARCH, 14, a=clamp(p * 2))


def s5(g, u, I):   # entrance sits in the US
    building(g, CX, 1160, 520, 340, a=.4)
    half_tint(g, CX, 1160, 500, 320, CA_RED, US_BLUE, .15)
    border_line(g, CX, 820, 1160)
    p = ease_out(prog(u, .1, 1.0))
    g.pill(CX + 140, 950, 200, 46, OCEAN, 'ENTRANCE', PARCH, 16, a=clamp(p * 2))


def s6(g, u, I):   # 1901, built for both towns
    building(g, CX, 1160, 520, 340, a=.8)
    p = ease_out(prog(u, .1, 1.2))
    with g.at(CX, 700, 1):
        g.counter(0, 1800, 0, 1901, p, '{:.0f}', 50, PARCH)


def s7(g, u, I):   # opera house split too
    building(g, CX, 1160, 520, 340, a=.5)
    p = ease_out(prog(u, .1, 1.0))
    for i in range(6):
        a = clamp(p * 7 - i, 0, 1)
        x = CX - 220 + i * 90
        g.rrect(x - 30, 1050, 60, 40, 6); g.fill(CA_RED if i < 3 else US_BLUE, a * .7)
    border_line(g, CX, 1000, 1100)


def s8(g, u, I):   # 400 seats, two nations
    building(g, CX, 1160, 520, 340, a=.5)
    p = ease_out(prog(u, .1, 1.2))
    with g.at(CX, 700, 1):
        g.counter(0, 0, 0, 400, p, '{:.0f} SEATS', 42, PARCH)


def s9(g, u, I):   # just don't make a scene
    building(g, CX, 1160, 520, 340, a=.5)
    border_line(g, CX, 820, 1160)
    g.qmark(CX, 720, 90, PARCH, a=.4 + .2 * math.sin(I.t * 3))


def s10(g, u, I):  # victorian building, ignoring a border
    building(g, CX, 1160, 520, 340)
    border_line(g, CX, 820, 1160, .6)


def s11(g, u, I):  # one line, two countries
    building(g, CX, 1160, 520, 340, a=.9)
    p = ease_out(prog(u, .1, 1.0))
    border_line(g, CX, 820, 1160, p)
    g.pill(CX, 700, 260, 50, OCEAN, 'ONE LINE, TWO NATIONS', PARCH, 14, a=clamp(p * 2))


def s12(g, u, I):  # cta
    building(g, CX, 1180, 400, 220, a=.3)
    mascots.draw(g, 'atlas', CX, 1000, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12])}
