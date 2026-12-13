"""Map Mysteries #50: Map Quiz: Can You Guess the World's Highest Capital? (La Paz). Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
ACCENT = '#5CC8FF'
ROCK = '#8A7A63'
ROCK_D = '#5C4E3C'
WHITE = '#FFFFFF'


def S(v):
    return max(.001, v)


def mountain(g, x, y, w=420, h=320, a=1.0, col=ROCK):
    g.poly([(x - w / 2, y), (x - 40, y - h), (x + 30, y - h * .7), (x + w / 2, y)])
    g.fill(col, a)
    g.poly([(x - 40, y - h), (x - 10, y - h + 50), (x + 20, y - h + 20)])
    g.fill(WHITE, a * .9)


def city_dots(g, x, y, n, a=1.0, col=PARCH):
    for i in range(n):
        g.rrect(x - 90 + i * 30, y - 14 - (i % 3) * 8, 18, 22, 3); g.fill(col, a)


def elevation_bar(g, x, y0, h, a=1.0, col=ACCENT, label=None):
    g.rrect(x - 16, y0 - h, 32, h, 8); g.fill(col, a)


def pin(g, x, y, s=1.0, a=1.0, col=PARCH):
    with g.at(x, y, S(s), 0, a):
        g.poly([(-24, 0), (0, -46), (24, 0)])
        g.circle(0, -34, 16)
        g.fill(col)


def asterisk(g, x, y, s=1.0, a=1.0, col=PARCH):
    with g.at(x, y, S(s), 0, a):
        for i in range(5):
            ang = i * math.tau / 5
            g.ctx.move_to(0, 0)
            g.ctx.line_to(math.cos(ang) * 46, math.sin(ang) * 46)
        g.stroke(col, 10, a)


def dizzy_head(g, x, y, s=1.0, a=1.0):
    with g.at(x, y, S(s), 0, a):
        g.circle(0, 0, 50); g.fill(PARCH)
        for i in range(3):
            g.star(-10 + i * 26, -60 - (i % 2) * 10, 8, ACCENT)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # highest capital quiz
    mountain(g, CX, 1120)
    city_dots(g, CX, 1110, 4)
    g.qmark(CX + 170, 740, 80, PARCH, a=.4 + .25 * math.sin(I.t * 3))
    mascots.draw(g, 'atlas', CX - 220, 1020, 100, I.t, 'wow')


def s1(g, u, I):   # La Paz or Thimphu
    p = ease_out(prog(u, .1, 1.0))
    pin(g, CX - 130, 920, 1.1, a=clamp(p * 2))
    pin(g, CX + 130, 920, 1.1, a=clamp(p * 2))
    g.pill(CX - 130, 820, 170, 40, OCEAN, 'LA PAZ', PARCH, 14, a=clamp(p * 2))
    g.pill(CX + 130, 820, 170, 40, OCEAN, 'THIMPHU', PARCH, 14, a=clamp(p * 2))


def s2(g, u, I):   # La Paz wins, easily
    mountain(g, CX, 1120)
    p = ease_out(prog(u, .1, 1.0))
    g.pill(CX, 700, 200, 50, OCEAN, 'LA PAZ', PARCH, 18, a=clamp(p * 2))


def s3(g, u, I):   # 3,600 meters up
    mountain(g, CX, 1150, a=.5)
    p = ease_out(prog(u, .1, 1.2))
    elevation_bar(g, CX - 150, 1150, lerp(40, 280, p))
    with g.at(CX + 80, 760, 1):
        g.counter(0, 0, 0, 3600, p, '{:.0f} M', 36, PARCH)


def s4(g, u, I):   # 40% of Everest's height
    p = ease_out(prog(u, .1, 1.2))
    elevation_bar(g, CX - 100, 1150, 280, a=.5)
    elevation_bar(g, CX + 20, 1150, lerp(100, 700, p) * .4 / .4, a=0)
    with g.at(CX, 760, 1):
        g.counter(0, 0, 0, 40, p, '{:.0f}%', 50, PARCH)


def s5(g, u, I):   # Thimphu is much lower
    p = ease_out(prog(u, .1, 1.0))
    elevation_bar(g, CX - 100, 1150, 280, a=.5)
    elevation_bar(g, CX + 100, 1150, lerp(20, 180, p), col=PARCH)


def s6(g, u, I):   # not the official capital?
    mountain(g, CX, 1120, a=.6)
    g.qmark(CX, 760, 90, PARCH, a=.4 + .25 * math.sin(I.t * 3))


def s7(g, u, I):   # Sucre is the real one
    p = ease_out(prog(u, .1, 1.0))
    pin(g, CX, 920, 1.2, a=clamp(p * 2))
    g.pill(CX, 780, 200, 50, OCEAN, 'SUCRE', PARCH, 18, a=clamp(p * 2))


def s8(g, u, I):   # La Paz just runs things
    mountain(g, CX, 1120, a=.7)
    city_dots(g, CX, 1110, 4)
    p = ease_out(out_back(prog(u, .1, 1.0)))
    with g.at(CX + 150, 840, S(p)):
        g.check(0, 0, 40, PARCH)


def s9(g, u, I):   # an asterisk on the title
    asterisk(g, CX, 900, 1.3)


def s10(g, u, I):  # altitude sickness is real
    dizzy_head(g, CX, 900, 1.2)


def s11(g, u, I):  # highest, technically unofficial
    mountain(g, CX, 1120, a=.8)
    p = ease_out(prog(u, .1, 1.0))
    g.pill(CX, 700, 300, 46, OCEAN, 'HIGHEST, UNOFFICIAL', PARCH, 15, a=clamp(p * 2))
    asterisk(g, CX + 180, 640, .5, a=clamp(p * 2))


def s12(g, u, I):  # cta
    mountain(g, CX, 1180, a=.3, h=200)
    mascots.draw(g, 'atlas', CX, 1000, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12])}
