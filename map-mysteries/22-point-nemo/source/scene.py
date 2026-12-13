"""Map Mysteries #22: The Loneliest Point in the Ocean (Point Nemo). Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
DEEP = '#092A47'
ACCENT = '#5CC8FF'
GOLD = '#FFD54A'
RED = '#D81E3A'


def S(v):
    return max(.001, v)


def sea(g, a=.3):
    g.rrect(60, 700, 860, 420, 0)
    g.fill(ACCENT, a)


def boat(g, x, y, s=1.0, a=1.0):
    with g.at(x, y, S(s), 0, a):
        g.poly([(-40, 10), (40, 10), (26, 30), (-26, 30)]); g.fill(PARCH)
        g.ctx.move_to(0, 10); g.ctx.line_to(0, -50)
        g.stroke(PARCH, 4)
        g.poly([(0, -50), (0, -10), (34, -10)]); g.fill('#FFFFFF', .92)


def island(g, x, y, s=1.0, col=PARCH, a=1.0):
    with g.at(x, y, S(s), 0, a):
        g.poly([(-24, 10), (24, 10), (14, -14), (-10, -14)]); g.fill(col, a)


def iss_icon(g, x, y, s=1.0, a=1.0, col=PARCH):
    with g.at(x, y, S(s), 0, a):
        g.rrect(-30, -10, 60, 20, 6); g.fill(col)
        g.rrect(-70, -6, 30, 12, 3); g.fill(col, .85)
        g.rrect(40, -6, 30, 12, 3); g.fill(col, .85)
        g.circle(0, 0, 8); g.fill(ACCENT)


def ruler(g, x1, y, x2, p, col=PARCH):
    xend = lerp(x1, x2, p)
    g.ctx.move_to(x1, y); g.ctx.line_to(xend, y)
    g.stroke(col, 4, .8)
    g.circle(x1, y, 6); g.fill(col)
    g.circle(xend, y, 6); g.fill(col, clamp(p * 3))


def debris(g, x, y, s, col, a):
    with g.at(x, y, S(s), 0, a):
        g.rrect(-10, -10, 20, 20, 4); g.fill(col)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # poster
    sea(g, .22)
    boat(g, CX, 970, 1.0)
    g.pill(CX, 650, 300, 56, OCEAN, 'LONELIEST POINT', PARCH, 22)
    mascots.draw(g, 'atlas', CX, 1110, 150, I.t, 'think')


def s1(g, u, I):   # point nemo
    sea(g, .22)
    boat(g, CX, 950, 1.0)
    p = ease_out(prog(u, .1, 1.0))
    g.pill(CX, 680, 240, 56, OCEAN, 'POINT NEMO', PARCH, 24, a=p)


def s2(g, u, I):   # 2,700 km
    sea(g, .22)
    boat(g, 200, 950, .8)
    p = ease_out(I.at('kilometers', .8))
    island(g, 820, 960, .8, a=clamp(p * 2))
    ruler(g, 240, 960, 790, p)
    g.pill(CX, 700, 260, 54, OCEAN, '2,700 KM', PARCH, 24, a=clamp(p * 2))


def s3(g, u, I):   # three tiny islands
    sea(g, .22)
    boat(g, CX, 980, .9)
    pts = [(-260, -60), (260, -40), (0, -220)]
    p = ease_out(prog(u, .1, 1.0))
    for i, (dx, dy) in enumerate(pts):
        a = clamp(p * 4 - i, 0, 1)
        island(g, CX + dx, 960 + dy, .7, a=a)


def s4(g, u, I):   # farther than almost anywhere
    sea(g, .22)
    boat(g, CX, 960, .9)
    p = ease_out(prog(u, .1, 1.0))
    for i in range(5):
        a = clamp(p * 7 - i, 0, 1)
        g.star(CX - 300 + i * 150, 760, 10, PARCH, a * .6, n=4, inner=.3)


def s5(g, u, I):   # astronauts beat that distance
    g.glow(CX, 760, 150, ACCENT, .25)
    iss_icon(g, CX, 760, 1.1)
    boat(g, CX, 1060, .7)
    p = ease_out(prog(u, .15, 1.0))
    g.ctx.move_to(CX, 820); g.ctx.line_to(CX, lerp(820, 1010, p))
    g.stroke(PARCH, 2, .5, dash=[8, 6])


def s6(g, u, I):   # 400 km overhead
    g.glow(CX, 740, 140, ACCENT, .25)
    iss_icon(g, CX, 740, 1.1)
    boat(g, CX, 1070, .7)
    p = ease_out(prog(u, .1, 1.0))
    g.pill(CX, 900, 240, 54, OCEAN, '400 KM', PARCH, 24, a=p)


def s7(g, u, I):   # closest humans to this spot
    g.glow(CX, 740, 160 + 20 * math.sin(I.t * 3), ACCENT, .3)
    iss_icon(g, CX, 740, 1.15)
    p = ease_out(I.at('spot.', .8))
    boat(g, CX, 1070, .7, a=.5)
    g.pill(CX, 950, 320, 54, OCEAN, 'CLOSEST HUMANS', PARCH, 22, a=p)


def s8(g, u, I):   # spacecraft graveyard
    sea(g, .25)
    g.rrect(60, 870, 860, 250, 0); g.fill(DEEP, .7)
    pts = [(-260, -60), (-60, 20), (160, -40), (300, 40)]
    p = ease_out(prog(u, .1, 1.0))
    for i, (dx, dy) in enumerate(pts):
        a = clamp(p * 6 - i, 0, 1)
        debris(g, CX + dx, 960 + dy, .6, '#8A8A8A', a)
    g.pill(CX, 700, 300, 54, OCEAN, 'SPACECRAFT GRAVEYARD', PARCH, 20, a=clamp(p * 2))


def s9(g, u, I):   # steered there on purpose
    sea(g, .25)
    g.rrect(60, 870, 860, 250, 0); g.fill(DEEP, .7)
    p = ease_out(I.at('purpose,', .8))
    debris(g, lerp(250, CX - 40, p), lerp(680, 960, p), .7, '#8A8A8A', 1.0)
    g.arrow(250, 680, CX - 60, 940, PARCH, 6, 20, p)


def s10(g, u, I):  # the station ends here too
    g.glow(CX, 780, 180, RED, .25 + .1 * math.sin(I.t * 4))
    iss_icon(g, CX, 780, 1.15, col=PARCH)
    p = ease_out(I.at('there.', .8))
    g.rrect(60, 870, 860, 230, 0); g.fill(DEEP, clamp(p * .7))


def s11(g, u, I):  # most isolated spot
    sea(g, .22)
    boat(g, CX, 980, .9)
    p = ease_out(prog(u, .1, 1.1))
    with g.at(CX, 760, lerp(.8, 1, out_back(p))):
        g.counter(0, 0, 0, 1, p, '#1', 54, PARCH)
    g.text(CX, 820, 'MOST ISOLATED', 22, PARCH, a=p)


def s12(g, u, I):  # cta
    mascots.draw(g, 'atlas', CX, 900, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12])}
