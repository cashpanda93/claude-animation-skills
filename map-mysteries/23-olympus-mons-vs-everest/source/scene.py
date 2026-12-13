"""Map Mysteries #23: The Volcano That Makes Everest Look Small (Olympus Mons). Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
ACCENT = '#5CC8FF'
MARS = '#C1440E'
MARS_D = '#7A2A08'
DUST = '#E8A878'
WHITE = '#FFFFFF'


def S(v):
    return max(.001, v)


def mars_sky(g, a=.25):
    g.rrect(60, 560, 860, 560, 0); g.fill(MARS, a)


def volcano(g, x, y, w, h, col=MARS, a=1.0):
    g.poly([(x - w / 2, y), (x, y - h), (x + w / 2, y)]); g.fill(col, a)
    g.poly([(x, y - h), (x + w * .12, y), (x - w * .08, y)]); g.fill(MARS_D, a * .6)


def everest(g, x, y, s=1.0, col=PARCH, a=1.0):
    with g.at(x, y, S(s), 0, a):
        g.poly([(-28, 0), (0, -58), (28, 0)]); g.fill(col)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # poster: Everest isn't even close
    mars_sky(g, .2)
    volcano(g, CX, 1150, 560, 420)
    everest(g, CX - 260, 1150, 1.0)
    mascots.draw(g, 'atlas', CX + 230, 1100, 140, I.t, 'wow')


def s1(g, u, I):   # meet Olympus Mons
    mars_sky(g, .2)
    p = ease_out(I.at('Mons,', .9))
    volcano(g, CX, 1120, lerp(200, 560, p), lerp(120, 420, p))
    g.pill(CX, 650, 300, 56, OCEAN, 'OLYMPUS MONS', PARCH, 22, a=clamp(p * 2))


def s2(g, u, I):   # 22 kilometers tall
    mars_sky(g, .2)
    volcano(g, CX, 1150, 560, 420)
    p = ease_out(prog(u, .1, 1.3))
    with g.at(CX, 700, 1):
        g.counter(0, 0, 0, 22, p, '{:.0f} KM', 52, PARCH)


def s3(g, u, I):   # 2.5 Everests stacked
    mars_sky(g, .2)
    volcano(g, CX + 160, 1150, 420, 420, a=.6)
    p = ease_out(prog(u, .1, 1.0))
    for i in range(3):
        a = clamp(p * 4 - i, 0, 1)
        sc = 1.0 if i < 2 else .5
        everest(g, CX - 220, 1150 - i * 150, sc, a=a)


def s4(g, u, I):   # base the size of Arizona
    mars_sky(g, .2)
    volcano(g, CX, 1120, 400, 280, a=.5)
    p = ease_out(prog(u, .1, 1.0))
    g.ctx.rectangle(CX - 300 * p, 1000, 600 * p, 180)
    g.stroke(PARCH, 4, .8, dash=[10, 8])
    g.pill(CX, 900, 220, 50, OCEAN, 'ARIZONA', PARCH, 22, a=clamp(p * 2))


def s5(g, u, I):   # why grow so big?
    mars_sky(g, .2)
    volcano(g, CX, 1150, 500, 380, a=.4)
    g.qmark(CX, 800, 120, PARCH, a=.4 + .2 * math.sin(I.t * 3))


def s6(g, u, I):   # Earth's crust keeps shifting
    g.rrect(60, 900, 860, 100, 0); g.fill('#2B6CF6', .3)
    p = ease_out(prog(u, .1, 1.0))
    for i, dx in enumerate([-260, 0, 260]):
        a = clamp(p * 5 - i, 0, 1)
        volcano(g, CX + dx, 950, 120, 90, col='#5A7A3A', a=a * .9)
    g.arrow(CX - 380, 980, CX - 160, 980, PARCH, 6, 20, p)
    g.arrow(CX + 160, 980, CX + 380, 980, PARCH, 6, 20, p)


def s7(g, u, I):   # Mars' crust stays still
    mars_sky(g, .25)
    volcano(g, CX, 1150, 500, 360)
    p = (math.sin(I.t * 3) + 1) / 2
    g.glow(CX, 790, 60 + 20 * p, PARCH, .25)


def s8(g, u, I):   # layer by layer, it grew
    mars_sky(g, .2)
    p = ease_out(prog(u, .1, 1.0))
    layers = 6
    for i in range(layers):
        a = clamp(p * (layers + 1) - i, 0, 1)
        w = 540 - i * 60
        h = 60
        y = 1180 - i * 55
        g.rrect(CX - w / 2, y - h, w, h, 10); g.fill(MARS if i % 2 == 0 else MARS_D, a * .9)


def s9(g, u, I):   # no sea level on Mars
    mars_sky(g, .2)
    volcano(g, CX, 1120, 500, 380)
    p = ease_out(I.at('instead.', .8))
    g.ctx.move_to(100, 1120); g.ctx.line_to(880, 1120)
    g.stroke(PARCH, 3, .5 * clamp(p * 2), dash=[12, 10])
    g.pill(CX, 650, 260, 50, OCEAN, 'NO SEA LEVEL', PARCH, 20, a=clamp(p * 2))


def s10(g, u, I):  # nothing on Earth compares
    mars_sky(g, .2)
    volcano(g, CX, 1150, 540, 400)
    p = ease_out(prog(u, .1, 1.1))
    with g.at(CX, 720, lerp(.8, 1, out_back(p))):
        g.counter(0, 0, 0, 1, p, '#1', 54, PARCH)


def s11(g, u, I):  # a top Mars mission target
    mars_sky(g, .2)
    volcano(g, CX, 1150, 500, 380, a=.7)
    p = ease_out(I.at('missions.', .8))
    with g.at(CX, 820, S(out_back(p))):
        g.rrect(-10, -60, 6, 90, 2); g.fill(PARCH)
        g.poly([(-4, -60), (40, -44), (-4, -28)]); g.fill('#D81E3A')


def s12(g, u, I):  # cta: would you climb it?
    mars_sky(g, .18)
    mascots.draw(g, 'atlas', CX, 1000, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12])}
