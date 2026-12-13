"""Map Mysteries #37: Map Quiz: How Salty Is the Dead Sea? Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
ACCENT = '#5CC8FF'
SALT = '#2E8B8B'
WHITE = '#FFFFFF'


def S(v):
    return max(.001, v)


def water_blob(g, x, y, scale=1.0, col=SALT, a=.6):
    pts = [(-220, -140), (-80, -190), (110, -160), (210, -40),
           (180, 110), (40, 170), (-150, 140), (-230, 10)]
    pts = [(x + px * scale, y + py * scale) for px, py in pts]
    g.smooth(pts, close=True)
    g.fill(col, a)


def floater(g, x, y, s=1.0, a=1.0):
    with g.at(x, y, S(s), 0, a):
        g.ellipse(0, 0, 60, 26); g.fill(PARCH)
        g.circle(46, -4, 16); g.fill(PARCH)


def salt_crystal(g, x, y, s=1.0, a=1.0):
    with g.at(x, y, S(s), 0, a):
        g.poly([(0, -14), (12, 0), (0, 14), (-12, 0)]); g.fill(WHITE)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # how salty?
    water_blob(g, CX, 850, 1.1)
    g.qmark(CX, 700, 90, PARCH, a=.5)
    mascots.draw(g, 'atlas', CX, 1180, 150, I.t, 'think')


def s1(g, u, I):   # quick quiz: how salty?
    water_blob(g, CX, 850, 1.1)
    p = (math.sin(I.t * 3) + 1) / 2
    g.qmark(CX, 700, 70 + 10 * p, ACCENT, a=.5)


def s2(g, u, I):   # ocean salt: about 3.5%
    water_blob(g, CX, 850, 1.0, col=ACCENT, a=.5)
    p = ease_out(prog(u, .1, 1.2))
    with g.at(CX, 700, 1):
        g.counter(0, 0, 0, 3.5, p, '{:.1f}%', 48, PARCH)


def s3(g, u, I):   # 10 times saltier
    water_blob(g, CX, 850, 1.1)
    p = ease_out(I.at('that.', .8))
    with g.at(CX, 700, 1):
        g.counter(0, 0, 0, 10, p, '{:.0f}X', 52, PARCH)


def s4(g, u, I):   # a third is pure salt
    water_blob(g, CX, 850, 1.1, a=.4)
    p = ease_out(prog(u, .1, 1.0))
    for i in range(3):
        a = clamp(p * 4 - i, 0, 1)
        salt_crystal(g, CX - 100 + i * 100, 850, 1.3, a)


def s5(g, u, I):   # incredibly dense water
    water_blob(g, CX, 850, 1.1)
    p = (math.sin(I.t * 3) + 1) / 2
    g.glow(CX, 850, 160 + 20 * p, SALT, .3)


def s6(g, u, I):   # can't sink, even trying
    water_blob(g, CX, 900, 1.1)
    p = ease_out(I.at('try.', .8))
    floater(g, CX, lerp(950, 860, p), 1.1)


def s7(g, u, I):   # lowest point on dry land
    water_blob(g, CX, 1000, 1.0, a=.5)
    p = ease_out(prog(u, .1, 1.0))
    g.ctx.move_to(60, 860); g.ctx.line_to(920, 860)
    g.stroke(PARCH, 2, .4 * clamp(p * 2), dash=[10, 8])
    g.arrow(CX, 880, CX, 1050, PARCH, 4, 16, p)


def s8(g, u, I):   # 400+ meters below sea level
    water_blob(g, CX, 1000, 1.0, a=.4)
    p = ease_out(prog(u, .1, 1.2))
    with g.at(CX, 760, 1):
        g.counter(0, 0, 0, 430, p, '-{:.0f} M', 42, PARCH)


def s9(g, u, I):   # nothing can survive in it
    water_blob(g, CX, 850, 1.1, a=.6)
    p = ease_out(prog(u, .1, 1.0))
    g.cross(CX, 850, 1.2 * clamp(p * 2), '#D81E3A')


def s10(g, u, I):  # how it got its name
    water_blob(g, CX, 850, 1.1)
    p = ease_out(prog(u, .1, 1.0))
    g.pill(CX, 650, 240, 50, OCEAN, 'DEAD SEA', PARCH, 20, a=clamp(p * 2))


def s11(g, u, I):  # impossible to sink in
    water_blob(g, CX, 900, 1.1)
    p = ease_out(prog(u, .1, 1.0))
    floater(g, CX, 870, lerp(.7, 1.2, p))


def s12(g, u, I):  # cta
    water_blob(g, CX, 950, .9, a=.3)
    mascots.draw(g, 'atlas', CX, 1000, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12])}
