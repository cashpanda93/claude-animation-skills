"""Map Mysteries #15: The Map Point With Nothing On It (Null Island). Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
DEEP = '#092A47'
ACCENT = '#5CC8FF'
RED = '#D81E3A'
GOLD = '#FFD54A'


def S(v):
    return max(.001, v)


def sea(g, a=.3):
    g.rrect(60, 700, 860, 420, 0)
    g.fill(ACCENT, a)


def crosshair(g, x, y, s=1.0, col=PARCH, a=1.0):
    g.ctx.move_to(x - 60 * s, y); g.ctx.line_to(x + 60 * s, y)
    g.ctx.move_to(x, y - 60 * s); g.ctx.line_to(x, y + 60 * s)
    g.stroke(col, S(4 * s), a)
    g.circle(x, y, 10 * s); g.fill(col, a)


def pin(g, x, y, s=1.0, col=RED, a=1.0):
    with g.at(x, y, S(s), 0, a):
        g.poly([(-22, 0), (0, -46), (22, 0)])
        g.circle(0, -30, 16)
        g.fill(col)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # poster
    sea(g, .28)
    crosshair(g, CX, 870, 1.1)
    g.pill(CX, 650, 260, 56, OCEAN, '0° N, 0° E', PARCH, 24)
    mascots.draw(g, 'atlas', CX, 1050, 170, I.t, 'think')


def s1(g, u, I):   # 0 lat 0 long
    sea(g, .28)
    p = ease_out(I.at('longitude', .9))
    crosshair(g, CX, 870, S(.6 + .5 * p))
    g.pill(CX, 650, 260, 56, OCEAN, '0° N, 0° E', PARCH, 24, a=p)


def s2(g, u, I):   # equator meets prime meridian
    sea(g, .28)
    g.ctx.move_to(60, 870); g.ctx.line_to(920, 870)
    g.stroke(PARCH, 2, .5, dash=[10, 8])
    g.ctx.move_to(CX, 700); g.ctx.line_to(CX, 1080)
    g.stroke(PARCH, 2, .5, dash=[10, 8])
    crosshair(g, CX, 870, .9)
    g.text(120, 855, 'EQUATOR', 18, PARCH)
    g.text(CX + 20, 740, 'MERIDIAN', 18, PARCH)


def s3(g, u, I):   # open ocean, 3 miles deep
    sea(g, .35)
    p = ease_out(I.at('deep', .8))
    g.rrect(60, 870, 860, S(250 * p), 0); g.fill(DEEP, .7)
    crosshair(g, CX, 870, .9)
    g.pill(CX, 1120, 260, 56, OCEAN, '3 MILES DEEP', PARCH, 20, a=p)


def s4(g, u, I):   # Null Island
    sea(g, .35)
    g.rrect(60, 870, 860, 250, 0); g.fill(DEEP, .7)
    p = ease_out(I.at('Null', .8))
    with g.at(CX, 870, S(out_back(p))):
        g.pill(0, 0, 320, 70, OCEAN, 'NULL ISLAND', PARCH, 26)


def s5(g, u, I):   # bugs fill missing coords with 0,0
    sea(g, .3)
    crosshair(g, CX, 870, 1.0)
    p = (math.sin(I.t * 5) + 1) / 2
    g.text(CX, 790, '0,0', 26, GOLD, a=.5 + .5 * p)


def s6(g, u, I):   # lost phones glitch to same spot
    sea(g, .3)
    crosshair(g, CX, 870, .7)
    pts = [(-220, -120), (200, -80), (-150, 100), (180, 140), (0, -170)]
    p = ease_out(prog(u, .1, .9))
    for i, (dx, dy) in enumerate(pts):
        a = clamp(p * 6 - i, 0, 1)
        pin(g, lerp(CX + dx, CX, a), lerp(870 + dy, 870, a), .8, a=.9)


def s7(g, u, I):   # cartographers mark it as a warning
    sea(g, .3)
    crosshair(g, CX, 870, 1.0)
    p = ease_out(I.at('warning', .8))
    with g.at(CX, 980, S(out_back(p))):
        g.pill(0, 0, 280, 56, OCEAN, '⚠ WARNING', PARCH, 22)


def s8(g, u, I):   # now in real map data
    sea(g, .3)
    for gx in range(140, 900, 190):
        for gy in range(740, 1080, 170):
            g.circle(gx, gy, 5); g.fill(PARCH, .4)
    crosshair(g, CX, 870, 1.1)


def s9(g, u, I):   # a weather buoy named Soul
    sea(g, .32)
    p = ease_out(I.at('Soul', .8))
    with g.at(CX, 900 - 20 * math.sin(I.t * 2), S(.6 + .5 * p)):
        g.rrect(-18, -40, 36, 60, 10); g.fill('#D8B24A')
        g.circle(0, -50, 14); g.fill(GOLD)
    g.pill(CX, 1070, 180, 50, OCEAN, 'SOUL', PARCH, 20, a=p)


def s10(g, u, I):  # 16,000 feet of water
    g.rrect(60, 760, 860, 320, 0); g.fill(DEEP, .85)
    with g.at(CX, 820, 1.0):
        g.rrect(-18, -20, 36, 40, 8); g.fill('#D8B24A')
    p = ease_out(I.at('feet', .8))
    g.ctx.move_to(CX, 850); g.ctx.line_to(CX, lerp(850, 1060, p))
    g.stroke(ACCENT, 3, .7, dash=[8, 6])
    g.pill(CX, 1100, 260, 56, OCEAN, '16,000 FT', PARCH, 22, a=p)


def s11(g, u, I):  # most visited place on Earth
    sea(g, .3)
    crosshair(g, CX, 870, 1.0)
    p = ease_out(I.at('places', 1.0))
    with g.at(CX, 1050, S(out_back(p))):
        g.counter(CX, 0, 0, 999, p, '{:.0f}+', 46, PARCH)
    g.text(CX, 1090, 'VISITS', 20, PARCH, a=p)


def s12(g, u, I):  # nobody actually there
    sea(g, .3)
    crosshair(g, CX, 870, 1.0)
    g.qmark(CX, 770, 110, PARCH, a=.3 + .2 * math.sin(I.t * 3))


def s13(g, u, I):  # your GPS might send you there
    sea(g, .3)
    crosshair(g, CX, 870, .9)
    p = ease_out(I.at('here', .8))
    pin(g, lerp(250, CX, p), lerp(650, 870, p), .9)


def s14(g, u, I):  # cta
    mascots.draw(g, 'atlas', CX, 900, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14])}
