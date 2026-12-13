"""Map Mysteries #32: Map Quiz: Is Australia an Island? Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
ACCENT = '#5CC8FF'
LAND = '#D9A86C'
GREEN_ICE = '#F4F7FA'
WHITE = '#FFFFFF'


def S(v):
    return max(.001, v)


def sea(g, a=.25):
    g.rrect(60, 760, 860, 400, 28); g.fill(OCEAN, a)


def landmass(g, x, y, s=1.0, a=1.0, col=LAND):
    with g.at(x, y, S(s), 0, a):
        g.poly([(-180, -40), (-100, -90), (20, -70), (140, -30), (170, 40),
                (90, 90), (-60, 100), (-160, 50)])
        g.fill(col)


def greenland(g, x, y, s=1.0, a=1.0, col=GREEN_ICE):
    with g.at(x, y, S(s), 0, a):
        g.poly([(-70, -140), (0, -160), (60, -80), (70, 40), (20, 150), (-50, 120), (-80, 0)])
        g.fill(col)


def plate(g, x, y, w, h, a=1.0):
    g.rrect(x - w / 2, y - h / 2, w, h, 10)
    g.stroke(PARCH, 3, a)
    for i in range(1, 4):
        g.ctx.move_to(x - w / 2, y - h / 2 + i * h / 4)
        g.ctx.line_to(x + w / 2, y - h / 2 + i * h / 4)
        g.stroke(PARCH, 1, a * .4)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # poster: island or continent?
    sea(g, .2)
    landmass(g, CX, 900, 1.2)
    g.qmark(CX, 680, 90, PARCH, a=.6)
    mascots.draw(g, 'atlas', CX + 280, 1120, 120, I.t, 'wow')


def s1(g, u, I):   # quick quiz: island or what?
    sea(g, .2)
    landmass(g, CX, 900, 1.1)
    p = (math.sin(I.t * 3) + 1) / 2
    g.qmark(CX, 700, 70 + 10 * p, ACCENT, a=.5)


def s2(g, u, I):   # surrounded by ocean
    sea(g, .3)
    landmass(g, CX, 900, 1.1)
    p = ease_out(prog(u, .1, 1.0))
    for i in range(6):
        ang = i * math.tau / 6
        r = lerp(220, 300, p)
        g.circle(CX + math.cos(ang) * r, 900 + math.sin(ang) * r * .5, 10)
        g.fill(ACCENT, .5 * clamp(p * 2))


def s3(g, u, I):   # actually a continent, not island
    sea(g, .2)
    landmass(g, CX, 900, 1.1)
    p = ease_out(I.at('island.', .8))
    g.pill(CX, 680, 280, 54, OCEAN, 'CONTINENT', PARCH, 22, a=clamp(p * 2))


def s4(g, u, I):   # what makes a continent?
    sea(g, .2)
    landmass(g, CX, 900, 1.0, a=.5)
    g.qmark(CX, 700, 100, PARCH, a=.4 + .2 * math.sin(I.t * 3))


def s5(g, u, I):   # size and geology matter
    sea(g, .2)
    p = ease_out(prog(u, .1, 1.0))
    landmass(g, CX, 900, lerp(.6, 1.2, p))
    plate(g, CX, 1050, lerp(100, 300, p), 60, a=clamp(p * 2))


def s6(g, u, I):   # its own tectonic plate
    sea(g, .2)
    landmass(g, CX, 850, 1.1)
    p = ease_out(prog(u, .1, 1.0))
    plate(g, CX, 850, lerp(200, 440, p), lerp(160, 260, p), a=clamp(p * 2))


def s7(g, u, I):   # enough for continent status
    sea(g, .2)
    landmass(g, CX, 900, 1.1)
    p = ease_out(I.at('sea.', .8))
    g.pill(CX, 650, 300, 52, OCEAN, 'CONTINENT STATUS', PARCH, 18, a=clamp(p * 2))


def s8(g, u, I):   # world's largest island?
    sea(g, .2)
    landmass(g, CX - 150, 900, .8, a=.4)
    g.qmark(CX + 150, 850, 110, PARCH, a=.5 + .2 * math.sin(I.t * 3))


def s9(g, u, I):   # greenland takes the title
    sea(g, .2)
    p = ease_out(prog(u, .1, 1.1))
    greenland(g, CX, 900, lerp(.5, 1.0, p))
    g.pill(CX, 660, 260, 50, OCEAN, 'GREENLAND', PARCH, 20, a=clamp(p * 2))


def s10(g, u, I):  # still its own continental shelf
    sea(g, .2)
    greenland(g, CX, 900, 1.0)
    p = ease_out(prog(u, .1, 1.0))
    g.ctx.rectangle(CX - 220 * p, 1080, 440 * p, 60)
    g.stroke(PARCH, 3, .6 * clamp(p * 2), dash=[10, 8])


def s11(g, u, I):  # size draws the line
    sea(g, .2)
    p = ease_out(prog(u, .1, 1.0))
    landmass(g, CX - 180, 950, .9, a=clamp(p * 2))
    greenland(g, CX + 160, 900, .55, a=clamp(p * 2))
    g.ctx.move_to(CX, 760); g.ctx.line_to(CX, 1140)
    g.stroke(PARCH, 2, .4 * clamp(p * 2), dash=[8, 8])


def s12(g, u, I):  # cta
    sea(g, .18)
    mascots.draw(g, 'atlas', CX, 1000, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12])}
