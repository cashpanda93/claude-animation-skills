"""Map Mysteries #38: Greenland's Ice Is Up to 3 Kilometers Thick. Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
ACCENT = '#5CC8FF'
ICE = '#F4F7FA'
ROCK = '#6B5A4A'
WHITE = '#FFFFFF'


def S(v):
    return max(.001, v)


def sea_level(g, y, a=.4):
    g.ctx.move_to(60, y); g.ctx.line_to(920, y)
    g.stroke(ACCENT, 2, a, dash=[10, 8])


def ice_block(g, x, y0, h, w=420, a=1.0):
    g.rrect(x - w / 2, y0, w, h, 8); g.fill(ICE, a)


def bedrock(g, x, y0, h, w=420, a=1.0, dy=0):
    g.poly([(x - w / 2, y0), (x - w / 4, y0 - 30 + dy), (x, y0 + 10 + dy),
            (x + w / 4, y0 - 20 + dy), (x + w / 2, y0), (x + w / 2, y0 + h),
            (x - w / 2, y0 + h)])
    g.fill(ROCK, a)


def radar_sweep(g, x, y0, y1, p, a=.7):
    yy = lerp(y0, y1, p)
    g.ctx.move_to(x - 210, yy); g.ctx.line_to(x + 210, yy)
    g.stroke(ACCENT, 3, a)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # up to 3 km thick
    sea_level(g, 980)
    ice_block(g, CX, 700, 320)
    bedrock(g, CX, 1020, 140)
    mascots.draw(g, 'atlas', CX + 260, 700, 120, I.t, 'wow')


def s1(g, u, I):   # ice sheet, not a glacier
    p = ease_out(prog(u, .1, 1.0))
    ice_block(g, CX, lerp(900, 700, p), lerp(120, 320, p))
    bedrock(g, CX, 1020, 140, a=.6)


def s2(g, u, I):   # almost 3 km thick
    ice_block(g, CX, 700, 320, a=.6)
    bedrock(g, CX, 1020, 140, a=.5)
    p = ease_out(prog(u, .1, 1.2))
    with g.at(CX, 650, 1):
        g.counter(0, 0, 0, 3, p, '{:.1f} KM', 48, PARCH)


def s3(g, u, I):   # deep enough to bury mountains
    ice_block(g, CX, 700, 320, a=.5)
    p = ease_out(prog(u, .1, 1.0))
    bedrock(g, CX, 1020, 140, a=clamp(p * 2), dy=-60 * (1 - p))


def s4(g, u, I):   # mapped with radar from planes
    ice_block(g, CX, 700, 320, a=.8)
    bedrock(g, CX, 1020, 140, a=.7)
    p = prog(u, 0, 1.0)
    radar_sweep(g, CX, 720, 1020, p % 1.0)


def s5(g, u, I):   # a hidden landscape below
    ice_block(g, CX, 700, 320, a=.3)
    p = ease_out(I.at('ice.', .8))
    bedrock(g, CX, 1020, 140, a=clamp(p * 2))


def s6(g, u, I):   # so heavy, it pushes down
    ice_block(g, CX, 700, 320, a=.7)
    p = ease_out(prog(u, .1, 1.0))
    bedrock(g, CX, lerp(960, 1020, p), 140, a=.8)
    g.arrow(CX, 920, CX, 980, PARCH, 5, 18, p)


def s7(g, u, I):   # below sea level already
    sea_level(g, 1000, .7)
    ice_block(g, CX, 700, 320, a=.6)
    p = ease_out(prog(u, .1, 1.0))
    bedrock(g, CX, lerp(960, 1030, p), 140, a=.8)


def s8(g, u, I):   # pressed down about 1 km
    sea_level(g, 1000, .5)
    ice_block(g, CX, 700, 320, a=.5)
    p = ease_out(prog(u, .1, 1.2))
    with g.at(CX, 650, 1):
        g.counter(0, 0, 0, 1, p, '{:.1f} KM DOWN', 34, PARCH)


def s9(g, u, I):   # land would slowly rise back
    ice_block(g, CX, 700, 320, a=.2)
    p = ease_out(prog(u, .1, 1.0))
    bedrock(g, CX, lerp(1030, 960, p), 140, a=.8)
    g.arrow(CX, 1000, CX, 940, PARCH, 5, 18, p)


def s10(g, u, I):  # a landmass hiding under ice
    ice_block(g, CX, 700, 320, a=.5)
    p = ease_out(prog(u, .1, 1.0))
    bedrock(g, CX, 1020, 140, a=clamp(p * 2), dy=-40 * p)


def s11(g, u, I):  # buried mountains beneath it
    ice_block(g, CX, 700, 320)
    bedrock(g, CX, 1020, 140, dy=-40)
    p = ease_out(prog(u, .1, 1.0))
    g.pill(CX, 650, 280, 48, OCEAN, 'BURIED MOUNTAINS', PARCH, 16, a=clamp(p * 2))


def s12(g, u, I):  # cta
    ice_block(g, CX, 950, 180, a=.3)
    mascots.draw(g, 'atlas', CX, 1000, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12])}
