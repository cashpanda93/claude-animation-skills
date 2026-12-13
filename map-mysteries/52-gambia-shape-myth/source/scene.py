"""Map Mysteries #52: Why This African Country Is a Long, Thin Sliver (The Gambia). Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
ACCENT = '#5CC8FF'
SENEGAL = '#6B8E6B'
GAMBIA = '#D9A441'
WHITE = '#FFFFFF'


def S(v):
    return max(.001, v)


def senegal_block(g, x, y, s=1.0, a=1.0, col=SENEGAL):
    with g.at(x, y, S(s), 0, a):
        g.poly([(-220, -170), (200, -190), (230, 60), (120, 190), (-200, 170), (-240, -20)])
        g.fill(col)


def gambia_sliver(g, x0, x1, y, p, col=GAMBIA, h=26):
    xx = lerp(x0, x1, clamp(p))
    g.rrect(x0, y - h / 2, xx - x0, h, h / 2)
    g.fill(col)


def river_line(g, x0, x1, y, col=ACCENT, w=5, dash=None):
    g.poly([(x0, y), (x1, y)], close=False)
    g.stroke(col, w, dash=dash)


def ship(g, x, y, s=1.0, a=1.0, col=PARCH):
    with g.at(x, y, S(s), 0, a):
        g.poly([(-40, 10), (40, 10), (28, 30), (-28, 30)])
        g.fill(col)
        g.poly([(-3, 10), (-3, -34), (24, -6)])
        g.fill(col)


def cannonball(g, x, y, r=10, a=1.0, col='#2A2A2A'):
    g.circle(x, y, r); g.fill(col, a)


def treaty_doc(g, x, y, s=1.0, a=1.0, col=PARCH):
    with g.at(x, y, S(s), 0, a):
        g.rrect(-45, -60, 90, 120, 8)
        g.fill(col)
        for i in range(4):
            g.rrect(-28, -30 + i * 20, 56, 8, 3)
            g.fill(OCEAN, .5)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # strange shape on the map
    senegal_block(g, CX, 920, .8, a=.9)
    p = clamp(.3 + .3 * math.sin(I.t * 3))
    gambia_sliver(g, CX - 180, CX + 180, 940, 1.0)
    g.qmark(CX + 180, 760, 70, PARCH, a=p)
    mascots.draw(g, 'atlas', CX - 210, 1060, 90, I.t, 'wow')


def s1(g, u, I):   # swallowed by senegal
    senegal_block(g, CX, 920, .85, a=.9)
    p = ease_out(prog(u, .1, 1.0))
    gambia_sliver(g, CX - 180, CX + 180, 940, p)


def s2(g, u, I):   # 300+ km inland
    senegal_block(g, CX, 950, .6, a=.35)
    gambia_sliver(g, CX - 200, CX + 200, 960, 1.0, h=20)
    p = ease_out(prog(u, .1, 1.2))
    with g.at(CX, 780, 1):
        g.counter(0, 0, 0, 320, p, '{:.0f} KM', 34, PARCH)


def s3(g, u, I):   # just 50 km wide
    senegal_block(g, CX, 950, .6, a=.35)
    gambia_sliver(g, CX - 200, CX + 200, 960, 1.0, h=20)
    p = ease_out(prog(u, .1, 1.0))
    g.arrow(CX - 10, 960 - lerp(0, 60, p), CX - 10, 960 + lerp(0, 60, p), ACCENT, 7, 18)


def s4(g, u, I):   # a popular legend explains why
    gambia_sliver(g, CX - 180, CX + 180, 950, 1.0, h=22, col=PARCH)
    p = clamp(prog(u, .1, 1.0) * 2)
    g.pill(CX, 800, 240, 56, OCEAN, 'THE LEGEND', PARCH, 20, a=p)


def s5(g, u, I):   # british gunboat fired cannons
    river_line(g, CX - 200, CX + 200, 950, ACCENT, 6)
    p = ease_out(prog(u, .1, 1.0))
    ship(g, lerp(CX - 180, CX, p), 950, .9)


def s6(g, u, I):   # cannonballs marked the edge
    river_line(g, CX - 200, CX + 200, 950, ACCENT, 6)
    ship(g, CX, 950, .9, .8)
    p = ease_out(prog(u, .1, 1.0))
    cannonball(g, CX - lerp(0, 150, p), 950 - lerp(0, 60, p), 10, clamp(p * 2))
    cannonball(g, CX + lerp(0, 150, p), 950 + lerp(0, 60, p), 10, clamp(p * 2))


def s7(g, u, I):   # historians say it's false
    river_line(g, CX - 200, CX + 200, 950, ACCENT, 5, dash=[18, 14])
    p = ease_out(out_back(prog(u, .1, 1.0)))
    g.cross(CX, 850, S(p * 1.0), '#E0604A')


def s8(g, u, I):   # an 1889 treaty, really
    p = ease_out(prog(u, .1, 1.0))
    treaty_doc(g, CX, 900, lerp(.6, 1.0, p))
    with g.at(CX, 1040, 1):
        g.counter(0, 0, 1889, 1889, 1.0, '{:.0f}', 26, PARCH)


def s9(g, u, I):   # surveyors traced the river
    river_line(g, CX - 200, CX + 200, 950, ACCENT, 6)
    p = ease_out(prog(u, .1, 1.0))
    river_line(g, CX - 200, CX + 200, 950 - 40, PARCH, 3, dash=[10, 8])
    river_line(g, CX - lerp(200, 0, 1 - p), CX + lerp(0, 200, p), 950 + 40, PARCH, 3, dash=[10, 8])


def s10(g, u, I):  # britain kept the river
    senegal_block(g, CX, 950, .55, a=.4)
    river_line(g, CX - 200, CX + 200, 950, ACCENT, 7)
    gambia_sliver(g, CX - 200, CX + 200, 950, 1.0, h=22, col=GAMBIA)


def s11(g, u, I):  # the myth fits better
    gambia_sliver(g, CX - 180, CX + 180, 950, 1.0, h=22, col=GAMBIA)
    p = ease_out(prog(u, .1, 1.0))
    ship(g, CX - lerp(180, -180, p), 950, .7, .7)


def s12(g, u, I):  # cta
    gambia_sliver(g, CX - 140, CX + 140, 1110, 1.0, h=16, col=GAMBIA)
    mascots.draw(g, 'atlas', CX, 980, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12])}
