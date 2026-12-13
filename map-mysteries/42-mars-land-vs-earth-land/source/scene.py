"""Map Mysteries #42: Mars Has Almost as Much Land as Earth. Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
ACCENT = '#5CC8FF'
MARS = '#C1552C'
MARS_DARK = '#8E3C1E'
LAND = '#6FA85A'
WHITE = '#FFFFFF'


def S(v):
    return max(.001, v)


def mars_planet(g, x, y, r, a=1.0, craters=True):
    g.circle(x, y, r); g.fill(MARS, a)
    if craters:
        for dx, dy, cr in [(-.3, -.2, .16), (.25, .1, .12), (-.1, .35, .1)]:
            g.circle(x + dx * r, y + dy * r, cr * r); g.fill(MARS_DARK, a * .8)


def earth_planet(g, x, y, r, a=1.0, land_p=1.0):
    g.circle(x, y, r); g.fill(OCEAN, a)
    with g.clip_rect(x - r, y - r, r * 2, r * 2):
        g.poly([(x - r * .5, y - r * .6), (x + r * .1, y - r * .5), (x + r * .4, y - r * .1),
                (x + r * .2, y + r * .4), (x - r * .3, y + r * .5), (x - r * .55, y + r * .1)])
        g.fill(LAND, a * land_p)


def land_blob(g, x, y, s=1.0, a=1.0, col=LAND):
    with g.at(x, y, S(s), 0, a):
        g.poly([(-150, -110), (20, -130), (140, -60), (120, 60),
                (0, 120), (-120, 90), (-170, -10)])
        g.fill(col)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # Mars looks tiny next to Earth
    earth_planet(g, CX + 90, 900, 150, a=.9)
    mars_planet(g, CX - 170, 950, 70, a=.95)
    mascots.draw(g, 'atlas', CX + 230, 730, 110, I.t, 'wow')


def s1(g, u, I):   # half the width of Earth
    p = ease_out(prog(u, .1, 1.0))
    earth_planet(g, CX + 90, 900, 150, a=.8)
    mars_planet(g, CX - 170, 900, lerp(30, 72, p), a=.95)
    g.arrow(CX - 170, 760, CX - 170, 820, PARCH, 6, 16, a=clamp(p * 2))


def s2(g, u, I):   # just a quarter, not quite
    earth_planet(g, CX, 900, 150, a=.6)
    g.qmark(CX, 700, 90, PARCH, a=.4 + .25 * math.sin(I.t * 3))


def s3(g, u, I):   # 71 percent ocean
    earth_planet(g, CX, 900, 150, a=.9, land_p=.0)
    p = ease_out(prog(u, .1, 1.2))
    with g.at(CX, 700, 1):
        g.counter(0, 0, 0, 71, p, '{:.0f}% OCEAN', 40, PARCH)


def s4(g, u, I):   # dry land shrinks
    p = ease_out(prog(u, .1, 1.0))
    earth_planet(g, CX, 900, 150, a=lerp(1, .3, p))
    land_blob(g, CX, 900, lerp(1.0, .55, p), a=1.0)


def s5(g, u, I):   # zero oceans on Mars
    mars_planet(g, CX, 900, 150, a=1.0)
    p = ease_out(prog(u, .1, 1.0))
    a1 = clamp(p * 3)
    if a1 > .02:
        g.cross(CX + 150, 780, 1.2 * a1, '#5CC8FF')


def s6(g, u, I):   # rivals Earth's landmass
    mars_planet(g, CX - 140, 920, 120)
    land_blob(g, CX + 140, 920, .9)


def s7(g, u, I):   # 97 percent as much land
    mars_planet(g, CX, 900, 150, a=.6)
    p = ease_out(prog(u, .1, 1.2))
    with g.at(CX, 700, 1):
        g.counter(0, 0, 0, 97, p, '{:.0f}%', 50, PARCH)


def s8(g, u, I):   # same ground, smaller world
    p = ease_out(prog(u, .1, 1.0))
    mars_planet(g, CX - 130, 900, 130, a=.9)
    land_blob(g, CX + 140, 900, lerp(.5, .95, p))


def s9(g, u, I):   # 145 million square kilometers
    mars_planet(g, CX, 900, 150, a=.6)
    p = ease_out(prog(u, .1, 1.3))
    with g.at(CX, 700, 1):
        g.counter(0, 0, 0, 145, p, '{:.0f}M KM2', 38, PARCH)


def s10(g, u, I):  # room for new continents
    mars_planet(g, CX, 920, 150, a=.9)
    p = ease_out(prog(u, .1, 1.0))
    for i, (dx, dy) in enumerate([(-70, -40), (60, 10), (-20, 70)]):
        a = clamp(p * 4 - i, 0, 1)
        land_blob(g, CX + dx, 920 + dy, .35 * a + .15, a=a, col=PARCH)


def s11(g, u, I):  # half the size, same land
    earth_planet(g, CX + 90, 900, 150, a=.5)
    mars_planet(g, CX - 150, 900, 72, a=.95)
    p = ease_out(prog(u, .1, 1.0))
    g.pill(CX, 680, 300, 48, OCEAN, 'SAME AMOUNT OF LAND', PARCH, 15, a=clamp(p * 2))


def s12(g, u, I):  # cta
    mars_planet(g, CX, 980, 90, a=.4)
    mascots.draw(g, 'atlas', CX, 1000, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12])}
