"""Map Mysteries #13: The Only Spot Where Four States Meet (Four Corners). Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
CY = 870
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
ACCENT = '#5CC8FF'
GOLD = '#FFD54A'

QUADS = [
    (-1, -1, '#5CC8FF', 'UT'), (1, -1, '#7FD48C', 'CO'),
    (-1, 1, '#FF9A6B', 'AZ'), (1, 1, '#D81E3A', 'NM'),
]


def S(v):
    return max(.001, v)


def quadrants(g, a=.85, labels=True):
    for sx, sy, col, lb in QUADS:
        x0 = CX if sx > 0 else CX - 280
        y0 = CY if sy > 0 else CY - 280
        g.rrect(x0, y0, 280, 280, 0); g.fill(col, a)
        if labels:
            g.text(x0 + 140, y0 + 150, lb, 34, '#FFFFFF')
    g.circle(CX, CY, 16); g.fill(GOLD)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # poster
    quadrants(g)
    mascots.draw(g, 'atlas', CX, CY - 100, 160, I.t, 'point')


def s1(g, u, I):   # Arizona, Colorado, New Mexico, Utah
    quadrants(g, a=.5, labels=False)
    p = ease_out(I.at('Utah', 1.0))
    n = int(p * 4) + 1
    for i, (sx, sy, col, lb) in enumerate(QUADS):
        if i < n:
            x0 = CX if sx > 0 else CX - 280
            y0 = CY if sy > 0 else CY - 280
            g.rrect(x0, y0, 280, 280, 0); g.fill(col, .9)
            g.text(x0 + 140, y0 + 150, lb, 36, '#FFFFFF')
    g.circle(CX, CY, 16); g.fill(GOLD)


def s2(g, u, I):   # stand in all 4 states
    quadrants(g)
    for sx, sy, col, lb in QUADS:
        x = CX + sx * 90
        y = CY + sy * 90
        g.circle(x, y, 18); g.fill('#FFFFFF', .9)


def s3(g, u, I):   # the only four corners
    quadrants(g)
    p = ease_out(I.at('only', .8))
    with g.at(CX, 1150, S(out_back(p))):
        g.pill(0, 0, 400, 80, OCEAN, 'THE ONLY ONE', PARCH, 26)


def s4(g, u, I):   # the marker may be wrong
    quadrants(g, a=.5)
    wob = math.sin(I.t * 8) * 10
    g.circle(CX + wob, CY, 20); g.fill('#D81E3A')


def s5(g, u, I):   # 1875, Robbins sets it
    p = I.at('1875', .7)
    with g.at(CX, 700, S(out_back(p))):
        g.rrect(-160, -55, 320, 110, 22); g.fill('#8A6A3A')
        g.text(0, 18, '1875', 56, '#FFFFFF')
    g.ctx.move_to(CX, 1000); g.ctx.line_to(CX - 20, 1100); g.ctx.line_to(CX + 20, 1100)
    g.ctx.close_path(); g.fill(PARCH, .8)
    q = ease_out(I.at('Robbins', .8))
    if q > .05:
        with g.at(CX, 950, S(out_back(q))):
            g.pill(0, 0, 280, 64, OCEAN, 'C. ROBBINS', PARCH, 22)


def s6(g, u, I):   # limited tools, distant landmark
    g.poly([(260, 1050), (330, 920), (400, 1050)]); g.fill('#8A8578', .9)
    g.text(330, 900, 'SHIP ROCK', 20, PARCH)
    g.ctx.move_to(330, 950); g.ctx.line_to(CX, 950)
    g.stroke(PARCH, 3, .6, dash=[10, 8])
    g.circle(CX, 950, 14); g.fill(GOLD)


def s7(g, u, I):   # GPS finds it's off
    p = ease_out(I.at('GPS', 1.0))
    with g.at(CX, 650, 1):
        g.rrect(-50, -20, 100, 40, 10); g.fill('#8A8578')
        g.poly([(-70, -10), (-50, -20), (-50, 20), (-70, 10)]); g.fill(ACCENT, .8)
        g.poly([(70, -10), (50, -20), (50, 20), (70, 10)]); g.fill(ACCENT, .8)
    g.ctx.move_to(CX, 690); g.ctx.line_to(lerp(CX, CX + 60, p), 950)
    g.stroke(ACCENT, 4, .7, dash=[8, 6])
    g.circle(lerp(CX, CX + 60, p), 950, 14); g.fill('#D81E3A')
    g.circle(CX, 950, 10); g.fill(GOLD, .6)


def s8(g, u, I):   # off by 2.5 miles?
    p = ease_out(prog(u, .2, 1.4))
    with g.at(CX, 850, 1):
        g.counter(0, 20, 0, 2.5, p, '{:.1f} miles?', 50, PARCH)


def s9(g, u, I):   # that number was wrong
    p = I.at('wrong', .7)
    with g.at(CX, 850, 1):
        g.text(0, 0, '2.5 mi', 50, PARCH, a=.6)
        g.cross(0, 0, 1.3 * p, '#D81E3A')


def s10(g, u, I):  # a twist inside the twist
    p = ease_out(I.at('twist', .9))
    with g.at(CX, 870, 1, rot=p * math.pi):
        g.circle(0, 0, 70); g.fill(GOLD)


def s11(g, u, I):  # once set, it's official
    g.rrect(CX - 40, 950, 80, 180, 10); g.fill('#8A8578')
    p = I.at('official', .8)
    with g.at(CX, 800, S(out_back(p))):
        g.pill(0, 0, 320, 80, OCEAN, 'OFFICIAL', PARCH, 28)


def s12(g, u, I):  # the monument always wins
    g.glow(CX, 1000, 220, GOLD, .3)
    g.rrect(CX - 40, 950, 80, 180, 10); g.fill('#8A6A3A')
    g.pill(CX, 780, 260, 76, OCEAN, 'MONUMENT WINS', PARCH, 22)


def s13(g, u, I):  # wrong spot, legally right
    quadrants(g, a=.6)
    g.qmark(CX, 700, 120, PARCH, a=.3 + .2 * math.sin(I.t * 3))


def s14(g, u, I):  # cta
    mascots.draw(g, 'atlas', CX, 900, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14])}
