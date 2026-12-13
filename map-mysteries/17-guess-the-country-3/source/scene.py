"""Map Mysteries #17: Guess the Country by Its Outline (3). Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
ACCENT = '#5CC8FF'


def S(v):
    return max(.001, v)


def chile_shape(g, x, y, scale=1.0, col=PARCH, a=1.0):
    pts = [(0, -240), (12, -180), (-6, -120), (10, -60), (-8, 0),
           (12, 60), (-6, 120), (10, 180), (-2, 240)]
    pts = [(x + px * scale, y + py * scale) for px, py in pts]
    g.ctx.move_to(pts[0][0], pts[0][1])
    for px, py in pts:
        g.ctx.line_to(px, py)
    g.stroke(col, S(14 * scale), a)


def indonesia_shape(g, x, y, scale=1.0, col=PARCH, a=1.0):
    islands = [(-180, -20), (-130, 15), (-80, -18), (-30, 20), (10, -10),
               (60, 18), (110, -22), (160, 10), (-150, 45), (140, -45),
               (0, 45), (-60, -40)]
    for ix, iy in islands:
        g.ellipse(x + ix * scale, y + iy * scale, S(18 * scale), S(10 * scale))
        g.fill(col, a)


def iceland_shape(g, x, y, scale=1.0, col=PARCH, a=1.0):
    g.circle(x, y, S(140 * scale))
    g.fill(col, a)
    g.ctx.move_to(x, y - 140 * scale); g.ctx.line_to(x, y + 140 * scale)
    g.stroke(OCEAN, S(10 * scale), .9)


def panama_shape(g, x, y, scale=1.0, col=PARCH, a=1.0):
    pts = [(-200, -40), (-100, 40), (0, -40), (100, 40), (200, -40)]
    pts = [(x + px * scale, y + py * scale) for px, py in pts]
    g.ctx.move_to(pts[0][0], pts[0][1])
    for px, py in pts:
        g.ctx.line_to(px, py)
    g.stroke(col, S(30 * scale), a)


def shape_grid(g, highlight=-1):
    shapes = [chile_shape, indonesia_shape, iceland_shape, panama_shape]
    pos = [(260, 700), (720, 700), (260, 1020), (720, 1020)]
    for i, (fn, (x, y)) in enumerate(zip(shapes, pos)):
        a = 1.0 if (highlight == -1 or highlight == i) else .3
        with g.at(x, y, .45):
            fn(g, 0, 0, 1.0, a=a)
        if highlight != i:
            g.qmark(x, y, 50, PARCH, a=.6)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # poster
    shape_grid(g)
    mascots.draw(g, 'atlas', CX, 1230, 150, I.t, 'think')


def s1(g, u, I):   # ribbon of land, 4000+ km long
    p = ease_out(prog(u, .1, 1.2))
    with g.clip_rect(70, 560, 840, int(620 * p)):
        chile_shape(g, CX, 870, 1.5)


def s2(g, u, I):   # 180 km wide on average
    chile_shape(g, CX, 870, 1.5, a=.6)
    p = ease_out(prog(u, .2, 1.4))
    with g.at(CX, 700, 1):
        g.counter(0, 20, 0, 180, p, '{:.0f} km wide', 34, PARCH)


def s3(g, u, I):   # it's Chile
    p = I.at('Chile,', .6)
    chile_shape(g, CX, 870, 1.5)
    with g.at(CX, 1130, S(out_back(p))):
        g.pill(0, 0, 280, 80, OCEAN, 'CHILE', PARCH, 30)


def s4(g, u, I):   # 17,000 islands
    p = ease_out(prog(u, .1, 1.2))
    with g.clip_rect(70, 560, 840, int(620 * p)):
        indonesia_shape(g, CX, 870, 1.6)


def s5(g, u, I):   # nobody agrees on the count
    indonesia_shape(g, CX, 870, 1.6, a=.6)
    p = ease_out(prog(u, .2, 1.6))
    with g.at(CX, 700, 1):
        g.counter(0, 20, 0, 17000, p, '{:.0f} islands', 32, PARCH)


def s6(g, u, I):   # it's Indonesia
    p = I.at('Indonesia,', .6)
    indonesia_shape(g, CX, 870, 1.6)
    with g.at(CX, 1130, S(out_back(p))):
        g.pill(0, 0, 400, 80, OCEAN, 'INDONESIA', PARCH, 28)


def s7(g, u, I):   # island still growing
    p = ease_out(prog(u, .1, 1.2))
    with g.clip_rect(70, 560, 840, int(620 * p)):
        iceland_shape(g, CX, 870, 1.1)


def s8(g, u, I):   # crack in the crust, widening
    iceland_shape(g, CX, 870, 1.1, a=.8)
    p = (math.sin(I.t * 4) + 1) / 2
    g.ctx.move_to(CX - 10 - 10 * p, 870 - 140); g.ctx.line_to(CX + 10 + 10 * p, 870 + 140)
    g.stroke(ACCENT, 4, .8)


def s9(g, u, I):   # it's Iceland
    p = I.at('Iceland,', .6)
    iceland_shape(g, CX, 870, 1.1)
    with g.at(CX, 1130, S(out_back(p))):
        g.pill(0, 0, 320, 80, OCEAN, 'ICELAND', PARCH, 30)


def s10(g, u, I):  # shaped like a backwards S
    p = ease_out(prog(u, .1, 1.2))
    with g.clip_rect(70, 560, 840, int(620 * p)):
        panama_shape(g, CX, 870, 1.5)


def s11(g, u, I):  # not east to west
    panama_shape(g, CX, 870, 1.5, a=.6)
    g.pill(CX - 220, 760, 160, 50, OCEAN, 'ATLANTIC', PARCH, 16)
    g.pill(CX + 220, 980, 160, 50, OCEAN, 'PACIFIC', PARCH, 16)


def s12(g, u, I):  # it's Panama
    p = I.at('Panama,', .6)
    panama_shape(g, CX, 870, 1.5)
    with g.at(CX, 1130, S(out_back(p))):
        g.pill(0, 0, 300, 80, OCEAN, 'PANAMA', PARCH, 30)


def s13(g, u, I):  # how many did you get
    shape_grid(g)
    g.qmark(CX, 1230, 80, PARCH, a=.3 + .2 * math.sin(I.t * 3))


def s14(g, u, I):  # cta
    mascots.draw(g, 'atlas', CX, 900, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14])}
