"""Map Mysteries #46: The Night the Moon Looked Bigger Than a Skyline (moon illusion). Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
ACCENT = '#5CC8FF'
MOON = '#F4F1DE'
BUILD = '#13293D'
WHITE = '#FFFFFF'


def S(v):
    return max(.001, v)


def moon_circle(g, x, y, r, a=1.0, col=MOON, craters=True):
    g.circle(x, y, r); g.fill(col, a)
    if craters:
        for dx, dy, cr in [(-.3, -.1, .14), (.2, .25, .1), (.1, -.3, .08)]:
            g.circle(x + dx * r, y + dy * r, cr * r); g.fill('#D6D0B6', a * .7)


def skyline(g, x, y, a=1.0, col=BUILD):
    widths = [40, 60, 34, 70, 46]
    heights = [120, 180, 90, 220, 140]
    total = sum(widths) + 10 * (len(widths) - 1)
    sx = x - total / 2
    for w, h in zip(widths, heights):
        g.rrect(sx, y - h, w, h, 4); g.fill(col, a)
        sx += w + 10


def caliper(g, x0, x1, y, a=1.0, col=PARCH):
    g.rrect(x0, y - 3, x1 - x0, 6, 3); g.fill(col, a)
    for xx in (x0, x1):
        g.rrect(xx - 3, y - 20, 6, 40, 3); g.fill(col, a)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # giant moon, skyline trick
    moon_circle(g, CX, 780, 120, a=.9)
    skyline(g, CX, 1020, a=.95)
    mascots.draw(g, 'atlas', CX + 190, 650, 100, I.t, 'wow')


def s1(g, u, I):   # near the horizon, huge
    p = ease_out(prog(u, .1, 1.0))
    moon_circle(g, CX, 850, lerp(50, 120, p), a=.9)
    skyline(g, CX, 1020, a=.9)


def s2(g, u, I):   # same size, every time
    moon_circle(g, CX - 140, 780, 55, a=.9)
    moon_circle(g, CX + 140, 780, 55, a=.9)
    p = ease_out(prog(u, .1, 1.0))
    caliper(g, CX - 185, CX - 95, 870, a=clamp(p * 2))
    caliper(g, CX + 95, CX + 185, 870, a=clamp(p * 2))


def s3(g, u, I):   # your brain is tricking you
    with g.at(CX, 850, 1):
        g.circle(0, 0, 110); g.fill('#C98B52', .85)
        g.circle(-30, -20, 14); g.fill(BUILD, .3)
        g.circle(25, 10, 10); g.fill(BUILD, .3)
    p = ease_out(prog(u, .1, 1.0))
    for i in range(3):
        a = clamp(p * 4 - i, 0, 1)
        g.sparkle(CX + 100 + i * 20, 740 - i * 20, 14, PARCH, a)


def s4(g, u, I):   # compared to buildings nearby
    moon_circle(g, CX, 800, 90, a=.9)
    p = ease_out(prog(u, .1, 1.0))
    skyline(g, CX, 1020, a=clamp(p * 2))


def s5(g, u, I):   # nothing to compare it to
    p = ease_out(prog(u, .1, 1.0))
    moon_circle(g, CX, 850, 60, a=.9)
    skyline(g, CX, 1150, a=clamp(1 - p))


def s6(g, u, I):   # contrast makes it look huge
    moon_circle(g, CX, 800, 100, a=.9)
    skyline(g, CX, 1020, a=.9)
    p = ease_out(prog(u, .1, 1.0))
    g.arrow(CX - 130, 800, CX - 180, 800, PARCH, 6, 16, a=clamp(p * 2))
    g.arrow(CX + 130, 800, CX + 180, 800, PARCH, 6, 16, a=clamp(p * 2))


def s7(g, u, I):   # zoom lens fakes it
    moon_circle(g, CX, 850, 80, a=.9)
    p = ease_out(prog(u, .1, 1.0))
    with g.at(CX, 850, S(lerp(.6, 1.0, p))):
        g.circle(0, 0, 150); g.stroke(PARCH, 10, .8)
    g.rrect(CX - 40, 1020, 80, 44, 8); g.fill(BUILD, .9 * clamp(p * 2))


def s8(g, u, I):   # supermoons are actually bigger
    p = ease_out(prog(u, .1, 1.0))
    moon_circle(g, CX - 120, 850, 65, a=.9)
    moon_circle(g, CX + 120, 850, lerp(50, 74, p), a=.9)


def s9(g, u, I):   # 14% bigger, max
    moon_circle(g, CX, 900, 110, a=.6)
    p = ease_out(prog(u, .1, 1.2))
    with g.at(CX, 700, 1):
        g.counter(0, 0, 0, 14, p, '{:.0f}%', 50, PARCH)


def s10(g, u, I):  # barely noticeable to you
    with g.at(CX, 850, 1):
        g.ellipse(0, 0, 120, 70); g.fill(PARCH, .9)
        g.circle(0, 0, 34); g.fill(OCEAN)
        g.circle(0, 0, 16); g.fill(BUILD)
    g.qmark(CX + 150, 740, 70, PARCH, a=.4 + .25 * math.sin(I.t * 3))


def s11(g, u, I):  # your eyes lie more
    with g.at(CX, 850, 1):
        g.ellipse(0, 0, 120, 70); g.fill(PARCH, .9)
        g.circle(0, 0, 34); g.fill(OCEAN)
        g.circle(0, 0, 16); g.fill(BUILD)
    p = ease_out(prog(u, .1, 1.0))
    a1 = clamp(p * 3)
    if a1 > .02:
        g.cross(CX, 850, 1.4 * a1, '#D81E3A')


def s12(g, u, I):  # cta
    moon_circle(g, CX, 980, 70, a=.4)
    mascots.draw(g, 'atlas', CX, 1000, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12])}
