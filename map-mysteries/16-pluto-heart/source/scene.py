"""Map Mysteries #16: The Heart-Shaped Glacier on a Dwarf Planet (Pluto). Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
ACCENT = '#5CC8FF'
PLUTO_D = '#4A4C58'
PLUTO_L = '#8A8D99'
HEART = '#F2E9DD'
GOLD = '#FFD54A'


def S(v):
    return max(.001, v)


def pluto_disc(g, x, y, r):
    g.glow(x, y, r * 1.5, PLUTO_L, .3)
    g.circle(x, y, r)
    g.paint(g.rgrad(x - r * .3, y - r * .3, r * 1.6, [(0, PLUTO_L), (.6, PLUTO_D), (1, '#2A2C34')]))


def heart(g, cx, cy, r, col=HEART, a=1.0):
    g.circle(cx - r * .5, cy - r * .35, r * .62)
    g.fill(col, a)
    g.circle(cx + r * .5, cy - r * .35, r * .62)
    g.fill(col, a)
    g.poly([(cx - r * 1.05, cy - r * .15), (cx + r * 1.05, cy - r * .15), (cx, cy + r * 1.1)])
    g.fill(col, a)


def ship(g, x, y, s=1.0, rot=0.0):
    with g.at(x, y, S(s), rot):
        g.poly([(-10, 14), (0, -22), (10, 14)])
        g.fill('#C7CDD6')
        g.poly([(-22, 16), (-10, 14), (-10, 26)])
        g.fill(ACCENT, .8)
        g.poly([(22, 16), (10, 14), (10, 26)])
        g.fill(ACCENT, .8)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # poster: Pluto with glowing heart
    pluto_disc(g, CX, 870, 220)
    heart(g, CX, 870, 100)
    mascots.draw(g, 'atlas', CX, 1120, 140, I.t, 'look')


def s1(g, u, I):   # named Tombaugh Regio
    pluto_disc(g, CX, 850, 200)
    p = ease_out(I.at('discoverer.', .8))
    heart(g, CX, 850, S(60 + 40 * p))
    g.pill(CX, 1100, 360, 60, OCEAN, 'TOMBAUGH REGIO', PARCH, 20, a=p)


def s2(g, u, I):   # Clyde Tombaugh spotted it, 1930
    heart(g, CX, 800, 90)
    p = ease_out(I.at('1930.', .8))
    with g.at(CX, 1040, S(out_back(p))):
        g.pill(0, 0, 220, 56, OCEAN, '1930', PARCH, 24)
    mascots.draw(g, 'atlas', 280, 1050, 130, I.t, 'point')


def s3(g, u, I):   # Sputnik Planitia: nitrogen ice
    pluto_disc(g, CX, 850, 200)
    p = ease_out(I.at('ice.', .8))
    heart(g, CX, 850, 100)
    g.circle(CX - 50, 850, S(70 + 10 * p))
    g.fill(ACCENT, .35 * p)
    g.pill(CX, 1100, 320, 56, OCEAN, 'SPUTNIK PLANITIA', PARCH, 18, a=p)


def s4(g, u, I):   # 2.5 miles of ice thick
    g.rrect(60, 740, 860, 340, 0)
    g.fill(PLUTO_D, .5)
    g.rrect(60, 740, 860, 70, 0)
    g.fill(HEART, .85)
    p = ease_out(I.at('thick.', .8))
    g.ctx.move_to(CX, 740); g.ctx.line_to(CX, lerp(740, 1080, p * .3))
    g.stroke(ACCENT, 3, .8, dash=[8, 6])
    g.pill(CX, 1100, 260, 56, OCEAN, '2.5 MILES', PARCH, 22, a=p)


def s5(g, u, I):   # churns like a lava lamp
    heart(g, CX, 850, 100)
    for i in range(4):
        t = I.t * .6 + i * 1.7
        bx = CX + 70 * math.sin(t)
        by = 850 + 40 * math.cos(t * 1.3)
        g.circle(bx, by, 16 + 6 * math.sin(t * 2))
        g.fill(PLUTO_L, .5)


def s6(g, u, I):   # giant 30-mile ice cells churn
    heart(g, CX, 850, 100)
    p = ease_out(prog(u, .1, .9))
    cells = [(-50, -20), (40, -30), (0, 30), (-30, 40), (50, 20)]
    for i, (dx, dy) in enumerate(cells):
        a = clamp(p * 6 - i, 0, 1)
        g.poly([(CX + dx - 20, 850 + dy), (CX + dx, 850 + dy - 18),
                (CX + dx + 20, 850 + dy), (CX + dx, 850 + dy + 18)])
        g.stroke(PLUTO_D, 2, .7 * a)


def s7(g, u, I):   # New Horizons flew right over this heart
    pluto_disc(g, CX, 870, 190)
    heart(g, CX, 870, 95)
    p = ease_out(I.at('heart', .9))
    ship(g, lerp(150, 830, p), lerp(700, 650, p), 1.1, .15)
    g.pill(CX, 1110, 280, 54, OCEAN, 'JULY 2015', PARCH, 20, a=p)


def s8(g, u, I):   # Tombaugh died 1997, decades earlier
    heart(g, CX, 850, 80, a=.5)
    p = ease_out(I.at('1997,', .7))
    with g.at(CX, 1040, S(out_back(p))):
        g.pill(0, 0, 220, 56, OCEAN, '1997', PARCH, 24)
    p2 = ease_out(I.at('spacecraft', .8))
    if p2 > 0:
        with g.at(310, 650, S(.6 + .3 * p2), 0, .5 * p2):
            ship(g, 0, 0, 1.0)
            g.cross(0, 0, 1.6, '#D81E3A')
    mascots.draw(g, 'atlas', CX, 650, 130, I.t, 'think')


def s9(g, u, I):   # NASA carried his ashes aboard
    ship(g, CX, 850, 1.6)
    p = ease_out(I.at('ashes', .8))
    with g.at(CX, 950, S(out_back(p))):
        g.rrect(-16, -16, 32, 32, 8); g.fill(GOLD)
    g.text(CX, 1030, 'ASHES ABOARD', 20, PARCH, a=p)


def s10(g, u, I):  # flew past the world he discovered
    pluto_disc(g, 350, 870, 160)
    p = ease_out(I.at('discovered.', 1.0))
    ship(g, lerp(150, 780, p), lerp(900, 750, p), 1.1, .1)


def s11(g, u, I):  # straight over his own heart
    pluto_disc(g, CX, 870, 190)
    heart(g, CX, 870, 95)
    p = ease_out(prog(u, .1, .9))
    ship(g, lerp(150, 830, p), lerp(650, 650, p), 1.1, 0)
    g.glow(CX, 870, S(120 + 20 * math.sin(I.t * 3)), HEART, .25)


def s12(g, u, I):  # tipped Pluto onto its side
    p = ease_out(I.at('side.', 1.2))
    with g.at(CX, 870, 1.0, S(p * .9)):
        pluto_disc(g, 0, 0, 190)
        heart(g, 0, 0, 95)


def s13(g, u, I):  # heavy enough to roll it
    with g.at(CX, 870, 1.0, S(.5 + .3 * math.sin(I.t * 2))):
        pluto_disc(g, 0, 0, 190)
        heart(g, 0, 0, 95)


def s14(g, u, I):  # cta
    mascots.draw(g, 'atlas', CX, 900, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14])}
