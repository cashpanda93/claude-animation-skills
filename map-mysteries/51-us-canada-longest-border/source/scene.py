"""Map Mysteries #51: The World's Longest Border Is Shared by Just Two Countries (US-Canada). Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
ACCENT = '#5CC8FF'
FOREST = '#4C7A45'
RED = '#E0604A'
WHITE = '#FFFFFF'


def S(v):
    return max(.001, v)


def land_block(g, x, y, w, h, s=1.0, a=1.0, col=FOREST):
    with g.at(x, y, S(s), 0, a):
        g.rrect(-w / 2, -h / 2, w, h, 14)
        g.fill(col)


def border_line(g, x0, x1, y, p, col=PARCH, w=6, dash=None):
    xx = lerp(x0, x1, clamp(p))
    g.poly([(x0, y), (xx, y)], close=False)
    g.stroke(col, w, dash=dash)


def tree(g, x, y, s=1.0, a=1.0, col=FOREST):
    with g.at(x, y, S(s), 0, a):
        g.poly([(0, -36), (-22, 14), (22, 14)])
        g.fill(col)
        g.rrect(-5, 14, 10, 16, 2)
        g.fill('#6B4A2E')


def forest_row(g, x0, x1, y, n, a=1.0, gap=None):
    for i in range(n):
        xx = lerp(x0, x1, i / max(1, n - 1))
        if gap and gap[0] <= xx <= gap[1]:
            continue
        tree(g, xx, y, .9, a)


def plane(g, x, y, s=1.0, a=1.0, col=PARCH):
    with g.at(x, y, S(s), 0, a):
        g.poly([(-50, 0), (30, -8), (50, 0), (30, 8)])
        g.fill(col)
        g.poly([(-5, 0), (10, -30), (18, -28), (8, 0)])
        g.fill(col)
        g.poly([(-5, 0), (10, 30), (18, 28), (8, 0)])
        g.fill(col)


def no_entry(g, x, y, r, a=1.0, col=RED):
    g.circle(x, y, r); g.stroke(col, 10, a)
    g.poly([(x - r * .7, y - r * .7), (x + r * .7, y + r * .7)], close=False)
    g.stroke(col, 10, a)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # longest border on earth
    land_block(g, CX, 760, 360, 140, .95, .85, OCEAN)
    land_block(g, CX, 1000, 360, 140, .95, .85, FOREST)
    p = clamp(.3 + .3 * math.sin(I.t * 3))
    border_line(g, CX - 180, CX + 180, 880, 1.0, ACCENT, 8)
    g.circle(CX - 180, 880, 10); g.fill(ACCENT, p)
    mascots.draw(g, 'atlas', CX - 210, 1040, 90, I.t, 'wow')


def s1(g, u, I):   # 8,891 kilometers long
    land_block(g, CX, 780, 320, 110, .9, .4, OCEAN)
    land_block(g, CX, 980, 320, 110, .9, .4, FOREST)
    p = ease_out(prog(u, .1, 1.2))
    with g.at(CX, 880, 1):
        g.counter(0, 0, 0, 8891, p, '{:.0f} KM', 36, PARCH)


def s2(g, u, I):   # beats russia and kazakhstan
    p = ease_out(prog(u, .1, 1.0))
    with g.at(CX - 90, 950, 1):
        g.rrect(-24, -lerp(0, 220, p), 48, lerp(0, 220, p), 10)
        g.fill(ACCENT)
    with g.at(CX + 90, 950, 1):
        g.rrect(-24, -lerp(0, 190, p * .86), 48, lerp(0, 190, p * .86), 10)
        g.fill(PARCH, .7)


def s3(g, u, I):   # alaska holds longest stretch
    land_block(g, CX, 950, 340, 220, .9, .35, FOREST)
    p = ease_out(prog(u, .1, 1.0))
    g.rrect(CX - 170, 900, lerp(0, 150, p), 24, 8)
    g.fill(ACCENT)
    mascots.draw(g, 'atlas', CX + 150, 1050, 70, I.t, 'wow')


def s4(g, u, I):   # forest cut down on purpose
    p = ease_out(prog(u, .1, 1.0))
    gap = (CX - lerp(0, 50, p), CX + lerp(0, 50, p))
    forest_row(g, CX - 220, CX + 220, 920, 9, .9, gap)
    forest_row(g, CX - 220, CX + 220, 1040, 9, .9, gap)


def s5(g, u, I):   # known as the slash
    forest_row(g, CX - 220, CX + 220, 920, 9, .6, (CX - 45, CX + 45))
    forest_row(g, CX - 220, CX + 220, 1040, 9, .6, (CX - 45, CX + 45))
    p = clamp(prog(u, .1, 1.0) * 2)
    g.pill(CX, 980, 220, 56, OCEAN, '"THE SLASH"', PARCH, 20, a=p)


def s6(g, u, I):   # six meters wide
    forest_row(g, CX - 220, CX + 220, 900, 9, .5, (CX - 45, CX + 45))
    forest_row(g, CX - 220, CX + 220, 1060, 9, .5, (CX - 45, CX + 45))
    p = ease_out(prog(u, .1, 1.0))
    g.arrow(CX - lerp(0, 45, p), 980, CX + lerp(0, 45, p), 980, PARCH, 8, 22)


def s7(g, u, I):   # re-cut every few years
    t = (math.sin(I.t * 1.6) * .5 + .5)
    forest_row(g, CX - 220, CX + 220, 980, 9, .5, (CX - 45, CX + 45))
    tree(g, CX, 980, lerp(.2, 1.0, t), lerp(.3, .9, t))


def s8(g, u, I):   # crossing it is illegal
    forest_row(g, CX - 220, CX + 220, 900, 9, .4, (CX - 45, CX + 45))
    forest_row(g, CX - 220, CX + 220, 1060, 9, .4, (CX - 45, CX + 45))
    p = ease_out(out_back(prog(u, .1, 1.0)))
    no_entry(g, CX, 980, S(p * 90))


def s9(g, u, I):   # no wall most of the way
    p = ease_out(prog(u, .1, 1.0))
    g.rrect(CX - 180, 900 - 10, 360, 20, 4)
    g.fill(PARCH, .9 - p * .7)
    border_line(g, CX - 180, CX + 180, 1020, p, ACCENT, 6, dash=[18, 14])


def s10(g, u, I):  # visible from an airplane
    border_line(g, CX - 200, CX + 200, 1020, 1.0, ACCENT, 6, dash=[18, 14])
    p = ease_out(prog(u, .1, 1.0))
    plane(g, lerp(CX - 240, CX + 240, p), lerp(900, 840, p), .9)


def s11(g, u, I):  # over $1M a year
    p = ease_out(prog(u, .1, 1.2))
    with g.at(CX, 920, 1):
        g.counter(0, 0, 0, 1.4, p, '${:.1f}M', 60, ACCENT)


def s12(g, u, I):  # cta
    border_line(g, CX - 160, CX + 160, 1120, 1.0, ACCENT, 5, dash=[16, 12])
    mascots.draw(g, 'atlas', CX, 980, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12])}
