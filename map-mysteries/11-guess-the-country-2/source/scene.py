"""Map Mysteries #11: Guess the Country by Its Outline (2). Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
ACCENT = '#5CC8FF'


def S(v):
    return max(.001, v)


def vietnam_shape(g, x, y, scale=1.0, col=PARCH, a=1.0):
    pts = [(10, -220), (40, -140), (0, -80), (30, -20), (-10, 40),
           (25, 100), (-5, 160), (15, 220)]
    pts = [(x + px * scale, y + py * scale) for px, py in pts]
    g.ctx.move_to(pts[0][0], pts[0][1] - 20 * scale)
    for px, py in pts:
        g.ctx.line_to(px, py)
    g.stroke(col, 36 * scale, a)


def nz_islands(g, x, y, scale=1.0, col=PARCH, a=1.0):
    g.ellipse(x - 10 * scale, y - 70 * scale, 60 * scale, 110 * scale)
    g.fill(col, a)
    g.ellipse(x + 20 * scale, y + 90 * scale, 50 * scale, 90 * scale)
    g.fill(col, a)


def turkey_shape(g, x, y, scale=1.0, col=PARCH, a=1.0):
    g.rrect(x - 180 * scale, y - 70 * scale, 360 * scale, 140 * scale, 30 * scale)
    g.fill(col, a)
    g.ctx.move_to(x - 10 * scale, y - 90 * scale)
    g.ctx.line_to(x - 10 * scale, y + 90 * scale)
    g.stroke(OCEAN, 8 * scale, .9)


def croatia_shape(g, x, y, scale=1.0, col=PARCH, a=1.0):
    g.ctx.arc(x, y, 160 * scale, math.radians(-30), math.radians(210))
    g.ctx.arc_negative(x, y, 100 * scale, math.radians(210), math.radians(-30))
    g.ctx.close_path()
    g.fill(col, a)
    g.rrect(x + 60 * scale, y + 90 * scale, 50 * scale, 60 * scale, 8 * scale)
    g.fill(OCEAN, .95)


def shape_grid(g, highlight=-1):
    shapes = [vietnam_shape, nz_islands, turkey_shape, croatia_shape]
    pos = [(260, 700), (720, 700), (260, 1020), (720, 1020)]
    for i, (fn, (x, y)) in enumerate(zip(shapes, pos)):
        a = 1.0 if (highlight == -1 or highlight == i) else .3
        with g.at(x, y, .5):
            fn(g, 0, 0, 1.0, a=a)
        if highlight != i:
            g.qmark(x, y, 50, PARCH, a=.6)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # poster
    shape_grid(g)
    mascots.draw(g, 'atlas', CX, 1230, 150, I.t, 'think')


def s1(g, u, I):   # lightning bolt coastline
    p = ease_out(prog(u, .1, 1.2))
    with g.clip_rect(70, 560, 840, int(620 * p)):
        vietnam_shape(g, CX, 870, 1.5)


def s2(g, u, I):   # 30 miles wide at narrowest
    vietnam_shape(g, CX, 870, 1.5, a=.6)
    p = ease_out(prog(u, .2, 1.4))
    with g.at(CX, 700, 1):
        g.counter(0, 20, 0, 30, p, '{:.0f} miles narrow', 36, PARCH)


def s3(g, u, I):   # it's Vietnam
    p = I.at('Vietnam', .6)
    vietnam_shape(g, CX, 870, 1.5)
    with g.at(CX, 1130, S(out_back(p))):
        g.pill(0, 0, 320, 80, OCEAN, 'VIETNAM', PARCH, 30)


def s4(g, u, I):   # two islands south pacific
    p = ease_out(prog(u, .1, 1.2))
    with g.clip_rect(70, 560, 840, int(620 * p)):
        nz_islands(g, CX, 870, 1.8)


def s5(g, u, I):   # 94% underwater continent
    g.rrect(70, 950, 840, 230, 0); g.fill(ACCENT, .25)
    nz_islands(g, CX, 870, 1.5, a=.9)
    p = ease_out(prog(u, .2, 1.6))
    with g.at(CX, 700, 1):
        g.counter(0, 20, 0, 94, p, '{:.0f}% underwater', 38, PARCH)


def s6(g, u, I):   # New Zealand sits on Zealandia
    p = I.at('Zealandia', .6)
    nz_islands(g, CX, 870, 1.5)
    with g.at(CX, 1130, S(out_back(p))):
        g.pill(0, 0, 420, 80, OCEAN, 'NEW ZEALAND', PARCH, 28)


def s7(g, u, I):   # one country, two continents
    p = ease_out(prog(u, .1, 1.2))
    with g.clip_rect(70, 560, 840, int(620 * p)):
        turkey_shape(g, CX, 870, 1.8)
    g.pill(CX - 150, 780, 200, 56, OCEAN, 'EUROPE', PARCH, 20)
    g.pill(CX + 150, 960, 200, 56, OCEAN, 'ASIA', PARCH, 20)


def s8(g, u, I):   # city on both sides
    turkey_shape(g, CX, 870, 1.8, a=.8)
    p = (math.sin(I.t * 3) + 1) / 2
    g.circle(CX, 870, 16 + 4 * p); g.fill('#D81E3A', .9)


def s9(g, u, I):   # it's Turkey
    p = I.at('Turkey', .6)
    turkey_shape(g, CX, 870, 1.8)
    with g.at(CX, 1130, S(out_back(p))):
        g.pill(0, 0, 280, 80, OCEAN, 'TURKEY', PARCH, 30)


def s10(g, u, I):  # crescent with a gap
    p = ease_out(prog(u, .1, 1.2))
    with g.clip_rect(70, 560, 840, int(620 * p)):
        croatia_shape(g, CX, 870, 2.0)


def s11(g, u, I):  # 9 miles of another country
    croatia_shape(g, CX, 870, 2.0, a=.7)
    p = ease_out(prog(u, .2, 1.4))
    with g.at(CX, 650, 1):
        g.counter(0, 20, 0, 9, p, '{:.0f} mile gap', 40, PARCH)


def s12(g, u, I):  # it's Croatia
    p = I.at('Croatia', .6)
    croatia_shape(g, CX, 870, 2.0)
    with g.at(CX, 1130, S(out_back(p))):
        g.pill(0, 0, 320, 80, OCEAN, 'CROATIA', PARCH, 30)


def s13(g, u, I):  # how many did you get
    shape_grid(g)
    g.qmark(CX, 1230, 80, PARCH, a=.3 + .2 * math.sin(I.t * 3))


def s14(g, u, I):  # cta
    mascots.draw(g, 'atlas', CX, 900, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14])}
